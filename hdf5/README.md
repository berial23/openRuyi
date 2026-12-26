# hdf5 2.3.0

[PR #2164](https://github.com/openRuyi-Project/openRuyi/pull/2164) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/hdf5) · [Scripts and logs](appendix.md)

Exercise the HDF5 API and core file, group, dataset and attribute operations.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 2 entries (2 passed) · 1,144 cases (1,082 passed, 62 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 2 entries (2 passed) · 1,144 cases (1,082 passed, 62 skipped) |

<a id="findings"></a><a id="environment"></a>

The 62 skips per architecture came from the native VOL API suite.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
