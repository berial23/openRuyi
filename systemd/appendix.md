# systemd · Scripts and logs

[Package](README.md) · [OBS package](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/systemd)

> **Rebased candidate · OBS revision 7.** These results cover the local candidate `608192a683`. The PR still points to `5547d33a8b`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/systemd/README.md)

| Configuration | OBS | Evidence |
|---|---|---|
| [x86_64 OFF](x86_64-commands-and-output.md#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/systemd/_log?nostream=1) | [Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz) |
| [x86_64 ON](x86_64-commands-and-output.md#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/systemd/_log?nostream=1) | [Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz) |
| [riscv64 OFF](riscv64-commands-and-output.md#riscv64-off) | [OBS failed](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/systemd/_log?nostream=1) | [Build log](evidence/riscv64-off-build.log.gz) |
| [riscv64 ON](riscv64-commands-and-output.md#riscv64-on) | [OBS failed](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/systemd/_log?nostream=1) | [Build log](evidence/riscv64-on-build.log.gz) |

Build logs use gzip. Run archives contain the scripts, configuration, transactions, exits and logs. The default working directory is `/tmp/tester`.
