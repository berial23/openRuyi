# python-pyside6 — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/python-pyside6/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/python-pyside6/x86_64/OFF/base-harness.py) · [config.json](../artifacts/python-pyside6/x86_64/OFF/config.json) · [command.json](../artifacts/python-pyside6/x86_64/OFF/command.json) | [result.json](../artifacts/python-pyside6/x86_64/OFF/result.json) · [install.log](../artifacts/python-pyside6/x86_64/OFF/install.log.gz) · [container.log](../artifacts/python-pyside6/x86_64/OFF/container.log.gz) · [installed-test-inventory.json](../artifacts/python-pyside6/x86_64/OFF/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-pyside6/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-pyside6/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/python-pyside6/x86_64/ON/harness.py) · [base-harness.py](../artifacts/python-pyside6/x86_64/ON/base-harness.py) · [config.json](../artifacts/python-pyside6/x86_64/ON/config.json) · [command.json](../artifacts/python-pyside6/x86_64/ON/command.json) | [result.json](../artifacts/python-pyside6/x86_64/ON/result.json) · [install.log](../artifacts/python-pyside6/x86_64/ON/install.log.gz) · [container.log](../artifacts/python-pyside6/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/python-pyside6/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-pyside6/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-pyside6/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/python-pyside6/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/python-pyside6/riscv64/OFF/base-harness.py) · [config.json](../artifacts/python-pyside6/riscv64/OFF/config.json) · [command.json](../artifacts/python-pyside6/riscv64/OFF/command.json) | [result.json](../artifacts/python-pyside6/riscv64/OFF/result.json) · [install.log](../artifacts/python-pyside6/riscv64/OFF/install.log.gz) · [container.log](../artifacts/python-pyside6/riscv64/OFF/container.log.gz) · [installed-test-inventory.json](../artifacts/python-pyside6/riscv64/OFF/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-pyside6/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-pyside6/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/python-pyside6/riscv64/ON/harness.py) · [base-harness.py](../artifacts/python-pyside6/riscv64/ON/base-harness.py) · [config.json](../artifacts/python-pyside6/riscv64/ON/config.json) · [command.json](../artifacts/python-pyside6/riscv64/ON/command.json) | [result.json](../artifacts/python-pyside6/riscv64/ON/result.json) · [install.log](../artifacts/python-pyside6/riscv64/ON/install.log.gz) · [container.log](../artifacts/python-pyside6/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/python-pyside6/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/python-pyside6/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/python-pyside6/riscv64/ON/manifest.json) |

## RISC-V build and installation evidence

Both OBS modes preserve the original build-time checks (ApiExtractor 36/36 and Shiboken 156/156). The native installation/runtime containers were removed and the host RPM inventory is unchanged.

[Build options and check results](../artifacts/python-pyside6/riscv64/build-verification-summary.json) · [Official RISC-V worker constraint](../artifacts/python-pyside6/riscv64/official-constraints.xml) · [Actual native container driver](../artifacts/python-pyside6/riscv64/runtime-host-driver.py) · [Container run plan and receipt](../artifacts/python-pyside6/riscv64/container-run.json) · [Host package audit](../artifacts/python-pyside6/riscv64/host-final-audit.json) · [RISC-V OFF complete build log](../artifacts/python-pyside6/riscv64/OFF/build.log.gz) · [RISC-V ON complete build log](../artifacts/python-pyside6/riscv64/ON/build.log.gz).

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/python-pyside6/source.json).

x86_64: [host-before.json](../artifacts/python-pyside6/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/python-pyside6/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/python-pyside6/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/python-pyside6/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/python-pyside6/riscv64/environment/hardware-firmware.json) · [hardware-firmware.json](../artifacts/python-pyside6/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
