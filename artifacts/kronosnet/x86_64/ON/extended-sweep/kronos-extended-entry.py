#!/usr/bin/env python3
"""Complete one unchanged finite upstream MTU sweep with an adequate explicit budget."""
import hashlib,json,os,signal,subprocess,time,traceback
from pathlib import Path
C=json.loads(Path('/bundle/config.json').read_text());O=Path('/evidence');O.mkdir(exist_ok=True);ENTRY='/usr/lib64/kronosnet/tests/fun_pmtud_crypto_test';BUDGET=int(C.get('entry_budget_seconds',108000))
DEFINITIONS=C.get('explicit_entry_definitions',[{'name':ENTRY,'path':ENTRY,'command':[ENTRY]}])
Path('/tmp/tester/run').mkdir(parents=True,exist_ok=True);os.environ.update(HOME='/tmp/tester',USER='tester',LOGNAME='tester',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',CTEST_PARALLEL_LEVEL='2')
R={'package':'kronosnet','architecture':C['architecture'],'mode':'ON','scope':'Supplement for one finite upstream entry; other completed entries are retained in the initial profile without rerunning.','source_mapping':C['source_mapping'],'rpms':C['rpms'],'entry':ENTRY,'entry_budget_seconds':BUDGET,'started_at':time.strftime('%FT%T%z'),'phases':[],'status':'RUNNING','test_entries':[{**d,'status':'PENDING'} for d in DEFINITIONS]}
def save():(O/'result.json').write_text(json.dumps(R,indent=2)+'\n')
def run(label,argv,timeout):
 with (O/(label+'.log')).open('wb') as out:
  start=time.monotonic();p=subprocess.Popen(argv,stdout=out,stderr=subprocess.STDOUT,start_new_session=True,cwd='/tmp/tester');(O/(label+'-process.json')).write_text(json.dumps({'pid':p.pid,'argv':argv,'budget_seconds':timeout,'started_at':time.strftime('%FT%T%z')},indent=2)+'\n');expired=False
  try:p.wait(timeout=timeout)
  except subprocess.TimeoutExpired:
   expired=True
   try:os.killpg(p.pid,signal.SIGKILL)
   except ProcessLookupError:pass
   p.wait()
 row={'phase':label,'command':argv,'exit_code':p.returncode,'timeout':expired,'seconds':round(time.monotonic()-start,3),'log':label+'.log'};R['phases'].append(row);save();return row
try:
 assert os.getuid()==0 and Path('/run/.containerenv').exists()
 for f in ['config.json','kronos-extended-entry.py']:(O/f).write_bytes((Path('/bundle')/f).read_bytes())
 save();arch=subprocess.check_output(['rpm','--eval','%{_arch}'],text=True).strip();assert arch==C['architecture']
 baseline=subprocess.check_output(['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'],text=True);(O/'baseline-rpms.log').write_text(baseline);assert hashlib.sha256(('\n'.join(sorted(baseline.splitlines()))+'\n').encode()).hexdigest()==C['baseline_sha256']
 for r in C['rpms']:
  with (Path('/bundle/rpms')/r['file']).open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256']
 dnf=['dnf','-y','--refresh','--setopt=install_weak_deps=False','--setopt=localpkg_gpgcheck=False','install'];row=run('install',dnf+[str(Path('/bundle/rpms')/r['file']) for r in C['rpms']],900);assert row['exit_code']==0
 expected={r['name']+'-'+r['version']+'-'+r['release']+'.'+r['arch'] for r in C['rpms']};installed=subprocess.check_output(['rpm','-q','--qf','%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n']+[r['name'] for r in C['rpms']],text=True);(O/'installed-nevra.log').write_text(installed);assert set(installed.splitlines())==expected
 row=run('dependency-check',['dnf','check'],180);assert row['exit_code']==0
 current=subprocess.check_output(['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'],text=True);(O/'installed-rpms.log').write_text(current)
 if C.get('previous_context_file'):
  previous=(Path('/bundle')/C['previous_context_file']).read_bytes();assert hashlib.sha256(previous).hexdigest()==C['previous_context_sha256'];(O/'original-installed-rpms.txt').write_bytes(previous);oldset=set(previous.decode().splitlines());newset=set(current.splitlines());R['entry_context_comparison']={'original_baseline_image':C['baseline_image'],'same_installed_package_set':oldset==newset,'only_original':sorted(oldset-newset),'only_continuation':sorted(newset-oldset),'previous_completed_entries_relabelled':False}
 assert R.get('entry_context_comparison',{}).get('same_installed_package_set'),'Original installed dependency NVR set changed; do not run/relabel the long entry'
 for i,e in enumerate(DEFINITIONS):run('entry-library-resolution-%03d'%i,['ldd',e['path']],180)
 row=run('entry-rpm-integrity',['rpm','-V']+[r['name'] for r in C['rpms']],180);assert row['exit_code']==0
 effective=int(next(x.split()[1] for x in Path('/proc/self/status').read_text().splitlines() if x.startswith('CapEff:')),16);assert effective & (1<<12)
 with Path(ENTRY).open('rb') as f:R['entry_sha256']=hashlib.file_digest(f,'sha256').hexdigest()
 R['installation']='PASS';R['status']='RUNNING';save()
 for i,d in enumerate(R['test_entries']):
  label='full-sweep' if len(DEFINITIONS)==1 else 'continued-entry-%03d'%i;row=run(label,d['command'],BUDGET);d.update(log=label+'.log',exit_code=row['exit_code'],seconds=row['seconds'],timeout=row['timeout'],status='TIMEOUT' if row['timeout'] else 'PASS' if row['exit_code']==0 else 'SKIP_UPSTREAM' if row['exit_code']==77 else 'FAIL');save()
 R['status']='PASS' if all(d['status']=='PASS' for d in R['test_entries']) else 'FAIL'
except Exception as ex:R.update(status='ERROR',error=str(ex));(O/'exception.log').write_text(traceback.format_exc())
finally:R['finished_at']=time.strftime('%FT%T%z');save()
