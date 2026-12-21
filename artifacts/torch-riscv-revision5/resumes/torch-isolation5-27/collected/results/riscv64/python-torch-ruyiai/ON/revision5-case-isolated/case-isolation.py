"""Run every registered case of the two failed original binaries in separate processes."""
import collections,hashlib,json,os,re,time,traceback
from pathlib import Path
O=Path('/evidence');source=Path('/bundle/base-harness.py').read_text();assert '\ntry:main()' in source
ns={'__name__':'installed_test_base','__file__':'/bundle/base-harness.py'}
exec(compile(source.rsplit('\ntry:main()',1)[0],'/bundle/base-harness.py','exec'),ns)
R=ns['R'];C=ns['C'];run=ns['run'];save=ns['save'];require=ns['require']
R['scope']='Only the two previously failed installed binaries; every registered GoogleTest case uses a fresh process. Original binaries/RPMs/fixtures/assertions remain unchanged.'
R['case_isolation_reason']='Original inline_container_test installs stack TestAllocator instances as the global CPU allocator without restoring the previous allocator across cases. Separate processes prevent cross-case global fixture state from leaking; this does not disable assertions.'
R['actual_supplement_script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
R['test_entries']=[];R['test_inventory']=[];R['isolated_case_results']=[]
lib=next(str(Path(f['path']).parent) for f in C['rpm_file_inventory'] if Path(f['path']).name=='libtorch.so')
env=dict(HOME='/tmp/tester',USER='tester',LOGNAME='tester',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2',CTEST_PARALLEL_LEVEL='2',LD_LIBRARY_PATH=lib)
R['shared_case_environment']=env
targets=['/usr/lib64/python3.15/site-packages/torch/bin/test_lazy','/usr/lib64/python3.15/site-packages/torch/test/inline_container_test']
def execute():
 for sequence,path in enumerate(targets):
  label='list-'+str(sequence);phase,output=run(label,[path,'--gtest_list_tests'],timeout=120,user=True,env=env,check=False)
  require(phase['exit_code']==0 and not phase['timeout'],'Unable to enumerate original binary '+path)
  suite=None;cases=[]
  for line in output.splitlines():
   raw=line.split('#',1)[0].rstrip()
   if not raw.strip():continue
   if not raw.startswith((' ','\t')) and raw.endswith('.') and re.fullmatch(r'[\w/.,<>-]+\.',raw):suite=raw
   elif suite and raw.startswith((' ','\t')) and re.fullmatch(r'[\w/.,<>-]+',raw.strip()):cases.append(suite+raw.strip())
  require(cases and len(set(cases))==len(cases),'Empty or ambiguous GoogleTest enumeration for '+path)
  entry={'name':path,'path':path,'command':[path],'kind':'native-case-isolated','status':'PENDING','enumeration':{'command':[path,'--gtest_list_tests'],'exit_code':phase['exit_code'],'log':phase['log'],'registered_cases':cases},'processes':[],'prerequisites':[]}
  R['test_entries'].append(entry);save()
  for number,case in enumerate(cases):
   argv=[path,'--gtest_filter='+case];phase,output=run('case-%d-%04d'%(sequence,number),argv,timeout=600,user=True,env=env,check=False)
   matches=re.findall(r'\[\s*==========\s*\] Running (\d+) tests?',output);ran=int(matches[-1]) if matches else None
   status='TIMEOUT' if phase['timeout'] else 'FAIL' if phase['exit_code']!=0 or re.search(r'\[\s*FAILED\s*\]\s+[1-9]',output) else 'SKIP_UPSTREAM' if ran==0 or re.search(r'\[\s*SKIPPED\s*\]\s+1 test',output) else 'PASS' if ran==1 else 'ERROR'
   record={'case':case,'command':argv,'status':status,'exit_code':phase['exit_code'],'timeout':phase['timeout'],'log':phase['log'],'seconds':phase['seconds'],'registered_tests_run':ran,'environment':env}
   entry['processes'].append(record);R['isolated_case_results'].append(dict(record,entry=path));save()
  counter=collections.Counter(x['status'] for x in entry['processes']);entry['case_counts']=dict(counter)
  entry['status']='FAIL' if counter['FAIL'] else 'TIMEOUT' if counter['TIMEOUT'] else 'ERROR' if counter['ERROR'] else 'PASS_WITH_UPSTREAM_SKIPS' if counter['SKIP_UPSTREAM'] else 'PASS'
  entry['all_registered_cases_have_outcomes']=len(entry['processes'])==len(cases)
  entry['environment']=env;entry['uid']=2000;entry['log']=label+'.log';entry['reason']='Every registered case was attempted in a separate original-binary process; see per-case commands, raw exits and logs.'
  R['tests']=R['test_entries'];save();print(path,entry['status'],dict(counter),flush=True)
 R['inventory_complete']=True;R['all_automatable_attempted']=True;R['entry_counts']=dict(collections.Counter(e['status'] for e in R['test_entries']));R['supplement_only']=True
ns['execute']=execute
try:
 ns['main']()
 R['status']='FAIL' if any(e['status'] in ['FAIL','TIMEOUT','ERROR'] for e in R['test_entries']) else 'PASS_CASE_ISOLATION'
except Exception as e:
 R.update(status='ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:
 R['finished_at']=time.strftime('%FT%T%z');save();print(R['status'],flush=True)

