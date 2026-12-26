# python-torch-ruyiai 2.15.0~a0+git20260921.6d667e1

[PR #2186](https://github.com/openRuyi-Project/openRuyi/pull/2186) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-torch-ruyiai) · [Scripts and logs](appendix.md)

Exercise tensor operators, runtime components, execution backends and serialization.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded (archived) | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded (archived) | PASS | present | PASS | 124 entries (122 passed, 1 failed, 1 timed out) · 3,594 cases (3,576 passed, 12 failed, 4 skipped, 1 timed out, 1 incomplete) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 124 entries (122 passed, 2 failed) · 4,157 cases (4,151 passed, 6 skipped) |

<a id="findings"></a><a id="environment"></a>

On x86_64, test_lazy crashes and inline_container_test times out. Both combined invocations also fail on riscv64, where separate processes passed 620 cases and skipped 3.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
