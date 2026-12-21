# gimp — saved scripts and complete logs

[Return to the reviewer report](README.md).

## Executed scripts and raw output

| Architecture | tests | Script / configuration | Complete logs and results |
|---|---|---|---|
| x86_64 | OFF | [harness.py](../artifacts/gimp/x86_64/OFF/harness.py) · [base-harness.py](../artifacts/gimp/x86_64/OFF/base-harness.py) · [config.json](../artifacts/gimp/x86_64/OFF/config.json) · [command.json](../artifacts/gimp/x86_64/OFF/command.json) | [result.json](../artifacts/gimp/x86_64/OFF/result.json) · [install.log](../artifacts/gimp/x86_64/OFF/install.log.gz) · [container.log](../artifacts/gimp/x86_64/OFF/container.log.gz) · [installed-test-inventory.json](../artifacts/gimp/x86_64/OFF/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gimp/x86_64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/gimp/x86_64/OFF/manifest.json) |
| x86_64 | ON | [harness.py](../artifacts/gimp/x86_64/ON/harness.py) · [base-harness.py](../artifacts/gimp/x86_64/ON/base-harness.py) · [config.json](../artifacts/gimp/x86_64/ON/config.json) · [command.json](../artifacts/gimp/x86_64/ON/command.json) | [result.json](../artifacts/gimp/x86_64/ON/result.json) · [install.log](../artifacts/gimp/x86_64/ON/install.log.gz) · [container.log](../artifacts/gimp/x86_64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/gimp/x86_64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gimp/x86_64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/gimp/x86_64/ON/manifest.json) |
| riscv64 | OFF | [harness.py](../artifacts/gimp/riscv64/OFF/harness.py) · [base-harness.py](../artifacts/gimp/riscv64/OFF/base-harness.py) · [config.json](../artifacts/gimp/riscv64/OFF/config.json) · [command.json](../artifacts/gimp/riscv64/OFF/command.json) | [result.json](../artifacts/gimp/riscv64/OFF/result.json) · [install.log](../artifacts/gimp/riscv64/OFF/install.log.gz) · [container.log](../artifacts/gimp/riscv64/OFF/container.log.gz) · [installed-test-inventory.json](../artifacts/gimp/riscv64/OFF/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gimp/riscv64/OFF/logs.tar.gz) · [Build and RPM manifest](../artifacts/gimp/riscv64/OFF/manifest.json) |
| riscv64 | ON | [harness.py](../artifacts/gimp/riscv64/ON/harness.py) · [base-harness.py](../artifacts/gimp/riscv64/ON/base-harness.py) · [config.json](../artifacts/gimp/riscv64/ON/config.json) · [command.json](../artifacts/gimp/riscv64/ON/command.json) | [result.json](../artifacts/gimp/riscv64/ON/result.json) · [install.log](../artifacts/gimp/riscv64/ON/install.log.gz) · [container.log](../artifacts/gimp/riscv64/ON/container.log.gz) · [installed-test-inventory.json](../artifacts/gimp/riscv64/ON/installed-test-inventory.json) · [Profile logs and scripts](../artifacts/gimp/riscv64/ON/logs.tar.gz) · [Build and RPM manifest](../artifacts/gimp/riscv64/ON/manifest.json) |

## RISC-V Python runtime dependencies

[Official RISC-V Python 3.15 provider index](../artifacts/gimp/runtime-support/official-python315/index.json) · [Actual provider capture script](../artifacts/gimp/scripts/capture-official-python-providers.py) · [python source/build manifest](../artifacts/gimp/runtime-support/official-python315/python/manifest.json) · [python-pygobject source/build manifest](../artifacts/gimp/runtime-support/official-python315/python-pygobject/manifest.json) · [libffi source/build manifest](../artifacts/gimp/runtime-support/official-python315/libffi/manifest.json).

The index binds matching runtime providers to the official target-build dependencies. Per-profile commands and results retain their normal DNF installation; the tested package inputs are unchanged.

## Matching Python ABI dependency closure

[Provider index](../artifacts/gimp/runtime-support/official-python315-closure/index.json) · [Actual capture script](../artifacts/gimp/scripts/capture-abi-closure.py) · [python source/build manifest](../artifacts/gimp/runtime-support/official-python315-closure/python/manifest.json) · [python-packaging source/build manifest](../artifacts/gimp/runtime-support/official-python315-closure/python-packaging/manifest.json) · [at-spi2-core source/build manifest](../artifacts/gimp/runtime-support/official-python315-closure/at-spi2-core/manifest.json).

The selected runtime uses matching official build dependencies through normal DNF transactions. Actual package inputs and installed tests remain unchanged.

<a id="executed-procedures"></a>

## Sphere and file-plug-in execution

The following links contain the actual dedicated runners and original process output. Readable commands, parameters and output remain in the two architecture documents.

| Architecture | tests | Scope | Actual scripts and invocation | Complete original output |
|---|---|---|---|---|
| x86_64 | OFF | Sphere | [gimp-runtime.py](../artifacts/gimp/x86_64/OFF/sphere/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/x86_64/OFF/sphere/gimp-api-case.py) · [config.json](../artifacts/gimp/x86_64/OFF/sphere/config.json) · [command.json](../artifacts/gimp/x86_64/OFF/sphere/command.json) | [sphere-three-scenes.log](../artifacts/gimp/x86_64/OFF/sphere/sphere-three-scenes.log.gz) |
| x86_64 | ON | Sphere | [gimp-runtime.py](../artifacts/gimp/x86_64/ON/sphere/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/x86_64/ON/sphere/gimp-api-case.py) · [config.json](../artifacts/gimp/x86_64/ON/sphere/config.json) · [command.json](../artifacts/gimp/x86_64/ON/sphere/command.json) | [sphere-three-scenes.log](../artifacts/gimp/x86_64/ON/sphere/sphere-three-scenes.log.gz) |
| x86_64 | ON | File plug-in and batch entries | [gimp-runtime.py](../artifacts/gimp/x86_64/ON/file-plugins/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/x86_64/ON/file-plugins/gimp-api-case.py) · [config.json](../artifacts/gimp/x86_64/ON/file-plugins/config.json) · [command.json](../artifacts/gimp/x86_64/ON/file-plugins/command.json) | [plugin-import.log](../artifacts/gimp/x86_64/ON/file-plugins/plugin-import.log.gz) · [plugin-export.log](../artifacts/gimp/x86_64/ON/file-plugins/plugin-export.log.gz) · [batch-import.log](../artifacts/gimp/x86_64/ON/file-plugins/batch-import.log.gz) · [batch-export.log](../artifacts/gimp/x86_64/ON/file-plugins/batch-export.log.gz) |
| riscv64 | OFF | Sphere | [gimp-runtime.py](../artifacts/gimp/riscv64/OFF/sphere/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/riscv64/OFF/sphere/gimp-api-case.py) · [config.json](../artifacts/gimp/riscv64/OFF/sphere/config.json) · [command.json](../artifacts/gimp/riscv64/OFF/sphere/command.json) | [sphere-three-scenes.log](../artifacts/gimp/riscv64/OFF/sphere/sphere-three-scenes.log.gz) |
| riscv64 | ON | Sphere | [gimp-runtime.py](../artifacts/gimp/riscv64/ON/sphere/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/riscv64/ON/sphere/gimp-api-case.py) · [config.json](../artifacts/gimp/riscv64/ON/sphere/config.json) · [command.json](../artifacts/gimp/riscv64/ON/sphere/command.json) | [sphere-three-scenes.log](../artifacts/gimp/riscv64/ON/sphere/sphere-three-scenes.log.gz) |
| riscv64 | ON | File plug-in and batch entries | [gimp-runtime.py](../artifacts/gimp/riscv64/ON/file-plugins/gimp-runtime.py) · [gimp-api-case.py](../artifacts/gimp/riscv64/ON/file-plugins/gimp-api-case.py) · [config.json](../artifacts/gimp/riscv64/ON/file-plugins/config.json) · [command.json](../artifacts/gimp/riscv64/ON/file-plugins/command.json) | [plugin-import.log](../artifacts/gimp/riscv64/ON/file-plugins/plugin-import.log.gz) · [plugin-export.log](../artifacts/gimp/riscv64/ON/file-plugins/plugin-export.log.gz) · [batch-import.log](../artifacts/gimp/riscv64/ON/file-plugins/batch-import.log.gz) · [batch-export.log](../artifacts/gimp/riscv64/ON/file-plugins/batch-export.log.gz) |

The Sphere process results are followed by the PNG numerical and visual checks linked with each rendered scene.

## Source, environment and hashes

[PR source and SPEC checksum](../artifacts/gimp/source.json).

x86_64: [host-before.json](../artifacts/gimp/x86_64/environment/host-before.json) · [baseline-rpm-audit.json](../artifacts/gimp/x86_64/environment/baseline-rpm-audit.json).

riscv64: [preflight.json](../artifacts/gimp/riscv64/environment/preflight.json) · [baseline-probe.json](../artifacts/gimp/riscv64/environment/baseline-probe.json) · [hardware.json](../artifacts/gimp/riscv64/environment/hardware.json) · [hardware-firmware.json](../artifacts/gimp/riscv64/environment/hardware-firmware.json).

The build manifests identify the RPMs used for each configuration.
