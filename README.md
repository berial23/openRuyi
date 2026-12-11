# Mesa installed-test evidence

Each profile links the actual execution scripts, raw logs and exact source/RPM identities. Test data and helper files are distinguished from independent test entries.

| Package | Architecture | Installed tests | Build | Installation/smoke | Results | Scripts | Logs |
|---|---|---|---|---|---|---|---|
| mesa 26.3.1 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](mesa/x86_64-off/results.json) | [Script](mesa/x86_64-off/scripts) | [Log](mesa/x86_64-off/logs.tar.gz) |
| mesa 26.3.1 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](mesa/x86_64-on/results.json) | [Script](mesa/x86_64-on/scripts) | [Log](mesa/x86_64-on/logs.tar.gz) |
| mesa 26.3.1 | riscv64 | OFF | native openRuyi container rpmbuild | PASS | [Results](mesa/riscv64-off/results.json) | [Script](mesa/riscv64-off/scripts) | [Log](mesa/riscv64-off/logs.tar.gz) |
| mesa 26.3.1 | riscv64 | ON | native openRuyi container rpmbuild | NOT RUN | [Results](mesa/riscv64-on/results.json) | [Script](mesa/riscv64-on/scripts) | [Log](mesa/riscv64-on/logs.tar.gz) |

The final per-entry result mapping identifies the supporting log. Raw diagnostic evidence is retained without treating skipped or prerequisite-limited cases as passes. RPM binaries are omitted; their NEVRAs and SHA256 values remain in the records.

Environment and host-integrity records are in `environment/`. `SHA256SUMS` covers the retained artifacts.
