#!/usr/bin/env python3
"""Run source-gated native RPM profiles in fresh rootful containers; preserve every attempt."""
import concurrent.futures,hashlib,json,os,subprocess,sys,threading,time,traceback
from pathlib import Path
root=Path(sys.argv[1]).resolve();image=sys.argv[2];names=sys.argv[3:];arch='riscv64'
assert root.name=='openruyi-24-riscv64-20261217' and root.parent==Path('/home/berial')
assert os.getuid()==0,'Start once through sudo; no saved credential or periodic sudo refresh.'
assert subprocess.check_output(['uname','-m'],text=True).strip()==arch
podman=['podman'];assert subprocess.run(podman+['image','exists',image]).returncode==0
envroot=root/'environment'/os.environ.get('OPENRUYI_RUN_ID','runtime');envroot.mkdir(exist_ok=True,parents=True)
if not (envroot/'host-packages-before.txt').exists():
 before=subprocess.check_output(['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'],text=True);(envroot/'host-packages-before.txt').write_text('\n'.join(sorted(before.splitlines()))+'\n')
before_rootful=envroot/'rootful-containers-before.json'
if not before_rootful.exists():before_rootful.write_bytes(subprocess.check_output(podman+['ps','-a','--format','json']))
plan_file=os.environ.get('OPENRUYI_RUN_PLAN','run-plan.json');run_id=os.environ.get('OPENRUYI_RUN_ID','runtime');profiles=json.loads((root/plan_file).read_text());assert all(x['package'] in names for x in profiles)
lock=threading.Lock();rows=[];heavy=threading.Semaphore(1)
def save():
 with lock:(root/('runtime-progress-'+run_id+'.json')).write_text(json.dumps(rows,indent=2)+'\n')
def one(package):
 package_rows=[]
 for profile in [p for p in profiles if p['package']==package]:
  mode=profile['mode'];bundle=root/'bundles'/profile.get('bundle_name',arch+'-'+package+'-'+mode)
  attempt=profile.get('attempt','initial');out=root/'results'/arch/package/mode/attempt
  if (out/'result.json').exists():
   data=json.loads((out/'result.json').read_text());assert data.get('finished_at'),'A partial attempt exists: recover explicitly, never overwrite.'
   row={'package':package,'mode':mode,'attempt':attempt,'status':data.get('status'),'resumed_completed':True};rows.append(row);save();continue
  out.mkdir(exist_ok=True,parents=True)
  for source in bundle.iterdir():
   if source.is_file() and source.suffix in ['.json','.py']:(out/source.name).write_bytes(source.read_bytes())
  cfg=json.loads((bundle/'config.json').read_text());assert cfg['architecture']==arch and cfg['package']==package and cfg['mode']==mode and cfg['source_gate']['allowed_to_install']
  for r in cfg['rpms']:
   with (bundle/'rpms'/r['file']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
  for fixture in cfg.get('bundle_file_manifest',[]):
   fpath=bundle/fixture['name'];assert fpath.stat().st_size==fixture['bytes']
   with fpath.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==fixture['sha256']
  name='or24-rv-'+package.replace(':','-')+'-'+mode.lower()+'-'+attempt
  resource=['--cpus='+os.environ.get('OPENRUYI_RUNTIME_CPUS','8'),'--memory=6g','--pids-limit=4096']
  if package=='kronosnet' and not profile.get('memory'):resource=['--cpus='+os.environ.get('OPENRUYI_RUNTIME_CPUS','8'),'--memory=24g','--pids-limit=4096']
  if profile.get('memory'):resource=['--cpus='+str(profile.get('cpus',2)),'--memory='+profile['memory'],'--pids-limit=2048']
  extra=['--security-opt=seccomp=unconfined','--security-opt=label=disable','--tmpfs','/run:rw,exec,size=128m,mode=755']
  if package in ['kronosnet']:extra+=['--cap-add=NET_ADMIN']
  if package in ['strace']:extra+=['--cap-add=SYS_PTRACE']
  cmd=podman+['run','--init','--pull=never','--name',name,'--ulimit=core=0:0','--security-opt=no-new-privileges',*resource,*extra,'--mount','type=bind,source='+str(bundle)+',destination=/bundle,ro=true','--mount','type=bind,source='+str(out)+',destination=/evidence,rw=true',image,'python3','/bundle/'+profile.get('harness','harness.py')]
  (out/'command.json').write_text(json.dumps(cmd,indent=2)+'\n')
  try:
   with (out/'container.log').open('wb') as log:process=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
   inspection=subprocess.run(podman+['inspect',name],capture_output=True);(out/'container-inspect.json').write_bytes(inspection.stdout)
   cleanup=subprocess.run(podman+['rm',name],capture_output=True,text=True);(out/'container-cleanup.log').write_text(cleanup.stdout+cleanup.stderr);assert cleanup.returncode==0
   data=json.loads((out/'result.json').read_text()) if (out/'result.json').exists() else {'status':'CONTAINER_ERROR'}
   row={'package':package,'mode':mode,'attempt':attempt,'container_exit':process.returncode,'status':data.get('status'),'error':data.get('error'),'entry_counts':data.get('entry_counts'),'result':str(out/'result.json')}
  except Exception as ex:
   (out/'driver-exception.log').write_text(traceback.format_exc());row={'package':package,'mode':mode,'attempt':attempt,'status':'DRIVER_ERROR','error':str(ex)}
  package_rows.append(row);rows.append(row);save();print(json.dumps(row),flush=True)
 return package_rows
ordinary=[n for n in names if n!='kronosnet']
with concurrent.futures.ThreadPoolExecutor(max_workers=int(os.environ.get('OPENRUYI_RUNTIME_WORKERS','2'))) as pool:list(pool.map(one,ordinary))
if 'kronosnet' in names:one('kronosnet')
(root/('runtime-complete-'+run_id+'.json')).write_text(json.dumps(rows,indent=2)+'\n')
after=subprocess.check_output(['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'],text=True);after='\n'.join(sorted(after.splitlines()))+'\n';(envroot/'host-packages-after.txt').write_text(after)
before=(envroot/'host-packages-before.txt').read_text();(envroot/'host-final-audit.json').write_text(json.dumps({'host_packages_unchanged':before==after,'before_sha256':hashlib.sha256(before.encode()).hexdigest(),'after_sha256':hashlib.sha256(after.encode()).hexdigest()},indent=2)+'\n');assert before==after,'Host RPM database changed during validation'
(envroot/'rootful-containers-after.json').write_bytes(subprocess.check_output(podman+['ps','-a','--format','json']))
# All retained evidence remains readable to the invoking test account.
for folder in [root/'results']:
 for p in folder.rglob('*'):
  if p.is_file():p.chmod(p.stat().st_mode|0o444)
print('All selected native RPM profiles reached a recorded runtime state.',flush=True)
