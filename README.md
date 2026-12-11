# systemd and D-Bus installed-test evidence

Each profile links the actual execution scripts, raw logs and exact source/RPM identities. Test data and helper files are distinguished from independent test entries.

| Package | Architecture | Installed tests | Build | Installation/smoke | Results | Scripts | Logs |
|---|---|---|---|---|---|---|---|
| systemd 262.2 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](systemd/x86_64-off/results.json) | [Script](systemd/x86_64-off/scripts) | [Log](systemd/x86_64-off/logs.tar.gz) |
| systemd 262.2 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](systemd/x86_64-on/results.json) | [Script](systemd/x86_64-on/scripts) | [Log](systemd/x86_64-on/logs.tar.gz) |
| systemd 262.2 | riscv64 | OFF | OBS | PASS | [Results](systemd/riscv64-off/results.json) | [Script](systemd/riscv64-off/scripts) | [Log](systemd/riscv64-off/logs.tar.gz) |
| systemd 262.2 | riscv64 | ON | OBS | PASS | [Results](systemd/riscv64-on/results.json) | [Script](systemd/riscv64-on/scripts) | [Log](systemd/riscv64-on/logs.tar.gz) |
| dbus 1.16.6 | x86_64 | OFF | native openRuyi container rpmbuild | PASS | [Results](dbus/x86_64-off/results.json) | [Script](dbus/x86_64-off/scripts) | [Log](dbus/x86_64-off/logs.tar.gz) |
| dbus 1.16.6 | x86_64 | ON | native openRuyi container rpmbuild | PASS | [Results](dbus/x86_64-on/results.json) | [Script](dbus/x86_64-on/scripts) | [Log](dbus/x86_64-on/logs.tar.gz) |
| dbus 1.16.6 | riscv64 | OFF | OBS | PASS | [Results](dbus/riscv64-off/results.json) | [Script](dbus/riscv64-off/scripts) | [Log](dbus/riscv64-off/logs.tar.gz) |
| dbus 1.16.6 | riscv64 | ON | OBS | PASS | [Results](dbus/riscv64-on/results.json) | [Script](dbus/riscv64-on/scripts) | [Log](dbus/riscv64-on/logs.tar.gz) |

The final per-entry result mapping identifies the supporting log. Raw diagnostic evidence is retained without treating skipped or prerequisite-limited cases as passes. RPM binaries are omitted; their NEVRAs and SHA256 values remain in the records.

Environment and host-integrity records are in `environment/`. `SHA256SUMS` covers the retained artifacts.
