# gcab — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/gcab/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/gcab/x86_64/OFF/base-harness.py) · [config.json](../artifacts/gcab/x86_64/OFF/config.json) · [command.json](../artifacts/gcab/x86_64/OFF/command.json) | [result.json](../artifacts/gcab/x86_64/OFF/result.json) · [install.log](../artifacts/gcab/x86_64/OFF/install.log.gz) · [container.log](../artifacts/gcab/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/gcab/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/gcab/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/gcab/x86_64/ON/harness.py) · [base-harness.py](../artifacts/gcab/x86_64/ON/base-harness.py) · [config.json](../artifacts/gcab/x86_64/ON/config.json) · [command.json](../artifacts/gcab/x86_64/ON/command.json) | [result.json](../artifacts/gcab/x86_64/ON/result.json) · [install.log](../artifacts/gcab/x86_64/ON/install.log.gz) · [container.log](../artifacts/gcab/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/gcab/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gcab/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/gcab/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/gcab/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/gcab/riscv64/OFF/base-harness.py) · [config.json](../artifacts/gcab/riscv64/OFF/config.json) · [command.json](../artifacts/gcab/riscv64/OFF/command.json) | [result.json](../artifacts/gcab/riscv64/OFF/result.json) · [install.log](../artifacts/gcab/riscv64/OFF/install.log.gz) · [container.log](../artifacts/gcab/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/gcab/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/gcab/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/gcab/riscv64/ON/harness.py) · [base-harness.py](../artifacts/gcab/riscv64/ON/base-harness.py) · [config.json](../artifacts/gcab/riscv64/ON/config.json) · [command.json](../artifacts/gcab/riscv64/ON/command.json) | [result.json](../artifacts/gcab/riscv64/ON/result.json) · [install.log](../artifacts/gcab/riscv64/ON/install.log.gz) · [container.log](../artifacts/gcab/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/gcab/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gcab/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/gcab/riscv64/ON/manifest.json) |

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/gcab/source.json).

x86_64: [host-before.json](../artifacts/gcab/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/gcab/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/gcab/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/gcab/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/gcab/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/gcab/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
