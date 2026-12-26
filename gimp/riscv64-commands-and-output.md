# gimp 3.2.0 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/gimp)

Check clipboard transfer, file plug-ins and rendered Sphere images.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/gimp/_log?nostream=1) | PASS | absent | PASS | 2 entries (2 passed) · 4 cases (4 passed) |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/gimp/_log?nostream=1) | PASS | present | PASS | 5 entries (1 passed, 2 failed, 2 limited) · 1,578 cases (1,458 passed, 120 failed) |

The batch import reported 120 regressions despite exit 0. Export failed on num-drawables.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 5, fail 0.

These entries also ship with tests disabled.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/gimp/appendix.md)

### Installed tests · OFF

2 of 2 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>gimp-test-clipboard-3.2</code>](#off-1) | PASS | 1 | 1 passed | Transfer image data via the clipboard |
| [<code>test-sphere-v3.scm</code>](#off-2) | PASS | 3 | 3 passed | Render a sphere using Script-Fu |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DISPLAY": ":99"
}
```

</details>

<a id="off-1"></a>

### 1. gimp-test-clipboard-3.2

**PASS** · exit 0 · 1 clipboard results · 1 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```


| Case | Result |
|---|---|
| <code>primary UTF8_STRING 23 bytes matched</code> | PASS |

<a id="off-2"></a>

### 2. test-sphere-v3.scm

**PASS** · exit 0 · 3 scenario results · 3 passed · E1 · <code>supplements/supplement10/sphere-three-scenes.log</code>

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```


| Case | Result |
|---|---|
| <code>sphere-default</code> | PASS |
| <code>sphere-horizontal</code> | PASS |
| <code>sphere-vertical</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201off.riscv64.rpm xorg-server-xvfb
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
gimp --version
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 5, fail 0.

The table uses the 10 GiB run. The first import was killed at 4 GiB. [Initial attempt](evidence/riscv64-on-initial.tar.gz)

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)

### Installed tests · ON

3 of 5 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>gimp-test-clipboard-3.2</code>](#on-1) | PASS | 1 | 1 passed | Transfer image data via the clipboard |
| [<code>batch-export-tests.py</code>](#on-2) | FAIL | — | — | Export test images through file plug-ins |
| [<code>batch-import-tests.py</code>](#on-3) | FAIL | 1577 | 1,457 passed, 120 failed | Compare image imports with expected results |
| [<code>test-file-plug-ins.py</code>](#on-4) | BLOCKED | — | — | Test plug-in import and export |
| [<code>test-sphere-v3.scm</code>](#on-5) | BLOCKED | — | — | Render a sphere using Script-Fu |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DISPLAY": ":99"
}
```

E2

```json
{
  "DISPLAY": ":99",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-full-tests.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

</details>

<a id="on-1"></a>

### 1. gimp-test-clipboard-3.2

**PASS** · exit 0 · 1 clipboard results · 1 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
python3 -c 'import subprocess,sys,pathlib,time
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tester/clipboard-check'"'"');root.mkdir(exist_ok=True)
for selection in ['"'"'primary'"'"','"'"'secondary'"'"','"'"'clipboard'"'"']:
 for target,data in [('"'"'UTF8_STRING'"'"','"'"'clipboard UTF-8 验收\n'"'"'.encode()),('"'"'application/octet-stream'"'"',bytes(range(256)))]:
  src=root/'"'"'input'"'"';dst=root/'"'"'output'"'"';src.write_bytes(data)
  if dst.exists():dst.unlink()
  owner=subprocess.Popen([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-c'"'"',str(src)],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  try:
   ready=False
   for attempt in range(50):
    listing=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-l'"'"'],stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if target in listing.stdout:ready=True;break
    time.sleep(.1)
   assert ready,listing.stdout
   r=subprocess.run([p,'"'"'-s'"'"',selection,'"'"'-t'"'"',target,'"'"'-p'"'"',str(dst)]);assert r.returncode==0 and dst.exists() and dst.read_bytes()==data
   print('"'"'PASS'"'"',selection,target,len(data),'"'"'bytes matched'"'"',flush=True)
  finally:
   owner.terminate();out=owner.communicate(timeout=5)[0];sys.stdout.buffer.write(out);sys.stdout.flush()
' /usr/bin/gimp-test-clipboard-3.2
```


| Case | Result |
|---|---|
| <code>primary UTF8_STRING 23 bytes matched</code> | PASS |

<a id="on-2"></a>

### 2. batch-export-tests.py

**FAIL** · exit 64 · E2 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py'"'"',"exec"))' --quit
```

The export procedure rejected the num-drawables property.

<a id="on-3"></a>

### 3. batch-import-tests.py

**FAIL** · exit 0 · 1577 JUnit results · 1,457 passed, 120 failed · E2 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import sys;sys.path.insert(0,'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins'"'"');exec(compile(open('"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"').read(),'"'"'/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py'"'"',"exec"))' --quit
```

The framework reports import regressions even though the process returned zero.


Case results · [1–950 (94 failed)](cases/riscv64-on-3-1.md) · [951–1577 (26 failed)](cases/riscv64-on-3-2.md)

<a id="on-4"></a>

### 4. test-file-plug-ins.py

**BLOCKED** · not run

Installed path · <code>/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py</code>

GUI plug-in entry requires selecting import/export actions from the GIMP development menu. The two batch entry points are accounted separately.

<a id="on-5"></a>

### 5. test-sphere-v3.scm

**BLOCKED** · not run

Installed path · <code>/usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm</code>

Script-Fu visual sphere demonstration requires choosing the sphere radius, light and background parameters and inspecting the rendered image.

### Procedure checks

These extra calls exercise the two manual entries without the menus. They are separate from the primary totals.

[Sphere archive](evidence/extra-gimp-sphere.tar.gz) · [File procedures archive](evidence/extra-gimp-file-plugins.tar.gz)

**Sphere · 3 cases passed.** All outputs matched the expected size, shading, text and shadow. Each scene was also inspected visually.

```sh
/usr/sbin/gimp-3.2 --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'import os;from pathlib import Path
code=Path('"'"'/bundle/gimp-api-case.py'"'"').read_text()
for case in ['"'"'sphere-default'"'"','"'"'sphere-horizontal'"'"','"'"'sphere-vertical'"'"']:
 os.environ['"'"'GIMP_CASE'"'"']=case;os.environ['"'"'GIMP_CASE_RESULT'"'"']='"'"'/tmp/tester/gimp-acceptance-images/'"'"'+case+'"'"'.json'"'"';exec(compile(code,'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details><summary>Environment</summary>

```json
{
  "DISPLAY": ":99"
}
```

</details>

- <code>sphere-default</code> · PASS · process exit 0
- <code>sphere-horizontal</code> · PASS · process exit 0
- <code>sphere-vertical</code> · PASS · process exit 0

**File procedures.** Results use the procedure output and regression totals.

```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details><summary>Environment</summary>

```json
{
  "DISPLAY": ":99",
  "GIMP_CASE": "plugin-export",
  "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-export.json",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-export-framework.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

</details>

- <code>plugin-export</code> · FAIL · process exit 0
```sh
/usr/sbin/gimp-console-3.2 --no-interface --no-data --no-splash --new-instance --batch-interpreter=python-fu-eval --batch 'exec(compile(open('"'"'/bundle/gimp-api-case.py'"'"').read(),'"'"'/bundle/gimp-api-case.py'"'"','"'"'exec'"'"'))' --quit
```

<details><summary>Environment</summary>

```json
{
  "DISPLAY": ":99",
  "GIMP_CASE": "plugin-import",
  "GIMP_CASE_RESULT": "/tmp/tester/gimp-acceptance-images/plugin-import.json",
  "GIMP_TESTS_CONFIG_FILE": "/tmp/tester/gimp-acceptance-config/batch-config.ini",
  "GIMP_TESTS_DATA_FOLDER": "/tmp/tester/gimp-full-data/",
  "GIMP_TESTS_LOG_FILE": "/tmp/tester/gimp-acceptance-images/plugin-import-framework.log",
  "PYTHONPATH": "/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins"
}
```

</details>

- <code>plugin-import</code> · FAIL · process exit 0
  Total number of tests executed: 1577 · Total number of regressions: 120 · Total number of crashes: 1 · Total number of todo tests: 7


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201on.riscv64.rpm xorg-server-xvfb fonts-dejavu python-pygobject
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V gimp
```

**smoke-0** · exit 0

```sh
gimp --version
```

</details>
