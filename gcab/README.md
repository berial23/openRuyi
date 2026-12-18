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

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "896983cc58a0a71df7b3bf86388671bc8998f8e8",
  "currenttree": "16b2486cebe1b8f26bb2c3d3b5aaf324cc7391c1",
  "testedhead": "6524a9271b25dd1fb78329d609532c698b2d846c",
  "testedtree": "16b2486cebe1b8f26bb2c3d3b5aaf324cc7391c1",
  "spec_sha256": "50ba0cad65f5bb28b9a0e73b5a8bc6c423a6af90798638553cbda11c4e71e89b",
  "input_equivalent": true
}
```

