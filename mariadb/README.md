# mariadb · Installed tests

Both configurations passed installation and SQL rollback checks. Enabling `%bcond tests` installs two test programs. `test-connect-t` passed on both architectures.

| Arch | Test scripts | Passed | Partial | Skipped | Disabled | Failed | Blocked |
|---|---:|---:|---:|---:|---:|---:|---:|
| [x86_64](x86_64-commands-and-output.md) | 8531 | 6278 | 127 | 1024 | 211 | 170 | 721 |
| [riscv64](riscv64-commands-and-output.md) | 7233 | 5241 | 147 | 928 | 104 | 92 | 721 |

Each installed `.test` script counts once. The MariaDB test runner (MTR) can run a script with several option combinations. A script fails if any combination fails. Partial means some combinations passed and the rest were skipped or disabled.

The totals include 721 scripts per architecture blocked by `No SST scripts` across six suites.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a><a id="findings"></a><a id="environment"></a><a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a><a id="x86_64-off"></a><a id="x86_64-on"></a><a id="riscv64-off"></a><a id="riscv64-on"></a>
