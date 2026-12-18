# signon 8.61 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for signon 8.61, disabled by default. The macro controls qmake `CONFIG+=install_tests` / `CONFIG-=install_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 8 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 8 passed |

<a id="findings"></a>

## Findings and limits

No failure or prerequisite-limited outcome is recorded in the selected completed profiles.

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
| loadable-library-or-configuration | 3 | 3 |
| test-entry | 8 | 8 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib64/signon/libsignon-mock-ac.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/libsignon-qt-tests — test-entry — owner signon
/usr/lib64/signon/libssotest2plugin.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/libssotestplugin.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/signon-passwordplugin-tests — test-entry — owner signon
/usr/lib64/signon/tst_access_control — test-entry — owner signon
/usr/lib64/signon/tst_access_control_manager — test-entry — owner signon
/usr/lib64/signon/tst_access_control_manager_helper — test-entry — owner signon
/usr/lib64/signon/tst_database — test-entry — owner signon
/usr/lib64/signon/tst_pluginproxy — test-entry — owner signon
/usr/lib64/signon/tst_timeouts — test-entry — owner signon
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib64/signon/libsignon-mock-ac.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/libsignon-qt-tests — test-entry — owner signon
/usr/lib64/signon/libssotest2plugin.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/libssotestplugin.so — loadable-library-or-configuration — owner signon
/usr/lib64/signon/signon-passwordplugin-tests — test-entry — owner signon
/usr/lib64/signon/tst_access_control — test-entry — owner signon
/usr/lib64/signon/tst_access_control_manager — test-entry — owner signon
/usr/lib64/signon/tst_access_control_manager_helper — test-entry — owner signon
/usr/lib64/signon/tst_database — test-entry — owner signon
/usr/lib64/signon/tst_pluginproxy — test-entry — owner signon
/usr/lib64/signon/tst_timeouts — test-entry — owner signon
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201off.x86_64.rpm dbus-tools
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon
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
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/signon-devel-8.61-3.1.nor.it20261201on.x86_64.rpm dbus-tools gcc-c++ make qt6-qtbase-devel pkgconfig
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon signon-devel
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
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201off.riscv64.rpm dbus-tools
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon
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
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/signon-devel-8.61-3.1.nor.it20261201on.riscv64.rpm dbus-tools gcc-c++ make qt6-qtbase-devel pkgconf-pkg-config
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon signon-devel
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
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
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
  "currenthead": "bcf150bd7d6a28dcdae73e97938d361ee46abec4",
  "currenttree": "08cb8523b44cd8d13a7d01a8e0df88e3a1927c17",
  "testedhead": "909fae2b925ab3684695ddef79ff84a1ac471ff5",
  "testedtree": "08cb8523b44cd8d13a7d01a8e0df88e3a1927c17",
  "spec_sha256": "febad05a9bb9cd257ce578863956fc116a8c12d71e7d459fde64edb2f4a49699",
  "input_equivalent": true
}
```

