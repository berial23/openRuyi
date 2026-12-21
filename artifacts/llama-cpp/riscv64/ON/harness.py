#!/usr/bin/env python3
"""Inventory installed RPM payload and account for every test entry in a private container."""
import collections,configparser,ctypes,hashlib,json,os,re,shlex,shutil,stat,subprocess,time,traceback
from pathlib import Path

# Reuse the verified installation/ownership/smoke checks; replace its selected-test adapter.
base=Path('/bundle/base-harness.py').read_text().split('\ntry:main()')[0]
base=base.replace("os.getpid()==1 and Path('/run/.containerenv').exists()", "(os.getpid()==1 or Path('/proc/1/comm').read_text().strip() in ['podman-init','catatonit','tini']) and Path('/run/.containerenv').exists()")
exec(compile(base,'/bundle/base-harness.py','exec'),globals())
original_execute=execute
PKG=C['package'].split(':')[0]
ENTRIES=[];FILES=[]

def blocked(entry,category,reason,prerequisites):
    entry.update(status='BLOCKED_'+category,reason=reason,prerequisites=prerequisites)

def entry(path,argv=None,kind='native'):
    d=dict(name=path,path=path,kind=kind,command=argv or [path],status='PENDING',prerequisites=[])
    ENTRIES.append(d);return d

def systemd_manual_command(p):
    n=Path(p).name
    if n=='test-sleep':return [p,'1ms']
    if n=='test-journal-append':return [p]
    if n=='test-install':return [p]
    if n=='test-bus-benchmark':
        code='''import subprocess,sys
p=sys.argv[1]
for args in [[p,'chart','direct','1ms'],['dbus-run-session','--',p,'chart','legacy','1ms']]:
 print('SCENARIO',args,flush=True);subprocess.run(args,check=True)
'''
    elif n=='test-chase-manual':
        code='''import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('/tmp/chase-acceptance');root.mkdir();target=root/'input';target.write_text('fixture');link=root/'link';link.symlink_to('input')
for args in [[p,'--open',str(link)],[p,'--nofollow',str(link)],[p,str(root/'..'/'chase-acceptance'/'input')]]:
 r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);print(r.stdout,flush=True);assert r.returncode==0 and 'failed:' not in r.stdout.lower() and str(root) in r.stdout
'''
    elif n=='test-tar':
        code='''import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('/tmp/tar-acceptance');root.mkdir();src=root/'source';src.mkdir();(src/'payload').write_bytes(b'installed tar roundtrip\\n'*128);archive=root/'data.tar';dst=root/'restored'
for args in [[p,'-c',str(archive),str(src)],[p,'-x',str(archive),str(dst)]]:subprocess.run(args,check=True)
assert (dst/'payload').read_bytes()==(src/'payload').read_bytes();print('create/extract payload bytes matched',flush=True)
'''
    elif n=='test-coredump-vacuum':
        code='''import subprocess,sys,pathlib,time
root=pathlib.Path('/var/lib/systemd/coredump');root.mkdir(parents=True,exist_ok=True)
for i in range(10):(root/('core.acceptance.0.0123456789abcdef0123456789abcdef.1.%d'%i)).write_bytes(b'x'*16384)
subprocess.run([sys.argv[1]],check=True);remaining=sum(p.stat().st_blocks*512 for p in root.iterdir() if p.is_file());print('remaining allocated bytes',remaining,flush=True);assert remaining<=70*1024
'''
    elif n=='test-thp':
        code='''import subprocess,sys,ctypes,errno
libc=ctypes.CDLL(None,use_errno=True)
for mode,flag,advised in [('no-disable',0,0),('disable',1,0),('madvise',1,2)]:
 child=subprocess.run(['python3','-c','import ctypes,os,sys;libc=ctypes.CDLL(None,use_errno=True);r=libc.prctl(41,int(sys.argv[2]),int(sys.argv[4]),0,0);print("prctl",r,"errno",ctypes.get_errno(),flush=True);sys.exit(77) if r<0 else os.execv(sys.argv[1],[sys.argv[1],sys.argv[3]])',sys.argv[1],str(flag),mode,str(advised)])
 if child.returncode==77:print('test skipped: kernel does not support THP mode '+mode,flush=True)
 else:assert child.returncode==0,(mode,child.returncode)
'''
    else:raise RuntimeError('No finite manual-entry scenario: '+n)
    return ['python3','-c',code,p]

def ibus_session_command(argv):
    script='''ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap 'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"'''
    return ['dbus-run-session','--','sh','-c',script,'sh']+argv

def inventory():
    gpu=[]
    for card in sorted(Path('/sys/class/drm').glob('card[0-9]*')):
        if '-' in card.name:continue
        vendor=card/'device/vendor';node=Path('/dev/dri')/card.name
        gpu.append(dict(card=card.name,vendor=vendor.read_text().strip() if vendor.exists() else None,driver=(card/'device/driver').resolve().name,node=str(node),readable=os.access(node,os.R_OK),writable=os.access(node,os.W_OK)))
        if PKG=='libdrm' and gpu[-1]['readable'] and gpu[-1]['writable']:
            class Version(ctypes.Structure):
                _fields_=[('major',ctypes.c_int),('minor',ctypes.c_int),('patch',ctypes.c_int),('name_len',ctypes.c_int),('name',ctypes.c_char_p),('date_len',ctypes.c_int),('date',ctypes.c_char_p),('desc_len',ctypes.c_int),('desc',ctypes.c_char_p)]
            fd=None;version=None
            try:
                drm=ctypes.CDLL('libdrm.so.2');drm.drmGetVersion.argtypes=[ctypes.c_int];drm.drmGetVersion.restype=ctypes.POINTER(Version);drm.drmFreeVersion.argtypes=[ctypes.POINTER(Version)]
                fd=os.open(node,os.O_RDWR);version=drm.drmGetVersion(fd)
                if version:gpu[-1]['drm_driver_name']=version.contents.name.decode()
            except (OSError,ValueError) as error:gpu[-1]['version_query_error']=str(error)
            finally:
                if version:drm.drmFreeVersion(version)
                if fd is not None:os.close(fd)
    R['drm_environment']=gpu
    files={f['path']:f for f in C['rpm_file_inventory']}
    payload=sorted(set(C['test_payload'])|{p for p,f in files.items() if any(s in p for s in C['additional_test_roots']) or '/tests/' in p or (stat.S_ISREG(f['mode']) and f['mode']&0o111 and ('test' in p.lower() or '/examples/' in p))})
    require(all(os.path.lexists(p) for p in payload),'RPM-listed test file missing from the installed image')
    for start in range(0,len(payload),100):
        subset=payload[start:start+100];_,owners=run('inventory-owners-%03d'%(start//100),['rpm','-qf','--qf','%{NAME}\n']+subset)
        require(owners.splitlines()==[files[p]['owner'] for p in subset],'Full inventory file ownership mismatch')
    _,verify=run('inventory-rpm-integrity',['rpm','-V']+[r['name'] for r in C['rpms']],check=False)
    require(not any(line.split() and line.split()[-1] in payload for line in verify.splitlines()),'Full test inventory integrity verification failed')
    descriptors=[p for p in payload if p.endswith('.test') and '/share/installed-tests/' in p]
    covered={};descript={}
    for p in descriptors:
        cfg=configparser.ConfigParser(interpolation=None);cfg.read(p);s=cfg['Test'];argv=shlex.split(s['Exec']);env={}
        for a in s.get('TestEnvironment','').split(';'):
            if a:k,v=a.split('=',1);env[k]=v
        d=entry(p,argv,'installed-test-descriptor');d.update(environment=env,descriptor=dict(s));descript[p]=d
        tokens=list(argv)
        for arg in argv:
            try:tokens.extend(shlex.split(arg))
            except ValueError:pass
        for a in tokens:
            if a in payload:covered.setdefault(a,[]).append(p)
    helpers={
      'glib':set(['appinfo-test', 'apps', 'assert-msg-test', 'basic-application', 'codegen-test-extension.py', 'dbus-launch', 'echo-script', 'fake-service-name', 'gdbus-connection-flush-helper', 'gdbus-testserver', 'gsubprocess-testprog', 'messages-low-memory', 'snapinfo-test', 'spawn-path-search-helper', 'spawn-test-helper', 'test-spawn-echo', 'testing-helper', 'autorun.exe']),
      'glib-networking':{'create-files.sh','update-certificate-test.py','update-chain-with-new-root.py','update-test-database.py'},
      'dbus':{'test-service','test-sleep-forever','test-apparmor-activation','GetAllMatchRules.py','dbus-test-tool'},
      'libsoup':{'ntlm-test-helper','ws-test-helper'},
      'python-dbus-python':{'cross-test-client.py','cross-test-server.py','run-test.sh','test-client.py','test-service.py','wait-for-name.py'},
      'ibus':{'ibus-dconf','ibus-desktop-testing-autostart','ibus-desktop-testing-module','xkb-latin-layouts'},
      'libqb':{'ipc_sock.test','crash_test_dummy','file_change_bytes','blackbox-segfault.sh'},
      'systemd':{'sys-script.py','test-coredump-stacktrace','test-dbus-name-holder','test-modem-manager-mock','test-resolved-dummy-server'},
      'gimp':{'gimpconfig.py','gimpexporttests.py','gimplogger.py','gimptestframework.py'},
    }.get(PKG,set())
    for p in payload:
        q=Path(p);meta=files.get(p,{});row=dict(path=p,owner=meta.get('owner'),rpm_mode=meta.get('mode'),role='data-or-configuration')
        if q.is_file():
            with q.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
            row.update(bytes=q.stat().st_size,sha256=digest)
        if p in descript:row['role']='descriptor';row['entries']=[p]
        elif p in covered:row.update(role='descriptor-program' if os.access(q,os.X_OK) else 'descriptor-data',entries=covered[p])
        elif q.is_symlink():row.update(role='symlink',target=os.readlink(q))
        elif PKG=='systemd' and '/integration-tests/TEST-' in p and q.name=='meson.build':
            d=entry(p,[],kind='boot-integration-suite-definition');d['command']=[];row.update(role='suite-definition',entries=[p])
        elif q.is_file() and (os.access(q,os.X_OK) or (PKG=='strace' and p.endswith('.test')) or (PKG=='systemd' and '/testunits/' in p and q.name.startswith('TEST-') and q.suffix in ['.sh','.py'])):
            name=q.name
            if re.search(r'\.so(?:\.|$)',name) or q.suffix in ['.desktop','.conf','.la']:row['role']='loadable-library-or-configuration'
            elif q.suffix in ['.c','.cpp','.h','.hpp'] or '/qtpy2cpp_lib/tests/baseline/' in p:row.update(role='source-or-baseline-fixture',reason='Input/reference data consumed by the installed Python converter test, not an independent executable suite.')
            elif name in helpers or (PKG=='glib-networking' and '/files/' in p):
                row.update(role='helper',reason='Fixture/service/helper consumed by the installed '+PKG+' test runner; not an independent test suite.')
                if PKG=='libqb' and name=='ipc_sock.test':row['covered_by']='sock_ipc_wrapper.test'
            elif PKG=='strace' and not name.endswith('.test'):
                wrappers=[x for x in payload if x in [p+'.gen.test',p+'.test']]
                row.update(role='test-program-covered-by-wrapper' if wrappers else 'test-harness-helper',entries=wrappers)
            elif PKG=='systemd' and '/unit-tests/' not in p and '/manual-tests/' not in p and not name.startswith('TEST-'):
                row.update(role='integration-harness-or-helper',reason='Installed systemd boot-image harness/helper, consumed by TEST-* integration entries; no independent test verdict.')
            elif PKG=='systemd' and '/testdata/' in p and '/testdata/units/' not in p:
                row.update(role='integration-unit-payload-helper',reason='Child program/fixture launched by its boot-image TEST-* service unit with supplied arguments, environment and inherited file descriptors; not a stand-alone test.')
            else:
                argv=['sh',p] if PKG=='strace' or q.suffix=='.sh' else ['python3',p] if q.suffix=='.py' else [p]
                d=entry(p,argv);row.update(role='test-entry',entries=[p])
        FILES.append(row)
    for d in ENTRIES:classify(d)
    R.update(test_inventory=FILES,test_entries=ENTRIES,inventory_complete=True,
             inventory_policy='All RPM-controlled test files and installed-test metadata; helper/data roles explicit. Each independent entry has a command or concrete prerequisite. No representative test selection.')
    (O/'installed-test-inventory.json').write_text(json.dumps(dict(files=FILES,entries=ENTRIES),ensure_ascii=False,indent=2)+'\n');save()

def classify(d):
    p=d['path'];n=Path(p).name
    if PKG=='gtk3' and n in ['cairo','display','encoding','keysyms','rectangle','rgba','seat','visual','tree-performance']:
        d['command']=[p,'--tap','-k']
    if PKG=='gtk3' and n in ['accessibility-dump','state-record']:
        directory=Path(p).parent/('a11ytests' if n=='accessibility-dump' else 'state')
        d['command']=[p,'--tap','-k','--directory',str(directory)]
        d['prerequisites']=['All installed upstream fixtures in '+str(directory)+'; actual missing-fixture output retained if absent']
    if PKG=='glib' and n=='gdbus-overflow':
        d['prerequisites']=['Independent upstream /gdbus/overflow GTest, not registered by Meson because of upstream unreliability; normal finite invocation attempted and actual exit/timeout retained.']
    if PKG=='glib' and n=='gdbus-test-codegen':
        d['prerequisites']=['matching installed GDBus code generation fixtures and toolchain; actual probe output retained']
    if PKG=='systemd':
        if '/integration-tests/' in p or '/testunits/' in p or '/testdata/units/' in p:
            blocked(d,'ENVIRONMENT','This installed integration entry must run in a disposable booted systemd test image; this private container does not boot systemd as PID 1 and has no delegated system cgroup/device namespace.',
                    ['Booted disposable VM/image with systemd PID 1','mkosi/integration wrapper and matching systemd image','delegated cgroup v2 and virtual block/network devices; TPM tests additionally need swtpm/TPM'])
        elif ('/manual-tests/' in p or '/unit-tests/manual/' in p) and n!='test-hostname-pick-word':
            needs='operator-supplied scenario and interactive observation'
            if re.search('net|acd|ndisc|ipv4ll|modem',n):needs='isolated network interface/peer and explicit network address or packet scenario'
            elif re.search('partition|qcow|install|shift-uid',n):needs='operator-selected disposable disk image, mount tree or partition device and arguments'
            elif re.search('inhibit|sleep|homectl|session|prompt|ask-password',n):needs='booted logind/homed session, an interactive terminal and operator responses'
            elif re.search('journal|coredump',n):needs='booted journald/coredump service and operator-supplied journal/crash fixture'
            exact={'test-acd':'network interface name and IPv4 address in an isolated address-conflict scenario','test-bpf-restrict-fsaccess':'BPF LSM-capable kernel, privileged isolated policy and an attach/check/mmap target path','test-fdstore':'a supervising systemd service with NOTIFY_SOCKET and a store/check/listen/exit scenario','test-nft-set':'an isolated nftables namespace, family/table/set and all six command arguments','test-ns':'disposable chroot/project trees and namespace privileges','test-qcow2':'input QCOW2 and reference raw image paths','test-shift-uid':'a disposable file tree plus UID shift/range arguments','test-tar':'input tree/output archive paths for -c or -x','test-udev-rule-runner':'a selected device/syspath and corresponding udev rules','test-luo':'a booted disposable live-update environment and store/check mode','test-homed-regression-31896':'a booted homed service on system D-Bus and disposable home/credential setup'}
            needs=exact.get(n,needs)
            blocked(d,'MANUAL','Upstream manual-test entry: '+needs+'.',[needs,'The previous default invocation, where attempted, remains in historical evidence'])
            concrete={
              'test-display-quota':('ENVIRONMENT','quota-enabled disposable filesystem, a selected user and known quota limits; this container overlay has no quota test filesystem'),
              'test-dnssec-complex':('ENVIRONMENT','a booted systemd-resolved service with DNSSEC enabled on system D-Bus and reachable upstream public DNSSEC test domains'),
              'test-journal-dump':('DATA','an existing valid binary .journal fixture with a known expected header; no such journal is installed in this container'),
              'test-reread-partition-table-manual':('HARDWARE','a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed'),
              'test-shift-uid':('ENVIRONMENT','a disposable file tree and user namespace mapping covering both original and shifted UID/GID ranges; this rootless namespace cannot chown to an additional shifted range'),
            }
            if n in concrete:
                category,req=concrete[n];blocked(d,category,'Required fixture/environment: '+req+'.',[req])
            automatic={'test-bus-benchmark','test-chase-manual','test-coredump-vacuum','test-install','test-journal-append','test-sleep','test-tar','test-thp'}
            if n in automatic:
                d.update(status='PENDING',reason='Finite upstream entry with an explicit private-container scenario; the manual installation directory alone does not imply human interaction.',prerequisites=['Disposable container-only files and process settings; exact command and assertions are recorded.'])
                d['command']=systemd_manual_command(p)
        if n=='test-hostname-pick-word':
            override=C.get('test_environment',{}).get('SYSTEMD_HOSTNAME_WORDLIST_PATH')
            roots=[override] if override else ['/etc/systemd/hostname-wordlist','/run/systemd/hostname-wordlist','/usr/local/lib/systemd/hostname-wordlist','/usr/lib/systemd/hostname-wordlist']
            if not any((Path(root)/'1').is_file() for root in roots):
                blocked(d,'DATA','systemd 262.2 reads numbered hostname-wordlist/1 files, not /usr/share/dict/words; no configured first wordlist is available.',
                        ['A nonempty valid numbered wordlist named 1 in a systemd/hostname-wordlist configuration directory, or SYSTEMD_HOSTNAME_WORDLIST_PATH pointing to a private fixture directory'])
    if PKG=='libdrm' and n not in ['drmdevice','modetest','modeprint']:
        family=next((v for k,v in [('amdgpu','AMD AMDGPU'),('etnaviv','Vivante etnaviv'),('exynos','Samsung Exynos FIMD/G2D'),('tegra','NVIDIA Tegra DRM/VIC')] if n.startswith(k)),'DRM/KMS')
        usable=[g for g in R['drm_environment'] if g['readable'] and g['writable']]
        matching=[g for g in usable if family=='DRM/KMS' or next((k for k in ['amdgpu','etnaviv','exynos','tegra'] if n.startswith(k)),'') in g['driver']]
        if not matching:blocked(d,'HARDWARE','No accessible '+family+' device with a matching driver; actual card/permission probe is recorded in drm_environment.',[family+' DRM device and matching kernel driver','read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC'])
        elif n=='proptest':blocked(d,'MANUAL','Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration.',['DRM object ID, property ID and valid property value for the selected connector/CRTC','exclusive display access and observation of the requested change'])
    if PKG=='libdrm' and n=='modeprint':
        cards=sorted(Path('/dev/dri').glob('card*'))
        if not cards or not any(os.access(p,os.R_OK|os.W_OK) for p in cards):
            blocked(d,'HARDWARE','modeprint requires a DRM module name and an accessible card; available card nodes cannot be opened by this rootless verification user.',['DRM module name corresponding to the tested card','read/write permission on /dev/dri/cardN; current host user is not permitted to open it'])
        else:
            try:
                driver=next((g.get('drm_driver_name',g['driver']) for g in R['drm_environment'] if g['node']==str(cards[0])),(Path('/sys/class/drm')/cards[0].name/'device/driver').resolve().name)
                d['command']=[p,driver]
            except OSError:blocked(d,'ENVIRONMENT','Cannot determine the module argument for modeprint.',['the DRM module name for the accessible card'])
    if PKG=='libdrm' and n=='modetest':
        usable=[g for g in R['drm_environment'] if g['readable'] and g['writable'] and g.get('drm_driver_name')]
        d['command']=[p]+(['-M',usable[0]['drm_driver_name']] if usable else [])+['-c']
    if PKG=='mesa' and not any(g['vendor']=='0x8086' and g['readable'] and g['writable'] for g in R['drm_environment']):blocked(d,'HARDWARE','Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none.',['Intel GPU generation matching '+n,'matching Intel kernel DRM driver and accessible card/render node'])
    if PKG=='kpipewire':blocked(d,'ENVIRONMENT','Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.',['Wayland compositor with screencast protocol','PipeWire daemon and session manager','xdg-desktop-portal screencast backend','portal source selection/permission and recording output verification'])
    if PKG=='SDL2' and d['kind']!='installed-test-descriptor':
        automatic={'testiconv','testlock','testoffscreen','testsem','testresample','torturethread','testfile','testloadso'}
        if n=='testloadso':d['command']=[p,'--hello','libc.so.6']
        if n=='testresample':d['command']=[p,'/usr/libexec/installed-tests/SDL2/sample.wav','/tmp/tester/resampled.wav','22050','1']
        if n=='testsem':d['command']=[p,'10']
        if n=='testlock':
            code='''import subprocess,signal,time,sys
c=subprocess.Popen([sys.argv[1]],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);time.sleep(4);c.send_signal(signal.SIGINT)
try:out=c.communicate(timeout=30)[0]
except subprocess.TimeoutExpired:c.kill();out=c.communicate()[0];sys.stdout.buffer.write(out);sys.exit(1)
sys.stdout.buffer.write(out);print('UPSTREAM_EXIT',c.returncode,'EXPECTED_SIGTERM_EXIT',signal.SIGTERM);sys.exit(0 if c.returncode==signal.SIGTERM and out.count(b'working!')>=2 and b'Cleaning up...' in out and b"Couldn't lock" not in out and b"Couldn't unlock" not in out else 1)
'''
            d['command']=['python3','-c',code,p];d['prerequisites']=['automatic SIGINT after mutex contention, using the upstream-installed signal/cleanup handler']
        if n not in automatic:
            req='display/input event loop and operator visual/input verification'
            if re.search('joystick|controller|haptic|rumble|hotplug|sensor',n):req='matching joystick/game controller/haptic/sensor device and operator input/hotplug'
            elif re.search('audio|wave|surround',n):req='working ALSA capture/playback device, sample audio and operator listening/capture verification'
            elif re.search('gl|vulkan|shader',n):req='compatible OpenGL/GLES/Vulkan device/window surface and visual rendering verification'
            blocked(d,'MANUAL','Interactive SDL test/demo: '+req+'.',[req,'dummy audio/video cannot establish this entry\'s intended result'])
    if PKG=='pipewire':
        if '/examples/' in p:blocked(d,'ENVIRONMENT','Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.',['running PipeWire/media session','matching media source/sink/graph peer for '+n,'audio/video output observation or graph assertions'])
        elif 'alsa-stress' in p:blocked(d,'HARDWARE','ALSA stress requires a real ALSA card; /dev/snd is absent.',['ALSA capture/playback card with matching kernel driver','accessible /dev/snd and exclusive device availability'])
    if PKG=='libsoup' and n=='logger-test.test':
        limit=Path('/sys/fs/cgroup/memory.max').read_text().strip()
        if limit!='max' and int(limit)<6*1024**3:blocked(d,'RESOURCE','The installed logger suite allocates a >4 GiB HTTP body; this container has less than 6 GiB allocation headroom.',['more than 4 GiB body allocation plus server/client runtime memory','a separate sufficiently provisioned verification run'])
    if PKG=='gimp':
        if n=='test-file-plug-ins.py':blocked(d,'MANUAL','GUI plug-in entry requires selecting import/export actions from the GIMP development menu. The two batch entry points are accounted separately.',['interactive GIMP display/session','operator development-menu selection and UI observation'])
        elif not Path('/bundle/gimp-full-data.json').exists():blocked(d,'DATA','Installed file-plug-in framework needs the matching complete import/export corpus and expected-result INI lists; a one-PNG smoke fixture does not satisfy full acceptance.',['official gimp-test-images corpus','installed batch-config.ini and per-format expected outcomes','GIMP Python batch host'])
        if n=='test-sphere-v3.scm':blocked(d,'MANUAL','Script-Fu visual sphere demonstration requires choosing the sphere radius, light and background parameters and inspecting the rendered image.',['GIMP graphical display and Script-Fu menu invocation','operator visual oracle for sphere shading, background and lighting'])
        if n=='gimp-test-clipboard-3.2':
            d.update(status='PENDING',prerequisites=['private Xvfb and two independent installed clipboard processes','byte-for-byte transfer oracle for primary, secondary and clipboard selections'])
            code='''import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('/tmp/tester/clipboard-check');root.mkdir(exist_ok=True)
for selection in ['primary','secondary','clipboard']:
 for target,data in [('UTF8_STRING','clipboard UTF-8 验收\\n'.encode()),('application/octet-stream',bytes(range(256)))]:
  src=root/'input';dst=root/'output';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'-s',selection,'-t',target,'-c',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'-s',selection,'-l'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'-s',selection,'-t',target,'-p',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('PASS',selection,target,len(data),'bytes matched',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
'''
            d['command']=['python3','-c',code,p]
            d['blocked_subscenarios']=[dict(mode='--store',reason='Private Xvfb has no clipboard manager implementing CLIPBOARD_MANAGER/SAVE_TARGETS; copy/paste selections are exercised separately.',prerequisites=['clipboard manager implementing CLIPBOARD_MANAGER/SAVE_TARGETS on the same private X server'])]
    if PKG=='python-pyside6' and n=='test_qtpy2cpp.py':d['command']=['python3','-m','pytest','-vv','-o','cache_dir=/tmp/tester/pytest-cache',p]
    if PKG=='signon':
        script='''set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap 'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"' EXIT
sleep 1
"$@"
'''
        script=script.replace('mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"','umask 077\nmkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"\nchmod 0700 "$XDG_RUNTIME_DIR"')
        if n=='tst_access_control' and C.get('signon_access_control_fixture'):
            script=script.replace('export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"','export SSO_EXTENSIONS_DIR=/tmp/signon-test-fixture/extensions SSO_CONFIG_FILE_DIR=/tmp/signon-test-fixture/config SSO_PLUGINS_DIR=/usr/lib64/signon\ncd /tmp/signon-test-fixture')
        d['command']=['dbus-run-session','--','sh','-c',script,'sh',p]
        d['prerequisites']=['private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME','test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output']
    if PKG=='ibus' and n=='ibus-desktop-testing-runner':blocked(d,'MANUAL','Desktop integration runner needs an actual desktop/autostart session; private Xvfb compose tests are accounted separately.',['running desktop session with IBus autostart and configured input engines','operator desktop/input-method interaction'])
    if PKG=='kronosnet' and n=='api_knet_handle_new_limit_test':
        limit=Path('/sys/fs/cgroup/memory.max').read_text().strip()
        if limit!='max' and int(limit)<24*1024**3:blocked(d,'RESOURCE','Upstream allocates 255 simultaneous handles (about 1785 worker threads). The initial 4 GiB run was killed near handle 48; this VM cannot provision the larger 24 GiB reference run.',['memory for all 255 handles; 24 GiB acceptance container on the 32 GiB RISC-V host','pids limit above 1800; the initial SIGKILL log is retained'])
    if PKG=='kronosnet' and n=='knet_bench_test':
        code='''import subprocess,sys
p=sys.argv[1];common=['-n','1,UDP/127.0.0.1','-n','2,UDP/127.0.0.2','-b','55200','-T','perf-by-time','-s','1','-S','1','-x','128','-v','-a']
children=[subprocess.Popen([p,'-t',str(i)]+common,stdout=subprocess.PIPE,stderr=subprocess.STDOUT) for i in [1,2]]
ok=True
for i,c in enumerate(children,1):
 try:out=c.communicate(timeout=90)[0]
 except subprocess.TimeoutExpired:c.kill();out=c.communicate()[0];ok=False
 print('NODE',i,'EXIT',c.returncode,flush=True);sys.stdout.buffer.write(out);sys.stdout.flush();ok=ok and c.returncode==0
sys.exit(0 if ok else 1)
'''
        d['command']=['python3','-c',code,p];d['prerequisites']=['two private loopback UDP nodes, provisioned by the acceptance wrapper','1 second finite throughput run with packet verification; no host network changes']
    if PKG=='kronosnet' and n=='fun_pmtud_crypto_test':
        d['prerequisites']=['CAP_NET_ADMIN in the private container network namespace','loopback MTU sweep 576..65535 by 15 for four cipher/hash configurations','long-run completion; a timeout is recorded as unfinished, not a pass']
        eff=int(next(line.split()[1] for line in Path('/proc/self/status').read_text().splitlines() if line.startswith('CapEff:')),16)
        if not eff & (1<<12):blocked(d,'ENVIRONMENT','The upstream test ignores SIOCSIFMTU failure and then compares against the unchanged 65536 MTU; without CAP_NET_ADMIN its sweep cannot run correctly.',d['prerequisites'])
    if PKG=='dbus' and n=='manual-dir-iter':d['command']=[p,'/usr/libexec/installed-tests/dbus/data']
    if PKG=='dbus' and n=='manual-tcp':
        code='import subprocess,sys;rc=0\nfor f in ["ipv4","ipv6"]:\n print("ADDRESS FAMILY",f,flush=True);r=subprocess.run([sys.argv[1],f]);rc=rc or r.returncode\nsys.exit(rc)'
        d['command']=['python3','-c',code,p]
    if PKG=='dbus' and n=='manual-test-thread-blocking':d['environment']={'DBUS_TEST_DATA':'/usr/libexec/installed-tests/dbus/data','DBUS_TEST_EXEC':'/usr/libexec/installed-tests/dbus','DBUS_TEST_TIMEOUT_MULTIPLIER':'4'}
    if PKG=='dbus' and n in ['manual-authz']:
        req={'manual-authz':'the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required','manual-test-thread-blocking':'a responsive external D-Bus peer and controlled blocking/reply timing scenario'}[n]
        blocked(d,'MANUAL','Upstream manual D-Bus integration diagnostic requires '+req+'.',[req,'the ordinary session regression descriptors run separately with their own fixtures'])
    if PKG=='gtk3' and d['status']=='PENDING':d['command']=['dbus-run-session','--']+d['command']
    if PKG=='ibus' and d['status']=='PENDING':d['command']=ibus_session_command(d['command'])

def setup_common():
    if PKG=='signon' and C.get('signon_access_control_fixture'):
        archive=Path('/bundle')/C['signon_fixture_archive'];expected=next(f['sha256'] for f in C['bundle_file_manifest'] if f['name']==archive.name)
        with archive.open('rb') as stream:require(hashlib.file_digest(stream,'sha256').hexdigest()==expected,'signon fixture SHA mismatch')
        dest=Path('/tmp/signon-source-fixture');dest.mkdir()
        with tarfile.open(archive) as t:
            for member in t:
                target=(dest/member.name).resolve();require(target.is_relative_to(dest),'unsafe signon fixture path')
                if member.isfile():target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(t.extractfile(member).read())
        shutil.copytree(dest,O/'fixture-inputs/signon',dirs_exist_ok=False)
        run('signon-upstream-helpers',['python3',str(dest/'prepare-in-container.py'),str(dest),str(O/'signon-fixture-build')],timeout=600)
        R['signon_acl_fixture']=json.loads((O/'signon-fixture-build/result.json').read_text());require(R['signon_acl_fixture']['status']=='PASS','signon source helper preparation failed')
    if PKG=='gtk3':
        configdir=Path('/tmp/tester/.config');configdir.mkdir(exist_ok=True);os.chown(configdir,2000,2000)
        env=dict(os.environ,HOME='/tmp/tester',XDG_CONFIG_HOME=str(configdir),LANG='C.UTF-8')
        run('gtk-xdg-user-dirs',['xdg-user-dirs-update'],user=True,env=env)
        if shutil.which('fc-match'):run('gtk-font-fixture',['fc-match','sans-serif'],user=True,env=env)
    if C.get('private_xvfb'):
        sink=(O/'xvfb.log').open('wb');p=subprocess.Popen(['Xvfb',':99','-screen','0','1280x1024x24','-nolisten','tcp','-ac'],stdout=sink,stderr=subprocess.STDOUT)
        for _ in range(100):
            if Path('/tmp/.X11-unix/X99').exists():break
            time.sleep(.1)
        require(p.poll() is None,'Xvfb start failed');C.setdefault('test_environment',{})['DISPLAY']=':99'
    if PKG=='gtk3' and C.get('private_window_manager')=='i3':
        wm_config='font pango:DejaVu Sans 8\nfor_window [class=".*"] floating enable\ndefault_border none\ndefault_floating_border none\nfocus_follows_mouse no\nfocus_on_window_activation focus\n'
        config=Path('/tmp/tester/i3-fixture.conf');config.write_text(wm_config);os.chown(config,2000,2000)
        (O/'i3-fixture.conf').write_text(wm_config)
        env=dict(os.environ,HOME='/tmp/tester',XDG_RUNTIME_DIR='/tmp/tester/run',DISPLAY=':99')
        def wm_user():os.setgroups([]);os.setgid(2000);os.setuid(2000)
        argv=['dbus-run-session','--','i3','--config',str(config)]
        sink=(O/'i3.log').open('wb');process=subprocess.Popen(argv,stdout=sink,stderr=subprocess.STDOUT,env=env,preexec_fn=wm_user)
        for _ in range(100):
            probe=subprocess.run(['i3-msg','-t','get_version'],env=env,preexec_fn=wm_user,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if probe.returncode==0 or process.poll() is not None:break
            time.sleep(.1)
        require(process.poll() is None and probe.returncode==0,'Private real X11 window manager failed to become ready')
        run('gtk-window-manager-ready',['i3-msg','-t','get_version'],user=True,env=env)
        R['gtk_private_window_manager']={'command':argv,'uid':2000,'config':'i3-fixture.conf','log':'i3.log','scope':'Real i3 on private Xvfb; normal EWMH/window activation; no direct focus-forcing helper.'}
    if C.get('focus_x11_test_windows'):
        require(hashlib.sha256(Path('/bundle/x11-focus-fixture.py').read_bytes()).hexdigest()==C['focus_fixture_sha256'],'Focus fixture SHA mismatch')
        sink=(O/'x11-focus-fixture.log').open('wb');subprocess.Popen(['python3','/bundle/x11-focus-fixture.py'],stdout=sink,stderr=subprocess.STDOUT,env=dict(os.environ,DISPLAY=':99'))
    if PKG in ['libqb','strace']:
        for p in C['test_payload']:
            q=Path(p);target=Path('/tmp/tester')/q.name
            if q.is_file() and not target.exists():
                if os.access(q,os.X_OK) or PKG=='strace':target.symlink_to(q)
                else:shutil.copyfile(q,target);os.chown(target,2000,2000)
    if PKG=='systemd':
        Path('/etc/machine-id').write_text('0123456789abcdef0123456789abcdef\n')
        units={'/usr/lib/systemd/system/avahi-daemon.service':'[Unit]\nDescription=Acceptance fixture\n[Service]\nExecStart=/bin/true\n[Install]\nWantedBy=multi-user.target\n','/home/lennart/test.service':'[Unit]\nDescription=Acceptance fixture\n[Service]\nExecStart=/bin/true\n[Install]\nWantedBy=multi-user.target\n'}
        for name,text in units.items():
            q=Path(name);q.parent.mkdir(parents=True,exist_ok=True)
            if not q.exists():q.write_text(text)
        preset=Path('/etc/systemd/system-preset/00-acceptance.preset');preset.parent.mkdir(parents=True,exist_ok=True);preset.write_text('enable avahi-daemon.service\n')
        R['systemd_private_fixtures']={'machine_id':'private fixed test identity','unit_install_fixtures':list(units),'source':'262.2 Source0 checksum verified; manual entries classified by actual finite/interactive behavior'}
        if C.get('private_systemd_buses'):
            addresses={}
            for kind,key in [('session','DBUS_SESSION_BUS_ADDRESS'),('system','DBUS_SYSTEM_BUS_ADDRESS')]:
                socket=Path('/tmp/tester/private-'+kind+'-bus');address='unix:path='+str(socket)
                sink=(O/('private-'+kind+'-bus.log')).open('wb')
                daemon=subprocess.Popen(['dbus-daemon','--'+kind,'--nofork','--nopidfile','--address='+address],stdout=sink,stderr=subprocess.STDOUT)
                for _ in range(100):
                    if socket.exists() or daemon.poll() is not None:break
                    time.sleep(.05)
                require(daemon.poll() is None and socket.exists(),'Private '+kind+' D-Bus fixture failed')
                addresses[key]=address
            C.setdefault('test_environment',{}).update(addresses)
            R['systemd_private_fixtures']['private_bus_addresses']=addresses
            R['systemd_private_fixtures']['host_services_changed']=False
        data=Path('/tmp/tester/testdata')
        if not data.exists():data.symlink_to('/usr/lib/systemd/tests/testdata')
        for d in ENTRIES:
            if Path(d['path']).name in ['test-fstab-generator.sh','test-network-generator-conversion.sh']:
                alias=Path('/tmp/tester')/Path(d['path']).name
                if not alias.exists():alias.symlink_to(d['path'])
                d['command']=['bash',str(alias)];d['prerequisites']=['The immutable installed shell entry is invoked via a temporary symlink beside its RPM-owned testdata, as required by dirname($0) lookup.']
    if PKG=='strace' and Path('/bundle/strace-support.json').exists():
        meta=json.loads(Path('/bundle/strace-support.json').read_text());archive=Path('/bundle/strace-support.tar')
        with archive.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
        require(actual==meta['sha256'],'strace support checksum mismatch');dest=Path('/tmp/tester/strace-source-support');dest.mkdir(exist_ok=True);provided=[]
        for name in C['test_payload']:
            p=Path(name);target=dest/p.name
            if p.is_file() and not target.exists():target.symlink_to(p)
        with tarfile.open(archive) as t:
            for m in t:
                if not m.isfile() or (dest/m.name).exists():continue
                target=(dest/m.name).resolve();require(target.is_relative_to(dest),'unsafe support path')
                target.write_bytes(t.extractfile(m).read());provided.append(m.name)
        C['strace_srcdir']=str(dest);R['external_test_support']={**meta,'provided_missing_helpers':provided,'installed_entry_files_unchanged':True}
        sibling=dest.parent/'src';sibling.mkdir(exist_ok=True)
        merge=sibling/'strace-log-merge'
        if not merge.exists():merge.symlink_to('/usr/bin/strace-log-merge')
        R['external_test_support']['installed_tool_layout_alias']=str(merge)
    if C.get('fixture_archive') and PKG=='opencv':
        dest=Path('/tmp/opencv-fixtures');dest.mkdir(exist_ok=True)
        archive=Path('/bundle')/C['fixture_archive'];expected=C['fixture_sha256']
        if Path('/bundle/opencv-full-data.json').exists():
            meta=json.loads(Path('/bundle/opencv-full-data.json').read_text());archive=Path('/bundle/opencv-full-data.tar');expected=meta['fixture_sha256'];R['full_fixture_provenance']=meta
        with archive.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
        require(actual==expected,'fixture hash mismatch')
        with tarfile.open(archive) as t:
            for m in t:
                p=(dest/m.name).resolve();require(p.is_relative_to(dest),'unsafe fixture path')
                if m.isfile():p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(t.extractfile(m).read())
        C.setdefault('test_environment',{}).update(OPENCV_TEST_DATA_PATH=str(dest/'opencv-extra/testdata'),OPENCV_SAMPLES_DATA_PATH=str(dest/'opencv-samples'))
    if PKG=='gimp' and Path('/bundle/gimp-full-data.json').exists() and any(Path(d['path']).name in ['batch-export-tests.py','batch-import-tests.py'] and d['status']=='PENDING' for d in ENTRIES):
        meta=json.loads(Path('/bundle/gimp-full-data.json').read_text());archive=Path('/bundle/gimp-full-data.tar')
        with archive.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
        require(actual==meta['sha256'],'GIMP corpus checksum mismatch');dest=Path('/tmp/tester/gimp-full-data');dest.mkdir(exist_ok=True)
        with tarfile.open(archive) as t:
            for m in t:
                p=(dest/m.name).resolve();require(p.is_relative_to(dest),'unsafe corpus path')
                if m.isfile():p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(t.extractfile(m).read())
        for p in [dest]+list(dest.rglob('*')):os.chown(p,2000,2000)
        R['full_fixture_provenance']=meta
        original=Path(next(d['path'] for d in ENTRIES if Path(d['path']).name=='batch-import-tests.py')).parent/'tests'
        configdir=dest.parent/'gimp-acceptance-config';shutil.copytree(original,configdir,dirs_exist_ok=True)
        config=configdir/'batch-config.ini';cfg=configparser.ConfigParser(interpolation=None);cfg.read(config);overrides=[]
        for section in cfg.sections():
            for option in ['enabled','enabled-export']:
                if cfg.has_option(section,option) and not cfg.getboolean(section,option):
                    overrides.append({'section':section,'option':option,'original':cfg.get(section,option),'runtime_copy':'True'});cfg.set(section,option,'True')
        with config.open('w') as f:cfg.write(f)
        for p in [configdir]+list(configdir.rglob('*')):os.chown(p,2000,2000)
        (O/'gimp-runtime-acceptance-config.ini').write_bytes(config.read_bytes());R['gimp_runtime_configuration']={'installed_source':str(original/'batch-config.ini'),'source_unchanged':True,'runtime_copy':str(config),'enabled_all_declared_format_and_export_groups':overrides}
        for d in ENTRIES:
            if d['status']=='PENDING' and Path(d['path']).name in ['batch-export-tests.py','batch-import-tests.py']:
                path=Path(d['path']);require(config.is_file(),'Installed batch-config.ini missing')
                code='import sys;sys.path.insert(0,'+repr(str(path.parent))+');exec(compile(open('+repr(str(path))+').read(),'+repr(str(path))+',"exec"))'
                binary=shutil.which('gimp-console-3.2') or shutil.which('gimp');d['command']=[binary,'--no-interface','--no-data','--no-splash','--new-instance','--batch-interpreter=python-fu-eval','--batch',code,'--quit']
                d['environment']={'PYTHONPATH':str(path.parent),'GIMP_TESTS_CONFIG_FILE':str(config),'GIMP_TESTS_DATA_FOLDER':str(dest)+'/','GIMP_TESTS_LOG_FILE':'/tmp/tester/gimp-full-tests.log'}
    if PKG=='llama-cpp' and Path('/bundle/llama-source-data.json').exists():
        meta=json.loads(Path('/bundle/llama-source-data.json').read_text());archive=Path('/bundle/llama-source-data.tar')
        with archive.open('rb') as stream:actual=hashlib.file_digest(stream,'sha256').hexdigest()
        require(actual==meta['fixture_sha256'],'llama source fixture checksum mismatch');dest=Path('/tmp/tester')
        with tarfile.open(archive) as t:
            for m in t:
                p=(dest/m.name).resolve();require(p.is_relative_to(dest),'unsafe llama fixture')
                if m.isfile():p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(t.extractfile(m).read())
        for directory in ['models','grammars','tests']:
            for p in [dest/directory]+list((dest/directory).rglob('*')):os.chown(p,2000,2000)
        modeldir=dest/'test-models';modeldir.mkdir(exist_ok=True);os.chown(modeldir,2000,2000)
        phase,out=run('generate-upstream-dummy-models',['/usr/bin/test-llama-archs','-o',str(modeldir)],timeout=600,user=True,check=False)
        generated=phase['exit_code']==0 and bool(list(modeldir.glob('*.gguf')))
        R['model_fixture_generation']={'status':'PASS' if generated else 'FAIL','phase':phase,'reason':None if generated else 'Installed test-llama-archs reports no backends loaded in GGML_BACKEND_DL mode.'}
        R['full_fixture_provenance']=meta;R['generated_model_files']=[dict(path=str(p),bytes=p.stat().st_size) for p in sorted(modeldir.glob('*.gguf'))]
        tiny=Path('/bundle/stories15M-q4_0.gguf')
        if tiny.exists():
            with tiny.open('rb') as stream:digest=hashlib.file_digest(stream,'sha256').hexdigest()
            require(digest=='66967fbece6dbe97886593fdbb73589584927e29119ec31f08090732d1861739','Upstream model checksum mismatch')
        for d in ENTRIES:
            name=Path(d['path']).name;p=d['path']
            if name=='test-llama-archs':
                d.update(command=phase['command'],status='PASS' if generated else 'FAIL',exit_code=phase['exit_code'],seconds=phase['seconds'],log=phase['log'],reason=None if generated else R['model_fixture_generation']['reason'])
            if name=='test-tokenizer-0':
                proof=json.loads(Path('/bundle/active-models-proof.json').read_text())
                for item in proof['verified_fixture_files']:
                    fixture=dest/item['path']
                    require(hashlib.sha256(fixture.read_bytes()).hexdigest()==item['sha256'],'Release tokenizer model/oracle differs: '+item['path'])
                models=proof['active_test_tokenizer_0_models'];require(len(models)==15,'All active upstream CTest scenarios required')
                code="import json,subprocess,sys,pathlib\nrows=[]\nfor model in json.loads(sys.argv[1]):\n command=['/usr/bin/test-tokenizer-0',model];print('COMMAND',json.dumps(command),flush=True)\n child=subprocess.run(command);row={'command':command,'exit_code':child.returncode};rows.append(row);print('RESULT',json.dumps(row),flush=True)\npathlib.Path('/tmp/tester/tokenizer-case-results.json').write_text(json.dumps(rows,indent=2)+'\\n');sys.exit(0 if all(r['exit_code']==0 for r in rows) else 1)\n"
                d['command']=['python3','-c',code,json.dumps(models)]
            if name=='test-tokenizer-1-bpe':d['command']=[p,'models/ggml-vocab-gpt-2.gguf']
            if name=='test-tokenizer-1-spm':d['command']=[p,'models/ggml-vocab-llama-spm.gguf']
            if name=='test-gbnf-validator':
                sample=dest/'grammar-input.json';sample.write_text('{"answer":[1,true,null,"test"]}\n');os.chown(sample,2000,2000);d['command']=[p,'grammars/json.gbnf',str(sample)]
            if name=='test-save-load-state':
                d['command']=[p,'--models',str(modeldir),'-t','2']
                if not generated:blocked(d,'DATA','The installed upstream dummy model generator failed before producing the required architecture corpus.',['generated .gguf model directory from test-llama-archs -o','working dynamic backend initialization in that installed generator; raw failure preserved'])
            if name=='test-recurrent-state-rollback':
                code='import subprocess,sys;rc=0\nfor n in ["qwen35-dense.gguf","nemotron_h-dense.gguf","deepseek4-moe.gguf","kimi-k3-moe.gguf"]:\n p=sys.argv[2]+"/"+n;print("RECURRENT MODEL",p,flush=True);c=subprocess.run([sys.argv[1],"-m",p,"-t","2"]);rc=rc or c.returncode\nsys.exit(rc)'
                d['command']=['python3','-c',code,p,str(modeldir)]
                if not generated:blocked(d,'DATA','The installed dummy model generator failed; the four exact upstream recurrent model fixtures are unavailable.',['qwen35-dense.gguf','nemotron_h-dense.gguf','deepseek4-moe.gguf','kimi-k3-moe.gguf','working installed test-llama-archs -o generator'])
            if name in ['test-thread-safety','test-state-restore-fragmented','test-export-graph-ops']:
                if tiny.exists():d['command']=[p,'-m',str(tiny),'-t','2']+(['-ngl','0','-p','The meaning of life is','-n','128','-c','256','-ub','32','-np','4'] if name=='test-thread-safety' else ['-b','256'] if name=='test-state-restore-fragmented' else [])
                else:blocked(d,'DATA','Upstream CTest requires the checksummed stories15M-q4_0.gguf model, not a vocabulary-only GGUF.',['stories15M-q4_0.gguf SHA256 66967fbece6dbe97886593fdbb73589584927e29119ec31f08090732d1861739'])
            if name=='test-fusion':blocked(d,'DATA','Fusion regression checking requires a trusted device-specific baseline CSV; generating it from the binary under test cannot establish a regression result.',['reference fusion baseline CSV for CPU or the actual target device','matching generated test models; supplied by the native installed model generator'])

def full_execute():
    inventory()
    if PKG in ['rtkit','hdf5']:
        original_execute()
        for d in ENTRIES:
            matches=[x for x in R['tests'] if Path(x['name']).name==Path(d['path']).name]
            if matches:d.update(matches[-1],path=d['path'])
        return
    setup_common()
    base_env=dict(os.environ,HOME='/tmp/tester',USER='tester',LOGNAME='tester',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',CTEST_PARALLEL_LEVEL='2')
    for i,d in enumerate(ENTRIES):
        if d['status']!='PENDING':continue
        argv=d['command'];extra={**C.get('test_environment',{}),**d.get('environment',{})}
        if PKG=='SDL2':extra.update(SDL_VIDEODRIVER='dummy',SDL_AUDIODRIVER='dummy')
        if PKG=='python-pyside6':extra['QT_QPA_PLATFORM']='offscreen'
        if PKG=='python-torch-ruyiai':
            extra['LD_LIBRARY_PATH']=next((str(Path(f['path']).parent) for f in C['rpm_file_inventory'] if Path(f['path']).name=='libtorch.so'),'/usr/lib64')
            if Path(d['path']).name=='test_shim':d['prerequisites']=['LD_LIBRARY_PATH=/usr/lib64/python3.14/site-packages/torch/lib; the installed test_shim has no working libtorch RUNPATH by itself']
        if PKG=='strace':extra.update(srcdir=C.get('strace_srcdir','/usr/libexec/strace/tests'),STRACE='/usr/bin/strace',TIMEOUT_DURATION='300',SIZEOF_LONG='8',SIZEOF_KERNEL_LONG_T='8',STRACE_ARCH=C['architecture'],STRACE_NATIVE_ARCH=C['architecture'])
        if PKG=='systemd':extra.update(SYSTEMD_TEST_DATA='/usr/lib/systemd/tests/testdata')
        timeout=1800 if PKG=='gimp' else 600 if PKG in ['libqb','kronosnet','llama-cpp','python-torch-ruyiai','opencv','ibus'] else 300 if PKG=='strace' else 120
        timeout=C.get('test_entry_timeouts',{}).get(d['path'],C.get('test_timeout',timeout))
        try:
            events=Path('/sys/fs/cgroup/memory.events');before_events=events.read_text() if events.exists() else None
            as_user=(PKG not in ['systemd','kronosnet','mesa','libdrm'] and not (PKG=='libqb' and Path(d['path']).name=='sock_ipc_wrapper.test')) or (PKG=='systemd' and Path(d['path']).name=='test-bus-watch-bind')
            phase,out=run('entry-%05d'%i,argv,timeout=timeout,check=False,user=as_user,env={**base_env,**extra})
            status='TIMEOUT' if phase['timeout'] else 'PASS' if phase['exit_code']==0 else 'SKIP_UPSTREAM' if phase['exit_code']==77 else 'FAIL'
            if re.search(r'^\s*not ok\b(?!.*#\s*(?:SKIP|TODO))',out,re.M|re.I) or re.search(r'\[\s*FAILED\s*\]\s+[1-9][0-9]*\s+tests?',out):status='FAIL'
            if PKG=='gimp' and Path(d['path']).name in ['batch-export-tests.py','batch-import-tests.py']:
                generated=Path('/tmp/tester/gimp-full-tests.log')
                if generated.exists():
                    text=generated.read_text(errors='replace');(O/('entry-%05d-gimp-framework.log'%i)).write_text(text)
                    combined=text+'\n'+out
                    if Path(d['path']).name=='batch-export-tests.py':
                        successes=len(re.findall(r'Exporting image .* succeeded\.',combined));bad=len(re.findall(r'Exporting image .* failed|Could not find configuration',combined));d['export_checks']={'success_messages':successes,'failure_messages':bad,'upstream_summary_not_implemented':True}
                        if not successes or bad or 'Export tests finished' not in combined:status='FAIL'
                    elif 'Total number of regressions: 0' not in combined or not re.search(r'Total number of tests executed:\s*[1-9][0-9]*',combined):status='FAIL'
                    xml=Path('/tmp/tester/gimp-full-tests.xml')
                    if xml.exists():(O/('entry-%05d-gimp.xml'%i)).write_bytes(xml.read_bytes())
                else:status='FAIL'
            d.update(status=status,exit_code=phase['exit_code'],seconds=phase['seconds'],log=phase['log'],command=argv,environment=extra,uid=phase['uid'])
            d['resource_observation']={'memory_events_before':before_events,'memory_events_after':events.read_text() if events.exists() else None,'memory_peak':Path('/sys/fs/cgroup/memory.peak').read_text().strip() if Path('/sys/fs/cgroup/memory.peak').exists() else None,'pids_peak':Path('/sys/fs/cgroup/pids.peak').read_text().strip() if Path('/sys/fs/cgroup/pids.peak').exists() else None}
            if PKG=='llama-cpp' and Path(d['path']).name=='test-tokenizer-0':
                cases=Path('/tmp/tester/tokenizer-case-results.json')
                if cases.exists():
                    rows=json.loads(cases.read_text());d['subcases']=rows;d['registered_case_count']=15
                    (O/'tokenizer-case-results.json').write_bytes(cases.read_bytes())
                    (O/'active-models-proof.json').write_bytes(Path('/bundle/active-models-proof.json').read_bytes())
            if status in ['SKIP_UPSTREAM','FAIL','TIMEOUT']:d['diagnostic_tail']='\n'.join(out.splitlines()[-30:])
            if PKG=='libdrm' and (not Path('/dev/dri').exists() or 'Permission denied' in out or 'no device found' in out):blocked(d,'HARDWARE','DRM node is absent or cannot be opened; enumeration exit status is not hardware validation.',['accessible /dev/dri card/render device and matching driver','read/write permission for the native verification user'])
            if PKG=='libdrm' and Path(d['path']).name=='vbltest' and 'drmWaitVBlank (relative) failed' in out:
                blocked(d,'HARDWARE','The accessible vmwgfx card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target.',['active CRTC/display with working VBlank interrupts','DRM driver/card supporting drmWaitVBlank; actual failed ioctl output retained'])
            if PKG=='strace' and 'src/config.h' in out and re.search(r'(?:No such file|cannot open|can.t read).*config.h|config.h.*(?:No such file|cannot open)',out):
                blocked(d,'DATA','This installed wrapper requires the generated src/config.h from its exact build, which the RPM/OBS published artifacts do not include.',['generated strace src/config.h matching this exact RPM build','the missing-header output and original exit status are retained'])
        except Exception as e:d.update(status='ERROR',reason=str(e))
        R['tests']=ENTRIES;save();print('ENTRY',i,Path(d['path']).name,d['status'],flush=True)
    R['tests']=ENTRIES

execute=full_execute
try:
    main()
    baseline_off=C['mode']=='OFF' and bool(C.get('baseline_test_payload'))
    if C['mode']=='OFF':
        R['macro_controlled_payload_absence']=R['payload_check']
        if baseline_off:
            R['macro_controlled_test_paths']=C['test_payload'];C['test_payload']=C['baseline_test_payload']
            R['baseline_test_scope']=C['baseline_test_scope']
            require(all(os.path.lexists(p) for p in C['test_payload']),'Baseline test payload missing')
            for i in range(0,len(C['test_payload']),100):
                paths=C['test_payload'][i:i+100]
                _,owners=run('baseline-owners-%03d'%(i//100),['rpm','-qf','--qf','%{NAME}\n']+paths)
                require(owners.splitlines()==[C['test_owners'][p] for p in paths],'Unexpected baseline test ownership')
            _,output=run('baseline-rpm-verify',['rpm','-V']+[r['name'] for r in C['rpms']],check=False)
            require(not any(line.split() and line.split()[-1] in C['test_payload'] for line in output.splitlines()),'Baseline test RPM file verification failed')
            full_execute()
        else:R.update(test_inventory=[],test_entries=[],inventory_complete=True,all_automatable_attempted=True,status='PASS_NO_TEST_PAYLOAD')
    if C['mode']=='ON' or baseline_off:
        R['tests']=ENTRIES;R['test_entries']=ENTRIES
        pending=[d for d in ENTRIES if d['status']=='PENDING'];require(not pending,'Unaccounted installed test entries remain')
        counts=dict(collections.Counter(d['status'] for d in ENTRIES));R['entry_counts']=counts
        R['all_automatable_attempted']=True
        R['all_automatable_passed']=not any(k in counts for k in ['FAIL','TIMEOUT','ERROR'])
        R['status']='FAIL' if not R['all_automatable_passed'] else 'COMPLETE_WITH_BLOCKERS' if any(k.startswith('BLOCKED_') for k in counts) else 'COMPLETE_WITH_SKIPS' if 'SKIP_UPSTREAM' in counts else 'PASS_ALL_AUTOMATABLE'
        R['test_coverage']='RPM-complete entry enumeration; every entry executed or has explicit prerequisites and reason'
except Exception as e:
    R.update(status='ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:
    if FILES:(O/'installed-test-inventory-final.json').write_text(json.dumps(dict(files=FILES,entries=ENTRIES),ensure_ascii=False,indent=2)+'\n')
    R['finished_at']=time.strftime('%FT%T%z');save();print('FINAL',R.get('status'),R.get('entry_counts'),R.get('error',''),flush=True)
