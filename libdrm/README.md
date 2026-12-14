# libdrm 2.4.134 — package installation and installed-test report

Add `%bcond tests 0` to make upstream test installation optional for libdrm 2.4.134, disabled by default. RPMs were built and installed with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstall-test-programs` and the test-program file list in the main package. Existing `-Dtests=true` build-time checks remain enabled in both modes.

[PR #2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) · [All six package reports](../README.md)

## Final results

Each link opens an explanation page, with file lists, actual commands/parameters, exit codes and key output. No archive download or local setup is required.

| Architecture | Tests | Build | Installation / file check / smoke | Installed test result | Read report |
|---|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](x86_64-off/README.md) |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required | [Commands, files and results](x86_64-on/README.md) |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](riscv64-off/README.md) |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required | [Commands, files and results](riscv64-on/README.md) |

## Issues reviewers should see first

No build or executed installed-test failure is recorded. Entries requiring hardware, a booted integration image or manual interaction are listed explicitly in each profile report.

## Test files and commands at a glance

| Architecture / ON profile | Installed test-related paths | Independent entries | Complete file inventory |
|---|---:|---:|---|
| x86_64 | 19 | 19 | [Every named path and role](x86_64-on/files.md) |
| riscv64 | 19 | 19 | [Every named path and role](riscv64-on/files.md) |

### Complete ON test-command index

The result columns link directly to the recorded command, arguments, prerequisites and output. **Not executed** entries list candidate commands only.

| Test file / descriptor | Recorded command / candidate | x86_64 ON result | riscv64 ON result |
|---|---|---|---|
| <code>/usr/bin/amdgpu_stress</code> | <code>/usr/bin/amdgpu_stress</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-1) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-1) |
| <code>/usr/bin/drmdevice</code> | <code>/usr/bin/drmdevice</code> | [Passed (exit 0)](x86_64-on/tests-pass.md#entry-1) | [Passed (exit 0)](riscv64-on/tests-pass.md#entry-1) |
| <code>/usr/bin/etnaviv_2d_test</code> | <code>/usr/bin/etnaviv_2d_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-2) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-2) |
| <code>/usr/bin/etnaviv_bo_cache_test</code> | <code>/usr/bin/etnaviv_bo_cache_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-3) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-3) |
| <code>/usr/bin/etnaviv_cmd_stream_test</code> | <code>/usr/bin/etnaviv_cmd_stream_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-4) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-4) |
| <code>/usr/bin/exynos_fimg2d_event</code> | <code>/usr/bin/exynos_fimg2d_event</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-5) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-5) |
| <code>/usr/bin/exynos_fimg2d_perf</code> | <code>/usr/bin/exynos_fimg2d_perf</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-6) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-6) |
| <code>/usr/bin/exynos_fimg2d_test</code> | <code>/usr/bin/exynos_fimg2d_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-7) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-7) |
| <code>/usr/bin/modeprint</code> | <code>/usr/bin/modeprint vmwgfx</code> | [Passed (exit 0)](x86_64-on/tests-pass.md#entry-2) | [Passed (exit 0)](riscv64-on/tests-pass.md#entry-2) |
| <code>/usr/bin/modetest</code> | <code>/usr/bin/modetest -M vmwgfx -c</code> | [Passed (exit 0)](x86_64-on/tests-pass.md#entry-3) | [Passed (exit 0)](riscv64-on/tests-pass.md#entry-3) |
| <code>/usr/bin/proptest</code> | <code>/usr/bin/proptest</code> | [Manual interaction required — not executed](x86_64-on/tests-blocked-manual.md#entry-1) | [Manual interaction required — not executed](riscv64-on/tests-blocked-manual.md#entry-1) |
| <code>/usr/bin/tegra-gr2d-fill</code> | <code>/usr/bin/tegra-gr2d-fill</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-8) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-8) |
| <code>/usr/bin/tegra-openclose</code> | <code>/usr/bin/tegra-openclose</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-9) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-9) |
| <code>/usr/bin/tegra-syncpt-timeout</code> | <code>/usr/bin/tegra-syncpt-timeout</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-10) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-10) |
| <code>/usr/bin/tegra-syncpt-wait</code> | <code>/usr/bin/tegra-syncpt-wait</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-11) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-11) |
| <code>/usr/bin/tegra-vic-blit</code> | <code>/usr/bin/tegra-vic-blit</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-12) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-12) |
| <code>/usr/bin/tegra-vic-clear</code> | <code>/usr/bin/tegra-vic-clear</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-13) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-13) |
| <code>/usr/bin/tegra-vic-flip</code> | <code>/usr/bin/tegra-vic-flip</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-14) | [Hardware prerequisites missing — not executed](riscv64-on/tests-blocked-hardware.md#entry-14) |
| <code>/usr/bin/vbltest</code> | <code>/usr/bin/vbltest</code> | [Hardware prerequisites missing (exit 255)](x86_64-on/tests-blocked-hardware.md#entry-15) | [Hardware prerequisites missing (exit 255)](riscv64-on/tests-blocked-hardware.md#entry-15) |

## How the report is organized

| Page | What reviewers can inspect |
|---|---|
| Profile overview | Conclusion, important issues, environment and direct installation/smoke output |
| Test result pages | Every named entry, exact command/arguments, status, output and skip/failure reason |
| File inventory | Every installed test/data/helper path, owning RPM, permissions and role |
| Command ledger | Installation, dependency, ownership and private fixture commands |
| Archive file guide | A plain-language description of every original archive member |

The reports preserve the published final result mapping. Package source, test behavior and verdicts are unchanged.

<a id="source-and-artifacts"></a>

## Source and optional artifact reference

- Tested source commit(s): `66bf3b1dccf5cfe230ce96bd406a67393af82d64`
- PR head checked for the report: `fc22ac1a4561443d22af57972facd005439bad05`
- All files in the PR package directory match the tested package inputs.
- [Original archive checksums](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/SHA256SUMS) are available for deeper inspection. The profile reports already show the installed RPM versions/hashes, commands and key output directly.
