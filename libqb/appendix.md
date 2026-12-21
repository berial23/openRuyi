# libqb — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/libqb/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/libqb/x86_64/OFF/base-harness.py) · [config.json](../artifacts/libqb/x86_64/OFF/config.json) · [command.json](../artifacts/libqb/x86_64/OFF/command.json) | [result.json](../artifacts/libqb/x86_64/OFF/result.json) · [install.log](../artifacts/libqb/x86_64/OFF/install.log.gz) · [container.log](../artifacts/libqb/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/libqb/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/libqb/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/libqb/x86_64/ON/harness.py) · [base-harness.py](../artifacts/libqb/x86_64/ON/base-harness.py) · [config.json](../artifacts/libqb/x86_64/ON/config.json) · [command.json](../artifacts/libqb/x86_64/ON/command.json) | [result.json](../artifacts/libqb/x86_64/ON/result.json) · [install.log](../artifacts/libqb/x86_64/ON/install.log.gz) · [container.log](../artifacts/libqb/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/libqb/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/libqb/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/libqb/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/libqb/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/libqb/riscv64/OFF/base-harness.py) · [config.json](../artifacts/libqb/riscv64/OFF/config.json) · [command.json](../artifacts/libqb/riscv64/OFF/command.json) | [result.json](../artifacts/libqb/riscv64/OFF/result.json) · [install.log](../artifacts/libqb/riscv64/OFF/install.log.gz) · [container.log](../artifacts/libqb/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/libqb/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/libqb/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/libqb/riscv64/ON/harness.py) · [base-harness.py](../artifacts/libqb/riscv64/ON/base-harness.py) · [config.json](../artifacts/libqb/riscv64/ON/config.json) · [command.json](../artifacts/libqb/riscv64/ON/command.json) | [result.json](../artifacts/libqb/riscv64/ON/result.json) · [install.log](../artifacts/libqb/riscv64/ON/install.log.gz) · [container.log](../artifacts/libqb/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/libqb/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/libqb/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/libqb/riscv64/ON/manifest.json) |

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/libqb/source.json).

x86_64: [host-before.json](../artifacts/libqb/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/libqb/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/libqb/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/libqb/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/libqb/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/libqb/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
