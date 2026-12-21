# signon — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/signon/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/signon/x86_64/OFF/base-harness.py) · [config.json](../artifacts/signon/x86_64/OFF/config.json) · [command.json](../artifacts/signon/x86_64/OFF/command.json) | [result.json](../artifacts/signon/x86_64/OFF/result.json) · [install.log](../artifacts/signon/x86_64/OFF/install.log.gz) · [container.log](../artifacts/signon/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/signon/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/signon/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/signon/x86_64/ON/harness.py) · [base-harness.py](../artifacts/signon/x86_64/ON/base-harness.py) · [config.json](../artifacts/signon/x86_64/ON/config.json) · [command.json](../artifacts/signon/x86_64/ON/command.json) | [result.json](../artifacts/signon/x86_64/ON/result.json) · [install.log](../artifacts/signon/x86_64/ON/install.log.gz) · [container.log](../artifacts/signon/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/signon/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/signon/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/signon/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/signon/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/signon/riscv64/OFF/base-harness.py) · [config.json](../artifacts/signon/riscv64/OFF/config.json) · [command.json](../artifacts/signon/riscv64/OFF/command.json) | [result.json](../artifacts/signon/riscv64/OFF/result.json) · [install.log](../artifacts/signon/riscv64/OFF/install.log.gz) · [container.log](../artifacts/signon/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/signon/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/signon/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/signon/riscv64/ON/harness.py) · [base-harness.py](../artifacts/signon/riscv64/ON/base-harness.py) · [config.json](../artifacts/signon/riscv64/ON/config.json) · [command.json](../artifacts/signon/riscv64/ON/command.json) | [result.json](../artifacts/signon/riscv64/ON/result.json) · [install.log](../artifacts/signon/riscv64/ON/install.log.gz) · [container.log](../artifacts/signon/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/signon/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/signon/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/signon/riscv64/ON/manifest.json) |

## Runtime support

Support-package checks and helper programs are separate from the target suite counts.

[Actual helper preparation script](../artifacts/signon/runtime-support/signon-fixture/prepare-in-container.py) · [Frozen fixture manifest](../artifacts/signon/runtime-support/signon-fixture/fixture.json) · [Complete source fixture](../artifacts/signon/runtime-support/signon-fixture.tar).

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/signon/source.json).

x86_64: [host-before.json](../artifacts/signon/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/signon/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/signon/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/signon/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/signon/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/signon/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
