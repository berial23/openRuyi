# systemd 262.2 — package installation and installed-test report

Add `%bcond tests 0` to make upstream test installation optional for systemd 262.2, disabled by default. RPMs were built, installed and tested with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstall-tests`, the additional test runtime dependencies, and the test files in the main package. Existing package layout and build-time check configuration are preserved.

[PR #2003](https://github.com/openRuyi-Project/openRuyi/pull/2003) · [All six package reports](../README.md)

## Final results

Each link opens an explanation page, with file lists, actual commands/parameters, exit codes and key output. No archive download or local setup is required.

| Architecture | Tests | Build | Installation / file check / smoke | Installed test result | Read report |
|---|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](x86_64-off/README.md) |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 399 environment prerequisites missing; 16 manual interaction required; 356 passed; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips | [Commands, files and results](x86_64-on/README.md) |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent | [Commands, files and results](riscv64-off/README.md) |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 399 environment prerequisites missing; 16 manual interaction required; 356 passed; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips | [Commands, files and results](riscv64-on/README.md) |

## Issues reviewers should see first

No build or executed installed-test failure is recorded. Entries requiring hardware, a booted integration image or manual interaction are listed explicitly in each profile report.

## Test files and commands at a glance

| Architecture / ON profile | Installed test-related paths | Independent entries | Complete file inventory |
|---|---:|---:|---|
| x86_64 | 2439 | 810 | [Every named path and role](x86_64-on/files.md) |
| riscv64 | 2439 | 810 | [Every named path and role](riscv64-on/files.md) |

All 810 named entries are organized by verdict: [x86_64 commands/results](x86_64-on/tests.md) · [riscv64 commands/results](riscv64-on/tests.md).

Examples of the actual x86_64 commands with explicit output checks:

- [<code>/usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word</code>](x86_64-on/tests-pass-1.md#entry-4): name=100 selections from the supplied wordlist; passed=True.
- [<code>/usr/lib/systemd/tests/unit-tests/manual/test-journal-append</code>](x86_64-on/tests-pass-1.md#entry-6): name=full unchanged default 100-iteration workload; passed=True; iterations_completed=100.
- [<code>/usr/lib/systemd/tests/unit-tests/manual/test-journal-dump /var/tmp/journal-1CfT9S/test.journal</code>](x86_64-on/tests-pass-1.md#entry-7): name=verified journal header is printed; passed=True.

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

- Tested source commit(s): `606b92e605d4868493a6a378dcd8622df666c194`
- PR head checked for the report: `ae67239371cdd010bb151537708911c22328df61`
- All files in the PR package directory match the tested package inputs.
- [Original archive checksums](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/SHA256SUMS) are available for deeper inspection. The profile reports already show the installed RPM versions/hashes, commands and key output directly.
