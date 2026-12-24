#!/usr/bin/env python3
"""Build an unchanged frozen recipe in a disposable native container."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import traceback

O = Path('/evidence')
package, mode, architecture, jobs = sys.argv[1:]
prepare = mode == 'PREP'
macro_mode = 'OFF' if prepare else mode
assert package in ['libdrm', 'mesa'] and mode in ['PREP', 'OFF', 'ON']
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
    assert run('compiler-llvm', ['llvm-config-23','--version']).strip().startswith('23.')
    assert run('spirv-translator', ['pkg-config','--modversion','LLVMSPIRVLib']).strip().startswith('23.')
    run('environment-rpm', ['rpm', '--version'])
    if prepare:
        run('install-base-tools', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', 'rpm-build', 'gcc', 'gcc-c++', 'make', 'ninja-build', 'patch', 'git'])
    top = Path('/tmp/rpmbuild'); top.mkdir(exist_ok=True)
    home = Path('/tmp/builder'); home.mkdir(exist_ok=True)
    for p in [top, home]: os.chown(p, 2000, 2000)
    with open('/etc/passwd', 'a') as f: f.write('builder:x:2000:2000:Disposable RPM builder:/tmp/builder:/bin/sh\n')
    with open('/etc/group', 'a') as f: f.write('builder:x:2000:\n')
    defines = ['--define', 'autorelease 1%{?dist}', '--define', 'autochangelog %{nil}',
               '--define', 'dist .nor.it20261223' + macro_mode.lower(),
               '--define', 'bcond_override_default_tests ' + ('1' if macro_mode == 'ON' else '0'),
               '--define', '_topdir ' + str(top), '--define', '_sourcedir ' + str(inputs),
               '--define', '_smp_build_ncpus ' + jobs]
    R['build_environment_defines'] = defines
    reqs = run('buildrequires', ['rpmspec', '-q', '--buildrequires', *defines, str(spec)]).splitlines()
    assert all(not r.startswith(('error:', 'warning:')) for r in reqs)
    if prepare:
        run('install-buildrequires', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', *reqs])
    run('dependency-check', ['dnf', 'check'])
    run('environment-rpms', ['rpm', '-qa', '--qf', '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    assert run('architecture', ['rpm', '--eval', '%{_arch}']).strip() == architecture
    expanded = run('expanded-spec', ['rpmspec', '-P', *defines, str(spec)])
    option = '-Dinstall-test-programs=' if package == 'libdrm' else '-Dinstall-intel-gpu-tests='
    assert option + ('true' if macro_mode == 'ON' else 'false') in expanded
    if prepare:
        R.update(status='PASS', requirements=reqs);save();sys.exit(0)
    assert '1000-llvmpipe-fix-fallback-round-test.patch' in expanded
    assert '/usr/bin/meson test' in expanded
    assert all(n in expanded for n in frozen['inputs'] if n.endswith('.patch'))
    assert ('intel_*_mi_builder_test' in expanded)==(mode=='ON')
    assert ('gtest-all.cc' in expanded)==(mode=='ON')
    assert ('-Dbuild-tests=true' in expanded) == (mode=='ON')
    run('rpmbuild', ['rpmbuild', '-ba', *defines, str(spec)], user=True, timeout=36000)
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
    logs = Path('/evidence/meson-logs'); logs.mkdir(exist_ok=True)
    for source in Path('/tmp/rpmbuild').glob('BUILD/**/meson-logs'):
        if source.is_dir():
            destination=logs/str(source.relative_to('/tmp/rpmbuild/BUILD')).replace('/', '__')
            shutil.copytree(source, destination, dirs_exist_ok=True)
    save(); print('FINAL', package, mode, R['status'], R.get('error', ''), flush=True)
sys.exit(0 if R['status'] == 'PASS' else 1)
