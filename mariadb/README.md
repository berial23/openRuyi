# mariadb 11.8.10

[PR #2183](https://github.com/openRuyi-Project/openRuyi/pull/2183) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/mariadb) · [Scripts and logs](appendix.md)

Check installation of the database test suite and its client tools.

> **Rebased candidate · OBS revision 3.** These results cover the local candidate `f98f8807ef`. The PR still points to `131c900c83`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/mariadb/README.md)

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | failed | NOT RUN | — | — | NOT RUN |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 2 entries (1 passed, 1 failed) · 19 cases (19 passed) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | failed | NOT RUN | — | — | NOT RUN |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 2 entries (1 passed, 1 failed) · 19 cases (19 passed) |

<a id="findings"></a><a id="environment"></a>

Both OFF builds left ten manual pages unpackaged. The default ON run stopped before any cases because the package excludes wsrep_sst_rsync. The SQL cases ran separately.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
