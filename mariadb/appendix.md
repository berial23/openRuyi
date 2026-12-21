# mariadb — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | No installed-test script executed | [Diagnosis](../artifacts/mariadb/x86_64/OFF/diagnosis.json) · [Build metadata](../artifacts/mariadb/x86_64/OFF/_buildinfo.xml) · [Complete build log](../artifacts/mariadb/x86_64/OFF/_log.log.gz) |
| x86_64 | ON | No installed-test script executed | [Diagnosis](../artifacts/mariadb/x86_64/ON/diagnosis.json) · [Build metadata](../artifacts/mariadb/x86_64/ON/_buildinfo.xml) · [Complete build log](../artifacts/mariadb/x86_64/ON/_log.log.gz) |
| riscv64 | OFF | No installed-test script executed | [Diagnosis](../artifacts/mariadb/riscv64/OFF/diagnosis.json) · [Build metadata](../artifacts/mariadb/riscv64/OFF/_buildinfo.xml) · [Complete build log](../artifacts/mariadb/riscv64/OFF/_log.log.gz) |
| riscv64 | ON | No installed-test script executed | [Diagnosis](../artifacts/mariadb/riscv64/ON/diagnosis.json) · [Build metadata](../artifacts/mariadb/riscv64/ON/_buildinfo.xml) · [Complete build log](../artifacts/mariadb/riscv64/ON/_log.log.gz) |

## Original SPEC comparison

Source, dependency and performed-job identities supporting the reported original-SPEC/source comparison.

[Original repository SPEC](../artifacts/mariadb/control/mariadb.spec) · [Official performed source/job identity](../artifacts/mariadb/control/performed-build-control.json) · [Current PR input equivalence](../artifacts/mariadb/control/current-input-equality.json) · [Original full x86_64 build output](../artifacts/mariadb/control/build.log.gz).

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/mariadb/source.json).

x86_64: [host-before.json](../artifacts/mariadb/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/mariadb/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/mariadb/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/mariadb/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/mariadb/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/mariadb/riscv64/environment/hardware-firmware.json).

Build diagnostics and logs cover both test settings on each architecture.
