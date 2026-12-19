"""Fresh exact-RPM installation plus real public GIMP procedure calls and PNG exports."""
import json,os,time,traceback,shutil,collections,re
from pathlib import Path
adapter=Path('/bundle/harness.py').read_text().split('\nexecute=full_execute\ntry:')[0]
assert 'def full_execute()' in adapter
exec(compile(adapter,'/bundle/harness.py','exec'),globals())
def supplementary():
    if C['mode']=='ON':inventory();setup_common()
    else:
        C['private_xvfb']=True
        sink=(O/'xvfb.log').open('wb');p=subprocess.Popen(['Xvfb',':99','-screen','0','1280x1024x24','-nolisten','tcp'],stdout=sink,stderr=subprocess.STDOUT)
        for _ in range(100):
            if Path('/tmp/.X11-unix/X99').exists():break
            time.sleep(.1)
        require(p.poll() is None,'Private Xvfb start failed')
    env=dict(os.environ,HOME='/tmp/tester',USER='tester',LOGNAME='tester',DISPLAY=':99',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8')
    images=Path('/tmp/tester/gimp-acceptance-images');images.mkdir(exist_ok=True);os.chown(images,2000,2000)
    cases=['sphere-default','sphere-horizontal','sphere-vertical']+(['plugin-import','plugin-export','batch-import','batch-export'] if C['mode']=='ON' else [])
    R['tests']=[]
    for case in cases:
        output=images/(case+'.json');extra=dict(env,GIMP_CASE=case,GIMP_CASE_RESULT=str(output))
        logfile=images/(case+'-framework.log')
        if case.startswith(('plugin-','batch-')):
            extra.update(GIMP_TESTS_CONFIG_FILE='/tmp/tester/gimp-acceptance-config/batch-config.ini',GIMP_TESTS_DATA_FOLDER='/tmp/tester/gimp-full-data/',GIMP_TESTS_LOG_FILE=str(logfile),PYTHONPATH='/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins')
        code="exec(compile(open('/bundle/gimp-api-case.py').read(),'/bundle/gimp-api-case.py','exec'))"
        binary=shutil.which('gimp-3.2') or shutil.which('gimp')
        if case.startswith('batch-'):
            source='/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-'+('import' if case.endswith('import') else 'export')+'-tests.py'
            code='import sys;sys.path.insert(0,'+repr(str(Path(source).parent))+');exec(compile(open('+repr(source)+').read(),'+repr(source)+',"exec"))'
            binary=shutil.which('gimp-console-3.2') or binary
        argv=[binary,'--no-splash','--new-instance','--batch-interpreter=python-fu-eval','--batch',code,'--quit']
        if case.startswith(('plugin-','batch-')):argv[0]=shutil.which('gimp-console-3.2') or binary;argv[1:1]=['--no-interface','--no-data']
        before_memory=Path('/sys/fs/cgroup/memory.events').read_text()
        phase,text=run(case,argv,timeout=1800 if case.startswith(('plugin-','batch-')) else 240,check=False,user=True,env=extra)
        data=json.loads(output.read_text()) if output.exists() else {'status':'FAIL','error':'GIMP did not write procedure result'}
        if phase['exit_code']!=0 or phase['timeout']:data['status']='TIMEOUT' if phase['timeout'] else 'FAIL'
        if case.startswith(('plugin-','batch-')):
            log=logfile.read_text(errors='replace') if logfile.exists() else ''
            if case.endswith('import'):
                passed='Total number of regressions: 0' in log and bool(re.search(r'Total number of tests executed:\s*[1-9][0-9]*',log))
            else:passed='Export tests finished' in log and 'Exporting image ' in log and ' succeeded.' in log and not re.search('Exporting image .* failed|Traceback|Could not find configuration',log)
            if case.startswith('batch-'):data={'case':case,'status':'PASS' if passed and phase['exit_code']==0 and not phase['timeout'] else 'FAIL'}
            elif not passed:data['status']='FAIL'
            data['framework_summary']=[l for l in log.splitlines() if any(w in l for w in ['Total number','regression','crash','finished'])][-12:]
        data['memory_events_before']=before_memory;data['memory_events_after']=Path('/sys/fs/cgroup/memory.events').read_text();data['memory_peak']=Path('/sys/fs/cgroup/memory.peak').read_text().strip()
        data.update(command=argv,environment={k:v for k,v in extra.items() if k in ['DISPLAY','GIMP_CASE','GIMP_CASE_RESULT','GIMP_TESTS_CONFIG_FILE','GIMP_TESTS_DATA_FOLDER','GIMP_TESTS_LOG_FILE','PYTHONPATH']},exit_code=phase['exit_code'],timeout=phase['timeout'],log=phase['log'])
        R['tests'].append(data);save()
        for f in images.iterdir():
            if f.is_file():shutil.copyfile(f,O/f.name)
    R['entry_counts']=dict(collections.Counter(v['status'] for v in R['tests']));R['test_scope']='Three Script-Fu parameter scenarios, two installed file-plug-in procedures and the two original full-corpus batch entries in ON. Counts are scenarios; one file plug-in is not counted twice as independent import/export entries.'
execute=supplementary
try:
    main()
    if C['mode']=='OFF':supplementary()
    R['status']='FAIL' if any(v['status'] in ['FAIL','ERROR','TIMEOUT'] for v in R['tests']) else 'AWAITING_VISUAL_REVIEW'
except Exception as e:R.update(status='ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:R['finished_at']=time.strftime('%FT%T%z');save();print('FINAL',R.get('status'),R.get('entry_counts'),R.get('error'),flush=True)
