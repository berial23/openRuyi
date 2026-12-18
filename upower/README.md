# upower 1.91.5 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for upower 1.91.5, disabled by default. The macro controls `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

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
| data-or-configuration | 8 | 8 |
| descriptor | 1 | 1 |
| descriptor-program | 1 | 1 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/upower/integration-test.py — descriptor-program — owner upower
/usr/libexec/installed-tests/upower/output_checker.py — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/logitech-g903.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/steelseries-headset.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/usb-headset.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-bluetooth-active.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-dongle-active.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-dongle-waiting.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-pen-digitiser.device — data-or-configuration — owner upower
/usr/share/installed-tests/upower/upower-integration.test — descriptor — owner upower
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/upower/integration-test.py — descriptor-program — owner upower
/usr/libexec/installed-tests/upower/output_checker.py — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/logitech-g903.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/steelseries-headset.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/usb-headset.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-bluetooth-active.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-dongle-active.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-dongle-waiting.device — data-or-configuration — owner upower
/usr/libexec/installed-tests/upower/tests/wacom-pen-digitiser.device — data-or-configuration — owner upower
/usr/share/installed-tests/upower/upower-integration.test — descriptor — owner upower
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower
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
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/umockdev-0.20.0-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch.rpm systemd-udev
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower umockdev python-dbusmock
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
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower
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
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/upower-1.91.5-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/umockdev-0.20.0-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python-dbusmock-0.38.1-1.nor.runtimehelper315.noarch.rpm /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm systemd-udev
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' upower umockdev python-dbusmock python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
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
python3 -c 'import ctypes; ctypes.CDLL("libupower-glib.so.3"); print("UPower library load OK")'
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
  "currenthead": "90e7c5eb8bd1d7454d37e954f6d06f131e97730b",
  "currenttree": "88298a4d053b20e908c957999cdb6b75012d5c76",
  "testedhead": "fe01f24e97be243f87ba4e06c9e9554644590068",
  "testedtree": "88298a4d053b20e908c957999cdb6b75012d5c76",
  "spec_sha256": "462f7da56c7f4ccc59ddac98f322e38fa3afd8c85d2fd0e451286d34c2f4891d",
  "input_equivalent": true
}
```

