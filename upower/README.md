# upower 1.91.5

[PR #2174](https://github.com/openRuyi-Project/openRuyi/pull/2174) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/upower) · [Scripts and logs](appendix.md)

Use mock devices and D-Bus services to exercise power-state changes.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | FAILED | — | — | NOT RUN |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | FAILED | — | — | NOT RUN |

<a id="findings"></a><a id="environment"></a>

The Base repository lacks umockdev-wrapper, the UMockdev typelib and python3dist(python-dbusmock). The ON transaction stopped before any integration test ran.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
