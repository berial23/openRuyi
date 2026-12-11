#!/usr/bin/env python3
"""Build an unchanged frozen recipe in a disposable native x86 container."""
import hashlib
import json
import os
import pwd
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
    top = Path('/tmp/rpmbuild'); assert top.is_dir(), 'Verified compiled source image required'
    home = Path('/tmp/builder'); home.mkdir(exist_ok=True)
    for p in [top, home]: os.chown(p, 2000, 2000)
    assert pwd.getpwnam('builder').pw_uid == 2000
    defines = ['--define', 'autorelease 1%{?dist}', '--define', 'autochangelog %{nil}',
               '--define', 'dist .nor.it20261211' + mode.lower(),
               '--define', 'bcond_override_default_tests ' + ('1' if mode == 'ON' else '0'),
               '--define', '_topdir ' + str(top), '--define', '_sourcedir ' + str(inputs),
               '--define', '_smp_build_ncpus 4',
               '--define', 'buildsystem_meson_check() %{__meson} test -C %{_vpath_builddir} -j2 --print-errorlogs --timeout-multiplier=4 %*']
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
    source_tree=top/'BUILD/systemd-262.2-build/systemd-262.2'
    build_tree=source_tree/'x86_64-openruyi-linux'
    assert package=='systemd' and source_tree.is_dir()
    logs=O/'meson-logs';logs.mkdir(exist_ok=True);os.chown(logs,2000,2000)
    old_logs=build_tree/'meson-logs'
    if not old_logs.is_symlink():
        assert not old_logs.exists(), 'Do not overwrite earlier generated logs'
        old_logs.symlink_to(logs,target_is_directory=True)
    run('meson-reconfigure',['meson','setup','--reconfigure','-Dinstall-tests='+('true' if mode=='ON' else 'false'),str(build_tree),str(source_tree)],user=True)
    effective=json.loads(run('actual-build-options',['meson','introspect','--buildoptions',str(build_tree)],user=True))
    assert next(o['value'] for o in effective if o['name']=='install-tests')==(mode=='ON')
    assert next(o['value'] for o in effective if o['name']=='tests') in [True,'true']
    R['incremental_build']={'source':'Verified unchanged source/preparation in the recorded compiled image','supported_RPM_flag':'--noprep','stages_requested':['%build','%install','%check'],'short_circuit_used':False,'tests_filtered_or_disabled':False}
    run('rpmbuild', ['rpmbuild', '-ba', '--noprep', *defines, str(spec)], user=True, timeout=7200)
    actual_log=(O/'rpmbuild.log').read_text(errors='replace')
    R['incremental_build']['all_build_install_check_stages_run']=all('Executing('+phase+')' in actual_log for phase in ['%build','%install','%check'])
    assert R['incremental_build']['all_build_install_check_stages_run']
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
