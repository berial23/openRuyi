# llama-cpp 1.2.0

[PR #2179](https://github.com/openRuyi-Project/openRuyi/pull/2179) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/llama-cpp) · [Scripts and logs](appendix.md)

Exercise installed model, tokenizer, sampling and backend test programs.

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `f08063d5ec`. The PR still points to `ee4af27a34`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/llama-cpp/README.md)

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |
| [x86_64](x86_64-commands-and-output.md#rocm-x86_64-off) | ROCm OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#rocm-x86_64-on) | ROCm ON | succeeded | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |
| [riscv64](riscv64-commands-and-output.md#rocm-riscv64-off) | ROCm OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#rocm-riscv64-on) | ROCm ON | succeeded | PASS | present | PASS | 51 entries (46 passed, 4 failed, 1 limited) · 1,232 cases (1,215 passed, 4 failed, 13 skipped) |

<a id="findings"></a><a id="environment"></a>

Four cases referenced the OBS build directory. Graph export and BPE also failed. Fusion needs a device baseline. GPU execution was not verified.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
