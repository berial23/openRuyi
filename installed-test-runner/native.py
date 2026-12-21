"""Schedule a previously frozen set of ON bundles on its original test host."""
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import time
from pathlib import Path

from runner import timestamp

CODE = Path(__file__).resolve().parent
BASE = CODE.parent
ARCH = platform.machine()


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, data):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, indent=2) + '\n')
    tmp.replace(path)


def launch(suite, dest):
    cmd = list(suite['command'])
    if cmd[:2] == ['sudo', '-n']:
        cmd = cmd[2:]
    if cmd[:2] != ['podman', 'run'] or cmd[-2] != 'python3' or '--pull=never' not in cmd:
        raise ValueError('unexpected test command')
    src = next(i for i in cmd if 'destination=/bundle,' in i)
    folder = Path(src.split(',')[1].split('=', 1)[1])
    for target, expected in suite.get('mount_hashes', {}).items():
        mount = next(i for i in cmd if f'destination={target},ro=true' in i)
        if digest(Path(mount.split(',')[1].split('=', 1)[1])) != expected:
            raise ValueError(f'mounted input changed: {target}')
    for file, expected in suite['hashes'].items():
        if digest(folder / file) != expected:
            raise ValueError(f'script or input changed: {file}')
    config = json.loads((folder / 'config.json').read_text())
    if config['mode'] != 'ON' or config['architecture'] != ARCH:
        raise ValueError('wrong mode or architecture')
    for rpm in config['rpms']:
        if digest(folder / 'rpms' / rpm['file']) != rpm['sha256']:
            raise ValueError(f'RPM changed: {rpm["file"]}')
    mount = next(i for i in cmd if 'destination=/evidence,' in i)
    cmd[cmd.index(mount)] = f'type=bind,source={dest},destination=/evidence,rw=true'
    name = 'oru-' + str(os.getpid()) + '-' + suite['id']
    cmd[cmd.index('--name') + 1] = name
    cmd[-1] = '/runner/acceptance.py'
    cmd[-3:-3] = ['--mount', f'type=bind,source={CODE},destination=/runner,ro=true']
    save(dest / 'selection.json', suite)
    save(dest / 'command.json', cmd)
    start = time.monotonic()
    with (dest / 'container.log').open('wb') as log:
        result = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL)
    info = subprocess.run(['podman', 'inspect', name], capture_output=True)
    (dest / 'container-inspect.json').write_bytes(info.stdout + info.stderr)
    row = dict(container_exit=result.returncode, duration_s=round(time.monotonic() - start, 2))
    if info.returncode == 0 and result.returncode != 125:
        state = json.loads(info.stdout)[0]['State']
        row['oom'] = state.get('OOMKilled')
        clean = subprocess.run(['podman', 'rm', name], capture_output=True)
        (dest / 'cleanup.log').write_bytes(clean.stdout + clean.stderr)
        row['cleanup'] = clean.returncode
    path = dest / 'result.json'
    if path.exists():
        report = json.loads(path.read_text())
        row.update(status=report.get('status'), error=report.get('error'),
                   counts=report.get('entry_counts'), installation=report.get('installation'))
    else:
        row.update(status='CONTAINER_ERROR', error=(dest / 'container.log').read_text(errors='replace')[-300:])
    return row


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if not args:
        raise SystemExit("usage: runner.py native RUN_ID [PACKAGE ...]")
    run, *packages = args
    if not re.fullmatch('[a-z0-9-]+', run):
        raise ValueError('invalid run id')
    dest = BASE / run
    dest.mkdir()
    plan_file = BASE / 'plan.json'
    plan = json.loads(plan_file.read_text())
    write = lambda name, data: save(dest / name, data)
    write('start.json', dict(pid=os.getpid(), arch=ARCH, started=timestamp(), uid=os.getuid(),
                             plan=digest(plan_file), kernel=platform.release(),
                             scripts={p.name: digest(p) for p in CODE.glob('*.py')}))
    snapshot = ['rpm', '-qa', '--qf', '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\\n']
    before = sorted(subprocess.check_output(snapshot).splitlines())
    suites = [s for p in plan if not packages or p['package'] in packages for s in p['suites']]
    keys = [(p['package'], entry) for p in plan for s in p['suites'] for entry in s['entries']]
    if len(keys) != len(set(keys)):
        raise ValueError('multiple execution environments for the same entry')
    # Keep the long upstream PMTU sweep behind all shorter profiles.
    suites.sort(key=lambda s: s['id'] == 'kronosnet-1')
    incomplete = []
    for s in suites:
        folder = dest / s['id']
        folder.mkdir()
        print(timestamp(), 'START', s['id'], flush=True)
        try:
            if os.getuid() and s['command'][0] == 'sudo':
                raise PermissionError('requires original rootful container settings')
            # Untagged parent layers can be absent from the default images listing.
            image = s['command'][-3]
            probe = subprocess.run(['podman', 'image', 'exists', image], capture_output=True, text=True)
            if probe.returncode:
                raise RuntimeError(f'cannot resolve {image} ({probe.returncode}): {probe.stderr}')
            row = launch(s, folder)
        except Exception as exc:
            row = dict(status='ERROR', error=str(exc))
        if row.get('container_exit') != 0 or row.get('cleanup') != 0 or row.get('status') == 'ERROR':
            incomplete.append(s['id'])
        save(folder / 'done.json', row)
        print(timestamp(), s['id'], row, flush=True)
    after = sorted(subprocess.check_output(snapshot).splitlines())
    write('complete.json', dict(finished=timestamp(), host_packages_unchanged=before == after,
                                scheduled=len(suites), incomplete=incomplete))
    if incomplete or before != after or not suites:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
