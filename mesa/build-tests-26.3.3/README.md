# Mesa 26.3.3 · OBS build tests

The default build runs the extra Meson tests. **`lp_test_arit` passed on x86_64 and riscv64** with the llvmpipe test fix. Both baseline builds also passed.

| Architecture | Build tests | OBS | Meson entries | Passed | Failed | Skipped | Arithmetic |
|---|---|---|---:|---:|---:|---:|---|
| [x86_64](x86_64.md) | [ON](x86_64.md#on-command) | [Passed](appendix.md#x86-64-tests-on) | 109 | 108 | 0 | 1 | [Passed](x86_64.md#suite-llvmpipe) |
| [x86_64](x86_64.md) | [OFF](x86_64.md#off-command) | [Passed](appendix.md#x86-64) | 20 | 20 | 0 | 0 | Not registered |
| [riscv64](riscv64.md) | [ON](riscv64.md#on-command) | [Passed](appendix.md#riscv64-tests-on) | 107 | 106 | 0 | 1 | [Passed](riscv64.md#suite-llvmpipe) |
| [riscv64](riscv64.md) | [OFF](riscv64.md#off-command) | [Passed](appendix.md#riscv64) | 20 | 20 | 0 | 0 | Not registered |

[x86_64 suites, commands and results](x86_64.md) · [riscv64 suites, commands and results](riscv64.md) · [Logs and RPM contents](appendix.md)

## What changed

- `%bcond tests 1` enables `-Dbuild-tests=true`. Building with `--without tests` disables the extra targets. Both modes keep the existing Meson check stage.
- [Mesa !46048](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048) corrects the arithmetic test’s expectations for halfway values on the fallback path. Patch7 changes only the test. Runtime rounding is unchanged.
- Meson built nine Intel MI builder programs in each ON build. Mesa does not register them as Meson tests. The binary RPMs contain neither these executables nor `gtest-all.cc`. No post-install or GPU hardware tests were run.

## Coverage and limits

- **x86_64** added 89 entries over the 20 baseline checks. All seven llvmpipe entries passed.
- **riscv64** added 87 entries over the 20 baseline checks. All seven llvmpipe entries passed.
- Mesa registers two more entries on x86_64. `hasvk_tests` requires x86, and `ac_surface_meta_address_test` is limited to x86, x86_64 and AArch64. Neither is registered on riscv64.
- Both ON runs skipped `nvk_rs`. Meson gave no reason in the OBS output. The tables count Meson entries, including skips, and exclude framework subtests from the totals.
