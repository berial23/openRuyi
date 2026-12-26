# mariadb 11.8.10 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/mariadb)

Check installation of the database test suite and its client tools.

> **Rebased candidate · OBS revision 3.** These results cover the local candidate `f98f8807ef`. The PR still points to `131c900c83`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/mariadb/README.md)

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS failed](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/mariadb/_log?nostream=1) | NOT RUN | — | — | NOT RUN |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/mariadb/_log?nostream=1) | PASS | present | PASS | 2 entries (1 passed, 1 failed) · 19 cases (19 passed) |

OFF left ten manual pages unpackaged. ON installed successfully. The default MTR run stopped before the first case because the package excludes wsrep_sst_rsync. The SQL checks are a separate run.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 99.

**RPM found ten unpackaged manual pages for test clients. The OFF cleanup did not expand the file-list patterns.**

[Build log](evidence/riscv64-off-build.log.gz)

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 99.

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)

### Installed tests · ON

2 of 2 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>mariadb-test-run.pl</code>](#on-1) | FAIL | — | — |
| [<code>main (19 SQL cases)</code>](#on-2) | PASS | 19 | 19 passed |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "HOME": "/tmp/tester",
  "LANG": "C",
  "LC_ALL": "C",
  "LOGNAME": "tester",
  "USER": "tester"
}
```

</details>

<a id="on-1"></a>

### 1. mariadb-test-run.pl

**FAIL** · exit 1 · E1 · UID 2000 · <code>mariadb-test-run.log</code>

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=2 --force --retry=1 --vardir=/tmp/tester/mtr-var'
```

The default runner stopped before any case ran. Its wsrep check requires wsrep_sst_rsync, which the SPEC removes with the other Galera helpers.

<a id="on-2"></a>

### 2. main (19 SQL cases)

**PASS** · exit 0 · 19 MTR results · 19 passed · E1 · UID 2000 · <code>mtr-independent.log</code>

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=2 --force --retry=1 --vardir=/tmp/tester/independent-var --suite=main create alter_table insert select update delete truncate distinct order_by limit join group_by having subselect union view commit rollback show'
```

All 19 SQL checks passed. The wrapper expected a different summary string. MTR returned 0, with 19 pass lines and a matching final count. The default suite remains blocked.


| Case | Result | Purpose |
|---|---|---|
| <code>main.delete</code> | PASS | Remove matching rows. |
| <code>main.update</code> | PASS | Change existing rows and check their values. |
| <code>main.view</code> | PASS | Create and query views. |
| <code>main.union</code> | PASS | Combine query results. |
| <code>main.alter_table</code> | PASS | Change a table definition and verify the result. |
| <code>main.commit</code> | PASS | Retain committed changes. |
| <code>main.distinct</code> | PASS | Eliminate duplicate rows. |
| <code>main.order_by</code> | PASS | Check the ordering of query results. |
| <code>main.group_by</code> | PASS | Group rows for aggregation. |
| <code>main.join</code> | PASS | Combine rows from related tables. |
| <code>main.subselect</code> | PASS | Evaluate nested queries. |
| <code>main.show</code> | PASS | Check the metadata returned by SHOW. |
| <code>main.truncate</code> | PASS | Empty a table with TRUNCATE. |
| <code>main.having</code> | PASS | Filter groups after aggregation. |
| <code>main.create</code> | PASS | Create tables and check their definitions. |
| <code>main.insert</code> | PASS | Insert new rows and check stored values. |
| <code>main.limit</code> | PASS | Apply limits and offsets to query results. |
| <code>main.rollback</code> | PASS | Undo uncommitted changes. |
| <code>main.select 'nm'</code> | PASS | Read rows and compare the returned data. |


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/mariadb-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-bench-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-client-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-errormessages-11.8.10-1.1.nor.it20261201on.noarch.rpm /bundle/rpms/mariadb-libs-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-test-11.8.10-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/mariadb-tools-11.8.10-1.1.nor.it20261201on.riscv64.rpm patch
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

**rpm-verify** · exit 0

```sh
rpm -V mariadb mariadb-bench mariadb-client mariadb-errormessages mariadb-libs mariadb-test mariadb-tools
```

**smoke-0** · exit 0

```sh
mariadb --version
```

</details>
