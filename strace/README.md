# strace 6.19

[PR #2182](https://github.com/openRuyi-Project/openRuyi/pull/2182) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/strace) · [Scripts and logs](appendix.md)

Compare decoded system calls, options and diagnostics with the installed test expectations.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 1,467 entries (1,260 passed, 8 failed, 199 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 1,467 entries (1,211 passed, 6 failed, 250 skipped) |

<a id="findings"></a><a id="environment"></a>

Six stack-trace scripts per architecture require unsupported stack tracing. Two more x86_64 scripts hit the SELinux context parser assertion.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
