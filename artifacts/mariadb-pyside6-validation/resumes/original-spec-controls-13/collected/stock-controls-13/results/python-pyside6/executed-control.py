"""Original-recipe targeted controls, never a full-RPM/suite success claim."""
import json,os,subprocess,time,traceback,hashlib,re,shlex,sys
from pathlib import Path
O=Path('/evidence');package=sys.argv[1];R={'package':package,'scope':'Original SPEC/source targeted regression control, not full stock RPM build or installed-RPM acceptance','phases':[]}
def save():(O/'result.json').write_text(json.dumps(R,indent=2)+'\n')
def run(label,argv,check=True,timeout=1800,cwd=None):
 with (O/(label+'.log')).open('wb') as f:p=subprocess.run(argv,stdout=f,stderr=subprocess.STDOUT,timeout=timeout,cwd=cwd,env=dict(os.environ,LANG='C.UTF-8',PYTHONDONTWRITEBYTECODE='1'))
 R['phases'].append({'label':label,'command':argv,'exit_code':p.returncode,'log':label+'.log'});save()
 if check:assert p.returncode==0,label+' failed'
 return p.returncode,(O/(label+'.log')).read_text(errors='replace')
try:
 assert Path('/run/.containerenv').exists();plan=json.loads(Path('/bundle/control-plan.json').read_text());R['plan']=plan
 run('install-base-tools',['dnf','-y','--setopt=install_weak_deps=False','install','rpm-build','python-rpm-macros','qt6-macros','cmake','gcc','gcc-c++','make','ninja-build','patch','tar','gzip','python-pytest','diffutils','findutils'])
 run('python-version',['python3','--version']);run('environment-rpms',['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
 stock=Path('/bundle/original-inputs')/package/(package+'.spec');assert hashlib.sha256(stock.read_bytes()).hexdigest()==plan['original_spec_sha256'][package]
 defines=['--define','autorelease 1','--define','autochangelog %{nil}','--define','_topdir /tmp/stock-rpmbuild','--define','_sourcedir /bundle/original-inputs/'+package]
 if package=='python-pyside6':
  rc,expanded=run('original-expanded-spec',['rpmspec','-P',*defines,str(stock)])
  assert 'BUILD_TESTS=ON' in expanded and 'INSTALL_TESTS=' not in expanded
  tree=Path('/bundle/pyside-pristine');R['test_input_sha256']={str(p.relative_to(tree)):hashlib.sha256(p.read_bytes()).hexdigest() for p in tree.rglob('*') if p.is_file()}
  rc,text=run('original-qtpy2cpp-entry',['python3','-m','pytest','-vv','-o','cache_dir=/tmp/pytest-cache',str(tree/'qtpy2cpp_lib/tests/test_qtpy2cpp.py')],check=False,cwd=str(tree));R['status']='REPRODUCED' if rc!=0 and 'NameConstant' in text else 'NOT_REPRODUCED';R['target_exit_code']=rc;R['same_failure']='NameConstant' in text
 else:
  archive=stock.parent/'mariadb-11.8.6.tar.gz';R['archive_sha256']=hashlib.sha256(archive.read_bytes()).hexdigest();assert R['archive_sha256']=='b126581a8ca89376d2a3ce63fee97c114c3e15315345e769b9d00c51e1b7d619'
  _,raw=run('original-buildrequires',['rpmspec','-q','--buildrequires',*defines,str(stock)]);reqs=[l for l in raw.splitlines() if l and not l.startswith('warning:')]
  run('install-original-buildrequires',['dnf','-y','--setopt=install_weak_deps=False','install',*reqs])
  _,expanded=run('original-expanded-spec',['rpmspec','-P',*defines,str(stock)]);options=re.findall(r'^BuildOption\(conf\):\s*(.+)$',expanded,re.M);assert options and '-DWITH_SSL=system' in options
  modified=Path('/bundle/modified-inputs/mariadb/mariadb.spec')
  for mode in ['0','1']:
   _,ex=run('modified-expanded-'+mode,['rpmspec','-P',*defines,'--define','bcond_override_default_tests '+mode,str(modified)]);other=re.findall(r'^BuildOption\(conf\):\s*(.+)$',ex,re.M);assert [x for x in other if not x.startswith('-DINSTALL_MYSQLTESTDIR=')]==options
  Path('/tmp/stock-rpmbuild').mkdir();run('original-prep',['rpmbuild','-bp',*defines,str(stock)])
  source=next(Path('/tmp/stock-rpmbuild/BUILD').glob('**/unittest/mysys/aes-t.c')).parents[2];files=[source/'mysys_ssl/my_crypt.cc',source/'unittest/mysys/aes-t.c',source/'unittest/mysys/mf_iocache-t.c'];R['source_files_before']={str(p.relative_to(source)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
  script=O/'configure-from-original-spec.sh';script.write_text('set -eu\ncmake -S '+shlex.quote(str(source))+' -B /tmp/stock-build -GNinja -DCMAKE_BUILD_TYPE=RelWithDebInfo '+' '.join(options)+'\n');run('configure-original-options',['bash',str(script)]);run('build-two-original-targets',['cmake','--build','/tmp/stock-build','--target','aes-t','mf_iocache-t','-j2'])
  rc,text=run('original-two-ctest-entries',['ctest','--test-dir','/tmp/stock-build','--output-on-failure','-R','^(aes|mf_iocache)$','-j1'],check=False)
  R['source_files_after']={str(p.relative_to(source)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files};assert R['source_files_before']==R['source_files_after'];R['target_exit_code']=rc;R['status']='REPRODUCED' if rc!=0 and all(re.search(n+r'\s+\.+\*\*\*Failed',text) for n in ['aes','mf_iocache']) else 'CONTROL_COMPLETED_REVIEW_OUTPUT'
  for name in ['CMakeCache.txt','Testing/Temporary/LastTest.log']:
   p=Path('/tmp/stock-build')/name
   if p.is_file():(O/Path(name).name).write_bytes(p.read_bytes())
  run('openssl-versions',['rpm','-q','openssl-libs','openssl-devel'])
 run('dependency-check',['dnf','check'])
except Exception as e:R.update(status='CONTROL_SETUP_ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:R['finished_at']=time.strftime('%FT%T%z');save();print(package,R.get('status'),R.get('error'),flush=True)
