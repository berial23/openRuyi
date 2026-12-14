# mesa 26.3.1 — package installation and installed-test report

Add `%bcond tests 0` to make upstream test installation optional for mesa 26.3.1, disabled by default. The macro controls `-Dinstall-intel-gpu-tests`, the required `-Dbuild-tests=true` setting when enabled, and the test files and conditional license in the existing Vulkan drivers subpackage.

[PR #2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) · [All six package reports](../README.md)

## Final results

Each link opens an explanation page, with file lists, actual commands/parameters, exit codes and key output. No archive download or local setup is required.

| Architecture | Tests | Build | Installation / file check / smoke | Installed test result | Read report |
|---|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](x86_64-off/README.md) |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 9 hardware prerequisites missing | [Commands, files and results](x86_64-on/README.md) |
| riscv64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](riscv64-off/README.md) |
| riscv64 | ON | FAIL (native openRuyi container rpmbuild) | NOT RUN / NOT RUN / NOT RUN | Not run: build failed | [Commands, files and results](riscv64-on/README.md) |

## Issues reviewers should see first

- **riscv64 / tests ON — build failed:** The %check lp_test_arit case reports round.v1/round.v4 mismatches at +/-0.5 (expected signed zero, produced +/-1). No successful ON RPMs were produced. [Build explanation](riscv64-on/build.md).

## Test files and commands at a glance

| Architecture / ON profile | Installed test-related paths | Independent entries | Complete file inventory |
|---|---:|---:|---|
| x86_64 | 10 | 9 | [Every named path and role](x86_64-on/files.md) |
| riscv64 | 0 | 0 | [Every named path and role](riscv64-on/files.md) |

### Complete ON test-command index

The result columns link directly to the recorded command, arguments, prerequisites and output. **Not executed** entries list candidate commands only.

| Test file / descriptor | Recorded command / candidate | x86_64 ON result | riscv64 ON result |
|---|---|---|---|
| <code>/usr/bin/intel_gfx11_mi_builder_test</code> | <code>/usr/bin/intel_gfx11_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-1) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx125_mi_builder_test</code> | <code>/usr/bin/intel_gfx125_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-2) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx12_mi_builder_test</code> | <code>/usr/bin/intel_gfx12_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-3) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx20_mi_builder_test</code> | <code>/usr/bin/intel_gfx20_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-4) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx30_mi_builder_test</code> | <code>/usr/bin/intel_gfx30_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-5) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx7_mi_builder_test</code> | <code>/usr/bin/intel_gfx7_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-6) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx8_mi_builder_test</code> | <code>/usr/bin/intel_gfx8_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-7) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_gfx9_mi_builder_test</code> | <code>/usr/bin/intel_gfx9_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-8) | Not run — no successful ON RPM |
| <code>/usr/bin/intel_hsw_mi_builder_test</code> | <code>/usr/bin/intel_hsw_mi_builder_test</code> | [Hardware prerequisites missing — not executed](x86_64-on/tests-blocked-hardware.md#entry-9) | Not run — no successful ON RPM |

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

- Tested source commit(s): `78a3c527b4561326d06fee310ec4cf1482487cec`
- PR head checked for the report: `2545a548efc51ec89d49df9fd85a5f1f8bd09e67`
- All files in the PR package directory match the tested package inputs.
- [Original archive checksums](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/SHA256SUMS) are available for deeper inspection. The profile reports already show the installed RPM versions/hashes, commands and key output directly.
