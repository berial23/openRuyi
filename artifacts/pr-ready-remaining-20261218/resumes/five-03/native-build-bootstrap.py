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
macro_mode = 'ON' if prepare else mode
assert package in ['colord', 'python-pyside6', 'llama-cpp', 'python-torch-ruyiai'] and mode in ['PREP', 'OFF', 'ON']
R = {'package': package, 'mode': mode, 'method': 'native openRuyi container rpmbuild', 'phases': []}
def save(): (O / 'build-result.json').write_text(json.dumps(R, indent=2) + '\n')
def run(label, argv, user=False, timeout=1200):
    def demote():
        os.setgroups([]); os.setgid(2000); os.setuid(2000)
    env = dict(os.environ, LANG='C.UTF-8', HOME='/tmp/builder' if user else '/root', MAX_JOBS=jobs, CMAKE_BUILD_PARALLEL_LEVEL=jobs)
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
    if prepare:
        run('install-base-tools', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', 'rpm-build', 'python-rpm-macros', 'pyproject-rpm-macros', 'gcc', 'gcc-c++', 'make', 'ninja-build', 'patch', 'git', 'tar', 'xz', 'gzip', 'unzip', 'findutils', 'diffutils', 'which', 'file'])
    top = Path('/tmp/rpmbuild'); top.mkdir(exist_ok=True)
    home = Path('/tmp/builder'); home.mkdir(exist_ok=True)
    for p in [top, home]: os.chown(p, 2000, 2000)
    with open('/etc/passwd', 'a') as f: f.write('builder:x:2000:2000:Disposable RPM builder:/tmp/builder:/bin/sh\n')
    with open('/etc/group', 'a') as f: f.write('builder:x:2000:\n')
    defines = ['--define', 'autorelease 1%{?dist}', '--define', 'autochangelog %{nil}',
               '--define', 'dist .nor.it20261217native' + macro_mode.lower(),
               '--define', 'bcond_override_default_tests ' + ('1' if macro_mode == 'ON' else '0'),
               '--define', '_topdir ' + str(top), '--define', '_sourcedir ' + str(inputs),
               '--define', '_smp_build_ncpus ' + jobs, '--define', '_smp_build_ncpus_max ' + jobs, '--define', '_smp_mflags -j' + jobs]
    R['build_environment_defines'] = defines
    reqs = run('buildrequires', ['rpmspec', '-q', '--buildrequires', *defines, str(spec)]).splitlines()
    assert all(not r.startswith(('error:', 'warning:')) for r in reqs)
    if prepare:
        run('install-buildrequires', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', *reqs])
    if prepare and package == 'colord':
        run('install-standard-mime-database', ['dnf', '-y', '--setopt=install_weak_deps=False', 'install', 'shared-mime-info'])
        run('update-standard-mime-cache', ['update-mime-database', '/usr/share/mime'])
        mime_probe = """import ctypes,tarfile,sys
from pathlib import Path
root=Path(sys.argv[1]);archive=next(root.glob('colord-*.tar.xz'))
with tarfile.open(archive) as t:
 member=next(m for m in t if m.isfile() and m.name.endswith('.icc'));data=t.extractfile(member).read()
gio=ctypes.CDLL('libgio-2.0.so.0');gio.g_content_type_guess.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_size_t,ctypes.POINTER(ctypes.c_int)];gio.g_content_type_guess.restype=ctypes.c_char_p
uncertain=ctypes.c_int();kind=gio.g_content_type_guess(member.name.encode(),data,len(data),ctypes.byref(uncertain)).decode()
print('ICC_FIXTURE',member.name,'CONTENT_TYPE',kind,'UNCERTAIN',uncertain.value);assert kind=='application/vnd.iccprofile'
"""
        run('verify-icc-mime-fixture', ['python3', '-c', mime_probe, str(inputs)])
    run('dependency-check', ['dnf', 'check'])
    run('environment-rpms', ['rpm', '-qa', '--qf', '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    assert run('architecture', ['rpm', '--eval', '%{_arch}']).strip() == architecture
    expanded = run('expanded-spec', ['rpmspec', '-P', *defines, str(spec)])
    patterns = {'colord': '-Dinstalled_tests=' + ('true' if macro_mode == 'ON' else 'false'),
                'python-pyside6': '-DINSTALL_TESTS=' + macro_mode,
                'llama-cpp': '-DLLAMA_TESTS_INSTALL=' + macro_mode,
                'python-torch-ruyiai': 'export INSTALL_TEST=' + macro_mode}
    assert patterns[package] in expanded, 'Actual parsed test-install option mismatch'
    if prepare:
        R.update(status='PASS', requirements=reqs);save();sys.exit(0)
    run('rpmbuild', ['rpmbuild', '-ba', *defines, str(spec)], user=True, timeout=21600)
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
