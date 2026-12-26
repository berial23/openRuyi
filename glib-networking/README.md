# glib-networking 2.80.1

[PR #2162](https://github.com/openRuyi-Project/openRuyi/pull/2162) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/glib-networking) · [Scripts and logs](appendix.md)

Verify TLS certificates, connections, trust databases and proxy discovery.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 4 entries (4 passed) · 91 cases (90 passed, 1 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 4 entries (4 passed) · 91 cases (90 passed, 1 skipped) |

<a id="findings"></a><a id="environment"></a>

The tls-unique channel binding was unsupported.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
