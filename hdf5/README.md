# hdf5 2.3.0

[PR #2164](https://github.com/openRuyi-Project/openRuyi/pull/2164) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/hdf5) · [Scripts and logs](appendix.md)

Exercise the HDF5 API and core file, group, dataset and attribute operations.

> **Rebased candidate · OBS revision 6.** These results cover the local candidate `1545c4ce3a`. The PR still points to `44bc413529`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/hdf5/README.md)

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 2 entries (2 passed) · 1,145 cases (1,083 passed, 62 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | building | NOT RUN | — | — | NOT RUN |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | building | NOT RUN | — | — | NOT RUN |

<a id="findings"></a><a id="environment"></a>

The x86_64 API log contains one extra result line. Counts use individual outcomes.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
