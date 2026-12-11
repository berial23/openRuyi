# rtkit and PipeWire installed-test evidence

Each profile links the actual execution scripts, raw logs and exact source/RPM identities. Test data and helper files are distinguished from independent test entries.

| Package | Architecture | Installed tests | Build | Installation/smoke | Results | Scripts | Logs |
|---|---|---|---|---|---|---|---|
| rtkit 0.14 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](rtkit/x86_64-off/results.json) | [Script](rtkit/x86_64-off/scripts) | [Log](rtkit/x86_64-off/logs.tar.gz) |
| rtkit 0.14 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](rtkit/x86_64-on/results.json) | [Script](rtkit/x86_64-on/scripts) | [Log](rtkit/x86_64-on/logs.tar.gz) |
| rtkit 0.14 | riscv64 | OFF | OBS | PASS | [Results](rtkit/riscv64-off/results.json) | [Script](rtkit/riscv64-off/scripts) | [Log](rtkit/riscv64-off/logs.tar.gz) |
| rtkit 0.14 | riscv64 | ON | OBS | PASS | [Results](rtkit/riscv64-on/results.json) | [Script](rtkit/riscv64-on/scripts) | [Log](rtkit/riscv64-on/logs.tar.gz) |
| pipewire 1.5.84 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](pipewire/x86_64-off/results.json) | [Script](pipewire/x86_64-off/scripts) | [Log](pipewire/x86_64-off/logs.tar.gz) |
| pipewire 1.5.84 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](pipewire/x86_64-on/results.json) | [Script](pipewire/x86_64-on/scripts) | [Log](pipewire/x86_64-on/logs.tar.gz) |
| pipewire 1.5.84 | riscv64 | OFF | OBS | PASS | [Results](pipewire/riscv64-off/results.json) | [Script](pipewire/riscv64-off/scripts) | [Log](pipewire/riscv64-off/logs.tar.gz) |
| pipewire 1.5.84 | riscv64 | ON | OBS | PASS | [Results](pipewire/riscv64-on/results.json) | [Script](pipewire/riscv64-on/scripts) | [Log](pipewire/riscv64-on/logs.tar.gz) |

The final per-entry result mapping identifies the supporting log. Raw diagnostic evidence is retained without treating skipped or prerequisite-limited cases as passes. RPM binaries are omitted; their NEVRAs and SHA256 values remain in the records.

Environment and host-integrity records are in `environment/`. `SHA256SUMS` covers the retained artifacts.
