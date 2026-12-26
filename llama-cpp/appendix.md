# llama-cpp · Scripts and logs

[Package](README.md) · [OBS package](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/llama-cpp)

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `f08063d5ec`. The PR still points to `ee4af27a34`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/llama-cpp/README.md)

| Configuration | OBS | Evidence |
|---|---|---|
| [x86_64 OFF](x86_64-commands-and-output.md#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/llama-cpp/_log?nostream=1) | [Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz) |
| [x86_64 ON](x86_64-commands-and-output.md#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/llama-cpp/_log?nostream=1) | [Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz) · [Context run](evidence/extra-llama-args.tar.gz) · [FP8 run](evidence/extra-llama-dense.tar.gz) · [Sampling run](evidence/extra-llama-spec.tar.gz) |
| [x86_64 ROCm OFF](x86_64-commands-and-output.md#rocm-x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/llama-cpp:rocm/_log?nostream=1) | [Build log](evidence/rocm-x86_64-off-build.log.gz) |
| [x86_64 ROCm ON](x86_64-commands-and-output.md#rocm-x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/llama-cpp:rocm/_log?nostream=1) | [Build log](evidence/rocm-x86_64-on-build.log.gz) |
| [riscv64 OFF](riscv64-commands-and-output.md#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/llama-cpp/_log?nostream=1) | [Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz) |
| [riscv64 ON](riscv64-commands-and-output.md#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/llama-cpp/_log?nostream=1) | [Build log](evidence/riscv64-on-build.log.gz) |
| [riscv64 ROCm OFF](riscv64-commands-and-output.md#rocm-riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/llama-cpp:rocm/_log?nostream=1) | [Build log](evidence/rocm-riscv64-off-build.log.gz) · [Run archive](evidence/rocm-riscv64-off-run.tar.gz) · [install.log](evidence/rocm-riscv64-off-install.log.gz) · [container.log](evidence/rocm-riscv64-off-container.log.gz) |
| [riscv64 ROCm ON](riscv64-commands-and-output.md#rocm-riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/llama-cpp:rocm/_log?nostream=1) | [Build log](evidence/rocm-riscv64-on-build.log.gz) |

Build logs use gzip. Run archives contain the scripts, configuration, transactions, exits and logs. The default working directory is `/tmp/tester`.
