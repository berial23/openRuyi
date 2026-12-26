# mariadb 11.8.10 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/mariadb)

Check installation of the database test suite and its client tools.

> **Rebased candidate · OBS revision 3.** These results cover the local candidate `f98f8807ef`. The PR still points to `131c900c83`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/mariadb/README.md)

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS failed](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/mariadb/_log?nostream=1) | NOT RUN | — | — | NOT RUN |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/mariadb/_log?nostream=1) | PASS | IN PROGRESS | PENDING | IN PROGRESS |

Both OFF builds failed on the same ten manual pages. The ON results cover only the enabled test subpackage.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 99.

**RPM found ten unpackaged manual pages for test clients. The OFF cleanup did not expand the file-list patterns.**

[Build log](evidence/riscv64-off-build.log.gz)

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 99.

**Partial run. Pending entries are excluded from case counts.**

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/mariadb-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-bench-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-client-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-errormessages-11.8.10-1.1.nor.it20261201on.noarch.rpm /bundle/rpms/mariadb-libs-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-test-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-tools-11.8.10-1.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' mariadb mariadb-bench mariadb-client mariadb-errormessages mariadb-libs mariadb-test mariadb-tools
```

**dependency-check** · exit 0

```sh
dnf check
```

</details>
