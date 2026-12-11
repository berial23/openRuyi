
from pathlib import Path
import json,subprocess,time
root=Path.home()/'openruyi-tests-20261211T034519'
for attempt in range(240):
 progress=json.loads((root/'native-build-progress.json').read_text())
 checkpoint=root/'native-systemd-checkpoint.json'
 if any(r['package']=='systemd' and r['mode']=='ON' for r in progress) and checkpoint.exists():break
 time.sleep(30)
else:raise RuntimeError('Bounded wait for native build/checkpoint completion expired')
image=json.loads(checkpoint.read_text())['image'];inputs=root/'native-inputs';rows=[]
for mode in ['OFF','ON']:
 out=root/'native-builds-corrected/systemd'/mode;out.mkdir(parents=True,exist_ok=True)
 assert not (out/'build-result.json').exists(),'Inspect existing corrected results before repeating'
 name='or-tests-build-systemd-'+mode.lower()+'-corrected-20261211'
 cmd=['podman','run','--init','--name',name,'--pull=never','--cpus=4','--memory=5g','--memory-swap=6g','--pids-limit=2048','--ulimit=core=0:0','--security-opt','label=disable','--security-opt','seccomp=unconfined','--mount','type=bind,source='+str(inputs)+',destination=/bundle,ro=true','--mount','type=bind,source='+str(out)+',destination=/evidence,rw=true',image,'python3','/bundle/native-build-corrected.py','systemd',mode]
 (out/'command.json').write_text(json.dumps(cmd,indent=2)+'\n');(out/'checkpoint.json').write_text(checkpoint.read_text())
 with (out/'container.log').open('wb') as log:p=subprocess.run(cmd,stdout=log,stderr=subprocess.STDOUT)
 (out/'container-inspect.json').write_bytes(subprocess.check_output(['podman','inspect',name]))
 result=json.loads((out/'build-result.json').read_text()) if (out/'build-result.json').exists() else {'status':'CONTAINER_ERROR'}
 subprocess.run(['podman','rm',name],check=True,stdout=subprocess.DEVNULL)
 rows.append({'package':'systemd','mode':mode,'exit_code':p.returncode,'status':result['status'],'error':result.get('error')})
 (root/'native-corrected-progress.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows[-1]),flush=True)
