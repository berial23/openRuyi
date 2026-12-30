# mariadb · Build and test evidence

[Package](README.md) · [OBS package](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/mariadb)

**MariaDB 11.8.10 · OBS revision 4**

Both configurations passed the build, installation, file and SQL rollback checks on x86_64 and riscv64. Each build passed all 99 CTest targets.

The tested package tree `2437e6f58f5acc34fdb54bb223314df6e3ac1ddb` matches [the MariaDB change](https://github.com/berial23/openRuyi/commit/c3efd5b3cf1ea6b4d3b018ae1ec694efd8a2f2fc).

## Historical evidence

The files below belong to [OBS revision 3](https://github.com/berial23/openRuyi/blob/919e34660dc82213fbac47ba6e9f8c608047d7ce/mariadb/appendix.md).

| Configuration | OBS | Evidence |
|---|---|---|
| x86_64 OFF | OBS failed | [Build log](evidence/x86_64-off-build.log.gz) |
| x86_64 ON | OBS pass | [Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz) |
| riscv64 OFF | OBS failed | [Build log](evidence/riscv64-off-build.log.gz) |
| riscv64 ON | OBS pass | [Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz) |

Build logs use gzip. Run archives contain the scripts, configuration, transactions, exits and logs. The default working directory is `/tmp/tester`.
