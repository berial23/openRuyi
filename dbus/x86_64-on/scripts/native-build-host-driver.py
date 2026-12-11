
from pathlib import Path
import json,subprocess,sys
root=Path.home()/sys.argv[1];inputs=root/'native-inputs'
old='or-dbus1166-build-tools-x86'
inspect=json.loads(subprocess.check_output(['podman','inspect',old],text=True))[0]
assert not inspect['State']['Running']
image=subprocess.check_output(['podman','commit',old,'localhost/openruyi-tests-build-env:20261211'],text=True).strip()
(root/'native-build-image.json').write_text(json.dumps({'image':image,'source_container':old},indent=2)+'\n')
rows=[]
for package in ['dbus','systemd']:
 for mode in ['OFF','ON']:
  out=root/'native-builds'/package/mode;out.mkdir(parents=True,exist_ok=True)
  assert not (out/'build-result.json').exists(),'Inspect prior result before repeating'
  name='or-tests-build-'+package+'-'+mode.lower()+'-20261211'
  cmd=['podman','run','--init','--name',name,'--pull=never','--cpus=2','--memory=4g','--memory-swap=6g','--pids-limit=2048','--ulimit=core=0:0','--mount','type=bind,source='+str(inputs)+',destination=/bundle,ro=true,relabel=private','--mount','type=bind,source='+str(out)+',destination=/evidence,rw=true,relabel=private',image,'python3','/bundle/native-build.py',package,mode]
  (out/'command.json').write_text(json.dumps(cmd,indent=2)+'\n')
  with (out/'container.log').open('wb') as log:p=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
  (out/'container-inspect.json').write_bytes(subprocess.check_output(['podman','inspect',name]))
  result=json.loads((out/'build-result.json').read_text()) if (out/'build-result.json').exists() else {'status':'CONTAINER_ERROR'}
  subprocess.run(['podman','rm',name],check=True,stdout=subprocess.DEVNULL)
  rows.append({'package':package,'mode':mode,'exit_code':p.returncode,'status':result['status'],'error':result.get('error')})
  (root/'native-build-progress.json').write_text(json.dumps(rows,indent=2)+'\n')
  print(json.dumps(rows[-1]),flush=True)
