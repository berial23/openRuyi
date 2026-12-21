# upower — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/upower/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/upower/x86_64/OFF/base-harness.py) · [config.json](../artifacts/upower/x86_64/OFF/config.json) · [command.json](../artifacts/upower/x86_64/OFF/command.json) | [result.json](../artifacts/upower/x86_64/OFF/result.json) · [install.log](../artifacts/upower/x86_64/OFF/install.log.gz) · [container.log](../artifacts/upower/x86_64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/upower/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/upower/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/upower/x86_64/ON/harness.py) · [base-harness.py](../artifacts/upower/x86_64/ON/base-harness.py) · [config.json](../artifacts/upower/x86_64/ON/config.json) · [command.json](../artifacts/upower/x86_64/ON/command.json) | [result.json](../artifacts/upower/x86_64/ON/result.json) · [install.log](../artifacts/upower/x86_64/ON/install.log.gz) · [container.log](../artifacts/upower/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/upower/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/upower/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/upower/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/upower/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/upower/riscv64/OFF/base-harness.py) · [config.json](../artifacts/upower/riscv64/OFF/config.json) · [command.json](../artifacts/upower/riscv64/OFF/command.json) | [result.json](../artifacts/upower/riscv64/OFF/result.json) · [install.log](../artifacts/upower/riscv64/OFF/install.log.gz) · [container.log](../artifacts/upower/riscv64/OFF/container.log.gz) · [Profile logs and scripts](../artifacts/upower/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/upower/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/upower/riscv64/ON/harness.py) · [base-harness.py](../artifacts/upower/riscv64/ON/base-harness.py) · [config.json](../artifacts/upower/riscv64/ON/config.json) · [command.json](../artifacts/upower/riscv64/ON/command.json) | [result.json](../artifacts/upower/riscv64/ON/result.json) · [install.log](../artifacts/upower/riscv64/ON/install.log.gz) · [container.log](../artifacts/upower/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/upower/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/upower/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/upower/riscv64/ON/manifest.json) |

## Runtime support

Support-package checks and helper programs are separate from the target suite counts.

[Actual native helper build script](../artifacts/upower/runtime-support/native/bundle/build-helper.py) · [Helper source/RPM manifest](../artifacts/upower/runtime-support/native/manifest.json) · [Complete helper build inputs and logs](../artifacts/upower/runtime-support/archives/python-dbusmock-native-build-28166e4666c78feda8a57ccf366df6d436ea7db8e0fa750906eeddde2d54ea60.tar.gz) · [UMockdev provider identities](../artifacts/upower/runtime-support/helper-index.json).

Standard libudev environment verification: [Probe result and provider identity](../artifacts/upower/x86_64/environment/diagnostics/upower-provider-plan/summary.json) · [Actual diagnostic scripts and complete output](../artifacts/upower/runtime-support/archives/upower-standard-libudev-probe-e9c7fd502384f030eda2947f8cb18e238615e7a48de4c01739e0838ebe7aa83d.tar.gz).

## RISC-V Python runtime dependencies

[Official RISC-V Python 3.15 provider index](../artifacts/upower/runtime-support/official-python315/index.json) · [Actual provider capture script](../artifacts/upower/scripts/capture-official-python-providers.py) · [python source/build manifest](../artifacts/upower/runtime-support/official-python315/python/manifest.json) · [python-pygobject source/build manifest](../artifacts/upower/runtime-support/official-python315/python-pygobject/manifest.json) · [libffi source/build manifest](../artifacts/upower/runtime-support/official-python315/libffi/manifest.json).

The index binds matching runtime providers to the official target-build dependencies. Per-profile commands and results retain their normal DNF installation; the tested package inputs are unchanged.

## Matching Python ABI dependency closure

[Provider index](../artifacts/upower/runtime-support/official-python315-closure/index.json) · [Actual capture script](../artifacts/upower/scripts/capture-abi-closure.py) · [python source/build manifest](../artifacts/upower/runtime-support/official-python315-closure/python/manifest.json) · [python-packaging source/build manifest](../artifacts/upower/runtime-support/official-python315-closure/python-packaging/manifest.json) · [at-spi2-core source/build manifest](../artifacts/upower/runtime-support/official-python315-closure/at-spi2-core/manifest.json).

The selected runtime uses matching official build dependencies through normal DNF transactions. Actual package inputs and installed tests remain unchanged.

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/upower/source.json).

x86_64: [host-before.json](../artifacts/upower/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/upower/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/upower/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/upower/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/upower/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/upower/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
