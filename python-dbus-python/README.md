# python-dbus-python 1.5.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for python-dbus-python 1.5.1, disabled by default. The macro controls `-Dtests` and `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 7 passed; 1 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 7 passed; 1 passed with upstream skips |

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
| data-or-configuration | 16 | 16 |
| descriptor | 8 | 8 |
| descriptor-program | 8 | 8 |
| helper | 4 | 4 |
| loadable-library-or-configuration | 1 | 1 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-x86_64-linux-gnu.so — loadable-library-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py — helper — owner python-dbus-python
/usr/share/installed-tests/dbus-python/run-test.sh.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-client.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-exception-py3.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-import-repeatedly.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-p2p.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-signals.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-standalone.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test — descriptor — owner python-dbus-python
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-riscv64-linux-gnu.so — loadable-library-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py — helper — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py — descriptor-program — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf — data-or-configuration — owner python-dbus-python
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py — helper — owner python-dbus-python
/usr/share/installed-tests/dbus-python/run-test.sh.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-client.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-exception-py3.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-import-repeatedly.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-p2p.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-signals.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-standalone.py.test — descriptor — owner python-dbus-python
/usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test — descriptor — owner python-dbus-python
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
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
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python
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
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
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
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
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
python3 -c 'import dbus; print(dbus.__version__)'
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
  "currenthead": "4c9082fffa129a2dcb032c9eb18d6ab6037ae27f",
  "currenttree": "0bb00627a0253334885fe68526bb352a31411f62",
  "testedhead": "1a6880fbf597c0f8dcb21ebc148f917c9f1c063a",
  "testedtree": "0bb00627a0253334885fe68526bb352a31411f62",
  "spec_sha256": "966e20f58967b796189d1eb87e74d18b471e4b41d0d8d2d4d681765b4643c595",
  "input_equivalent": true
}
```

