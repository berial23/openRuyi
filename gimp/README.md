# gimp 3.2.0

[PR #2181](https://github.com/openRuyi-Project/openRuyi/pull/2181) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/gimp) · [Scripts and logs](appendix.md)

Check clipboard transfer, file plug-ins and rendered Sphere images.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | 2 entries (2 passed) · 9 cases (9 passed) |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 5 entries (2 passed, 3 failed) · 1,588 cases (1,466 passed, 122 failed) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | 2 entries (2 passed) · 4 cases (4 passed) |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 5 entries (1 passed, 2 failed, 2 limited) · 1 case (1 passed) |

<a id="findings"></a><a id="environment"></a>

The x86_64 import run reports regressions including a plug-in crash. The export helper uses an unavailable num-drawables property. The riscv64 import exceeded 4 GiB.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
