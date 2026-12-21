"""Run only inside a disposable native container; retain original helper checks."""
import hashlib,json,os,shutil,subprocess,sys,traceback
from pathlib import Path
B=Path('/bundle');O=Path('/evidence');O.mkdir(exist_ok=True);R={'package':'python-dbusmock','method':'native coherent Python3.15 container, unchanged helper SPEC','phases':[]}
def save():(O/'result.json').write_text(json.dumps(R,indent=2)+'\n')
def run(label,argv,user=False,timeout=1800):
 env=dict(os.environ,LANG='C.UTF-8',HOME='/tmp/support-builder' if user else '/root')
 def demote():os.setgroups([]);os.setgid(2000);os.setuid(2000)
 with (O/(label+'.log')).open('wb') as out:
  p=subprocess.run(argv,stdout=out,stderr=subprocess.STDOUT,env=env,preexec_fn=demote if user else None,timeout=timeout)
 row={'phase':label,'command':argv,'exit_code':p.returncode,'log':label+'.log'};R['phases'].append(row);save();print(label,p.returncode,flush=True);assert p.returncode==0,label+' failed';return (O/(label+'.log')).read_text(errors='replace')
try:
 assert Path('/run/.containerenv').exists() and os.getuid()==0,'Refusing host execution'
 frozen=json.loads((B/'frozen.json').read_text());R['frozen']=frozen
 for name,sha in frozen['source_inputs'].items():assert hashlib.sha256((B/name).read_bytes()).hexdigest()==sha
 run('architecture',['uname','-m']);assert sys.version_info[:2]==(3,15),sys.version
 run('tools',['dnf','-y','--setopt=install_weak_deps=False','install','rpm-build','pyproject-rpm-macros','python3','python-pip'])
 home=Path('/tmp/support-builder');top=Path('/tmp/support-rpmbuild');home.mkdir();top.mkdir()
 for d in [home,top]:os.chown(d,2000,2000)
 with open('/etc/passwd','a') as f:f.write('support-builder:x:2000:2000:Disposable helper builder:/tmp/support-builder:/bin/sh\n')
 with open('/etc/group','a') as f:f.write('support-builder:x:2000:\n')
 defines=['--define','autorelease 1%{?dist}','--define','autochangelog %{nil}','--define','dist .nor.runtimehelper315','--define','_topdir '+str(top),'--define','_sourcedir '+str(B),'--define','_smp_build_ncpus 2','--define','_smp_mflags -j2']
 reqs=run('buildrequires',['rpmspec','-q','--buildrequires',*defines,str(B/'python-dbusmock.spec')]).splitlines();assert reqs and all(not r.startswith(('error:','warning:')) for r in reqs)
 run('install-buildrequires',['dnf','-y','--setopt=install_weak_deps=False','install',*reqs]);run('dependency-check',['dnf','check']);run('build-environment',['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
 run('rpmbuild',['rpmbuild','-ba',*defines,str(B/'python-dbusmock.spec')],user=True,timeout=3600)
 artifacts=[]
 for f in sorted(top.glob('**/*.rpm')):
  if 'RPMS' not in f.parts and 'SRPMS' not in f.parts:continue
  out=O/'rpms'/f.name;out.parent.mkdir(exist_ok=True);shutil.copyfile(f,out);artifacts.append({'file':str(out.relative_to(O)),'sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size})
 binary=next(O/a['file'] for a in artifacts if a['file'].endswith('.noarch.rpm'));header=run('rpm-header',['rpm','-qp','--qf','%{NAME} %{VERSION}-%{RELEASE}.%{ARCH}\n',str(binary)]);assert '.noarch' in header
 requires=run('rpm-requires',['rpm','-qp','--requires',str(binary)]);assert 'python(abi) = 3.15' in requires and 'python(abi) = 3.14' not in requires
 run('rpm-provides',['rpm','-qp','--provides',str(binary)]);R.update(status='PASS',artifacts=artifacts,noarch_RPM=str(binary.relative_to(O)),original_check_retained=True,normal_dependency_closure=True)
except Exception as ex:R.update(status='FAIL',error=str(ex));(O/'exception.log').write_text(traceback.format_exc())
finally:save();print('FINAL',R['status'],R.get('error',''),flush=True)
sys.exit(0 if R['status']=='PASS' else 1)
