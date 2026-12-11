#!/usr/bin/env python3
"""Fresh containers for each profile; retain commands, scripts, logs, cleanup."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import subprocess
import sys
root = Path.home() / sys.argv[1]
arch, image = sys.argv[2:4]
packages = sys.argv[4:]
if '--modes' in packages:
    split = packages.index('--modes')
    modes = packages[split + 1:]
    packages = packages[:split]
else:
    modes = ['OFF', 'ON']
assert arch in ['riscv64', 'x86_64']
assert subprocess.run(['sudo', '-n', 'true']).returncode == 0
if subprocess.run(['sudo', '-n', 'podman', 'image', 'exists', image]).returncode:
    with (root / 'rootful-image-load.log').open('wb') as log:
        save = subprocess.Popen(['podman', 'save', image], stdout=subprocess.PIPE, stderr=log)
        load = subprocess.run(['sudo', '-n', 'podman', 'load'], stdin=save.stdout, stdout=log, stderr=subprocess.STDOUT)
        save.stdout.close()
        assert save.wait() == load.returncode == 0

def execute(package):
    rows = []
    for mode in modes:
        folder = root / 'bundles' / (arch + '-' + package + '-' + mode)
        out = root / 'results' / arch / package / mode
        out.mkdir(parents=True, exist_ok=True)
        assert not (out / 'result.json').exists(), 'Preserve completed evidence; use another run path to retry'
        for name in ['config.json', 'harness.py', 'base-harness.py']:
            (out / name).write_bytes((folder / name).read_bytes())
        podman = ['sudo', '-n', 'podman']
        name = 'or-rp-runtime-' + arch + '-' + package + '-' + mode.lower() + '-20261212'
        extra = ['--tmpfs', '/tmp:rw,size=1g,mode=1777', '--tmpfs', '/run:rw,exec,size=128m,mode=755',
                 '--security-opt', 'seccomp=unconfined', '--security-opt', 'label=disable']
        if package in ['libdrm', 'mesa'] and Path('/dev/dri').is_dir():
            extra += ['--device', '/dev/dri']
        if package == 'rtkit':
            for cap in ['SYS_NICE', 'SYS_RESOURCE', 'DAC_READ_SEARCH']:
                extra += ['--cap-add', cap]
        if package == 'systemd':
            for cap in ['SYS_ADMIN', 'SYS_PTRACE', 'DAC_READ_SEARCH', 'NET_ADMIN', 'MKNOD', 'LINUX_IMMUTABLE']:
                extra += ['--cap-add', cap]
        cmd = podman + ['run', '--init', '--name', name, '--pull=never', '--memory=4g', '--pids-limit=2048',
                       '--ulimit=core=0:0', '--security-opt=no-new-privileges', *extra,
                       '--mount', 'type=bind,source=' + str(folder) + ',destination=/bundle,ro=true',
                       '--mount', 'type=bind,source=' + str(out) + ',destination=/evidence,rw=true',
                       image, 'python3', '/bundle/harness.py']
        (out / 'command.json').write_text(json.dumps(cmd, indent=2) + '\n')
        with (out / 'container.log').open('wb') as log:
            process = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
        (out / 'container-inspect.json').write_bytes(subprocess.check_output(podman + ['inspect', name]))
        cleanup = subprocess.run(podman + ['rm', name], capture_output=True, text=True)
        (out / 'container-cleanup.log').write_text(cleanup.stdout + cleanup.stderr)
        assert cleanup.returncode == 0
        data = json.loads((out / 'result.json').read_text()) if (out / 'result.json').exists() else {'status': 'CONTAINER_ERROR'}
        rows.append({'package': package, 'mode': mode, 'container_exit': process.returncode,
                     'status': data.get('status'), 'error': data.get('error'), 'entry_counts': data.get('entry_counts')})
        (root / (package + '-runtime-progress.json')).write_text(json.dumps(rows, indent=2) + '\n')
        print(json.dumps(rows[-1]), flush=True)
    return rows
with ThreadPoolExecutor(max_workers=2) as pool:
    rows = [r for group in pool.map(execute, packages) for r in group]
(root / 'runtime-complete.json').write_text(json.dumps(rows, indent=2) + '\n')
