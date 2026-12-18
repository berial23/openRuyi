"""Capture ABI-matching official RPM providers with source/build/header identities."""
import concurrent.futures,hashlib,json,re,sys,urllib.parse,urllib.request,xml.etree.ElementTree as E
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P.parents[1];sys.path.insert(0,str(R/'ops'));import inspect_installed_test_rpms as parser;import render_installed_tests_builds as renderer;import rpmfile
parser.ROOT=R;renderer.PROJECT='openruyi';GROUPS={'python':['python3','python3-libs','python3-devel'],'python-pygobject':['python-pygobject'],'libffi':['libffi','libffi-devel']};BASE='https://build.openruyi.cn/public/';planpath=P/'repairs/python-dbus-python/validation/builds/python-dbus-python/riscv64-tests-on/buildinfo.xml';expected={e.get('name'):e.attrib for e in E.fromstring(planpath.read_bytes()).findall('bdep')}
def get(path):
 q=urllib.request.Request(BASE+path,headers={'User-Agent':'openruyi-current-ABI-runtime-providers'})
 with urllib.request.urlopen(q,timeout=60) as r:return r.read()
def work(pair):
 source,names=pair;folder=P/'runtime-support/official-python315'/source;folder.mkdir(parents=True,exist_ok=True);manifest=folder/'manifest.json'
 if manifest.exists():return json.loads(manifest.read_text())
 prefix='build/openruyi/riscv64/riscv64/'+source;before=get(prefix);(folder/'binaries-before.xml').write_bytes(before);listing=E.fromstring(before)
 for endpoint,filename in [('_buildenv','buildenv.txt'),('_history?limit=1','history.xml'),('_statistics','statistics.xml')]: (folder/filename).write_bytes(get(prefix+'/'+endpoint))
 history=E.fromstring((folder/'history.xml').read_bytes()).find('entry');revision=history.get('rev');expanded=get('source/openruyi/'+source+'?'+urllib.parse.urlencode({'rev':revision,'expand':1}));(folder/'expanded-source.xml').write_bytes(expanded);expanded_md5=E.fromstring(expanded).get('srcmd5');assert expanded_md5==history.get('srcmd5')
 record={'project':'openruyi','package':source,'repository':'riscv64','arch':'riscv64','code':'succeeded','source_revision':revision};identity=renderer.performed_identity(folder,record,{'source_revision':revision},[{'expanded_srcmd5':expanded_md5}]);assert identity['verified'],identity;rpms=[]
 for name in names:
  b=expected.get(name);filename=f"{name}-{b['version']}-{b['release']}.{b['arch']}.rpm" if b else None;chosen=next((x for x in listing.findall('binary') if x.get('filename')==filename),None)
  assert chosen is not None,(name,'Exact performed target-build dependency no longer listed',filename)
  path=folder/filename;data=get(prefix+'/'+urllib.parse.quote(filename));assert len(data)==int(chosen.get('size'));path.write_bytes(data);header=parser.read_rpm(path);assert header['name']==name and header['arch'] in ['riscv64','noarch']
  with rpmfile.open(str(path)) as rpm:
   md5=rpm.headers['sigmd5'].hex();assert md5==b['hdrmd5'];h=rpm.headers;header['provides']=[{'name':parser.decoded(n),'version':parser.decoded(v),'flags':f} for n,v,f in zip(parser.values(h.get('providename',h.get('provides'))),parser.values(h.get('provideversion')),parser.values(h.get('provideflags')))]
  header.update(sha256=hashlib.sha256(data).hexdigest(),signature_md5=md5,planned_bdep_digest_matches=True);rpms.append(header)
 after=get(prefix);assert E.tostring(listing)==E.tostring(E.fromstring(after));(folder/'binaries-after.xml').write_bytes(after);record.update(performed_build_identity=identity,rpms=rpms,source_mapping={'source_revision':revision,'expanded_srcmd5':expanded_md5},role='Normal additional runtime providers for official OBS Python 3.15 artifacts; not an update to the native build baseline.');manifest.write_text(json.dumps(record,indent=2)+'\n');print(json.dumps({'source':source,'packages':[r['name'] for r in rpms],'bytes':sum((R/r['rpm']).stat().st_size for r in rpms),'identity_verified':True}),flush=True);return record
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for row in pool.map(work,GROUPS.items()):rows.append(row)
index={'role':'Exact official RISC-V target-build dependency providers; normal DNF installation only','rpms':[r for row in rows for r in row['rpms']],'manifests':[str((P/'runtime-support/official-python315'/row['package']/'manifest.json').relative_to(R)) for row in rows],'source_build_digest_proofs_verified':True};(P/'runtime-support/official-python315/index.json').write_text(json.dumps(index,indent=2)+'\n');print('Provider bundle ready; native baseline unchanged.',flush=True)
