# gimp 3.2.0 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for gimp 3.2.0, disabled by default. The macro controls `-Dfile-plug-ins-test` and the installed-test file lists. Existing package layout and build-time checks are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent; 2 pre-existing entries passed |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 2 passed; 3 failed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent; 2 pre-existing entries passed |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 2 passed; 3 failed |

<a id="findings"></a>

## Findings and limits

Sphere rendering passed all three parameter scenarios in both tests states on both architectures; all 12 PNGs passed size, color, text, shading, shadow and rotation checks. The import corpus reports regressions and a crash; export checks fail because the installed helper uses the unavailable `num-drawables` property. The OFF clipboard and Sphere entries are pre-existing unconditional tools/demos, separate from the macro-controlled payload.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| data-or-configuration | 33 | 33 |
| helper | 4 | 4 |
| symlink | 2 | 2 |
| test-entry | 5 | 5 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/bin/gimp-test-clipboard — symlink — owner gimp
/usr/bin/gimp-test-clipboard-3 — symlink — owner gimp
/usr/bin/gimp-test-clipboard-3.2 — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpconfig.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimplogger.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/avif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/batch-config.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-export-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/config.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dcx-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dds-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/eps-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fits-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fli-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/gif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/heic-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/hej2-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/icns-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/ico-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/j2k-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jp2-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jpeg-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jxl-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pcx-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/png-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pnm-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psb-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psd-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/qoi-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/sgi-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tga-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wbmp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/webp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wmf-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/xcf-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm — test-entry — owner gimp
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/bin/gimp-test-clipboard — symlink — owner gimp
/usr/bin/gimp-test-clipboard-3 — symlink — owner gimp
/usr/bin/gimp-test-clipboard-3.2 — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-export-tests.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/batch-import-tests.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpconfig.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimpexporttests.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimplogger.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/gimptestframework.py — helper — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/test-file-plug-ins.py — test-entry — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/avif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/batch-config.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-export-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/bmp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/config.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dcx-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/dds-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/eps-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fits-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/fli-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/gif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/heic-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/hej2-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/icns-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/ico-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/j2k-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jp2-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jpeg-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/jxl-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pcx-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/png-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/pnm-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psb-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psd-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/psp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/qoi-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/sgi-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tga-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/tif-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wbmp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/webp-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/wmf-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-file-plug-ins/tests/xcf-tests.ini — data-or-configuration — owner gimp
/usr/lib64/gimp/3.0/plug-ins/test-sphere-v3/test-sphere-v3.scm — test-entry — owner gimp
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201off.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
gimp --version
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201on.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
gimp --version
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201off.riscv64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
gimp --version
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gimp-3.2.0-2.2.nor.it20261201on.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm xorg-server-xvfb fonts-dejavu
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gimp python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
gimp --version
```

Exit: 0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "71216028738d1b11e2fdb9b01bd37569955209fe",
  "currenttree": "1361cd0b9fea184ec9591356a1ca2498fd473e2c",
  "testedhead": "4ec427efa83634cb62a0ef2333d3243857778920",
  "testedtree": "1361cd0b9fea184ec9591356a1ca2498fd473e2c",
  "spec_sha256": "124494ff41e00e7826bfe684ee71d7ce871712b2e390351b060591e0dc82143d",
  "input_equivalent": true
}
```

