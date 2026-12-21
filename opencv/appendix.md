# opencv — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/opencv/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/opencv/x86_64/OFF/base-harness.py) · [config.json](../artifacts/opencv/x86_64/OFF/config.json) · [command.json](../artifacts/opencv/x86_64/OFF/command.json) | [result.json](../artifacts/opencv/x86_64/OFF/result.json) · [install.log](../artifacts/opencv/x86_64/OFF/install.log.gz) · [container.log](../artifacts/opencv/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/opencv/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/opencv/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/opencv/x86_64/ON/harness.py) · [base-harness.py](../artifacts/opencv/x86_64/ON/base-harness.py) · [config.json](../artifacts/opencv/x86_64/ON/config.json) · [command.json](../artifacts/opencv/x86_64/ON/command.json) | [result.json](../artifacts/opencv/x86_64/ON/result.json) · [install.log](../artifacts/opencv/x86_64/ON/install.log.gz) · [container.log](../artifacts/opencv/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/opencv/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/opencv/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/opencv/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/opencv/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/opencv/riscv64/OFF/base-harness.py) · [config.json](../artifacts/opencv/riscv64/OFF/config.json) · [command.json](../artifacts/opencv/riscv64/OFF/command.json) | [result.json](../artifacts/opencv/riscv64/OFF/result.json) · [install.log](../artifacts/opencv/riscv64/OFF/install.log.gz) · [container.log](../artifacts/opencv/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/opencv/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/opencv/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/opencv/riscv64/ON/harness.py) · [base-harness.py](../artifacts/opencv/riscv64/ON/base-harness.py) · [config.json](../artifacts/opencv/riscv64/ON/config.json) · [command.json](../artifacts/opencv/riscv64/ON/command.json) | [result.json](../artifacts/opencv/riscv64/ON/result.json) · [install.log](../artifacts/opencv/riscv64/ON/install.log.gz) · [container.log](../artifacts/opencv/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/opencv/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/opencv/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/opencv/riscv64/ON/manifest.json) |

## Matching TIFF runtime provider

[Provider index](../artifacts/opencv/runtime-support/official-libtiff/index.json) · [Actual capture script](../artifacts/opencv/scripts/capture-official-libtiff.py) · [libtiff source/build manifest](../artifacts/opencv/runtime-support/official-libtiff/libtiff/manifest.json).

The selected runtime uses matching official build dependencies through normal DNF transactions. Actual package inputs and installed tests remain unchanged.

## Codec test prerequisites

The native RISC-V repository query found the GStreamer and base-plugin families; the queried good/bad/ugly plugin families were unavailable. The installed videoio commands and their actual failures remain in the architecture log.

[Native package availability](../artifacts/opencv/riscv64/provider/opencv-native-provider-summary.json) · [Actual query script](../artifacts/opencv/riscv64/provider/actual-host-driver.py) · [Command and arguments](../artifacts/opencv/riscv64/provider/command.json) · [Complete query output](../artifacts/opencv/riscv64/provider/stdout.log.gz) · [Query stderr](../artifacts/opencv/riscv64/provider/stderr.log.gz).

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/opencv/source.json).

x86_64: [host-before.json](../artifacts/opencv/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/opencv/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/opencv/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/opencv/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/opencv/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/opencv/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
