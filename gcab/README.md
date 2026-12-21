# gcab 1.6 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for gcab 1.6, disabled by default. The macro controls `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 passed |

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
| data-or-configuration | 11 | 11 |
| descriptor | 1 | 1 |
| descriptor-program | 1 | 1 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/libgcab-1.0/CVE-2014-9556.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2014-9732.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2015-4470.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2015-4471.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/gcab-self-test — descriptor-program — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/privkey.pem — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/src/test.sh — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/src/test.txt — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-mszip.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-ncbytes-overflow.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-none.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-signed.cab — data-or-configuration — owner gcab
/usr/share/installed-tests/libgcab-1.0/gcab-self-test.test — descriptor — owner gcab
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/libgcab-1.0/CVE-2014-9556.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2014-9732.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2015-4470.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/CVE-2015-4471.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/gcab-self-test — descriptor-program — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/privkey.pem — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/src/test.sh — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/src/test.txt — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-mszip.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-ncbytes-overflow.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-none.cab — data-or-configuration — owner gcab
/usr/libexec/installed-tests/libgcab-1.0/test-signed.cab — data-or-configuration — owner gcab
/usr/share/installed-tests/libgcab-1.0/gcab-self-test.test — descriptor — owner gcab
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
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
gcab --version
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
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
gcab --version
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201off.riscv64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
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
gcab --version
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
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
gcab --version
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

[PR #2161](https://github.com/openRuyi-Project/openRuyi/pull/2161) · [Package source](https://github.com/berial23/openRuyi/tree/04433c11ac6938bc5d26ace2c7fb9064ebf261b7/SPECS/gcab) · [Source identity](../artifacts/gcab/source.json)
