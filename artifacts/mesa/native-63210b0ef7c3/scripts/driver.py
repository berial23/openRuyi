from pathlib import Path
import json,subprocess,sys,os,select,traceback,shutil,hashlib
root=Path.cwd()
plan=json.loads(Path('plan.json').read_text())
arch=os.uname().machine
config=plan['machines'][arch]
prior=root.parent/plan['dependency_source']
rows=[]
def save(path,data): Path(path).write_text(json.dumps(data,indent=2)+'\n')
def capture(*cmd):return subprocess.check_output(cmd,text=True).strip()
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def wait_process(pid):
    try: fd=os.pidfd_open(pid)
    except ProcessLookupError:return
    try:select.select([fd],[],[])
    finally:os.close(fd)
mount=None
try:
    assert (root/'native-inputs/mesa/frozen.json').is_file()
    assert digest(prior/'prepare.sh')==config['prepare_sha256']
    save('host.json',dict(kernel=capture('uname','-a'),podman=capture('podman','--version'),arch=arch))
    if arch=='riscv64':
        cid=config['container']
        assert capture('podman','inspect','--format','{{.State.ExitCode}} {{.Id}}',cid)=='0 '+cid
        mount=capture('podman','mount',cid)
        source=['--rootfs',mount+':O']
        identity={'dependency_container':cid,'overlay':True,'parent_image':capture('podman','inspect','--format','{{.Image}}',cid)}
    else:
        save('queue.json',dict(stage='Dependency setup and shared machine reservation',dependencies=config['dependencies']))
        for pid in config['dependencies']:
            try:cwd=Path('/proc',str(pid),'cwd').resolve(strict=True)
            except FileNotFoundError:continue
            if cwd==prior:wait_process(pid)
        image=(prior/'image.id').read_text().strip()
        assert len(image)==64 and capture('podman','image','inspect','--format','{{.Id}}',image)==image
        source=['--pull=never',image]
        identity={'image':image}
    save('build-environment.json',identity)
    shutil.copyfile(prior/'prepare.log','dependency-setup.log')
    Path('host-before.txt').write_text('\n'.join(sorted(capture('rpm','-qa').splitlines()))+'\n')
    for mode in plan['modes']:
        out=root/'native-builds'/'mesa'/mode
        out.mkdir(parents=True,exist_ok=False)
        name='mesa2100-rebase-1223-'+arch+'-'+mode.lower()
        cmd=['podman','run','--init','--name',name,'--cpus='+config['jobs'],'--memory='+config['memory'],'--pids-limit=4096','--ulimit=core=0:0','--security-opt=label=disable','-v',str(root/'native-inputs')+':/bundle:ro','-v',str(out)+':/evidence:rw',*source,'/usr/bin/python3','/bundle/native-build.py','mesa',mode,arch,config['jobs']]
        save(out/'command.json',cmd)
        save('queue.json',dict(stage='rpmbuild',profile=mode,free=shutil.disk_usage(root).free))
        with (out/'container.log').open('wb') as f:
            rc=subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT).returncode
        info=json.loads(capture('podman','inspect',name))[0]
        save(out/'container-state.json',info['State'])
        report=out/'build-result.json'
        data=json.loads(report.read_text()) if report.is_file() else {}
        rows.append(dict(mode=mode,arch=arch,exit=rc,status=data.get('status','CONTAINER_ERROR'),error=data.get('error'),commit=plan['frozen']['commit']))
        save('native-build-progress.json',rows)
        subprocess.run(['podman','rm',name],check=True)
    Path('host-after.txt').write_text('\n'.join(sorted(capture('rpm','-qa').splitlines()))+'\n')
    save('native-build-complete.json',rows)
    save('queue.json',dict(stage='finished',rows=rows))
except Exception as e:
    save('queue.json',dict(stage='error',message=str(e),rows=rows))
    raise
finally:
    if mount:subprocess.run(['podman','unmount',config['container']],check=True)
