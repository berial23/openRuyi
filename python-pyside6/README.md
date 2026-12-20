# python-pyside6 6.12.0 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for python-pyside6 6.12.0, disabled by default. The macro controls `-DINSTALL_TESTS`, `-DTEST_INSTALL_DIR`, conditional test dependencies and the installed-test file lists. Existing build-time checks remain enabled.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent; pre-existing qtpy2cpp entry failed |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 failed; 37 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent; pre-existing qtpy2cpp entry failed |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 failed; 37 passed |

<a id="findings"></a>

## Findings and limits

On both architectures, the pre-existing `qtpy2cpp` test fails because Python 3.15 lacks `ast.NameConstant`; pristine-source execution reproduces the failure. The 37 macro-controlled installed test entries pass.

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
| loadable-library-or-configuration | 2 | 2 |
| source-or-baseline-fixture | 2 | 2 |
| test-entry | 38 | 38 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-x86_64-linux-gnu.so — loadable-library-or-configuration — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-x86_64-linux-gnu.so — loadable-library-or-configuration — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp — source-or-baseline-fixture — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py — source-or-baseline-fixture — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testabstractmetaclass — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testabstractmetatype — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testaddfunction — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testarrayargument — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testclangparser — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testcodeinjection — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testcontainer — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testconversionoperator — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testconversionruletag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testctorinformation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testdroptypeentries — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testdtorinformation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testenum — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testextrainclude — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testfunctiontag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testimplicitconversions — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testinserttemplate — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmodifydocumentation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmodifyfunction — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmultipleinheritance — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnamespace — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnestedtypes — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnumericaltypedef — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testprimitivetypetag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testrefcounttag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testreferencetopointer — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremovefield — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremoveimplconv — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremoveoperatormethod — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testresolvetype — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testreverseoperators — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtemplates — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtoposort — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtyperevision — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testvaluetypedefaultctortag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testvoidarg — test-entry — owner python-pyside6
/usr/share/shiboken6/tests/qtxmltosphinxtest — test-entry — owner python-pyside6
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib/python3.15/site-packages/PySide6/QtQuickTest.cpython-315-riscv64-linux-gnu.so — loadable-library-or-configuration — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/QtTest.cpython-315-riscv64-linux-gnu.so — loadable-library-or-configuration — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp — source-or-baseline-fixture — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py — source-or-baseline-fixture — owner python-pyside6
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testabstractmetaclass — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testabstractmetatype — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testaddfunction — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testarrayargument — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testclangparser — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testcodeinjection — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testcontainer — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testconversionoperator — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testconversionruletag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testctorinformation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testdroptypeentries — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testdtorinformation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testenum — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testextrainclude — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testfunctiontag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testimplicitconversions — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testinserttemplate — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmodifydocumentation — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmodifyfunction — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testmultipleinheritance — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnamespace — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnestedtypes — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testnumericaltypedef — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testprimitivetypetag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testrefcounttag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testreferencetopointer — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremovefield — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremoveimplconv — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testremoveoperatormethod — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testresolvetype — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testreverseoperators — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtemplates — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtoposort — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testtyperevision — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testvaluetypedefaultctortag — test-entry — owner python-pyside6
/usr/share/apiextractor/tests/testvoidarg — test-entry — owner python-pyside6
/usr/share/shiboken6/tests/qtxmltosphinxtest — test-entry — owner python-pyside6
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201off.x86_64.rpm clang python-pytest diffutils
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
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
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/python-shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/shiboken6-6.12.0-4.1.nor.it20261201on.x86_64.rpm clang python-pytest diffutils
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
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
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-5.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python-shiboken6-6.12.0-5.1.nor.it20261201off.riscv64.rpm /bundle/rpms/shiboken6-6.12.0-5.1.nor.it20261201off.riscv64.rpm clang python-pytest diffutils
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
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
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-pyside6-6.12.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python-shiboken6-6.12.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/shiboken6-6.12.0-5.1.nor.it20261201on.riscv64.rpm clang python-pytest diffutils
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-pyside6 python-shiboken6 shiboken6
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
python3 -c 'from PySide6.QtCore import qVersion; print(qVersion())'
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
  "currenthead": "65afb82ea66ba80bd69d0eeb823208b0e3010844",
  "currenttree": "745a92993bad4677f522bea692b0786a08a2e151",
  "testedhead": "65afb82ea66ba80bd69d0eeb823208b0e3010844",
  "testedtree": "745a92993bad4677f522bea692b0786a08a2e151",
  "spec_sha256": "f1b051d15f49bf3183f0cb8020b39912b27b2ae01e058e62717c8efe887740d0",
  "input_equivalent": true
}
```

