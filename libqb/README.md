# libqb 2.0.9 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for libqb 2.0.9, disabled by default. The macro controls `--enable-install-tests` / `--disable-install-tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 10 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 10 passed |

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
| helper | 4 | 4 |
| loadable-library-or-configuration | 1 | 1 |
| test-entry | 10 | 10 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib64/libqb/tests/array.test — test-entry — owner libqb
/usr/lib64/libqb/tests/blackbox-segfault.sh — helper — owner libqb
/usr/lib64/libqb/tests/crash_test_dummy — helper — owner libqb
/usr/lib64/libqb/tests/file_change_bytes — helper — owner libqb
/usr/lib64/libqb/tests/ipc.test — test-entry — owner libqb
/usr/lib64/libqb/tests/ipc_sock.test — helper — owner libqb
/usr/lib64/libqb/tests/list.test — test-entry — owner libqb
/usr/lib64/libqb/tests/log.test — test-entry — owner libqb
/usr/lib64/libqb/tests/loop.test — test-entry — owner libqb
/usr/lib64/libqb/tests/map.test — test-entry — owner libqb
/usr/lib64/libqb/tests/rb.test — test-entry — owner libqb
/usr/lib64/libqb/tests/sock_ipc_wrapper.test — test-entry — owner libqb
/usr/lib64/libqb/tests/test.conf — loadable-library-or-configuration — owner libqb
/usr/lib64/libqb/tests/tlist.test — test-entry — owner libqb
/usr/lib64/libqb/tests/util.test — test-entry — owner libqb
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib64/libqb/tests/array.test — test-entry — owner libqb
/usr/lib64/libqb/tests/blackbox-segfault.sh — helper — owner libqb
/usr/lib64/libqb/tests/crash_test_dummy — helper — owner libqb
/usr/lib64/libqb/tests/file_change_bytes — helper — owner libqb
/usr/lib64/libqb/tests/ipc.test — test-entry — owner libqb
/usr/lib64/libqb/tests/ipc_sock.test — helper — owner libqb
/usr/lib64/libqb/tests/list.test — test-entry — owner libqb
/usr/lib64/libqb/tests/log.test — test-entry — owner libqb
/usr/lib64/libqb/tests/loop.test — test-entry — owner libqb
/usr/lib64/libqb/tests/map.test — test-entry — owner libqb
/usr/lib64/libqb/tests/rb.test — test-entry — owner libqb
/usr/lib64/libqb/tests/sock_ipc_wrapper.test — test-entry — owner libqb
/usr/lib64/libqb/tests/test.conf — loadable-library-or-configuration — owner libqb
/usr/lib64/libqb/tests/tlist.test — test-entry — owner libqb
/usr/lib64/libqb/tests/util.test — test-entry — owner libqb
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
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
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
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
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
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
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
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
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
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
  "currenthead": "7cb31aec47d8715fd15f1c5e1b2749202d92a7e4",
  "currenttree": "b3febbd273deaa4ca8cbcc78c14929615be39b37",
  "testedhead": "6d4915a2b94b8e5f3b7b7fab3c6680ab6d9d8a8a",
  "testedtree": "b3febbd273deaa4ca8cbcc78c14929615be39b37",
  "spec_sha256": "7732bc5337437c59e98fbdcb6df5bc74e2ec5bef1a2f17c96052804154c8e25b",
  "input_equivalent": true
}
```

