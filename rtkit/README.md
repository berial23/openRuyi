# rtkit 0.14 — package installation and installed-test report

Add `%bcond tests 0` to make upstream test installation optional for rtkit 0.14, disabled by default. The macro controls `-Dinstalled_tests=true/false` and the test-program file list in the existing main package.

[PR #2101](https://github.com/openRuyi-Project/openRuyi/pull/2101) · [All six package reports](../README.md)

## Final results

Each link opens an explanation page, with file lists, actual commands/parameters, exit codes and key output. No archive download or local setup is required.

| Architecture | Tests | Build | Installation / file check / smoke | Installed test result | Read report |
|---|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](x86_64-off/README.md) |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 1 passed | [Commands, files and results](x86_64-on/README.md) |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](riscv64-off/README.md) |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 1 passed | [Commands, files and results](riscv64-on/README.md) |

## Issues reviewers should see first

No build or executed installed-test failure is recorded. Entries requiring hardware, a booted integration image or manual interaction are listed explicitly in each profile report.

## Test files and commands at a glance

| Architecture / ON profile | Installed test-related paths | Independent entries | Complete file inventory |
|---|---:|---:|---|
| x86_64 | 1 | 1 | [Every named path and role](x86_64-on/files.md) |
| riscv64 | 1 | 1 | [Every named path and role](riscv64-on/files.md) |

### Complete ON test-command index

The result columns link directly to the recorded command, arguments, prerequisites and output. **Not executed** entries list candidate commands only.

| Test file / descriptor | Recorded command / candidate | x86_64 ON result | riscv64 ON result |
|---|---|---|---|
| <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code> | <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code> | [Passed (exit 0)](x86_64-on/tests-pass.md#entry-1) | [Passed (exit 0)](riscv64-on/tests-pass.md#entry-1) |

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

- Tested source commit(s): `6aa0dc14de399866805b9841617a1cea6998689c`
- PR head checked for the report: `b9c1785805d4fbdcf828088584d350690d6f94a4`
- All files in the PR package directory match the tested package inputs.
- [Original archive checksums](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/SHA256SUMS) are available for deeper inspection. The profile reports already show the installed RPM versions/hashes, commands and key output directly.
