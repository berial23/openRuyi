# systemd 262.2

[PR #2003](https://github.com/openRuyi-Project/openRuyi/pull/2003) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/systemd) · [Scripts and logs](appendix.md)

Exercise installed system and service manager tests, including unit handling and device helpers.

> **Rebased candidate · OBS revision 7.** These results cover the local candidate `608192a683`. The PR still points to `5547d33a8b`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/systemd/README.md)

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 810 entries (370 passed, 2 failed, 21 skipped, 1 timed out, 416 limited) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | failed | NOT RUN | — | — | NOT RUN |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | failed | NOT RUN | — | — | NOT RUN |

<a id="findings"></a><a id="environment"></a>

riscv64 OFF failed during worker cleanup. ON timed out in test-kernel-install during %check. Journal append timed out. UID shifting and hostname setup failed. Integration tests require a booted system.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
