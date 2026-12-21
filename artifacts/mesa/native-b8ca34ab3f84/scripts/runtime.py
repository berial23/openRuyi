from pathlib import Path
import subprocess,json,sys,tarfile,io,shlex,hashlib
arch=sys.argv[1];modes=sys.argv[2:]
image={'riscv64':'0127910d545d722f5091896791b4f14d07f009e683d2fe9e7206d5039ec2f4b1','x86_64':'dfd3b70e0fce68bfb46acee25a855efc0e14ac0d54b284ee268544d8c808e0ac'}[arch]
ssh=['ssh','-o','BatchMode=yes','-o','ConnectTimeout=10']+(['riscv'] if arch=='riscv64' else ['-S','/tmp/openruyi-runner-x86.sock','openruyi-x86'])
remote='openruyi-mesa-round-20261221'
tag='-'.join(modes)
cmd=['python3','-u','runtime-host-driver.py',remote,arch,image,'mesa','--modes',*modes]
buffer=io.BytesIO()
with tarfile.open(fileobj=buffer,mode='w',format=tarfile.GNU_FORMAT) as t:
 t.add('scripts/runtime-host-driver.py','runtime-host-driver.py')
 for m in modes:
  b=arch+'-mesa-'+m
  t.add('native/'+arch+'/bundles/'+b,'bundles/'+b)
code=f"""set -eu
cd {remote}
test "$(uname -m)" = {arch}
podman image exists {image}
tar -xf -
rpm -qa | LC_ALL=C sort > host-before-{tag}.txt
(uname -a; cat /etc/os-release; podman --version; cat /sys/firmware/devicetree/base/model 2>/dev/null || cat /sys/class/dmi/id/product_name; cat /sys/class/dmi/id/bios_version 2>/dev/null || true; ls -la /dev/dri || true; cat /sys/class/drm/card*/device/vendor || true) > host-info-{tag}.txt 2>&1
python3 - <<'REMOTE'
from pathlib import Path
import json,os,hashlib,subprocess
for m in {modes!r}:
 b=Path('bundles/{arch}-mesa-'+m); cfg=json.loads((b/'config.json').read_text())
 assert not Path('results/{arch}/mesa',m).exists()
 assert cfg['source_mapping']['commit']==json.loads(Path('plan.json').read_text())['frozen']['commit']
 (b/'rpms').mkdir(exist_ok=True)
 for r in cfg['rpms']:
  path=Path('native-builds/mesa',m,'rpms',r['file'])
  assert hashlib.file_digest(path.open('rb'),'sha256').hexdigest()==r['sha256']
  os.link(path,b/'rpms'/r['file'])
cmd={cmd!r}
with open('runtime-{tag}.log','wb') as f:
 p=subprocess.Popen(cmd,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,start_new_session=True)
receipt=dict(pid=p.pid,cmd=cmd,driver_sha256=hashlib.sha256(Path('runtime-host-driver.py').read_bytes()).hexdigest())
Path('runtime-{tag}-receipt.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt))
REMOTE"""
receipt=json.loads(subprocess.check_output(ssh+[code],input=buffer.getvalue()))
assert receipt['driver_sha256']==hashlib.sha256(Path('scripts/runtime-host-driver.py').read_bytes()).hexdigest()
Path(f'{arch}-{tag}-receipt.json').write_text(json.dumps(receipt,indent=2))
print(arch,modes,receipt['pid'])
