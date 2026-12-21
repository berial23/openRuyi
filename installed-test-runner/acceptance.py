"""In-container bridge for archived openRuyi harnesses. Never run on the host."""
import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

from runner import wait_for_case, timestamp

OUT = Path('/evidence')


def restrict_entries(scope, names):
    """A package may reset statuses while preparing test data."""
    allowed = set(names)

    def filtered(function):
        def wrapper():
            result = function()
            for entry in scope['ENTRIES']:
                if entry['path'] not in allowed:
                    entry['status'] = 'NOT_SELECTED'
            return result
        return wrapper

    for key in ('inventory', 'setup_common'):
        if key in scope:
            scope[key] = filtered(scope[key])


def main():
    if not Path('/run/.containerenv').is_file() or os.getuid() != 0:
        raise SystemExit('a disposable test container is required')
    suite = json.loads((OUT / 'selection.json').read_text())
    path = Path(suite['command'][-1])
    scope = dict(__name__='__main__', __file__=str(path))
    source = path.read_text()
    # All archived harnesses define their functions before the top-level try.
    setup, marker, body = source.partition('\ntry:\n')
    if not marker or 'main()' not in body and 'kronos-extended' not in path.name:
        raise RuntimeError('unrecognized harness')
    exec(compile(setup, str(path), 'exec'), scope)
    kronos = path.name == 'kronos-extended-entry.py'
    if path.name == 'supplemental.py':
        # Keep the archived wrapper's root/user choice and private bus setup.
        requested = {Path(name).name for name in suite['entries']}
        if not requested.issubset(scope['selected']):
            raise ValueError('entry outside original supplemental scope')
        scope['selected'] = requested
    if 'inventory' in scope and path.name == 'harness.py':
        restrict_entries(scope, suite['entries'])

    def run(label, args, timeout=300, check=True, user=False, env=None):
        log = OUT / (label + '.log')
        start = time.monotonic()
        started_at = timestamp()
        identity = dict(user=2000, group=2000, extra_groups=[]) if user else {}
        with log.open('wb') as sink:
            child = subprocess.Popen(args, env=env, cwd='/tmp/tester', stdout=sink,
                                     stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                                     start_new_session=True, **identity)
            # Mirror the archived Podman harness's hard timeout. Preserve the
            # actual wait status even if the child exits before signal delivery.
            status = wait_for_case(child, timeout, threading.Event(), timeout_grace_s=0)
        phase = dict(phase=label, command=args, exit_code=child.returncode, timeout=status == 'TIMEOUT',
                     seconds=round(time.monotonic() - start, 4), log=log.name, uid=2000 if user else 0)
        with (OUT / 'runner.jsonl').open('a') as stream:
            print(json.dumps(dict(started_at=started_at, timeout_s=timeout, timeout_grace_s=0, status=status,
                                  duration_s=phase['seconds'], log_path=log.name,
                                  name=label, exit_code=child.returncode)), file=stream)
        scope['R']['phases'].append(phase)
        scope['save']()
        print(label, child.returncode, flush=True)
        if kronos:
            return phase
        if check and status != 'PASS':
            raise RuntimeError(f'{label} failed; see {log.name}')
        return phase, log.read_text(errors='replace')

    if path.name == 'supplemental.py':
        scope['original_run_for_selected'] = run
    else:
        scope['run'] = run
    exec(compile(marker + body, str(path), 'exec'), scope)
    return int(scope['R'].get('status') == 'ERROR')


if __name__ == '__main__':
    sys.exit(main())
