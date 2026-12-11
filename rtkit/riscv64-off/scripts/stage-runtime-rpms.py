
import json,hashlib,os,sys,shutil,urllib.request,urllib.parse
from pathlib import Path
root=Path.home()/sys.argv[1];arch,pkg,mode=sys.argv[2:];b=root/'bundles'/(arch+'-'+pkg+'-'+mode);(b/'rpms').mkdir(parents=True,exist_ok=True)
c=json.loads((b/'config.json').read_text());missing=[];downloads=[]
for r in c['rpms']:
 p=b/'rpms'/r['file']
 if p.exists():candidates=[p]
 else:candidates=list(Path.home().glob('openruyi-*/native-builds/*/*/rpms/'+r['file']))+list(Path.home().glob('openruyi-*/bundles/*/rpms/'+r['file']))
 for candidate in candidates:
  with candidate.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
  if actual==r['sha256']:
   if candidate!=p:
    try:os.link(candidate,p)
    except OSError:shutil.copyfile(candidate,p)
   break
 else:
  repository=arch+('-tests-on' if mode=='ON' else '')
  url='https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/'+repository+'/'+arch+'/'+pkg+'/'+urllib.parse.quote(r['file'])
  temporary=p.with_name(p.name+'.download')
  try:
   with urllib.request.urlopen(url,timeout=180) as response,temporary.open('wb') as target:
    shutil.copyfileobj(response,target,8*1024*1024)
   with temporary.open('rb') as target:actual=hashlib.file_digest(target,'sha256').hexdigest()
   assert actual==r['sha256'],'Native direct download SHA256 mismatch'
   temporary.replace(p);downloads.append(dict(file=r['file'],url=url,sha256=actual,verified=True))
  except Exception as error:
   temporary.unlink(missing_ok=True);missing.append(r['file']);downloads.append(dict(file=r['file'],url=url,error=str(error),fallback='verified local RPM transfer'))
(b/'native-downloads.json').write_text(json.dumps(downloads,indent=2)+'\n')
print(json.dumps(missing))
