# libdrm 2.4.134

[PR #2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/libdrm) · [Scripts and logs](appendix.md)

Probe DRM device discovery, display modes and driver-specific operations.

<a id="results"></a><a id="build"></a><a id="installation"></a><a id="test-results"></a>

| System | Mode | OBS | Installation | Files | Smoke | Test results |
|---|---|---|---|---|---|---|
| [x86_64](x86_64-commands-and-output.md#x86_64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [x86_64](x86_64-commands-and-output.md#x86_64-on) | ON | succeeded | PASS | present | PASS | 19 entries (3 passed, 16 limited) |
| [riscv64](riscv64-commands-and-output.md#riscv64-off) | OFF | succeeded | PASS | absent | PASS | No conditional tests |
| [riscv64](riscv64-commands-and-output.md#riscv64-on) | ON | succeeded | PASS | present | PASS | 19 entries (3 passed, 16 limited) |

<a id="findings"></a><a id="environment"></a>

The driver-specific tools require compatible DRM devices. The vblank ioctl failed and proptest needs operator-selected display objects.

[x86_64 test items and commands](x86_64-commands-and-output.md) · [riscv64 test items and commands](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a><a id="source-and-artifacts"></a><a id="installed-files"></a>

[Scripts, installation transactions and logs](appendix.md)

<a id="x86_64-off"></a>
<a id="x86_64-on"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>
