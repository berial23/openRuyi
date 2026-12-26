# opencv 5.1.0

[PR #2178](https://github.com/openRuyi-Project/openRuyi/pull/2178) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/opencv) · [Scripts and logs](appendix.md)

Test image processing, calibration, codecs, neural networks and video backends.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 16 entries (14 passed, 2 failed) · 46,934 cases (46,878 passed, 56 failed) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 16 entries (10 passed, 5 failed, 1 timed out) · 24,614 cases (24,552 passed, 59 failed, 1 timed out, 2 incomplete) |

<a id="findings"></a><a id="environment"></a>

The x86_64 failures affect image codecs and video I/O. The individual GoogleTest records identify the failing parameters. The riscv64 core suite exceeded 600 seconds. Other failures are listed by executable.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
