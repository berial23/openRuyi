# libsoup 3.7.1

[PR #2167](https://github.com/openRuyi-Project/openRuyi/pull/2167) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/libsoup) · [Scripts and logs](appendix.md)

Verify HTTP requests, streaming, authentication, caching and WebSocket handling.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 36 entries (36 passed) · 562 cases (541 passed, 21 skipped) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 36 entries (36 passed) · 562 cases (541 passed, 21 skipped) |

<a id="findings"></a><a id="environment"></a>

Apache and ntlm_auth were unavailable, accounting for the 21 skips per architecture.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
