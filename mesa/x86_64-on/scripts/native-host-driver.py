#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
root = Path.home() / sys.argv[1]
arch = sys.argv[2]
base = sys.argv[3]
packages = ['libdrm', 'mesa'] if arch == 'x86_64' else ['mesa']
jobs, memory = ('2', '5g') if arch == 'x86_64' else ('6', '20g')
rows = []
for package in packages:
    prepared = None
    prep_result = None
    for mode in ['PREP', 'OFF', 'ON']:
        out = root / 'native-builds' / package / mode
        out.mkdir(parents=True, exist_ok=True)
        if (out / 'build-result.json').exists():
            raise RuntimeError('Existing evidence: inspect and resume explicitly instead of repeating ' + str(out))
        if mode != 'PREP' and prepared is None:
            result = {'package': package, 'mode': mode, 'status': 'BLOCKED_DEPENDENCY', 'error': 'Shared build dependency preparation failed; see PREP logs. Normal RPM build was not started.'}
            (out / 'build-result.json').write_text(json.dumps(result, indent=2) + '\n')
            rows.append(result)
            continue
        name = 'or-lm-build-' + arch + '-' + package + '-' + mode.lower()
        cmd = ['podman', 'run', '--init', '--name', name, '--pull=never', '--cpus=' + jobs, '--memory=' + memory, '--pids-limit=4096', '--ulimit=core=0:0', '--security-opt=label=disable', '--security-opt=seccomp=unconfined', '--mount', 'type=bind,source=' + str(root / 'native-inputs') + ',destination=/bundle,ro=true', '--mount', 'type=bind,source=' + str(out) + ',destination=/evidence,rw=true', base if mode == 'PREP' else prepared, 'python3', '/bundle/native-build.py', package, mode, arch, jobs]
        (out / 'command.json').write_text(json.dumps(cmd, indent=2) + '\n')
        with (out / 'container.log').open('wb') as log:
            process = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT)
        (out / 'container-inspect.json').write_bytes(subprocess.check_output(['podman', 'inspect', name]))
        result = json.loads((out / 'build-result.json').read_text()) if (out / 'build-result.json').exists() else {'status': 'CONTAINER_ERROR', 'error': 'No build result; see container.log'}
        if mode == 'PREP' and result['status'] == 'PASS':
            prepared = subprocess.check_output(['podman', 'commit', name, 'localhost/openruyi-lm-build-' + package + ':' + arch], text=True).strip()
            (out / 'prepared-image.json').write_text(json.dumps({'image': prepared, 'architecture': arch}, indent=2) + '\n')
        subprocess.run(['podman', 'rm', name], check=True, stdout=subprocess.DEVNULL)
        row = {'package': package, 'architecture': arch, 'mode': mode, 'status': result['status'], 'exit_code': process.returncode, 'error': result.get('error')}
        rows.append(row)
        (root / 'native-build-progress.json').write_text(json.dumps(rows, indent=2) + '\n')
        print(json.dumps(row), flush=True)
(root / 'native-build-complete.json').write_text(json.dumps(rows, indent=2) + '\n')
