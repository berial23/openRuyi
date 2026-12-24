# Mesa 26.3.2 — validation evidence

[Validation report](README.md) · [Script excerpts](#scripts) · [Source identity](#tested-source-identity)

This public report contains command output excerpts and SHA256 checksums. Full logs, host details and complete scripts are retained locally.

<a id="scripts"></a>

## Script excerpts

The same harness checked all four profiles. These excerpts show how it verified and installed the selected RPMs, checked the optional files and ran the Intel programs.

### base-harness.py

SHA256 `c682593c282c9251d5dbee012760dee41b6987cada2819490b4457d4c1b3dd9e`

```python
    for rpm in C['rpms']:
        path=Path('/bundle/rpms')/rpm['file']
        require(hashlib.sha256(path.read_bytes()).hexdigest()==rpm['sha256'],'RPM SHA256 mismatch')
    dnf=['dnf','-y','--setopt=install_weak_deps=False','--setopt=localpkg_gpgcheck=False','--setopt=optional_metadata_types=filelists']
    run('install',dnf+['--refresh','install']+['/bundle/rpms/'+r['file'] for r in C['rpms']]+C.get('additional_test_packages',[]),timeout=900)
```

```python
    _,versions=run('installed-nevra',['rpm','-q','--qf','%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}\n']+[r['name'] for r in C['rpms']])
    require(set(versions.splitlines())=={r['name']+'-'+r['version']+'-'+r['release']+'.'+r['arch'] for r in C['rpms']},'Installed version differs from selected artifact')
    run('dependency-check',['dnf','check'])
    run('installed-rpms',['rpm','-qa','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n'])
    run('verify-all',['rpm','-V']+[r['name'] for r in C['rpms']])
    run('epochs',['rpm','-q','--qf','%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}\n']+[r['name'] for r in C['rpms']])
    R['installation']='PASS'
    if C['mode']=='ON':
        require(bool(C['test_payload']),'ON contains no test payload')
        require(all(os.path.lexists(p) for p in C['test_payload']),'Installed test payload incomplete')
        for i in range(0,len(C['test_payload']),100):
            paths=C['test_payload'][i:i+100]
            _,owners=run('owners-%03d'%(i//100),['rpm','-qf','--qf','%{NAME}\n']+paths)
            require(owners.splitlines()==[C['test_owners'][p] for p in paths],'Unexpected test file ownership')
        _,output=run('rpm-verify',['rpm','-V']+[r['name'] for r in C['rpms']],check=False)
        damaged=[line for line in output.splitlines() if line.split() and line.split()[-1] in C['test_payload']]
        require(not damaged,'Installed test payload verification failed: '+str(damaged))
        R['payload_check']='PASS'
    else:
        require(not any(os.path.lexists(p) for p in C['test_payload']),'OFF unexpectedly installs ON-only test files')
        require(not any(glob.glob(pattern) for pattern in C.get('negative_test_globs',[])),'OFF unexpectedly installs a test path covered by the SPEC')
        for directory,allowed in C.get('directory_allowlist',{}).items():
            require(Path(directory).is_dir() and sorted(p.name for p in Path(directory).iterdir())==sorted(allowed),'Unexpected native test payload in '+directory)
        R['payload_check']='PASS_ABSENT'
```

```python
      'mesa':[['python3','-c','import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")']],
```

### harness.py

SHA256 `061a7b9d27634a2cc93d0630b8d78b6eddf0c70fc3967a498bd6a638d2d046c8`

```python
    if PKG != 'mesa':
        return
    R['production_smoke'] = 'CHECKING_MESA_LICENSE'
    _, text = run('mesa-vulkan-license-header', ['rpm', '-q', '--qf', '%{LICENSE}\n', 'mesa-vulkan-drivers'])
    expected = 'MIT AND BSD-3-Clause' if C['mode'] == 'ON' else 'MIT'
    require(text.strip() == expected, 'Conditional Vulkan-driver license header mismatch')
    _, files = run('mesa-vulkan-license-files', ['rpm', '-qL', 'mesa-vulkan-drivers'])
    require(any(path.endswith('/gtest-all.cc') for path in files.splitlines()) == (C['mode'] == 'ON'), 'Conditional gtest license-file presence mismatch')
    R['production_smoke'] = 'PASS'
```

```python
def full_execute():
    inventory()
    if PKG=='mesa':
        for i,d in enumerate(ENTRIES):
            require(os.access(d['path'],os.X_OK),'Not executable: '+d['path'])
            ph,listing=run('list-%02d'%i,[d['path'],'--gtest_list_tests'],timeout=30,check=False)
            d['list_exit']=ph['exit_code'];d['list_log']=ph['log']
            if d['status']!='BLOCKED_HARDWARE': continue
            ph,out=run('entry-%05d'%i,d['command'],timeout=120,check=False)
            d.update(exit_code=ph['exit_code'],log=ph['log'],seconds=ph['seconds'],timeout=ph['timeout'])
            if ph['timeout']:d.update(status='TIMEOUT')
            elif ph['exit_code'] not in (0,1,77) or not any(x in out for x in ('Failed to find a DRM device','max_devices','[  SKIPPED ]','[ SKIPPED ]')):
                d.update(status='ERROR',diagnostic_tail=out[-700:])
            print('ENTRY',i,Path(d['path']).name,d['status'],flush=True)
            save()
```


<a id="x86_64-off"></a>

## x86_64 · tests OFF

[Build and installation commands](README.md#x86_64-off) · [Script excerpts](#scripts) · [Runtime output](x86_64-commands-and-output.md#x86_64-off)

The build, installation, dependency check, RPM verification and smoke command all exited 0.

```text
Ok:                20
Fail:              0
Warning: skipped OpenPGP checks for 11 packages from repository: @commandline
Complete!
GBM/Mesa EGL/lavapipe load OK
mesa-vulkan-drivers license = MIT
payload_check = PASS_ABSENT
```

<details>
<summary>Installed versions and SHA256 checksums for RPMs and test output</summary>

```text
libgbm 0:26.3.2-1.nor.it20261223off.x86_64
libgbm-devel 0:26.3.2-1.nor.it20261223off.x86_64
mesa-dril 0:26.3.2-1.nor.it20261223off.x86_64
mesa-dril-devel 0:26.3.2-1.nor.it20261223off.noarch
mesa-drirc 0:26.3.2-1.nor.it20261223off.noarch
mesa-gallium 0:26.3.2-1.nor.it20261223off.x86_64
mesa-gl 0:26.3.2-1.nor.it20261223off.x86_64
mesa-gl-ext-headers 0:26.3.2-1.nor.it20261223off.noarch
mesa-va 0:26.3.2-1.nor.it20261223off.x86_64
mesa-vulkan-drivers 0:26.3.2-1.nor.it20261223off.x86_64
mesa-vulkan-layers 0:26.3.2-1.nor.it20261223off.x86_64

8f4752c3657260bab800b32207e1b93ed90ab0354a52c8aa5663fb2b048bd0d3  mesa-dril-devel-26.3.2-1.nor.it20261223off.noarch.rpm
d0d6a7455ee05e0ba3f3ff28c62704279d9602242f528dc382dccf136a96ea82  mesa-drirc-26.3.2-1.nor.it20261223off.noarch.rpm
519e9e467c6a51ca6ca8fc757628953b57551081b0b7f26680d53935a2304bcc  mesa-gl-ext-headers-26.3.2-1.nor.it20261223off.noarch.rpm
fdc318a912736904ddd2b7dc95230bbaaf61e74fb3871644e3a5cd16d2d68e36  libgbm-26.3.2-1.nor.it20261223off.x86_64.rpm
f1c085e358651d1dc3f05032c0cdf09fd9af5ba691056f2b92448ed3e590b0bd  libgbm-devel-26.3.2-1.nor.it20261223off.x86_64.rpm
a6a8926b8e8022bc3222ec551d72fb0085b5535cf8c2f9f56941fc99d1e4eaea  mesa-debuginfo-26.3.2-1.nor.it20261223off.x86_64.rpm
0e33c051a0ddc779dc06a1b8f76e03e0bfff05b1a75fee1347972dde7aab4151  mesa-dril-26.3.2-1.nor.it20261223off.x86_64.rpm
82fe636a723bcf9bc825e2ee9f2840e9b4e8b43f1f75d9ba8ec2561fad7da8df  mesa-gallium-26.3.2-1.nor.it20261223off.x86_64.rpm
4b3a660352fb5eaa91090ca802d361ad4b4c5ada5c1c3dd54d1792cca8883f5d  mesa-gl-26.3.2-1.nor.it20261223off.x86_64.rpm
146dd2f7b5cf573aa8c931af9fdb4230a2be688815fded44b699f27921a98723  mesa-va-26.3.2-1.nor.it20261223off.x86_64.rpm
cc615a02f7daa62650520e2a36a50637fcb2ef16eeb21ca81d99c2eaf909aa36  mesa-vulkan-drivers-26.3.2-1.nor.it20261223off.x86_64.rpm
80a9a0f1b504f04bb38033b40fbdda5717437419422f6834181a0017671627f0  mesa-vulkan-layers-26.3.2-1.nor.it20261223off.x86_64.rpm
5ea85cb169a471effadc33bcc5c89e46998de130d9d70a52ce1c996edede19f8  mesa-26.3.2-1.nor.it20261223off.src.rpm

756c50877633b29785ed5c01df59471e50d6bfed17b89be4f14e6670b6de38de  rpmbuild.log.gz
5f1bef278bcb95c2849512eb5519de2a255400f1d1b2931aa1638a2c41a7161d  rpmbuild.stderr.log
141a7270ce9ca6b27b6329fb887d51e80887fdda3d19e66d536694be9d4d95ea  install.log
0e2ce16cffad2d190c6f830250532673f6d7531d3775c62d24a87cedcd1330c7  result.json
b077635366ff8c85e7254ea9748c1ce487d11bd9bc44ced2b45bfb465970cbeb  smoke-0.log
```

</details>

<a id="x86_64-on"></a>

## x86_64 · tests ON

[Build and installation commands](README.md#x86_64-on) · [Script excerpts](#scripts) · [Runtime output](x86_64-commands-and-output.md#x86_64-on)

The build, installation, dependency check, RPM verification and smoke command all exited 0.

```text
 81/109 nouveau - mesa:nvk_rs                                 SKIP             0.01s
 84/109 llvmpipe - mesa:lp_test_arit                          OK               0.57s
Ok:                108
Fail:              0
Skipped:           1
Warning: skipped OpenPGP checks for 11 packages from repository: @commandline
Complete!
GBM/Mesa EGL/lavapipe load OK
mesa-vulkan-drivers license = MIT AND BSD-3-Clause
payload_check = PASS
```

<details>
<summary>Installed versions and SHA256 checksums for RPMs and test output</summary>

```text
libgbm 0:26.3.2-1.nor.it20261223on.x86_64
libgbm-devel 0:26.3.2-1.nor.it20261223on.x86_64
mesa-dril 0:26.3.2-1.nor.it20261223on.x86_64
mesa-dril-devel 0:26.3.2-1.nor.it20261223on.noarch
mesa-drirc 0:26.3.2-1.nor.it20261223on.noarch
mesa-gallium 0:26.3.2-1.nor.it20261223on.x86_64
mesa-gl 0:26.3.2-1.nor.it20261223on.x86_64
mesa-gl-ext-headers 0:26.3.2-1.nor.it20261223on.noarch
mesa-va 0:26.3.2-1.nor.it20261223on.x86_64
mesa-vulkan-drivers 0:26.3.2-1.nor.it20261223on.x86_64
mesa-vulkan-layers 0:26.3.2-1.nor.it20261223on.x86_64

5cd87ecc47eef3a766c41136f34d55e15fbd0fb430849fa2cd3d1abe745915ef  mesa-dril-devel-26.3.2-1.nor.it20261223on.noarch.rpm
3fdd62a0b5c0d46f886e7300f6533a44d7868b94c8a166ea58dfb37f2bcbc99e  mesa-drirc-26.3.2-1.nor.it20261223on.noarch.rpm
8400e195039172d54632b660fbfc5c96cf2a19a3f1d3f9caba3d4eb7debe5685  mesa-gl-ext-headers-26.3.2-1.nor.it20261223on.noarch.rpm
7974923cb279751215fbfc1eeb7ea1f8645e6123a0af0f81da07a71062e3d10f  libgbm-26.3.2-1.nor.it20261223on.x86_64.rpm
2723a0d0f44c59eb399cfbc08b2f860a9d50a7847d79850b4ac8aa61b22144bf  libgbm-devel-26.3.2-1.nor.it20261223on.x86_64.rpm
4f85e14649b1848edf11b4d9e19a1115ee8ba5a6bc666807a4cdddb789b8b4a7  mesa-debuginfo-26.3.2-1.nor.it20261223on.x86_64.rpm
e0db1fbb579f06c4ceaef751030064a1b02a1836ae85692b49b58c183beb8cba  mesa-dril-26.3.2-1.nor.it20261223on.x86_64.rpm
e2cbaa4fcd7075853a6aaaaa216d58d18839de0d016ac4ef6591293a941fa4cf  mesa-gallium-26.3.2-1.nor.it20261223on.x86_64.rpm
02829ad903603b3acc2863e9bd9dec733b2eacf0c8fc6f9522949760f2783ad7  mesa-gl-26.3.2-1.nor.it20261223on.x86_64.rpm
2c9ac1dc3a118f45073ffc2bb5a65edc078c2ddef3627989d40ea083ff885b13  mesa-va-26.3.2-1.nor.it20261223on.x86_64.rpm
b69ce6f8a13989fb4bb9c1ae523ed937631f52a42a074ff885123a875613cfe9  mesa-vulkan-drivers-26.3.2-1.nor.it20261223on.x86_64.rpm
c320b58dce2e6ad5f9c8a344733bc204f695843230ee4fd4e05aa524ab386501  mesa-vulkan-layers-26.3.2-1.nor.it20261223on.x86_64.rpm
066b0b1ffeb92425352159db222e59863665b85ae37b1cdeacfb8ddf9baf6715  mesa-26.3.2-1.nor.it20261223on.src.rpm

b585bd9fd5b4c56551791eeab37d80b2e163daffd837108e1c55cc7cdef647ad  rpmbuild.log.gz
f0b30994bed1557919a0387e9e0d5123bb77b809cba28e56f852717d8bed2353  rpmbuild.stderr.log
267641fef9b16cfb26a7f65e7af84921215f8c6d24592feac9c1d29d8a6b09b3  install.log
6f3b87cb865d6e68d0ea5432db1e65107435a529b98155a9d76f917307ae61d5  result.json
b077635366ff8c85e7254ea9748c1ce487d11bd9bc44ced2b45bfb465970cbeb  smoke-0.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-00.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-01.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-02.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-03.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-04.log
359e5cc2d6b61b3df68416256af41afa894533465f8fdb1933521011a0ae1c6a  list-05.log
7f026feffd565de64f362692c4df2dc4a7d9f9438e61554e1c2028c6ae037d4f  list-06.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-07.log
24b6d393a36c461af31a9e0449102a918436824b096776dfd0a6a08a4a71dd37  list-08.log
ec7b2f64c8ee92b72fd700a53d82388cad2ad9c1e233b39b81305283d54fa9f7  entry-00000.log
e509af713529616a86e206b4b49a604d87fb98865ef846c6b359f04a1bbd3862  entry-00001.log
86303e2aa8d9f5c0a12ea244beb4c5f15aeea607c215e26c848cd85992e09913  entry-00002.log
97dd3b1e5ecbab4b8991c47dfb46564bac1ee2495cc990a714f5fc93f9561323  entry-00003.log
cd34c9c7aae53cc45c639ed52a6253ed5c9f593f57f63fe1b69c8f73fd09c119  entry-00004.log
4d91c8107cb85529e3226b41c75bcfc5756dcf92ea6d5f419cbc8c77f8ddd921  entry-00005.log
3db5bd17affa054cc8ab7e663c69ccf44c523e02c2ba0bcea993a1e62ada7a92  entry-00006.log
bbbfe20560f7e809a8f7db93a9757c75fee2be8b07860c5d1d09b47546c639b6  entry-00007.log
87e19a52fff921147a2721307529b147fd2ea41cd37ed2c047514efa78af40ef  entry-00008.log
```

</details>

<a id="riscv64-off"></a>

## riscv64 · tests OFF

[Build and installation commands](README.md#riscv64-off) · [Script excerpts](#scripts) · [Runtime output](riscv64-commands-and-output.md#riscv64-off)

The build, installation, dependency check, RPM verification and smoke command all exited 0.

```text
Ok:                20
Fail:              0
Warning: skipped OpenPGP checks for 11 packages from repository: @commandline
Complete!
GBM/Mesa EGL/lavapipe load OK
mesa-vulkan-drivers license = MIT
payload_check = PASS_ABSENT
```

<details>
<summary>Installed versions and SHA256 checksums for RPMs and test output</summary>

```text
libgbm 0:26.3.2-1.nor.it20261223off.riscv64
libgbm-devel 0:26.3.2-1.nor.it20261223off.riscv64
mesa-dril 0:26.3.2-1.nor.it20261223off.riscv64
mesa-dril-devel 0:26.3.2-1.nor.it20261223off.noarch
mesa-drirc 0:26.3.2-1.nor.it20261223off.noarch
mesa-gallium 0:26.3.2-1.nor.it20261223off.riscv64
mesa-gl 0:26.3.2-1.nor.it20261223off.riscv64
mesa-gl-ext-headers 0:26.3.2-1.nor.it20261223off.noarch
mesa-va 0:26.3.2-1.nor.it20261223off.riscv64
mesa-vulkan-drivers 0:26.3.2-1.nor.it20261223off.riscv64
mesa-vulkan-layers 0:26.3.2-1.nor.it20261223off.riscv64

9ff14056d5e6c1ca172df371ab973fe726f13c315d69f86bd7888496bb67fd53  mesa-dril-devel-26.3.2-1.nor.it20261223off.noarch.rpm
387438f074d42d4105d579dc9fbf0357afa06e616bfae91a85695b394f1d3c40  mesa-drirc-26.3.2-1.nor.it20261223off.noarch.rpm
94ebceb589b8aa2839ddebffda0b89812638b21d45397765f913e5e1fb23a426  mesa-gl-ext-headers-26.3.2-1.nor.it20261223off.noarch.rpm
061be41c349f3b6cf22b58cf90af77e68b73bf57bca2a273a75b79445771a1ab  libgbm-26.3.2-1.nor.it20261223off.riscv64.rpm
d8072df776993ae14f389565e0b1c67ade5527d0d141a3806202cca3a4590a62  libgbm-devel-26.3.2-1.nor.it20261223off.riscv64.rpm
1074e104b610342981c3c6de3c68247902028c78b5878796fc7150fd3e26332a  mesa-debuginfo-26.3.2-1.nor.it20261223off.riscv64.rpm
f96a939f21403aaf78a1766b342f21080eb62e14b1552f5c62c97c15e0248572  mesa-dril-26.3.2-1.nor.it20261223off.riscv64.rpm
f03ba02d938afe821129a560f7751f27304b2e1332db8094721a34065fcef758  mesa-gallium-26.3.2-1.nor.it20261223off.riscv64.rpm
5a546a467c465faae46914aef9a313249a058662d7968cb2466f027ae41dfa69  mesa-gl-26.3.2-1.nor.it20261223off.riscv64.rpm
342cd52b4a52631cd7306e95a773f90d2085a3ee9d77835ac821d3eb8d1c7a7a  mesa-va-26.3.2-1.nor.it20261223off.riscv64.rpm
b9cf18fa99019f771ed55ffca0b77ba0f42491d5963f61bce41b40b3acdd220e  mesa-vulkan-drivers-26.3.2-1.nor.it20261223off.riscv64.rpm
e4bc2ec518630a2e246fb307fabb0ed1bb2c7897bea820c4c4453bde87a27b2f  mesa-vulkan-layers-26.3.2-1.nor.it20261223off.riscv64.rpm
821972ee51638da0a21ba7a1b1cb7895d393642ad872543000a104bb2b92f200  mesa-26.3.2-1.nor.it20261223off.src.rpm

9caebb2bdc16c83c3c6929034bef958afbcf908ca4431e566d956a13af38f35d  rpmbuild.log.gz
8f0e7b49744893910b43c257f539f154a60cd051eb88e94c42fc4d717f904000  rpmbuild.stderr.log
6f3dc10957c777f195d39753cd3c243a0a36aa640883e6b9c51a448335bc147c  install.log
44a9151b6c16b96efb711710442c8f00f8cd183d6e275a71c3678324739c1c0b  result.json
b077635366ff8c85e7254ea9748c1ce487d11bd9bc44ced2b45bfb465970cbeb  smoke-0.log
```

</details>

<a id="riscv64-on"></a>

## riscv64 · tests ON

[Build and installation commands](README.md#riscv64-on) · [Script excerpts](#scripts) · [Runtime output](riscv64-commands-and-output.md#riscv64-on)

The build, installation, dependency check, RPM verification and smoke command all exited 0.

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.02s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
Warning: skipped OpenPGP checks for 11 packages from repository: @commandline
Complete!
GBM/Mesa EGL/lavapipe load OK
mesa-vulkan-drivers license = MIT AND BSD-3-Clause
payload_check = PASS
```

<details>
<summary>Installed versions and SHA256 checksums for RPMs and test output</summary>

```text
libgbm 0:26.3.2-1.nor.it20261223on.riscv64
libgbm-devel 0:26.3.2-1.nor.it20261223on.riscv64
mesa-dril 0:26.3.2-1.nor.it20261223on.riscv64
mesa-dril-devel 0:26.3.2-1.nor.it20261223on.noarch
mesa-drirc 0:26.3.2-1.nor.it20261223on.noarch
mesa-gallium 0:26.3.2-1.nor.it20261223on.riscv64
mesa-gl 0:26.3.2-1.nor.it20261223on.riscv64
mesa-gl-ext-headers 0:26.3.2-1.nor.it20261223on.noarch
mesa-va 0:26.3.2-1.nor.it20261223on.riscv64
mesa-vulkan-drivers 0:26.3.2-1.nor.it20261223on.riscv64
mesa-vulkan-layers 0:26.3.2-1.nor.it20261223on.riscv64

af8c9add3a5f37fe141c5a45043b2989651c198b6b3dc9c14a12f883c950ddf5  mesa-dril-devel-26.3.2-1.nor.it20261223on.noarch.rpm
c51116df9adde4f928d5f46e7a50c7950df72a000619787cecb5fa4468591cd9  mesa-drirc-26.3.2-1.nor.it20261223on.noarch.rpm
d7c88fe081161756d25467a68c2535741d0480a3811b469cf9c3338cfa721613  mesa-gl-ext-headers-26.3.2-1.nor.it20261223on.noarch.rpm
aad257b72bf2a765fc0e7dd6e3768388fd18b6e22ac340aca7e3846b2c67936b  libgbm-26.3.2-1.nor.it20261223on.riscv64.rpm
36d919ac49ec44f78ea68d86a201938ae2584a96c8b6e159455f895d0273a3fd  libgbm-devel-26.3.2-1.nor.it20261223on.riscv64.rpm
9de61d5078dd5866ee921cc738b9cf27cb8b47c2d5f80e1326a663c50570e269  mesa-debuginfo-26.3.2-1.nor.it20261223on.riscv64.rpm
6057b1732326aa9daaacfa5a4bb604b2eb8f1b1f6562100f29126721128d6a8d  mesa-dril-26.3.2-1.nor.it20261223on.riscv64.rpm
0832f5f0e2019ea6d7455fd6a514ad14c25c6cc15272fe32700dc902da86803c  mesa-gallium-26.3.2-1.nor.it20261223on.riscv64.rpm
6fd8c554df64b5a201941eb870e7de6cddbc20e49caa6eff7bb2a81ee745a18c  mesa-gl-26.3.2-1.nor.it20261223on.riscv64.rpm
63fb1ea16e3e4b15c66df6de308f72323b514a6f51bb528f2747a7ae53257796  mesa-va-26.3.2-1.nor.it20261223on.riscv64.rpm
82e3364af6676f349d52600f6f59649dc9e559d2817f936fa1773380413e2db9  mesa-vulkan-drivers-26.3.2-1.nor.it20261223on.riscv64.rpm
8de4adeac54e91f83e5d27eb182583b8746915ef52808c21277763c952df2a70  mesa-vulkan-layers-26.3.2-1.nor.it20261223on.riscv64.rpm
bc998b0ee2bfd022e1ee53c4d8170dcda73aca21802a28ebd40a5f373ecb78ae  mesa-26.3.2-1.nor.it20261223on.src.rpm

9c8e2b9ab2396e24d385686844b65acab29c522858822bcca8eb72e23d0b9486  rpmbuild.log.gz
bdbc71552551ade9ac82879edce32d3ea136d358b34e9b83c71a38a0c10dc825  rpmbuild.stderr.log
32b28487d8d746b1442ea4d832b05d42e4e18e214253ae7429b7be21852fa07e  install.log
76948e1f8b7d829e662efa023364be42d8db6b8ce8a81936d4e8e692edfb4e71  result.json
b077635366ff8c85e7254ea9748c1ce487d11bd9bc44ced2b45bfb465970cbeb  smoke-0.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-00.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-01.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-02.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-03.log
018fb6d99fe498a85be2ee65fce424c52fb633ede96570a8dfae60b3a2163d08  list-04.log
359e5cc2d6b61b3df68416256af41afa894533465f8fdb1933521011a0ae1c6a  list-05.log
7f026feffd565de64f362692c4df2dc4a7d9f9438e61554e1c2028c6ae037d4f  list-06.log
9c4e299106ab732d79dda12d58aa4af1a4d4aea90c5f7827b9fb4e737071348b  list-07.log
24b6d393a36c461af31a9e0449102a918436824b096776dfd0a6a08a4a71dd37  list-08.log
1eada2740b91471e8ce2b6662ebe30671971b2a83e088dccbc87bb88a3eaa4f4  entry-00000.log
33545e9bfcd9e21a9dbd0aabc9b8448c06c43838c3886e70644c76e90c2767d0  entry-00001.log
1eada2740b91471e8ce2b6662ebe30671971b2a83e088dccbc87bb88a3eaa4f4  entry-00002.log
6f9ef074488e56e7352df8b0ba6384e762758a443207fa69a13ef25ddefaf162  entry-00003.log
6f9ef074488e56e7352df8b0ba6384e762758a443207fa69a13ef25ddefaf162  entry-00004.log
4d91c8107cb85529e3226b41c75bcfc5756dcf92ea6d5f419cbc8c77f8ddd921  entry-00005.log
abbd0a254f9ed02574031afeb02352af6843f43334df38522968863645b700e1  entry-00006.log
1eada2740b91471e8ce2b6662ebe30671971b2a83e088dccbc87bb88a3eaa4f4  entry-00007.log
e2920d09b663f95b4b55f5ee07e7d7d25f0c856bbb2a7d027f1590e75419c1ae  entry-00008.log
```

</details>

## Tested source identity

[PR #2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) · [Tested source](https://github.com/berial23/openRuyi/commit/63210b0ef7c39d853bbcdf01bfd4099e16087294)

```text
commit = 63210b0ef7c39d853bbcdf01bfd4099e16087294
base = 38a2ef685742f5bf32b52d27350e76731da4e3c0
package_tree = 586226fd6ab22115b42d5d869cc89f92317cbd4c
source = https://archive.mesa3d.org/mesa-26.3.2.tar.xz
upstream_fix = 924b0c27be148c5a140476f8d2ba683cccd3bd00

694255be04850905b89189b42fdb4866367d6011cc2e3c7d2219c277c1e67841  1000-llvmpipe-fix-fallback-round-test.patch
f2823fdb518561c6f32126d6d8382b71098b7cf53a59eeafec70b3d2aa97c2cf  mesa-26.3.2-pvr-conformance.patch
6a849d4f3b48dce08573593cd2ba515eab9088603d55b324a71a27cc12a95902  mesa-26.3.2-zink-backport.patch
9139a969bdc90635c49603cf6f8c3e07fd4059bbb3a87263ef886361f3028d44  mesa-26.3.2-zink-kmsro-for-img-blob.patch
08196429435921cc227ddd1c3b94141f8eec94ad1ddaaa9ea218ff8702dc43ba  mesa-26.3.2-zink-remove-nulldescriptor-requirement.patch
a517285df253e605b5f5cb3ed600c2b2d44540e32ce46aa118d244bec89b103d  mesa-26.3.2.tar.xz
8c7d693785b0c426c2cc22add202af443e07eaa5613dd3e1279845627dbf78cc  mesa.spec
```
