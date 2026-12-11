# libdrm installed-test evidence

Each profile links the actual execution scripts, raw logs and exact source/RPM identities. Test data and helper files are distinguished from independent test entries.

| Package | Architecture | Installed tests | Build | Installation/smoke | Results | Scripts | Logs |
|---|---|---|---|---|---|---|---|
| libdrm 2.4.134 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](libdrm/x86_64-off/results.json) | [Script](libdrm/x86_64-off/scripts) | [Log](libdrm/x86_64-off/logs.tar.gz) |
| libdrm 2.4.134 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](libdrm/x86_64-on/results.json) | [Script](libdrm/x86_64-on/scripts) | [Log](libdrm/x86_64-on/logs.tar.gz) |
| libdrm 2.4.134 | riscv64 | OFF | OBS | PASS | [Results](libdrm/riscv64-off/results.json) | [Script](libdrm/riscv64-off/scripts) | [Log](libdrm/riscv64-off/logs.tar.gz) |
| libdrm 2.4.134 | riscv64 | ON | OBS | PASS | [Results](libdrm/riscv64-on/results.json) | [Script](libdrm/riscv64-on/scripts) | [Log](libdrm/riscv64-on/logs.tar.gz) |

The final per-entry result mapping identifies the supporting log. Raw diagnostic evidence is retained without treating skipped or prerequisite-limited cases as passes. RPM binaries are omitted; their NEVRAs and SHA256 values remain in the records.

Environment and host-integrity records are in `environment/`. `SHA256SUMS` covers the retained artifacts.
