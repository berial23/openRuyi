# python-pyside6 6.12.0

[PR #2184](https://github.com/openRuyi-Project/openRuyi/pull/2184) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-pyside6) · [Scripts and logs](appendix.md)

Test Qt bindings, Shiboken type handling and the existing Python-to-C++ converter.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded (archived) | PASS | absent | PASS | 1 entry (1 failed) · 1 case (1 failed) |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded (archived) | PASS | present | PASS | 38 entries (37 passed, 1 failed) · 320 cases (318 passed, 1 failed, 1 expected failure) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | 1 entry (1 failed) · 1 case (1 failed) |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 38 entries (37 passed, 1 failed) · 320 cases (318 passed, 1 failed, 1 expected failure) |

<a id="findings"></a><a id="environment"></a>

The existing qtpy2cpp test uses ast.NameConstant, which Python 3.15 removed. It fails with the switch both off and on.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
