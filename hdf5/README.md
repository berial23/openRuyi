# hdf5 2.2.0 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for hdf5 2.2.0, disabled by default. The macro controls `-DHDF5_TEST_API_INSTALL` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 2 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 2 passed |

<a id="findings"></a>

## Findings and limits

All installed test entries passed on both architectures.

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
| loadable-library-or-configuration | 1 | 1 |
| symlink | 2 | 2 |
| test-entry | 2 | 2 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/bin/h5_api_test — test-entry — owner hdf5
/usr/bin/testhdf5 — test-entry — owner hdf5
/usr/lib64/libhdf5_test.so — symlink — owner hdf5-devel
/usr/lib64/libhdf5_test.so.320 — symlink — owner hdf5
/usr/lib64/libhdf5_test.so.320.2.0 — loadable-library-or-configuration — owner hdf5
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/bin/h5_api_test — test-entry — owner hdf5
/usr/bin/testhdf5 — test-entry — owner hdf5
/usr/lib64/libhdf5_test.so — symlink — owner hdf5-devel
/usr/lib64/libhdf5_test.so.320 — symlink — owner hdf5
/usr/lib64/libhdf5_test.so.320.2.0 — loadable-library-or-configuration — owner hdf5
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so.320'"'"'); print("HDF5 library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201on.x86_64.rpm /bundle/rpms/hdf5-devel-2.2.0-5.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5 hdf5-devel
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so'"'"'); print("HDF5 library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so.320'"'"'); print("HDF5 library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/hdf5-devel-2.2.0-5.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5 hdf5-devel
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so'"'"'); print("HDF5 library load OK")'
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

[PR #2164](https://github.com/openRuyi-Project/openRuyi/pull/2164) · [Package source](https://github.com/berial23/openRuyi/tree/a6d19b4a6632f7181022f78cb7e37a166caeac0d/SPECS/hdf5) · [Source identity](../artifacts/hdf5/source.json)
