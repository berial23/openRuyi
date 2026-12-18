#!/usr/bin/env python3
"""Restore upstream signon ACL fixture helpers; never alter installed tests/plugins."""
import hashlib,json,os,shutil,subprocess,sys,traceback
from pathlib import Path
F=Path(sys.argv[1]);O=Path(sys.argv[2]);O.mkdir(parents=True,exist_ok=True);M=json.loads((F/'fixture.json').read_text());R={'phases':[],'fixture_source':M['source_archive_sha256'],'installed_test_or_plugin_modified':False};W=Path('/tmp/signon-test-fixture')
def save():(O/'result.json').write_text(json.dumps(R,indent=2)+'\n')
def run(label,argv):
 with (O/(label+'.log')).open('wb') as log:p=subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT,timeout=300)
 R['phases'].append({'phase':label,'command':argv,'exit_code':p.returncode,'log':label+'.log'});save();assert p.returncode==0,label+' failed'
try:
 assert Path('/run/.containerenv').exists(),'Refusing host execution';arch=os.uname().machine;binding=M['embedded_helper_paths'][arch];plugin=Path(binding['plugin_path']);before=hashlib.sha256(plugin.read_bytes()).hexdigest();assert before==binding['unmodified_plugin_sha256']
 for name,meta in M['source_files'].items():assert hashlib.sha256((F/name).read_bytes()).hexdigest()==meta['sha256']
 candidates=[shutil.which('qmake6'),'/usr/lib64/qt6/bin/qmake','/usr/lib/qt6/bin/qmake','/usr/bin/qmake'];qmake=None
 for candidate in candidates:
  if not candidate or not Path(candidate).is_file():continue
  probe=subprocess.run([candidate,'-query','QT_VERSION'],capture_output=True,text=True)
  if probe.returncode==0 and probe.stdout.strip().startswith('6.'):
   qmake=candidate;R['qmake_executable']=qmake;R['qmake_QT_VERSION']=probe.stdout.strip();break
 assert qmake,'Qt6 qmake executable is not installed; the SPEC qmake6 token is a macro, not a required executable name'
 run('qmake-tool-version',[qmake,'-query','QT_VERSION'])
 assert not W.exists(),'Use a fresh container; do not overwrite fixture outputs';W.mkdir()
 for name in ['identity-tool','identity-ac-helper']:
  build=O/name;build.mkdir();shutil.copyfile(F/(name+'.cpp'),build/(name+'.cpp'));shutil.copyfile(F/(name+'.pro'),build/(name+'.pro'))
  run(name+'-qmake',[qmake,'-o',str(build/'Makefile'),str(build/(name+'.pro'))]);run(name+'-make',['make','-C',str(build),'-j2'])
  shutil.copyfile(build/name,W/name);(W/name).chmod(0o755)
 helper=Path(binding['identity_ac_helper_path']);assert not helper.exists(),'Unexpected existing unowned source-build helper path';helper.parent.mkdir(parents=True,exist_ok=True);helper.symlink_to(W/'identity-ac-helper')
 config=W/'config';config.mkdir();shutil.copyfile(F/'signond.conf',config/'signond.conf');extensions=W/'extensions';extensions.mkdir();(extensions/plugin.name).symlink_to(plugin)
 assert hashlib.sha256(plugin.read_bytes()).hexdigest()==before
 R.update(status='PASS',helper_directory=str(W),SSO_CONFIG_FILE_DIR=str(config),SSO_EXTENSIONS_DIR=str(extensions),SSO_PLUGINS_DIR='/usr/lib64/signon',embedded_identity_ac_helper=str(helper),compiled_helpers=[{'path':str(W/name),'sha256':hashlib.sha256((W/name).read_bytes()).hexdigest()} for name in ['identity-tool','identity-ac-helper']],plugin_sha256_before=before,plugin_sha256_after=before)
except Exception as ex:R.update(status='FAIL',error=str(ex));(O/'exception.log').write_text(traceback.format_exc())
finally:save();print(json.dumps(R),flush=True)
sys.exit(0 if R['status']=='PASS' else 1)
