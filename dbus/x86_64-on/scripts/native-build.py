#!/usr/bin/env python3
"""Build an unchanged frozen recipe in a disposable native x86 container."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

O = Path('/evidence')
package, mode = sys.argv[1:]
assert package in ['systemd', 'dbus'] and mode in ['OFF', 'ON']
R = {'package': package, 'mode': mode, 'method': 'native openRuyi container rpmbuild', 'phases': []}
def save(): (O / 'build-result.json').write_text(json.dumps(R, indent=2) + '\n')
def run(label, argv, user=False, timeout=1200):
    def demote():
        os.setgroups([]); os.setgid(2000); os.setuid(2000)
    env = dict(os.environ, LANG='C.UTF-8', HOME='/tmp/builder' if user else '/root')
    with (O / (label + '.log')).open('wb') as stdout, (O / (label + '.stderr.log')).open('wb') as stderr:
        p = subprocess.run(argv, stdout=stdout, stderr=stderr, env=env,
                           preexec_fn=demote if user else None, timeout=timeout)
    R['phases'].append({'label': label, 'command': argv, 'exit_code': p.returncode})
    save(); print(label, p.returncode, flush=True)
    assert p.returncode == 0, label + ' failed'
    return (O / (label + '.log')).read_text(errors='replace')

try:
    assert Path('/run/.containerenv').exists() and os.getuid() == 0
    inputs = Path('/bundle') / package
    spec = inputs / (package + '.spec')
    frozen = json.loads((inputs / 'frozen.json').read_text())
    for filename, digest in frozen['inputs'].items():
        assert hashlib.sha256((inputs / filename).read_bytes()).hexdigest() == digest
    R.update(frozen)
    run('environment-python', ['python3', '--version'])
    run('environment-rpm', ['rpm', '--version'])
    top = Path('/tmp/rpmbuild'); top.mkdir()
    home = Path('/tmp/builder'); home.mkdir()
    for p in [top, home]: os.chown(p, 2000, 2000)
    with open('/etc/passwd', 'a') as f: f.write('builder:x:2000:2000:Disposable RPM builder:/tmp/builder:/bin/sh\n')
    with open('/etc/group', 'a') as f: f.write('builder:x:2000:\n')
    defines = ['--define', 'autorelease 1%{?dist}', '--define', 'autochangelog %{nil}',
               '--define', 'dist .nor.it20261211' + mode.lower(),
               '--define', 'bcond_override_default_tests ' + ('1' if mode == 'ON' else '0'),
               '--define', '_topdir ' + str(top), '--define', '_sourcedir ' + str(inputs),
               '--define', '_smp_build_ncpus 2']
    R['build_environment_defines'] = defines
    reqs = run('buildrequires', ['rpmspec', '-q', '--buildrequires', *defines, str(spec)]).splitlines()
    assert all(not r.startswith(('error:', 'warning:')) for r in reqs)
    run('install-buildrequires', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', *reqs])
    run('dependency-check', ['dnf', 'check'])
    run('environment-rpms', ['rpm', '-qa', '--qf', '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    assert run('architecture', ['rpm', '--eval', '%{_arch}']).strip() == 'x86_64'
    expanded = run('expanded-spec', ['rpmspec', '-P', *defines, str(spec)])
    option = '-Dinstall-tests=' if package == 'systemd' else '-Dinstalled_tests='
    assert option + ('true' if mode == 'ON' else 'false') in expanded
    if package == 'dbus': assert '-Dmodular_tests=' + ('enabled' if mode == 'ON' else 'disabled') in expanded
    run('rpmbuild', ['rpmbuild', '-ba', *defines, str(spec)], user=True, timeout=7200)
    artifacts = []
    for p in sorted(top.glob('**/*.rpm')):
        if 'RPMS' not in p.parts and 'SRPMS' not in p.parts: continue
        target = O / 'rpms' / p.name; target.parent.mkdir(exist_ok=True)
        shutil.copyfile(p, target)
        artifacts.append({'filename': p.name, 'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'bytes': target.stat().st_size})
    assert artifacts
    R.update(status='PASS', artifacts=artifacts)
except Exception as error:
    R.update(status='FAIL', error=str(error))
    (O / 'exception.log').write_text(traceback.format_exc())
finally:
    save(); print('FINAL', package, mode, R['status'], R.get('error', ''), flush=True)
sys.exit(0 if R['status'] == 'PASS' else 1)
