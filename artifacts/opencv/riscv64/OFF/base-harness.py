#!/usr/bin/env python3
"""Validate unchanged-layout first-six RPMs inside a disposable native container."""
import configparser
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import signal
import subprocess
import time
import traceback
import tarfile
import threading
import glob

C = json.loads(Path('/bundle/config.json').read_text())
O = Path('/evidence')
R = {k: C[k] for k in ['package','architecture','mode','source_manifest','rpms']}
R.update(phases=[], tests=[], started_at=time.strftime('%FT%T%z'),
         scope=C.get('execution_scope','Native architecture; rootless disposable openRuyi container on host kernel. No boot, firmware, desktop or hardware certification.'),
         harness_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if C.get('opencv_retest'):
    R['opencv_retest']=C['opencv_retest']
    R['fixture_sha256']=C['fixture_sha256']
    R['fixture_provenance']=C['fixture_provenance']
if C.get('native_retest'):
    R['native_retest']=C['native_retest']
    R['additional_test_packages']=C.get('additional_test_packages',[])

def save():
    (O/'result.json').write_text(json.dumps(R,ensure_ascii=False,indent=2)+'\n')

def require(v, message):
    if not v: raise AssertionError(message)

def run(label, args, timeout=300, check=True, user=False, env=None):
    def setup():
        os.setsid()
        if user:
            os.setgroups([]);os.setgid(2000);os.setuid(2000)
    start=time.monotonic();expired=False
    with (O/(label+'.log')).open('wb') as f:
        p=subprocess.Popen(args,stdout=f,stderr=subprocess.STDOUT,preexec_fn=setup,env=env,cwd='/tmp/tester')
        try: p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            expired=True
            try:os.killpg(p.pid,signal.SIGKILL)
            except ProcessLookupError:pass
            p.wait(timeout=10)
    output=(O/(label+'.log')).read_text(errors='replace')
    row={'phase':label,'command':args,'exit_code':p.returncode,'timeout':expired,
         'seconds':round(time.monotonic()-start,3),'log':label+'.log','uid':2000 if user else 0}
    R['phases'].append(row);save();print(label,p.returncode,flush=True)
    if check: require(p.returncode==0 and not expired,label+' failed; see '+label+'.log')
    return row,output

def smoke():
    pkg=C['package'].split(':')[0]
    commands={
      'colord':[['python3','-c','import ctypes; ctypes.CDLL("libcolord.so.2"); print("colord library load OK")']],
      'glib':[['python3','-c','import ctypes; g=ctypes.CDLL("libglib-2.0.so.0"); g.g_get_monotonic_time.restype=ctypes.c_int64; assert g.g_get_monotonic_time()>0; print("GLib monotonic clock OK")']],
      'gtk3':[['python3','-c','import ctypes; g=ctypes.CDLL("libgtk-3.so.0"); assert g.gtk_get_major_version()==3; print("GTK major version 3 OK")']],
      'mariadb':[['mariadb','--version']],
      'systemd':[['/usr/bin/systemctl','--version'],['/usr/bin/systemd-analyze','--version']],
      'dbus':[['/usr/bin/dbus-run-session','--','/usr/bin/dbus-send','--session','--print-reply','--dest=org.freedesktop.DBus','/org/freedesktop/DBus','org.freedesktop.DBus.ListNames']],
      'libdrm':[['python3','-c','import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")']],
      'mesa':[['python3','-c','import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")']],
      'rtkit':[['/usr/bin/rtkitctl','--version']],
      'pipewire':[['/usr/bin/pipewire','--version']],
      'hdf5':[['python3','-c','import ctypes; ctypes.CDLL('+repr(C.get('smoke_library','libhdf5.so.320'))+'); print("HDF5 library load OK")']],
      'llama-cpp':[['/usr/bin/llama-cli','--version']],
      'python-torch-ruyiai':[['python3','-c','import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)']],
      'opencv':[['python3','-c','import ctypes; ctypes.CDLL('+repr(C.get('smoke_library'))+'); print("OpenCV core load OK")']],
      'python-pyside6':[['python3','-c','from PySide6.QtCore import qVersion; print(qVersion())']],
      'SDL2':[['python3','-c','import ctypes; s=ctypes.CDLL("libSDL2-2.0.so.0"); assert s.SDL_Init(0)==0; s.SDL_Quit(); print("SDL_Init/SDL_Quit OK")']],
      'python-dbus-python':[['python3','-c','import dbus; print(dbus.__version__)']],
      'upower':[['python3','-c','import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")']],
      'ibus':[['ibus','version']],
      'strace':[['strace','-V']],
      'signon':[['python3','-c','import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")']],
      'gimp':[['gimp','--version']],
      'libqb':[['python3','-c','import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")']],
      'kronosnet':[['python3','-c','import ctypes; ctypes.CDLL("libknet.so.1"); print("libknet load OK")']],
      'gcab':[['gcab','--version']],
      **{p:[['python3','-c','import ctypes; ctypes.CDLL('+repr(C.get('smoke_library'))+'); print("library load OK")']] for p in ['kpipewire','graphene','glib-networking','json-glib','gdk-pixbuf','libsoup']}}
    for i,argv in enumerate(commands[pkg]):run('smoke-'+str(i),argv,user=True)
    R['production_smoke']='PASS';save()

def execute():
    pkg=C['package'].split(':')[0];commands=[]
    if C.get('private_xvfb'):
        sink=(O/'xvfb.log').open('wb');p=subprocess.Popen(['Xvfb',':99','-screen','0','1024x768x24','-nolisten','tcp','-ac'],stdout=sink,stderr=subprocess.STDOUT)
        for _ in range(50):
            if Path('/tmp/.X11-unix/X99').exists():break
            time.sleep(0.1)
        require(p.poll() is None and Path('/tmp/.X11-unix/X99').exists(),'Private Xvfb did not start')
        R['private_display']='Xvfb :99, container-only 1024x768x24';C.setdefault('test_environment',{})['DISPLAY']=':99'
    if C.get('focus_x11_test_windows'):
        require(hashlib.sha256(Path('/bundle/x11-focus-fixture.py').read_bytes()).hexdigest()==C['focus_fixture_sha256'],'Focus fixture SHA mismatch')
        sink=(O/'x11-focus-fixture.log').open('wb');subprocess.Popen(['python3','/bundle/x11-focus-fixture.py'],stdout=sink,stderr=subprocess.STDOUT,env=dict(os.environ,DISPLAY=':99'))
        R['focus_fixture']='Private Xvfb only: focus ibus-compose windows; no test source modification.'
    descriptors=[Path(f) for f in C['test_payload'] if '/share/installed-tests/' in f and f.endswith('.test')]
    if descriptors:
        R['test_coverage']='all-installed-descriptors-except-benchmarks-and-hardware-stress'
        for path in sorted(descriptors):
            if str(path) in C.get('excluded_test_entries',{}):
                R['tests'].append({'name':str(path),'status':'NOT_RUN','reason':C['excluded_test_entries'][str(path)]});continue
            if 'benchmark-' in str(path) or 'alsa-stress' in str(path):
                R['tests'].append({'name':str(path),'status':'NOT_RUN','reason':'Benchmark or hardware stress entry excluded from runtime validation.'});continue
            conf=configparser.ConfigParser(interpolation=None);conf.read(path)
            sec=conf['Test'];env={}
            for assignment in sec.get('TestEnvironment','').split(';'):
                if assignment:
                    k,v=assignment.split('=',1);env[k]=v
            commands.append((str(path),shlex.split(sec['Exec']),env))
    elif pkg=='systemd':
        R['test_coverage']='selected-installed-unit-tests; no boot/integration claim'
        for name in ['test-hashmap','test-id128','test-list','test-string-util']:
            path='/usr/lib/systemd/tests/unit-tests/'+name
            require(path in C['test_payload'],'Missing selected installed test '+path)
            commands.append((name,[path],{}))
    elif pkg=='mesa':
        R['test_coverage']='all-installed-Intel-MI-builder-tests; hardware-dependent'
        commands=[(Path(f).name,[f],{}) for f in C['test_payload'] if Path(f).name.startswith('intel_') and f.endswith('_mi_builder_test')]
    elif pkg=='libdrm':
        R['test_coverage']='safe installed DRM device enumeration; no stress or modeset'
        commands=[('drmdevice',['/usr/bin/drmdevice'],{}),('modetest-connectors',['/usr/bin/modetest','-c'],{})]
    elif pkg=='rtkit':
        R['test_coverage']='installed rtkit-test on private system D-Bus; private authorization fixture when requested'
        # A private bus/service is confined to this container's PID and mount namespaces.
        run('private-system-bus',['sh','-c','mkdir -p /run/dbus; dbus-daemon --system --fork --nopidfile'])
        def service(label,argv):
            sink=(O/(label+'.log')).open('wb')
            process=subprocess.Popen(argv,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            def drain():
                while True:
                    chunk=os.read(process.stdout.fileno(),4096)
                    if not chunk:break
                    sink.write(chunk);sink.flush()
            threading.Thread(target=drain,daemon=True).start()
            R.setdefault('private_services',[]).append({'name':label,'command':argv,'pid':process.pid,'log_transport':'pipe drained by parent; rtkit RLIMIT_FSIZE=0 respected'})
            return process
        if C.get('rtkit_private_polkit'):
            rule=Path('/etc/polkit-1/rules.d/00-installed-rtkit-test.rules');rule.parent.mkdir(parents=True,exist_ok=True)
            rule.write_text('polkit.addRule(function(action, subject) { if (subject.user == "tester" && (action.id == "org.freedesktop.RealtimeKit1.acquire-high-priority" || action.id == "org.freedesktop.RealtimeKit1.acquire-real-time")) return polkit.Result.YES; });\n')
            (O/'temporary-polkit-fixture.rules').write_bytes(rule.read_bytes())
            _,files=run('polkit-package-files',['rpm','-ql','polkit'])
            binary=next(p for p in files.splitlines() if p.endswith('/polkitd') and Path(p).is_file())
            polkit=service('private-polkit-daemon',[binary,'--no-debug']);time.sleep(1)
            R['authorization_fixture']='Private container only: tester user and two rtkit actions; shipped policy and host service unchanged.'
        daemon=service('private-rtkit-daemon',['/usr/libexec/rtkit-daemon','--no-chroot','--stderr']);time.sleep(1)
        commands=[('rtkit-test',['/usr/libexec/installed-tests/rtkit/rtkit-test'],{})]
    elif pkg=='llama-cpp':
        R['test_coverage']='four representative installed parser/grammar tests; no model inference or GPU claim'
        commands=[(name,['/usr/bin/'+name],{}) for name in ['test-arg-parser','test-json-schema','test-grammar-parser','test-grammar-integration']]
    elif pkg=='python-torch-ruyiai':
        R['test_coverage']='two representative installed CPU key-value store executables; no full PyTorch or GPU claim'
        for name in ['HashStoreTest','FileStoreTest']:
            path='/usr/lib64/python3.14/site-packages/torch/bin/'+name
            require(path in C['test_payload'],'Missing selected installed Torch test '+path)
            commands.append((name,[path],{'OMP_NUM_THREADS':'2','MKL_NUM_THREADS':'2'}))
    elif pkg=='kpipewire':
        R['test_coverage']='three installed CLI startup/help checks; live Wayland recording integration not run'
        R['tests'].append({'name':'live-Wayland-recording-integration','status':'NOT_RUN','reason':'Requires a running Plasma Wayland compositor, screen-cast portal and PipeWire session; not provided by this disposable headless container.'})
        for name in ['recordme','kpipewireheadlesstest','xdp-recordme']:
            path='/usr/bin/'+name;require(path in C['test_payload'],'Missing installed KPipeWire program '+path)
            commands.append((name+' --help',[path,'--help'],{'QT_QPA_PLATFORM':'offscreen','QT_QUICK_BACKEND':'software'}))
    elif pkg=='hdf5':
        R['test_coverage']='both installed upstream test executables with matching source fixtures'
        fixture=Path('/bundle')/C['fixture_archive']
        require(hashlib.sha256(fixture.read_bytes()).hexdigest()==C['fixture_sha256'],'HDF5 fixture SHA mismatch')
        dest=Path('/tmp/hdf5-source-data');dest.mkdir()
        with tarfile.open(fixture) as archive:
            for member in archive.getmembers():
                target=(dest/member.name).resolve()
                require(target.is_relative_to(dest),'Unsafe fixture path')
                if member.isfile():
                    target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(archive.extractfile(member).read())
        commands=[(name,['/usr/bin/'+name],{'srcdir':str(dest)}) for name in ['testhdf5','h5_api_test']]
    elif pkg=='opencv':
        R['test_coverage']='installed OpenCV core suite; no full module or external test-data claim'
        commands=[('opencv_test_core',['/usr/bin/opencv_test_core'],{})]
        if C.get('opencv_retest'):
            fixture=Path('/bundle')/C['fixture_archive'];require(hashlib.sha256(fixture.read_bytes()).hexdigest()==C['fixture_sha256'],'OpenCV fixture SHA mismatch')
            dest=Path('/tmp/opencv-fixtures');dest.mkdir()
            with tarfile.open(fixture) as archive:
                for member in archive.getmembers():
                    target=(dest/member.name).resolve();require(target.is_relative_to(dest),'Unsafe fixture path')
                    if member.isfile():target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(archive.extractfile(member).read())
            selected=C['opencv_retest']['test_names'];require(len(selected)==8 and len(set(selected))==8,'Expected exactly eight original failed tests')
            commands=[('opencv_test_core-eight-fixture-retests',['/usr/bin/opencv_test_core','--gtest_filter='+':'.join(selected)],
                       {'OPENCV_TEST_DATA_PATH':str(dest/'opencv-extra/testdata'),'OPENCV_SAMPLES_DATA_PATH':str(dest/'opencv-samples')})]
            R['test_coverage']='exact eight previously failing core entries; pinned official fixtures; full suite not rerun'
    elif pkg=='python-pyside6':
        R['test_coverage']='installed API extractor and XML converter tests; no display GUI claim'
        commands=[(Path(f).name,[f],{'QT_QPA_PLATFORM':'offscreen'}) for f in C['test_payload'] if '/apiextractor/tests/' in f or f.endswith('/qtxmltosphinxtest')]
        if C.get('native_retest'):
            selected=C['native_retest']['test_names'];commands=[c for c in commands if c[0] in selected]
            require({c[0] for c in commands}==set(selected),'Requested native retest entry missing')
            R['test_coverage']='previously failing testresolvetype with explicit Clang built-in header prerequisite; prior full-run evidence preserved'
    elif pkg=='signon':
        R['test_coverage']='four installed Qt unit-test executables; daemon/session integration not run'
        for name in ['signon-passwordplugin-tests','tst_access_control_manager','tst_access_control_manager_helper','tst_database']:
            f=next(p for p in C['test_payload'] if Path(p).name==name)
            commands.append((name,[f],{'QT_QPA_PLATFORM':'offscreen'}))
    elif pkg=='libqb':
        R['test_coverage']='installed libqb test programs; direct IPC server helper covered by its wrapper'
        import shutil
        for f in C['test_payload']:
            if '/libqb/tests/' in f:
                target=Path('/tmp/tester')/Path(f).name
                if os.path.isfile(f):
                    if os.access(f,os.X_OK):target.symlink_to(f)
                    else:shutil.copyfile(f,target)
        commands=[(Path(f).name,[f],{}) for f in C['test_payload'] if '/libqb/tests/' in f and f.endswith('.test') and Path(f).name!='ipc_sock.test']
    elif pkg=='kronosnet':
        names=['api_knet_addrtostr_test','api_knet_strtoaddr_test','api_knet_get_compress_list_test','api_knet_get_crypto_list_test','api_knet_get_transport_list_test']
        R['test_coverage']='five installed address/provider enumeration tests; no live network reconfiguration'
        for name in names:
            f=next(p for p in C['test_payload'] if Path(p).name==name);commands.append((name,[f],{}))
    elif pkg=='strace':
        R['test_coverage']='four installed syscall regression wrappers'
        for name in ['getpid','getuid','getgid','uname']:
            path=next((p for p in C['test_payload'] if p in ['/usr/libexec/strace/tests/'+name+'.gen.test','/usr/libexec/strace/tests/'+name+'.test']),None);require(path,'Missing installed wrapper '+name)
            (Path('/tmp/tester')/name).symlink_to('/usr/libexec/strace/tests/'+name)
            commands.append((name,['sh',path],{'srcdir':'/usr/libexec/strace/tests','STRACE':'/usr/bin/strace','TIMEOUT_DURATION':'300'}))
    elif pkg=='gimp':
        import shutil
        R['test_coverage']='installed import test framework with one PNG fixture owned by the same GIMP RPM; not the full external format corpus'
        _,files=run('gimp-package-files',['rpm','-ql','gimp'])
        image=next(Path(f) for f in files.splitlines() if f.endswith('.png') and Path(f).is_file())
        fixture=Path('/tmp/tester/gimp-data');fixture.mkdir();os.chown(fixture,2000,2000)
        shutil.copyfile(image,fixture/'fixture.png')
        texts={'config.ini':'[main]\nverbose=1\n[png]\nenabled=True\nplugin-import=file-png-load\nextension=png\ntests=one.ini\n','one.ini':'[test-1]\nenabled=True\ndescription=PNG fixture from the installed GIMP RPM\nfolder=./\nfiles=one.files\n','one.files':'fixture.png,EXPECTED_OK\n'}
        for name,text in texts.items():(fixture/name).write_text(text)
        for p in fixture.iterdir():os.chown(p,2000,2000)
        R['gimp_fixture']={'installed_source':str(image),'sha256':hashlib.sha256(image.read_bytes()).hexdigest()}
        path=next(p for p in C['test_payload'] if p.endswith('/batch-import-tests.py'))
        code='import sys;sys.path.insert(0,'+repr(str(Path(path).parent))+');exec(compile(open('+repr(path)+').read(),'+repr(path)+',"exec"))'
        binary=shutil.which('gimp-console-3.2') or shutil.which('gimp')
        commands=[('gimp-installed-import-framework',[binary,'--no-interface','--no-data','--no-splash','--new-instance','--batch-interpreter=python-fu-eval','--batch',code,'--quit'],{'GIMP_TESTS_CONFIG_FILE':str(fixture/'config.ini'),'GIMP_TESTS_DATA_FOLDER':str(fixture)+'/','GIMP_TESTS_LOG_FILE':'/tmp/tester/gimp-tests.log'})]
    if C.get('selected_test_entries'):
        selected=set(C['selected_test_entries']);commands=[c for c in commands if c[0] in selected]
        require({c[0] for c in commands}==selected,'Selected installed entries not all present')
        order={name:i for i,name in enumerate(C['selected_test_entries'])};commands.sort(key=lambda c:order[c[0]])
        R['test_coverage']='exact selected previously unrun installed entries; original results retained'
    base=dict(os.environ,HOME='/tmp/tester',USER='tester',LOGNAME='tester',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8')
    for i,(name,argv,extra) in enumerate(commands):
        if pkg=='SDL2':extra.update(SDL_VIDEODRIVER=C.get('sdl_video_driver','dummy'),SDL_AUDIODRIVER='dummy')
        env={**base,**C.get('test_environment',{}),**extra}
        if pkg=='ibus':
            script='''ibus-daemon --replace --xim --panel=disable --config=disable --verbose > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap 'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine > "$HOME/ibus-engines.log" 2>&1; then ready=1; break; fi; sleep 0.1; done; test "$ready" = 1 || exit 125; "$@"'''
            if C.get('ibus_config_backend'):
                script=script.replace('--config=disable','--config=default')
                ready='''backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep 0.1; done; test "$backend" = 1 || exit 126; "$@"'''
                script=script.replace('; "$@"','; '+ready)
            argv=['dbus-run-session','--','sh','-c',script,'sh']+argv
        if pkg=='upower':argv=['umockdev-wrapper']+argv
        phase,out=run('test-%04d'%i,argv,timeout=C.get('test_entry_timeouts',{}).get(name,C.get('test_timeout',900 if pkg in ['opencv','upower'] else 600 if pkg=='SDL2' else 300 if pkg=='hdf5' else 120)),check=False,user=pkg not in ['libdrm','mesa'] and not (pkg=='libqb' and name=='sock_ipc_wrapper.test'),env=env)
        status='TIMEOUT' if phase['timeout'] else 'PASS' if phase['exit_code']==0 else 'SKIP' if phase['exit_code']==77 else 'FAIL'
        tap={'pass':0,'fail':0,'skip':0}
        for line in out.splitlines():
            if re.match(r'^\s*(not )?ok\b',line):
                key='skip' if re.search(r'#\s*(SKIP|TODO)\b',line,re.I) else 'fail' if line.lstrip().startswith('not ok') else 'pass'
                tap[key]+=1
        if tap['fail']:status='FAIL'
        reason=None
        gtest_pass=re.search(r'\[\s*PASSED\s*\]\s+(\d+)\s+tests?',out)
        gtest_skip=re.search(r'\[\s*SKIPPED\s*\]\s+(\d+)\s+tests?',out)
        gtest_fail=re.search(r'\[\s*FAILED\s*\]\s+(\d+)\s+tests?',out)
        if gtest_fail and int(gtest_fail[1]):status='FAIL'
        if pkg=='gimp':
            import xml.etree.ElementTree as ET
            p=Path('/tmp/tester/gimp-tests.xml')
            if p.exists():
                (O/'gimp-tests.xml').write_bytes(p.read_bytes());xml=ET.parse(p).getroot()
                if not list(xml.iter('testcase')) or list(xml.iter('failure')) or list(xml.iter('error')):status='FAIL'
            else:status='FAIL'
        if pkg=='opencv' and C.get('opencv_retest'):
            executed=re.findall(r'^\[\s*RUN\s*\]\s+(\S+)',out,re.M)
            require(set(executed)==set(C['opencv_retest']['test_names']) and len(executed)==8,'The exact eight OpenCV tests were not all executed')
            if status=='PASS':require(gtest_pass and int(gtest_pass[1])==8 and not gtest_skip,'OpenCV targeted retest did not report 8 passing cases')
        if pkg=='mesa' and gtest_skip and (not gtest_pass or int(gtest_pass[1])==0):
            status='BLOCKED';reason='All GoogleTest cases skipped; no compatible Intel DRM GPU.'
        if pkg=='mesa' and 'Failed to find a DRM device' in out:
            status='BLOCKED';reason='Installed Intel MI builder tests cannot find a compatible DRM GPU; raw GoogleTest failures preserved.'
        if pkg=='libdrm' and 'Permission denied' in out:
            status='BLOCKED';reason='DRM node exists but opening it was denied.'
        if pkg in ['libdrm','mesa'] and not Path('/dev/dri').exists():
            if status in ['FAIL','SKIP']:status='BLOCKED';reason='No accessible DRM/render node on this host/container.'
        if pkg=='rtkit' and any(s in out for s in ['AccessDenied','ServiceUnknown','not permitted','failed','Failed']):
            status='FAIL' if C.get('rtkit_private_polkit') else 'BLOCKED';reason='The private container service cannot complete priority requests; inspect service logs.'
        if pkg=='rtkit' and status=='PASS':
            require(all(s in out for s in ['Successfully became high priority.','nice level: -10','Successfully became realtime.','SCHED_RR with priority 10']),'rtkit returned zero without completing scheduling changes')
        R['tests'].append({'name':name,'command':argv,'status':status,'exit_code':phase['exit_code'],
                           'log':phase['log'],'tap':tap,'reason':reason,'environment':extra,
                           'gtest_summary':{'passed':int(gtest_pass[1]) if gtest_pass else None,
                                            'failed':int(gtest_fail[1]) if gtest_fail else 0,
                                            'skipped':int(gtest_skip[1]) if gtest_skip else 0}});save()
    require(bool(commands),'No installed runtime test commands selected')

def main():
    O.mkdir(exist_ok=True)
    require(os.getuid()==0 and (os.getpid()==1 or Path('/proc/1/comm').read_text().strip() in ['podman-init','catatonit','tini']) and Path('/run/.containerenv').exists(),'Run only inside a private Podman container')
    for p in ['/tmp/tester','/tmp/tester/run']:
        Path(p).mkdir(exist_ok=True);os.chown(p,2000,2000)
    Path('/tmp/tester/run').chmod(0o700)
    with open('/etc/passwd','a') as f:f.write('tester:x:2000:2000:Test user:/tmp/tester:/bin/sh\n')
    with open('/etc/group','a') as f:f.write('tester:x:2000:\n')
    save()
    _,arch=run('architecture',['rpm','--eval','%{_arch}']);require(arch.strip()==C['architecture'],'Architecture mismatch')
    _,baseline=run('baseline-rpms',['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    digest=hashlib.sha256(('\n'.join(sorted(baseline.splitlines()))+'\n').encode()).hexdigest()
    require(digest==C['baseline_sha256'],'Baseline RPM database differs')
    for rpm in C['rpms']:
        path=Path('/bundle/rpms')/rpm['file']
        require(hashlib.file_digest(path.open('rb'),'sha256').hexdigest()==rpm['sha256'],'RPM SHA256 mismatch')
    dnf=['dnf','-y','--setopt=install_weak_deps=False','--setopt=localpkg_gpgcheck=False','--setopt=optional_metadata_types=filelists']
    prerequisites=list(C.get('additional_test_packages',[]))
    if C.get('require_systemd_udev'):
        row,_=run('udev-zero-provider-check',['rpm','-q','libudev-zero'],check=False)
        if row['exit_code']==0:run('udev-standard-provider-swap',dnf+['swap','libudev-zero','systemd-udev'],timeout=900)
        if 'systemd-udev' not in prerequisites:prerequisites.append('systemd-udev')
    run('install',dnf+['--refresh','install']+['/bundle/rpms/'+r['file'] for r in C['rpms']]+prerequisites,timeout=900)
    if C.get('require_systemd_udev'):
        _,provider=run('udev-standard-library-owner',['rpm','-qf','--qf','%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n','/usr/lib64/libudev.so.1'])
        require(provider.startswith('systemd-udev-'),'Mock test requires the standard systemd libudev implementation')
        run('udev-provider-versions',['rpm','-q','systemd-udev','systemd-libs','glibc'])
    if C.get('additional_test_packages'):
        run('test-prerequisites-nevra',['rpm','-q','--whatprovides','--qf','%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n']+C['additional_test_packages'])
        if C['package']=='python-pyside6':
            _,resource=run('clang-resource-directory',['clang','-print-resource-dir'])
            header=Path(resource.strip())/'include/stddef.h';require(header.is_file(),'Clang built-in stddef.h is unavailable')
            run('clang-resource-owner',['rpm','-qf',str(header)])
    _,versions=run('installed-nevra',['rpm','-q','--qf','%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n']+[r['name'] for r in C['rpms']])
    require(set(versions.splitlines())=={r['name']+'-'+r['version']+'-'+r['release']+'.'+r['arch'] for r in C['rpms']},'Installed version differs from selected artifact')
    run('dependency-check',['dnf','check'])
    run('installed-rpms',['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    R['installation']='PASS'
    if C['mode']=='ON':
        require(bool(C['test_payload']),'ON contains no test payload')
        require(all(os.path.lexists(p) for p in C['test_payload']),'Installed test payload incomplete')
        for i in range(0,len(C['test_payload']),100):
            paths=C['test_payload'][i:i+100]
            _,owners=run('owners-%03d'%(i//100),['rpm','-qf','--qf','%{NAME}\n']+paths)
            require(owners.splitlines()==[C['test_owners'][p] for p in paths],'Unexpected test file ownership')
        _,output=run('rpm-verify',['rpm','-V']+[r['name'] for r in C['rpms']],check=False)
        damaged=[line for line in output.splitlines() if line.split() and line.split()[-1] in C['test_payload']]
        require(not damaged,'Installed test payload verification failed: '+str(damaged))
        R['payload_check']='PASS'
    else:
        require(not any(os.path.lexists(p) for p in C['test_payload']),'OFF unexpectedly installs ON-only test files')
        require(not any(glob.glob(pattern) for pattern in C.get('negative_test_globs',[])),'OFF unexpectedly installs a test path covered by the SPEC')
        for directory,allowed in C.get('directory_allowlist',{}).items():
            require(Path(directory).is_dir() and sorted(p.name for p in Path(directory).iterdir())==sorted(allowed),'Unexpected native test payload in '+directory)
        R['payload_check']='PASS_ABSENT'
    smoke()
    if C['mode']=='ON':execute()
    statuses={t['status'] for t in R['tests']}
    R['status']='FAIL' if statuses & {'FAIL','TIMEOUT'} else 'BLOCKED' if 'BLOCKED' in statuses else 'PASS_PARTIAL' if C['mode']=='ON' and C['package'].split(':')[0] in ['systemd','llama-cpp','opencv','python-pyside6','python-torch-ruyiai'] else 'PASS_WITH_SKIPS' if statuses & {'SKIP','NOT_RUN'} else 'PASS'

try:main()
except Exception as e:
    R.update(status='ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:
    R['finished_at']=time.strftime('%FT%T%z');save();print(R.get('status'),R.get('error',''),flush=True)
