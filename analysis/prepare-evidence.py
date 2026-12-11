#!/usr/bin/env python3
"""Package terminal, identity-matched results and exact execution evidence."""
import collections, hashlib, io, json, re, shutil, tarfile
from pathlib import Path
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()
def identity(data):return {r['name']:r['sha256'] for r in data['rpms']}
def profile(package,arch,mode):
    repo=arch+('-tests-on' if mode=='ON' else '')
    obs=OUT/'builds'/package/repo
    index_path=OUT/'native-manifest-index.json'
    index=json.loads(index_path.read_text()) if index_path.exists() else {}
    obs_manifest=json.loads((obs/'manifest.json').read_text())
    build=obs if obs_manifest['code']=='succeeded' else (OUT/index.get(package+'/'+arch+'/'+mode,str(Path('native-builds')/arch/package/mode/'manifest.json'))).parent
    manifest=json.loads((build/'manifest.json').read_text())
    assert manifest['code']=='succeeded' and manifest['performed_build_identity']['verified']
    directory=OUT/'native'/arch/'results'/arch/package/mode
    result=json.loads((directory/'result.json').read_text())
    assert result.get('finished_at') and result.get('installation')=='PASS'
    assert result['production_smoke']=='PASS' and result['payload_check'] in ['PASS','PASS_ABSENT']
    assert identity(result)=={r['name']:r['sha256'] for r in json.loads((directory/'config.json').read_text())['rpms']}
    assert all(any(r['name']==name and r['sha256']==sha for r in manifest['rpms']) for name,sha in identity(result).items())
    entries={e['path']:{**e,'evidence_directory':str(directory.relative_to(OUT))} for e in result.get('test_entries',[])}
    controls=[]
    if mode=='ON':
        assert result.get('inventory_complete') and result.get('all_automatable_attempted')
        originals={f['path']:f.get('sha256') for f in result['test_inventory']}
        control_paths=list((OUT/'native'/arch/'controls'/arch/package).glob('*/result.json'))
        control_paths.sort(key=lambda p:json.loads(p.read_text()).get('finished_at',''))
        for path in control_paths:
            data=json.loads(path.read_text());assert data.get('finished_at') and data.get('selected_entries_only')
            assert identity(data)==identity(result)
            hashes={f['path']:f.get('sha256') for f in data['test_inventory']}
            for e in data['test_entries']:
                assert e['path'] in entries and originals[e['path']]==hashes[e['path']]
                entries[e['path']]={**e,'evidence_directory':str(path.parent.relative_to(OUT))}
            controls.append(path.parent)
        assert all(e['status'] not in ['PENDING','NOT_SELECTED'] for e in entries.values())
    counts=collections.Counter()
    for e in entries.values():
        folder=Path(e['evidence_directory'])
        prefix='runtime' if folder==directory.relative_to(OUT) else 'runtime/'+folder.name
        if e.get('log'):e['log_archive_path']=prefix+'/'+e['log']
        e['script_directory']='scripts' if folder==directory.relative_to(OUT) else 'scripts/'+folder.name
        status=e['status'];text=''
        if e.get('log'):text=(OUT/e['evidence_directory']/e['log']).read_text(errors='replace')
        if status=='PASS':
            taps=[line for line in text.splitlines() if re.match(r'^\s*(?:ok|not ok)\b',line)]
            skipped=[line for line in taps if re.search(r'#\s*(?:SKIP|TODO)\b',line,re.I)]
            if re.search(r'^\s*1\.\.0\s*#\s*SKIP\b',text,re.M|re.I) or (taps and len(skipped)==len(taps)):
                status='SKIP_UPSTREAM'
            elif skipped or re.search(r'(?mi)^.*(?:, skipping tests?\b|\btest skipped:|/\*.*skipping test)',text):status='PASS_WITH_UPSTREAM_SKIPS'
        name=Path(e['path']).name
        if e['status']=='PASS' and package=='systemd':
            oracle=None
            if name=='test-hostname-pick-word':
                allowed=set((OUT/e['evidence_directory']/'hostname-wordlist/1').read_text().splitlines())
                values=text.splitlines();oracle={'name':'100 selections from the supplied wordlist','passed':len(values)==100 and all(v in allowed for v in values)}
            elif name=='test-journal-dump':
                oracle={'name':'verified journal header is printed','passed':'File ID:' in text}
            elif name=='test-journal-append':
                iterations=[int(v) for v in re.findall(r'Iteration #(\d+), step:\s*1\b',text)]
                oracle={'name':'full unchanged default 100-iteration workload','passed':iterations==list(range(100)),'iterations_completed':len(iterations)}
            if oracle:
                e['output_oracle']=oracle
                if not oracle['passed']:status='FAIL';e['reason']='The recorded output does not satisfy the explicit private-scenario oracle.'
        overrides=json.loads((OUT/'analysis/entry-assessment-overrides.json').read_text())
        for correction in overrides:
            if (correction['package'],correction['architecture'],correction['mode'],correction['path'])==(package,arch,mode,e['path']):
                assert e['status']==correction['raw_status']
                e['raw_status']=e['status'];status=correction['final_status'];e['reason']=correction['reason'];e['prerequisites']=correction['prerequisites'];e['assessment_evidence']='analysis/entry-assessment-overrides.json'
        if status=='FAIL' and package=='pipewire' and 'libspa-aec-webrtc.so' in text:
            e['reason']='The benchmark hardcodes the WebRTC AEC plugin, which the unchanged SPEC disables; the plugin is absent from the RPM. Its installed descriptor also omits the required audio-file arguments.'
        e['final_status']=status;counts[status]+=1
    return {'package':package,'architecture':arch,'mode':mode,'build_directory':build,'OBS_directory':obs,
            'runtime_directory':directory,'controls':controls,'manifest':manifest,'runtime':result,
            'entries':list(entries.values()),'counts':dict(counts)}

profiles=[profile(p,a,m) for p in ['rtkit','pipewire'] for a in ['x86_64','riscv64'] for m in ['OFF','ON']]
assert not (OUT/'rtkit-pipewire-public-evidence').exists(),'Frozen evidence already exists; inspect before replacing it'
public=OUT/'rtkit-pipewire-public-evidence';public.mkdir()
summaries=[]
for p in profiles:
    package,arch,mode=p['package'],p['architecture'],p['mode']
    folder=public/package/(arch+'-'+mode.lower());scripts=folder/'scripts';scripts.mkdir(parents=True)
    primary=p['runtime_directory']
    for name in ['harness.py','base-harness.py','config.json','command.json']:
        shutil.copyfile(primary/name,scripts/name)
    shutil.copyfile(OUT/'scripts/runtime-host-driver.py',scripts/'runtime-host-driver.py')
    shutil.copyfile(OUT/'scripts/stage-runtime-rpms.py',scripts/'stage-runtime-rpms.py')
    for control in p['controls']:
        target=scripts/control.name;target.mkdir()
        for name in ['harness.py','base-harness.py','config.json','request.json','command.json']:
            if (control/name).exists():shutil.copyfile(control/name,target/name)
    for name in ['native-build.py','native-host-driver.py'] if p['build_directory']!=p['OBS_directory'] else []:
        shutil.copyfile(OUT/'scripts'/name,scripts/name)
    # Keep full raw logs and identities, excluding RPM binaries and core dumps.
    with tarfile.open(folder/'logs.tar.gz','w:gz') as archive:
        sources=[(primary,'runtime'),(p['build_directory'],'build'),(p['OBS_directory'],'OBS')]+[(d,'runtime/'+d.name) for d in p['controls']]
        prep=OUT/'native-builds'/arch/package/'PREP'
        if p['build_directory']!=p['OBS_directory'] and prep.exists(): sources.append((prep,'build-dependency-preparation'))
        original_native=OUT/'native-builds'/arch/package/mode
        if arch=='x86_64' and original_native.exists() and original_native!=p['build_directory']:
            sources.append((original_native,'build-diagnostics'))
        for source,label in sources:
            if label=='OBS' and source==p['build_directory']:continue
            for path in sorted(source.rglob('*')):
                if path.is_file() and 'rpms' not in path.relative_to(source).parts and not path.name.startswith('core.'):
                    if path.name=='container-inspect.json':
                        raw=json.loads(path.read_text());item=raw[0] if isinstance(raw,list) else raw
                        host=item.get('HostConfig',{})
                        relevant={'Image':item.get('Image'),'ImageDigest':item.get('ImageDigest'),'State':item.get('State'),
                                  'Isolation':{k:host.get(k) for k in ['Memory','MemorySwap','CpuQuota','CpuPeriod','NanoCpus','PidsLimit','CapAdd','CapDrop','SecurityOpt','UsernsMode','NetworkMode']}}
                        payload=(json.dumps(relevant,indent=2)+'\n').encode();member=tarfile.TarInfo(label+'/container-isolation.json');member.size=len(payload);archive.addfile(member,io.BytesIO(payload))
                    else:
                        archive.add(path,arcname=label+'/'+str(path.relative_to(source)))
        if package=='pipewire':
            for name in ['pipewire-source-prerequisites.json','pipewire-'+arch+'-failure-analysis.json']+(['entry-assessment-overrides.json'] if arch=='riscv64' else []):
                path=OUT/'analysis'/name
                assert path.exists(),name
                archive.add(path,arcname='analysis/'+name)
    install=[]
    for phase in p['runtime']['phases']:
        if phase['phase'].startswith(('install','dependency-check','installed-nevra','owners-','rpm-verify','smoke-')):
            source=primary/phase['log'];install.append('COMMAND: '+json.dumps(phase['command'])+'\nEXIT: '+str(phase['exit_code'])+'\n'+source.read_text(errors='replace'))
    (folder/'installation.log').write_text('\n\n'.join(install)+'\n')
    build_logs=[p['build_directory']/n for n in (['rpmbuild.log','rpmbuild.stderr.log'] if p['build_directory']!=p['OBS_directory'] else ['build.log'])]
    with tarfile.open(folder/'build-logs.tar.gz','w:gz') as archive:
        for path in build_logs:archive.add(path,arcname=path.name)
    plan=json.loads((OUT.parent/package/'plan.json').read_text())
    summary={'package':package,'version':plan['version'],'architecture':arch,'mode':mode,
             'commit':plan['commit'],'spec_sha256':plan['spec_sha256'],
             'build_method':p['manifest'].get('method','OBS'),
             'OBS_status':next(r['code']+(': '+r['details'] if r.get('details') else '') for r in json.loads((OUT/'latest-build-snapshot.json').read_text())['results'] if r['package']==package and r['arch']==arch and r['repository']==arch+('-tests-on' if mode=='ON' else '')),
             'build':'PASS','installation':'PASS','payload':p['runtime']['payload_check'],'smoke':'PASS',
             'test_entry_count':len(p['entries']),'test_counts':p['counts'],'test_entries':p['entries'],
             'rpms':[{k:r[k] for k in ['name','version','release','arch','sha256']} for r in p['runtime']['rpms']],
             'evidence':{'scripts':str(scripts.relative_to(public)),'logs':str((folder/'logs.tar.gz').relative_to(public)),
                         'installation':str((folder/'installation.log').relative_to(public)),
                         'build':str((folder/'build-logs.tar.gz').relative_to(public))}}
    (folder/'results.json').write_text(json.dumps(summary,indent=2)+'\n');summaries.append(summary)
for arch in ['x86_64','riscv64']:
    env=OUT/'native'/arch/'environment'
    audit=json.loads((env/'host-final-audit.json').read_text());assert audit['inventory_unchanged'] and audit['running_task_containers']==0
    target=public/'environment'/arch;target.mkdir(parents=True)
    for name in ['hardware.json','baseline-rpm-audit.json','host-final-audit.json']:
        shutil.copyfile(env/name,target/name)
    pre=json.loads((env/'preflight.json').read_text())['commands']
    sanitized={name:pre[name] for name in ['uname','arch','os_release','cpu','memory','id']}
    sanitized['podman_version']=json.loads(pre['podman']['stdout'])['version']['Version']
    sanitized['container_os']=json.loads((env/'baseline-probe.json').read_text())['os_release']['stdout']
    (target/'environment.json').write_text(json.dumps(sanitized,indent=2)+'\n')
(public/'analysis').mkdir()
shutil.copyfile(Path(__file__),public/'analysis/prepare-evidence.py')
for path in (OUT/'analysis').glob('*.json'):shutil.copyfile(path,public/'analysis'/path.name)
shutil.copyfile(OUT/'build-check-summary.json',public/'analysis/build-check-summary.json')
(public/'results.json').write_text(json.dumps(summaries,indent=2)+'\n')
binding=json.loads((OUT/'latest-source-refresh.json').read_text())['packages']
(public/'source-binding.json').write_text(json.dumps([{k:v for k,v in row.items() if k!='human_DCO_present'} for row in binding],indent=2)+'\n')
index=['# rtkit and PipeWire installed-test evidence', '', 'Each profile links the actual execution scripts, raw logs and exact source/RPM identities. Test data and helper files are distinguished from independent test entries.', '', '| Package | Architecture | Installed tests | Build | Installation/smoke | Results | Scripts | Logs |', '|---|---|---|---|---|---|---|---|']
for row in summaries:
    folder=row['package']+'/'+row['architecture']+'-'+row['mode'].lower()
    index.append('| '+row['package']+' '+row['version']+' | '+row['architecture']+' | '+row['mode']+' | '+row['build_method']+' | PASS | [Results]('+folder+'/results.json) | [Script]('+row['evidence']['scripts']+') | [Log]('+row['evidence']['logs']+') |')
index+=['', 'The final per-entry result mapping identifies the supporting log. Raw diagnostic evidence is retained without treating skipped or prerequisite-limited cases as passes. RPM binaries are omitted; their NEVRAs and SHA256 values remain in the records.', '', 'Environment and host-integrity records are in `environment/`. `SHA256SUMS` covers the retained artifacts.']
(public/'README.md').write_text('\n'.join(index)+'\n')
files=[{'path':str(p.relative_to(public)),'bytes':p.stat().st_size,'sha256':digest(p)} for p in sorted(public.rglob('*')) if p.is_file()]
assert all(f['bytes']<90*1024*1024 for f in files),'Review oversized evidence before publishing'
(public/'SHA256SUMS').write_text(''.join(f['sha256']+'  '+f['path']+'\n' for f in files))
(OUT/'rtkit-pipewire-public-evidence-manifest.json').write_text(json.dumps({'directory':str(public),'files':files},indent=2)+'\n')
print(json.dumps({'profiles':len(profiles),'evidence_files':len(files),'bytes':sum(f['bytes'] for f in files),'failures':[{k:s[k] for k in ['package','architecture','mode','test_counts']} for s in summaries if any(k in s['test_counts'] for k in ['FAIL','TIMEOUT','ERROR'])]}),flush=True)
