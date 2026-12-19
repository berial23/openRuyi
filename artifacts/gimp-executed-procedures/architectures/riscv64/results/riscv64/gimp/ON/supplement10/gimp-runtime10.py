"""Fresh exact-RPM installation plus real public GIMP procedure calls and PNG exports."""
import json,os,time,traceback,shutil,collections,re
from pathlib import Path
adapter=Path('/bundle/harness.py').read_text().split('\nexecute=full_execute\ntry:')[0]
assert 'def full_execute()' in adapter
exec(compile(adapter,'/bundle/harness.py','exec'),globals())
def supplementary():
    C['private_xvfb']=True
    sink=(O/'xvfb.log').open('wb');p=subprocess.Popen(['Xvfb',':99','-screen','0','1280x1024x24','-nolisten','tcp'],stdout=sink,stderr=subprocess.STDOUT)
    for _ in range(100):
        if Path('/tmp/.X11-unix/X99').exists():break
        time.sleep(.1)
    require(p.poll() is None,'Private Xvfb start failed')
    env=dict(os.environ,HOME='/tmp/tester',USER='tester',LOGNAME='tester',DISPLAY=':99',XDG_RUNTIME_DIR='/tmp/tester/run',LANG='C.UTF-8')
    images=Path('/tmp/tester/gimp-acceptance-images');images.mkdir(exist_ok=True);os.chown(images,2000,2000)
    cases=['sphere-default','sphere-horizontal','sphere-vertical']
    R['tests']=[]
    driver="import os;from pathlib import Path\ncode=Path('/bundle/gimp-api-case.py').read_text()\nfor case in ['sphere-default','sphere-horizontal','sphere-vertical']:\n os.environ['GIMP_CASE']=case;os.environ['GIMP_CASE_RESULT']='/tmp/tester/gimp-acceptance-images/'+case+'.json';exec(compile(code,'/bundle/gimp-api-case.py','exec'))"
    binary=shutil.which('gimp-3.2') or shutil.which('gimp');argv=[binary,'--no-splash','--new-instance','--batch-interpreter=python-fu-eval','--batch',driver,'--quit']
    phase,text=run('sphere-three-scenes',argv,timeout=300,check=False,user=True,env=env)
    for case in cases:
        output=images/(case+'.json');data=json.loads(output.read_text()) if output.exists() else {'case':case,'status':'DRIVER_ERROR','error':'No case result was produced'}
        if phase['exit_code']!=0 or phase['timeout']:data['status']='TIMEOUT' if phase['timeout'] else 'DRIVER_ERROR'
        if data.get('error'):data['status']='DRIVER_ERROR'
        data.update(command=argv,environment={'DISPLAY':':99'},exit_code=phase['exit_code'],log=phase['log'])
        R['tests'].append(data);save()
    for f in images.iterdir():
        if f.is_file():shutil.copyfile(f,O/f.name)
    R['entry_counts']=dict(collections.Counter(v['status'] for v in R['tests']));R['test_scope']='Only three finite Sphere scenes. Existing import/export and batch results remain selected from their completed contexts; no duplicate runs.'
execute=supplementary
try:
    main()
    if C['mode']=='OFF':supplementary()
    R['status']='FAIL' if any(v['status'] in ['FAIL','ERROR','TIMEOUT','DRIVER_ERROR'] for v in R['tests']) else 'AWAITING_VISUAL_REVIEW'
except Exception as e:R.update(status='ERROR',error=str(e));(O/'exception.log').write_text(traceback.format_exc())
finally:R['finished_at']=time.strftime('%FT%T%z');save();print('FINAL',R.get('status'),R.get('entry_counts'),R.get('error'),flush=True)
