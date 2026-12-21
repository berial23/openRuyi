# python-torch-ruyiai — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/python-torch-ruyiai/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/python-torch-ruyiai/x86_64/OFF/base-harness.py) · [config.json](../artifacts/python-torch-ruyiai/x86_64/OFF/config.json) · [command.json](../artifacts/python-torch-ruyiai/x86_64/OFF/command.json) | [result.json](../artifacts/python-torch-ruyiai/x86_64/OFF/result.json) · [install.log](../artifacts/python-torch-ruyiai/x86_64/OFF/install.log.gz) · [container.log](../artifacts/python-torch-ruyiai/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/python-torch-ruyiai/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-torch-ruyiai/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/python-torch-ruyiai/x86_64/ON/harness.py) · [base-harness.py](../artifacts/python-torch-ruyiai/x86_64/ON/base-harness.py) · [config.json](../artifacts/python-torch-ruyiai/x86_64/ON/config.json) · [command.json](../artifacts/python-torch-ruyiai/x86_64/ON/command.json) | [result.json](../artifacts/python-torch-ruyiai/x86_64/ON/result.json) · [install.log](../artifacts/python-torch-ruyiai/x86_64/ON/install.log.gz) · [container.log](../artifacts/python-torch-ruyiai/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/python-torch-ruyiai/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-torch-ruyiai/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-torch-ruyiai/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/python-torch-ruyiai/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/python-torch-ruyiai/riscv64/OFF/base-harness.py) · [config.json](../artifacts/python-torch-ruyiai/riscv64/OFF/config.json) · [command.json](../artifacts/python-torch-ruyiai/riscv64/OFF/command.json) | [result.json](../artifacts/python-torch-ruyiai/riscv64/OFF/result.json) · [install.log](../artifacts/python-torch-ruyiai/riscv64/OFF/install.log.gz) · [container.log](../artifacts/python-torch-ruyiai/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/python-torch-ruyiai/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-torch-ruyiai/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/python-torch-ruyiai/riscv64/ON/harness.py) · [base-harness.py](../artifacts/python-torch-ruyiai/riscv64/ON/base-harness.py) · [config.json](../artifacts/python-torch-ruyiai/riscv64/ON/config.json) · [command.json](../artifacts/python-torch-ruyiai/riscv64/ON/command.json) | [result.json](../artifacts/python-torch-ruyiai/riscv64/ON/result.json) · [install.log](../artifacts/python-torch-ruyiai/riscv64/ON/install.log.gz) · [container.log](../artifacts/python-torch-ruyiai/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/python-torch-ruyiai/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-torch-ruyiai/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-torch-ruyiai/riscv64/ON/manifest.json) |

## RISC-V case-isolated entry validation

The two binaries cover 623 cases in separate processes. Of these, 620 passed and upstream skipped 3.

[Actual case-isolation runner](../artifacts/python-torch-ruyiai/riscv64/ON/case-isolation/case-isolation.py) · [All 623 case commands and outcomes](../artifacts/python-torch-ruyiai/riscv64/ON/case-isolation/cases.json) · [Complete isolated raw scripts and logs](../artifacts/python-torch-ruyiai/riscv64/ON/case-isolation/isolation-evidence.tar.gz) · [Case coverage and host audit](../artifacts/python-torch-ruyiai/riscv64/ON/case-isolation/verified-isolation-results.json) · [Build options and functional checks](../artifacts/python-torch-ruyiai/riscv64/build-check-summary.json) · [RISC-V disk scheduling constraint](../artifacts/python-torch-ruyiai/riscv64/riscv-disk-constraints.xml) · [OFF complete build log](../artifacts/python-torch-ruyiai/riscv64/OFF/build.log.gz) · [ON complete build log](../artifacts/python-torch-ruyiai/riscv64/ON/build.log.gz).

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/python-torch-ruyiai/source.json).

x86_64: [host-before.json](../artifacts/python-torch-ruyiai/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/python-torch-ruyiai/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/python-torch-ruyiai/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/python-torch-ruyiai/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/python-torch-ruyiai/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/python-torch-ruyiai/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
