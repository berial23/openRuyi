# mariadb · x86_64

**Installed tests** · Enabling `%bcond tests` sets `-DINSTALL_MYSQLTESTDIR=share/mariadb-test` and installs the test suite, runner and clients in `mariadb-test`.

| Arch | `%bcond tests` | Entries | Test scripts | Passed | Partial | Skipped | Disabled | Failed | Blocked |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – | – | – | – |
| x86_64 | 1 (on) | 2 | 8531 | 6278 | 127 | 1024 | 211 | 170 | 721 |
| riscv64 | 0 (off) | 0 | – | – | – | – | – | – | – |
| riscv64 | 1 (on) | 2 | 7233 | 5241 | 147 | 928 | 104 | 92 | 721 |

Both configurations passed installation and SQL rollback checks. With tests enabled, `test-connect-t` passed on both architectures. Most failures involved storage engines. Other failures affected authentication, TLS and replication.

Each installed `.test` script counts once. The MariaDB test runner (MTR) can run a script with several option combinations. A script fails if any combination fails. Partial means some combinations passed and the rest were skipped or disabled.

Six suites require `wsrep_sst_rsync`, which was unavailable in the Base repository. MTR stopped at `No SST scripts` during discovery. The totals include all 721 affected scripts per architecture as blocked.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<details>
<summary>Run settings</summary>

Commands start in `/tmp/tester` as `tester` (UID 2000). The default and connection commands inherit the container environment with these overrides.

```json
{
  "HOME": "/tmp/tester",
  "LANG": "C",
  "LC_ALL": "C",
  "USER": "tester",
  "LOGNAME": "tester"
}
```

Explicit MTR suites run in this environment.

```json
{
  "HOME": "/tmp/tester",
  "USER": "tester",
  "LOGNAME": "tester",
  "LANG": "C",
  "LC_ALL": "C",
  "PATH": "/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin",
  "TMPDIR": "/tmp/tester"
}
```

The SQL discovery overlay uses Base package `diffutils` and sets `MYSQL_TEST=/bundle/overlay-client.py`. All suites use the same candidate test payload.

</details>

<a id="on-1"></a>

## 1. mariadb-test-run.pl · 8531 test scripts · 170 failed · 721 blocked

### Default suite discovery · BLOCKED

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=2 --force --retry=1 --vardir=/tmp/tester/mtr-var'
```

<details>
<summary>Command output · exit 1</summary>

```text
Logging: ./mariadb-test-run.pl  --parallel=2 --force --retry=1 --vardir=/tmp/tester/mtr-var
VS config: 
vardir: /tmp/tester/mtr-var
Removing old var directory...
Creating var directory '/tmp/tester/mtr-var'...
Checking supported features...
MariaDB Version 11.8.10-MariaDB
 - SSL connections supported
 - binaries built with wsrep patch
mysql-test-run: *** ERROR: No SST scripts
```

</details>

The following suites were blocked by `No SST scripts`.

| Suite | Blocked scripts |
|---|---:|
| `galera` | 519 |
| `galera_3nodes` | 50 |
| `galera_3nodes_sr` | 17 |
| `galera_sr` | 102 |
| `wsrep` | 32 |
| `wsrep_info` | 1 |
| **Total** | 721 |

<a id="on-2"></a>

### Test scripts by suite

| Suite group | Test scripts | Passed | Partial | Skipped | Disabled | Failed | Blocked |
|---|---:|---:|---:|---:|---:|---:|---:|
| Core SQL | 1400 | 1195 | 1 | 194 | 6 | 4 | 0 |
| InnoDB and Aria | 678 | 462 | 23 | 189 | 4 | 0 | 0 |
| Replication and binary logging | 912 | 620 | 53 | 230 | 8 | 1 | 0 |
| System variables, Performance Schema and sys schema | 1309 | 1196 | 0 | 73 | 40 | 0 | 0 |
| SQL features, plugins and backup | 976 | 786 | 6 | 169 | 11 | 4 | 0 |
| Mroonga | 731 | 672 | 0 | 55 | 4 | 0 | 0 |
| RocksDB | 493 | 359 | 2 | 45 | 79 | 8 | 0 |
| Spider | 257 | 247 | 0 | 5 | 5 | 0 | 0 |
| Engine functions and transactions | 426 | 395 | 11 | 0 | 3 | 17 | 0 |
| Storage engine conformance | 121 | 0 | 31 | 0 | 12 | 78 | 0 |
| Authentication, connectors and data types | 461 | 336 | 0 | 33 | 39 | 53 | 0 |
| Large tests, Performance Schema stress and S3 | 30 | 0 | 0 | 25 | 0 | 5 | 0 |
| Runner self-tests | 10 | 10 | 0 | 0 | 0 | 0 | 0 |
| SQL discovery wrappers | 6 | 0 | 0 | 6 | 0 | 0 | 0 |
| SST suites | 721 | 0 | 0 | 0 | 0 | 0 | 721 |
| **Total** | 8531 | 6278 | 127 | 1024 | 211 | 170 | 721 |

MTR reports results per option combination. For example, `main/ssl_autoverify.test` failed with both `auto,unix` and `pem,unix`. The table counts one failed script.

<a id="run-01"></a>

### mariadb-test-run.pl · Core SQL · 1400 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=main- --xml-report=/tmp/tester/xml/run-01.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 5/1226 tests, 99.59% were successful.

Failing test(s): main.plugin_auth main.ssl_autoverify main.ssl_7937 main.ssl_system_ca
```

</details>

**Test scripts** · 1195 passed · 1 partial · 194 skipped · 6 disabled · 4 failed

<details>
<summary>Failed scripts · 4</summary>

| Test script | Observed failure |
| --- | --- |
| `main/plugin_auth.test` | The client could not load /usr/lib64/mysql/plugin/mysql_clear_password.so. |
| `main/ssl_7937.test` | The result length differed from the expected output. |
| `main/ssl_autoverify.test` | TLS server certificate verification failed. |
| `main/ssl_system_ca.test` | The result length differed from the expected output. |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 1 | Needs SSL library 'openssl_3_or_later' |
| Skipped | 78 | Requires debug build |
| Skipped | 39 | debug_sync is not available |
| Skipped | 21 | Test needs --big-test |
| Skipped | 14 | Need windows |
| Skipped | 8 | Need udf example |
| Skipped | 4 | Need ps-protocol |
| Skipped | 4 | Requires admin privileges |
| Skipped | 3 | Test needs MYSQL_FIX_PRIVILEGE_TABLES |
| Skipped | 3 | Test requires: 'lowercase2' |
| Skipped | 2 | Need a 32 bit timestamps |
| Skipped | 2 | Test need MYSQL_FIX_PRIVILEGE_TABLES |
| Skipped | 2 | Test requires: embedded server |
| Skipped | 1 | Need InnoDB plugin |
| Skipped | 1 | Need POSIX locale de_DE.iso88591 |
| Skipped | 1 | Need POSIX locale zh_CN.gbk |
| Skipped | 1 | Not tested with utf8 command line support |
| Skipped | 1 | Test needs Perl modules DBI and DBD::MariaDB |
| Skipped | 1 | Test needs mysqld built with --with-max-indexes=128 |
| Skipped | 1 | Test requires Connector/C with OpenSSL library |
| Skipped | 1 | Test requires no partitioning |
| Skipped | 1 | Test requires view-protocol |
| Skipped | 1 | Test requires: 'case_insensitive_file_system' |
| Skipped | 1 | Test requires: 'case_insensitive_fs' |
| Skipped | 1 | Test requires: ps-protocol enabled, other protocols disabled |
| Skipped | 1 | no or wrong openssl version |
| Skipped | 1 | no socat |
| Disabled | 1 | Bug#11748886 2010-11-15 mattiasj report already exists |
| Disabled | 1 | Bug#12561297 2011-05-14 Anitha Dependent on PB2 changes - eventum#41836 |
| Disabled | 1 | MDEV-6526 these files are not installed anymore |
| Disabled | 1 | cannot possibly work, depends on timing |
| Disabled | 1 | disabled in MariaDB (no TABLESPACE table attribute) |
| Disabled | 1 | open_files_limit check broken by MDEV-18360 |

</details>

<a id="run-02"></a>

### mariadb-test-run.pl · InnoDB and Aria · 678 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=innodb-,innodb_fts-,innodb_gis-,innodb_i_s-,innodb_zip-,maria- --xml-report=/tmp/tester/xml/run-02.xml'
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

```text
Completed: All 758 tests were successful.

254 tests were skipped, 66 by the test itself.
```

</details>

**Test scripts** · 462 passed · 23 partial · 189 skipped · 4 disabled

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 19 | Requires debug |
| Partial | 2 | Not tested |
| Partial | 1 | Needs provider_snappy plugin |
| Partial | 1 | Test requires InnoDB compiled with snappy |
| Skipped | 131 | Requires debug build |
| Skipped | 36 | Test needs --big-test |
| Skipped | 16 | debug_sync is not available |
| Skipped | 2 | Need windows |
| Skipped | 1 | Extra checkpoint 1 after 29363392 (29387413,29421190) |
| Skipped | 1 | Need InnoDB plugin |
| Skipped | 1 | Test needs character set 'UTF8_UNICODE_CI' |
| Skipped | 1 | Test requires: 'lowercase2' |
| Disabled | 2 | MDEV-15284 COUNT(&#42;) mismatch |
| Disabled | 1 | Can't be used when Aria is used for privilege tables |
| Disabled | 1 | MDEV-16269 CHECK TABLE reports wrong count |

</details>

<a id="run-03"></a>

### mariadb-test-run.pl · Replication and binary logging · 912 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=rpl-,multi_source-,binlog-,binlog_encryption- --xml-report=/tmp/tester/xml/run-03.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 3/1282 tests, 99.77% were successful.

Failing test(s): rpl.rpl_ssl1
```

</details>

**Test scripts** · 620 passed · 53 partial · 230 skipped · 8 disabled · 1 failed

<details>
<summary>Failed scripts · 1</summary>

| Test script | Observed failure |
| --- | --- |
| `suite/rpl/t/rpl_ssl1.test` | The replication I/O thread hit the error condition in wait_for_slave_param.inc during SSL startup. |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 38 | Neither MIXED nor STATEMENT binlog format |
| Partial | 14 | Neither MIXED nor ROW binlog format |
| Partial | 1 | Neither ROW nor STATEMENT binlog format |
| Skipped | 196 | Requires debug build |
| Skipped | 15 | debug_sync is not available |
| Skipped | 12 | Test needs --big-test |
| Skipped | 6 | Need udf example |
| Skipped | 1 | No SERVER_AUDIT2 plugin |
| Disabled | 1 | (2026-07-24) MDEV-34104: waits for MDEV-32020 |
| Disabled | 1 | MDEV-11092 |
| Disabled | 1 | MDEV-11323 - unspecified behavior for IO thread |
| Disabled | 1 | MDEV-11486 - sporadic failure in IO thread |
| Disabled | 1 | MDEV-11666 |
| Disabled | 1 | MDEV-5077 2013-09-27 svoj Cannot exchange partition with archive table |
| Disabled | 1 | disabled for now |
| Disabled | 1 | waits for MDEV-22374 fix |

</details>

<a id="run-04"></a>

### mariadb-test-run.pl · System variables, Performance Schema and sys schema · 1309 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=sys_vars-,perfschema-,sysschema- --xml-report=/tmp/tester/xml/run-04.xml'
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

```text
Completed: All 1218 tests were successful.

73 tests were skipped, 10 by the test itself.
```

</details>

**Test scripts** · 1196 passed · 73 skipped · 40 disabled

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Skipped | 60 | Requires debug build |
| Skipped | 5 | Need windows |
| Skipped | 3 | Test needs --big-test |
| Skipped | 1 | Need a 32 bit machine/binary |
| Skipped | 1 | Test requires: Binary must be built with NUMA support. |
| Skipped | 1 | Test requires: embedded server |
| Skipped | 1 | debug_sync is not available |
| Skipped | 1 | needs safemutex deadlock detector |
| Disabled | 20 | todo |
| Disabled | 6 | needs slave_relay_log_info |
| Disabled | 6 | todo? |
| Disabled | 2 | No reason reported by MTR. |
| Disabled | 1 | MDEV-11454 follow-up needed (unstable) |
| Disabled | 1 | MDEV-29822 perfschema specific and Windows specific problems. |
| Disabled | 1 | Nirbhay TODO: Fix the test |
| Disabled | 1 | needs to be updated for MariaDB gtids |
| Disabled | 1 | obsolete, see sysvars_&#42; tests |
| Disabled | 1 | why P_S filters out Com_&#42; variables? |

</details>

<a id="run-05"></a>

### mariadb-test-run.pl · SQL features, plugins and backup · 976 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=archive-,atomic-,client-,csv-,compat/oracle-,compat/mssql-,compat/maxdb-,encryption-,events-,federated-,funcs_1-,funcs_2-,gcol-,handler-,heap-,json-,mariabackup-,merge-,optimizer_unfixed_bugs-,parts-,plugins-,roles-,stress-,sql_sequence-,unit-,vcol-,versioning-,period- --xml-report=/tmp/tester/xml/run-05.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 4/1093 tests, 99.63% were successful.

Failing test(s): plugins.multiauth plugins.mdev38431 plugins.mdev38550 plugins.auth_ed25519
```

</details>

**Test scripts** · 786 passed · 6 partial · 169 skipped · 11 disabled · 4 failed

<details>
<summary>Failed scripts · 4</summary>

| Test script | Observed failure |
| --- | --- |
| `suite/plugins/t/auth_ed25519.test` | The client could not load /usr/lib64/mysql/plugin/client_ed25519.so. |
| `suite/plugins/t/mdev38431.test` | The client could not load /usr/lib64/mysql/plugin/mysql_clear_password.so. |
| `suite/plugins/t/mdev38550.test` | The client could not load /usr/lib64/mysql/plugin/mysql_clear_password.so. |
| `suite/plugins/t/multiauth.test` | The client could not load /usr/lib64/mysql/plugin/client_ed25519.so. |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 2 | "Needs provider_snappy plugin" |
| Partial | 1 | Needs provider_snappy plugin |
| Partial | 1 | Test requires: 'lowercase2' |
| Partial | 1 | client_ed25519 is not found or contains unresolved symbols |
| Partial | 1 | pk or unique only |
| Skipped | 98 | Requires debug build |
| Skipped | 24 | Test needs --big-test |
| Skipped | 15 | Test requires: embedded server |
| Skipped | 10 | debug_sync is not available |
| Skipped | 3 | Not run as user owning auth_pam_tool_dir |
| Skipped | 3 | Test requires: 'lowercase2' |
| Skipped | 2 | Need windows |
| Skipped | 2 | No CRACKLIB_PASSWORD_CHECK plugin |
| Skipped | 2 | Test requires: ps-protocol enabled, other protocols disabled |
| Skipped | 1 | "Needs provider_snappy plugin" |
| Skipped | 1 | MTR_FEEDBACK_PLUGIN is not set |
| Skipped | 1 | Need bug25714 test program |
| Skipped | 1 | Need udf example |
| Skipped | 1 | No auth_named_pipe plugin |
| Skipped | 1 | No dialog auth plugin |
| Skipped | 1 | No feedback plugin |
| Skipped | 1 | Only to be run with mtr --stress |
| Skipped | 1 | Test needs Perl modules DBI and DBD::MariaDB |
| Skipped | 1 | needs qpress executable in PATH |
| Disabled | 4 | MDEV-5077 2013-09-27 svoj Cannot exchange partition with archive table |
| Disabled | 2 | CAST() in partitioning function is currently not supported |
| Disabled | 1 | MDEV-26154 (error 194 "Tablespace is missing for a table") |
| Disabled | 1 | MDEV-26210 |
| Disabled | 1 | MDEV-29181 Constant failures "InnoDB: tried to purge non-delete-marked record in index" |
| Disabled | 1 | MDEV-29282 2022:-08-16 Igor Babaev |
| Disabled | 1 | Test is not predictable as it depends on precise timing. |

</details>

<a id="run-06"></a>

### mariadb-test-run.pl · Mroonga · 731 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=mroonga/storage-,mroonga/wrapper- --xml-report=/tmp/tester/xml/run-06.xml'
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

```text
Completed: All 672 tests were successful.

55 tests were skipped, 55 by the test itself.
```

</details>

**Test scripts** · 672 passed · 55 skipped · 4 disabled

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Skipped | 11 | This test is for MySQL version 5.7.x or later |
| Skipped | 10 | This test is for environment that doesn't have signed 64bit time_t |
| Skipped | 9 | This test requires plugin_register of Groonga. libgroonga embedded build doesn't support it. |
| Skipped | 8 | This test is not for STRICT_ALL_TABLES nor STRICT_TRANS_TABLES |
| Skipped | 6 | This test is for MySQL |
| Skipped | 2 | This test is for MySQL version 5.5.x |
| Skipped | 2 | This test is not for MariaDB 10.x |
| Skipped | 1 | "This test is too fragile." |
| Skipped | 1 | Need OS FreeBSD |
| Skipped | 1 | This test is for MariaDB version 10.0.x |
| Skipped | 1 | This test is for MySQL version 5.6.x |
| Skipped | 1 | This test is for libgroonga doesn't support lz4 |
| Skipped | 1 | This test is for libgroonga doesn't support zlib |
| Skipped | 1 | This test is for libgroonga supports zstd |
| Disabled | 2 | Bundled Mroonga does not support this test yet. |
| Disabled | 2 | Bundled Mroonga does not support token filter yet. |

</details>

<a id="run-07"></a>

### mariadb-test-run.pl · RocksDB · 493 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=rocksdb-,rocksdb_hotbackup-,rocksdb_rpl-,rocksdb_stress-,rocksdb_sys_vars- --xml-report=/tmp/tester/xml/run-07.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 9/582 tests, 98.45% were successful.
```

</details>

**Test scripts** · 359 passed · 2 partial · 45 skipped · 79 disabled · 8 failed

<details>
<summary>Failed scripts · 8</summary>

| Test script | Observed failure |
| --- | --- |
| `plugin/rocksdb/rocksdb/t/check_ignore_unknown_options.test` | mysqltest: At line 47: command "$MYSQLD_CMD --plugin_load=$HA_ROCKSDB_SO --rocksdb_ignore_unknown_options=0 --log-error=$error_log" failed with wrong error: 139 |
| `plugin/rocksdb/rocksdb_hotbackup/t/gtid.test` | Server startup rejected the --rocksdb option. |
| `plugin/rocksdb/rocksdb_hotbackup/t/slocket.test` | Server startup rejected the --rocksdb option. |
| `plugin/rocksdb/rocksdb_hotbackup/t/stream.test` | Server startup rejected the --rocksdb option. |
| `plugin/rocksdb/rocksdb_hotbackup/t/wdt.test` | Server startup rejected the --rocksdb option. |
| `plugin/rocksdb/rocksdb_hotbackup/t/xbstream.test` | MTR could not open suite/rocksdb_hotbackup/include/setup.inc. |
| `plugin/rocksdb/rocksdb_hotbackup/t/xbstream_direct.test` | MTR could not open suite/rocksdb_hotbackup/include/setup.inc. |
| `plugin/rocksdb/rocksdb_hotbackup/t/xbstream_socket.test` | Server startup rejected the --rocksdb option. |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 2 | Test requires write_committed policy |
| Skipped | 31 | Requires debug build |
| Skipped | 7 | Test needs --big-test |
| Skipped | 6 | debug_sync is not available |
| Skipped | 1 | Requires RocksDB to be built with ZStandard Compression support |
| Disabled | 6 | Didn't try with MariaDB, yet |
| Disabled | 4 | Read-Free replication is not supported |
| Disabled | 3 | Test that use RQG are disabled |
| Disabled | 3 | requires @@enable_blind_replace support |
| Disabled | 3 | stress test |
| Disabled | 2 | Client scipt seems to hang on terminal input in MariaDB |
| Disabled | 2 | MDEV-11735: MyRocks: Gap Lock detector support |
| Disabled | 2 | MariaDB doesn't support --slave-use-idempotent-for-recovery |
| Disabled | 2 | MariaDB doesnt support slave_exec_mode='SEMI_STRICT' |
| Disabled | 2 | MariaDB's mysqldump doesn't support --print-ordering-key |
| Disabled | 2 | MariaDB: Read-Free replication is not supported |
| Disabled | 2 | Not supported |
| Disabled | 2 | Query bypass is not supported |
| Disabled | 2 | unique_check_lag_threshold is not available in MariaDB |
| Disabled | 1 | Consistent read does not work on serializable |
| Disabled | 1 | DDL commands with HIGH_PRIORITY syntax are not in MariaDB |
| Disabled | 1 | Direct IO is not supported on all filesystems |
| Disabled | 1 | FORCE INDEX gives wrong count |
| Disabled | 1 | Fails on gcc 4.8 and before, MDEV-12433 |
| Disabled | 1 | Hangs on shutdown |
| Disabled | 1 | MDEV-11480 |
| Disabled | 1 | MDEV-11481 |
| Disabled | 1 | MDEV-12663 : rocksdb.compact_deletes times out and causes other tests to fail |
| Disabled | 1 | MDEV-13404 |
| Disabled | 1 | MDEV-14372: unstable testcase |
| Disabled | 1 | MDEV-14729 (also MDEV-14165 which was fixed): problem in the client |
| Disabled | 1 | MDEV-33781: rocksdb.locking_issues_case5_rc fails on amd64-windows-packages |
| Disabled | 1 | MDEV-33789: rocksdb.bloomfilter2 failed on amd64-debian-12-rocksdb |
| Disabled | 1 | MDEV-33866: rocksdb.write_sync fails on amd64-windows-packages |
| Disabled | 1 | MariaDB doesn't have --block_create_no_primary_key |
| Disabled | 1 | MariaDB doesn't support Shared/Explicit snapshots |
| Disabled | 1 | MariaDB doesn't support printing "RocksDB: Last MySQL Gtid UUID" into server stderr on startup |
| Disabled | 1 | MariaDB doesnt support SHOW ENGINE rocksdb TRANSACTION STATUS |
| Disabled | 1 | MariaDB doesnt support Skip Scan |
| Disabled | 1 | MariaRocks: @@rpl_skip_tx_api doesn't work, yet. |
| Disabled | 1 | MariaRocks: MariaDB doesnt support SHOW ENGINE rocksdb TRANSACTION STATUS |
| Disabled | 1 | MariaRocks: requires GTIDs |
| Disabled | 1 | Needs I_S.TABLE_STATISTICS.IO_WRITE_BYTES |
| Disabled | 1 | Needs SHOW ENGINE ROCKSDB TRANSACTION STATUS |
| Disabled | 1 | Needs fractional @@lock_wait_timeout |
| Disabled | 1 | Not supported in MariaDB |
| Disabled | 1 | Requires Percona Server's Non-flushing ANALYZE feature |
| Disabled | 1 | Requires connection attributes and detached sessions |
| Disabled | 1 | Requires read-free slave. |
| Disabled | 1 | Stress test |
| Disabled | 1 | Tests START TRANSACTION WITH CONSISTENT $ENGINE_NAME SNAPSHOT |
| Disabled | 1 | Upstream RocksDB bug https://github.com/facebook/mysql-5.6/issues/579 |
| Disabled | 1 | Uses log_column_names=ON feature which is only present in FB/MySQL |
| Disabled | 1 | requires @@binlog_error_action support |
| Disabled | 1 | requires @@enable_blind_replace support. |
| Disabled | 1 | requires @@rpl_skip_tx_api |
| Disabled | 1 | requires slave-gtid-info=optimized which is an FB/MySQL-only feature |
| Disabled | 1 | requires slave_check_before_image_consistency feature |
| Disabled | 1 | requires slave_gtid_info=optimized |
| Disabled | 1 | requires support for SHUTDOWN statement which calls exit(). |
| Disabled | 1 | result difference, update after MDEV-16746 is fixed |

</details>

<a id="run-08"></a>

### mariadb-test-run.pl · Spider · 257 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=spider-,spider/bg-,spider/bugfix-,spider/feature-,spider/regression/e1121-,spider/regression/e112122- --xml-report=/tmp/tester/xml/run-08.xml'
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

```text
Completed: All 497 tests were successful.

10 tests were skipped, 0 by the test itself.
```

</details>

**Test scripts** · 247 passed · 5 skipped · 5 disabled

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Skipped | 5 | Requires debug build |
| Disabled | 1 | MDEV-26045 |
| Disabled | 1 | MDEV-31138 |
| Disabled | 1 | MDEV-32046 |
| Disabled | 1 | MDEV-32997 |
| Disabled | 1 | MDEV-37787 |

</details>

<a id="run-09"></a>

### mariadb-test-run.pl · Engine functions and transactions · 426 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=engines/funcs-,engines/iuds-,engines/rr_trx- --xml-report=/tmp/tester/xml/run-09.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 19/1052 tests, 98.19% were successful.
```

</details>

**Test scripts** · 395 passed · 11 partial · 3 disabled · 17 failed

<details>
<summary>Failed scripts · 17</summary>

| Test script | Observed failure |
| --- | --- |
| `suite/engines/funcs/t/rpl_alter.test` | The result length differed from the expected output. |
| `suite/engines/rr_trx/t/init_innodb.test` | The server returned ER_PARSE_ERROR while creating the test procedure. |
| `suite/engines/rr_trx/t/rr_c_count_not_zero.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_c_stats.test` | Missing table test.statistics (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_i_40-44.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_id_3.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_id_900.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_insert_select_2.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_iud_rollback-multi-50.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_replace_7-8.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_s_select-uncommitted.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_sc_select-limit-nolimit_4.test` | The query recorder tried to increment or decrement a non-numeric value. |
| `suite/engines/rr_trx/t/rr_sc_select-same_2.test` | The query recorder tried to increment or decrement a non-numeric value. |
| `suite/engines/rr_trx/t/rr_sc_sum_total.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_u_10-19.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_u_10-19_nolimit.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |
| `suite/engines/rr_trx/t/rr_u_4.test` | Missing table test.t1 (ER_NO_SUCH_TABLE). |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 9 | Neither MIXED nor STATEMENT binlog format |
| Partial | 2 | Neither MIXED nor ROW binlog format |
| Disabled | 1 | Bug#50495 'Row size too large' for plugin, but works for built-in innodb &#91;ERROR&#93; InnoDB: Cannot add field &#96;c726&#96; in table &#96;test&#96;.&#96;t1&#96; because after adding it, the row size is 8135 which is greater than maximum allowed size (8126 bytes) for a record on index leaf page |
| Disabled | 1 | Bug#52283 Innodb reports extra warnings when SELECT/WHERE is performed using invalid value |
| Disabled | 1 | Bug#52824 + Bug#52283(in case of Innodb) |

</details>

<a id="run-10"></a>

### mariadb-test-run.pl · Storage engine conformance · 121 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=storage_engine-,storage_engine/parts-,storage_engine/trx- --xml-report=/tmp/tester/xml/run-10.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 218/388 tests, 43.81% were successful.
```

</details>

**Test scripts** · 31 partial · 12 disabled · 78 failed

<details>
<summary>Failed scripts · 78</summary>

| Test script | Observed failure |
| --- | --- |
| `suite/storage_engine/1st.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/alter_table.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/analyze_table.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/autoinc_vars.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/autoincrement.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/cache_index.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/check_table.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/checksum_table.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result differed from the expected output. |
| `suite/storage_engine/checksum_table_live.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result differed from the expected output. |
| `suite/storage_engine/col_opt_default.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/create_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/delete.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/delete_ignore.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/delete_quick.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/delete_with_keys.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/describe.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/foreign_keys.test` | The result length differed from the expected output. |
| `suite/storage_engine/fulltext_search.test` | The result length differed from the expected output. |
| `suite/storage_engine/index.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/index_enable_disable.test` | The result length differed from the expected output. |
| `suite/storage_engine/index_key_block_size.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/index_primary.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/index_type_btree.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/index_type_hash.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/insert.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/insert_with_keys.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/loaddata.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/misc.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/repair_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/replace.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/select.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/show_table_status.test` | The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_ai.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_avg_row_length.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_checksum.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_connection.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_data_dir.test` | The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_delay_key_write.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_index_dir.test` | The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_insert_method.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_key_block_size.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_max_rows.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_min_rows.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_pack_keys.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_password.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_row_format.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_opt_union.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_standard_opts.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/tbl_temporary.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/truncate_table.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_binary_indexes.test` | The result length differed from the expected output. |
| `suite/storage_engine/type_bit.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_bit_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_blob.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_blob_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_bool.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_char_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_date_time.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_date_time_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_enum.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_enum_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_fixed_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_float_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_int_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_set.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_set_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/type_text.test` | The result length differed from the expected output. Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/type_text_indexes.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. The result length differed from the expected output. |
| `suite/storage_engine/update.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/update_with_keys.test` | Server startup failed because latin1_bin is incompatible with utf8mb4. |
| `suite/storage_engine/parts/analyze_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/parts/checksum_table.test` | The result differed from the expected output. |
| `suite/storage_engine/parts/create_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/parts/repair_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/parts/truncate_table.test` | The result length differed from the expected output. |
| `suite/storage_engine/trx/cons_snapshot_serializable.test` | The result length differed from the expected output. |
| `suite/storage_engine/trx/level_repeatable_read.test` | The result length differed from the expected output. |
| `suite/storage_engine/trx/xa_recovery.test` | The result length differed from the expected output. |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Partial | 9 | Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 8 | Not supported · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 4 | InnoDB does not use table-level locking · Not supported · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 2 | MDEV-13148 - LOCK TABLE on RocksDB table fails with a bogus error message · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 2 | MDEV-13151 - Indeterministic results of multi-table update on RocksDB tables · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | InnoDB does not use table-level locking · MDEV-12885 - MDL_SHARED_READ_ONLY is taken instead of MDL_SHARED_READ · Not supported · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | MDEV-12880 - INSERT DELAYED is not detected as inapplicable to a table under lock · Not supported · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | MDEV-12882 - Assertion failure · MDEV-13148 - LOCK TABLE on RocksDB table fails with a bogus error message · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | MDEV-13148 - LOCK TABLE on RocksDB table fails with a bogus error message · MDEV-17145 (Unexpected ER_LOCK_WAIT_TIMEOUT) · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | MDEV-13153 - Assertion &#96;global_status_var.global_memory_used == 0' · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Partial | 1 | SHOW ENGINE produces different number of lines depending on previous tests · Storage engine under test is not defined, export ENGINE env variable or set it in define_engine.inc |
| Disabled | 11 | MDEV-10252 - Row count in 'out of range' warnings is off |
| Disabled | 1 | MDEV-9705 - Field type conversion warnings have changed to worse |

</details>

<a id="run-11"></a>

### mariadb-test-run.pl · Authentication, connectors and data types · 461 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=auth_gssapi-,connect-,disks-,duckdb-,func_test-,handlersocket-,jp-,metadata_lock_info-,mysql_sha2-,query_response_time-,sequence-,sphinx-,sql_discovery-,type_inet-,type_mysql_timestamp-,type_test-,type_uuid-,user_variables- --xml-report=/tmp/tester/xml/run-11.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 55/397 tests, 86.15% were successful.
```

</details>

**Test scripts** · 336 passed · 33 skipped · 39 disabled · 53 failed

<details>
<summary>Failed scripts · 53</summary>

| Test script | Observed failure |
| --- | --- |
| `plugin/auth_mysql_sha2/mysql_sha2/socket.test` | The client could not load /usr/lib64/mysql/plugin/caching_sha2_password.so. |
| `plugin/auth_mysql_sha2/mysql_sha2/ssl_auto.test` | The client could not load /usr/lib64/mysql/plugin/caching_sha2_password.so. |
| `plugin/auth_mysql_sha2/mysql_sha2/ssl_manual.test` | The client could not load /usr/lib64/mysql/plugin/caching_sha2_password.so. |
| `plugin/auth_mysql_sha2/mysql_sha2/tcp_nossl.test` | The client could not load /usr/lib64/mysql/plugin/caching_sha2_password.so. |
| `plugin/duckdb/duckdb/t/alter_duckdb_column.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/alter_duckdb_column_copy.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/batch_disconnect.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/batch_rollback.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/charset_and_collation.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/create_database_duckdb.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/create_table_column.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_join.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_ryow.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_ryow_dup.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_ryow_limit.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_union.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/cross_engine_where.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/decimal_high_precision.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/dml_delete.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/dml_update.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/drop_database.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_appender_allocator_flush_threshold.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_auto_increment.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_collate.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_cte.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_db_table_strconvert.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_default_expr.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_default_value_injection.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_identifier_escaping.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_monitor.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_require_primary_key.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_set_operation.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_sql_syntax.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_string_func.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_time_func.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/duckdb_uuid.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/feature_duckdb_data_type.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/ha_duckdb.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mdev_40379.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mdev_40651.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mdev_40957.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mdev_40957_rpl.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mdev_41208.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/mixed_dml.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/pushdown_rewrite.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/rpl_delete_no_uuid_default.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/rpl_dml.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/run_in_duckdb_access.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/select_for_update.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/set_wide_members.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/space_reclaim.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/streaming_select.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |
| `plugin/duckdb/duckdb/t/transaction.test` | Server startup failed while loading ha_duckdb.so (file unavailable). |

</details>

<details>
<summary>Reasons for partial, skipped and disabled results</summary>

| Result | Test scripts | Reason |
| --- | --- | --- |
| Skipped | 14 | Requires debug build |
| Skipped | 8 | Need windows |
| Skipped | 6 | No ODBC support |
| Skipped | 3 | Environment variable GSSAPI_SHORTNAME and GSSAPI_FULLNAME need to be set |
| Skipped | 2 | 'indexer' binary not found |
| Disabled | 6 | Need MongoDB running and its Java Driver installed |
| Disabled | 4 | Variable settings depend on machine configuration |
| Disabled | 3 | Need MongoDB running and its C Driver installed |
| Disabled | 1 | ACOS domain error in DuckDB |
| Disabled | 1 | ALTER COLUMN DROP DEFAULT not propagated to DuckDB |
| Disabled | 1 | AVG(VARCHAR) not supported in pushdown |
| Disabled | 1 | Bug MDEV-9844,10179,14214 03/01/2018 OB Option THREAD removed |
| Disabled | 1 | DEBUG sync points not implemented, timeout |
| Disabled | 1 | DuckDB temp/system schema conflict |
| Disabled | 1 | MySQL keyring_file not available in MariaDB |
| Disabled | 1 | TODO |
| Disabled | 1 | UDF digit-name schema quoting |
| Disabled | 1 | XA PREPARED state handling |
| Disabled | 1 | appender not invalidated after DDL in transaction |
| Disabled | 1 | cross-schema rename not supported |
| Disabled | 1 | decimal &gt;38 conversion fails |
| Disabled | 1 | decimal &gt;38 precision |
| Disabled | 1 | different output b/w major MariaDB versions |
| Disabled | 1 | duplicate key name on ignored indexes |
| Disabled | 1 | hangs on mariadbd-safe restart |
| Disabled | 1 | hex/binary literal comparison broken in pushdown |
| Disabled | 1 | hopelessly obsolete |
| Disabled | 1 | json_contains() not in DuckDB |
| Disabled | 1 | oct() not in DuckDB |
| Disabled | 1 | server crash on 64MB JSON |
| Disabled | 1 | server log warnings on cross-schema rename |
| Disabled | 1 | strict GROUP BY in DuckDB |
| Disabled | 1 | timezone propagation mismatch |
| Disabled | 1 | unsupported time functions |

</details>

<a id="run-12"></a>

### mariadb-test-run.pl · Large tests, Performance Schema stress and S3 · 30 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=large_tests-,perfschema_stress-,s3- --xml-report=/tmp/tester/xml/run-12.xml'
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

```text
Completed: Failed 7/7 tests, 0.00% were successful.

Failing test(s): perfschema_stress.setup perfschema_stress.modify perfschema_stress.read perfschema_stress.work large_tests.rpl_slave_net_timeout
```

</details>

**Test scripts** · 25 skipped · 5 failed

<details>
<summary>MTR option combinations and results</summary>

| Case | Purpose | Result |
| --- | --- | --- |
| `large_tests.alter_table` |  | Skipped · Test needs --big-test |
| `large_tests.lock_tables_big` |  | Skipped · Need open_files_limit to be greater than 6100 |
| `large_tests.maria_recover_encrypted` |  | Skipped · Requires debug build |
| `large_tests.rpl_slave_net_timeout 'mix'` |  | Failed · The result length differed from the expected output. |
| `large_tests.rpl_slave_net_timeout 'row'` |  | Failed · The result length differed from the expected output. |
| `large_tests.rpl_slave_net_timeout 'stmt'` |  | Failed · The result length differed from the expected output. |
| `perfschema_stress.modify` |  | Failed · MTR could not open include/force_myisam_default.inc. |
| `perfschema_stress.read` |  | Failed · MTR could not open include/force_myisam_default.inc. |
| `perfschema_stress.setup` |  | Failed · MTR could not open include/force_myisam_default.inc. |
| `perfschema_stress.work` |  | Failed · MTR could not open include/force_myisam_default.inc. |
| `s3.alter` | S3 storage | Skipped · Need S3 engine |
| `s3.alter2` | S3 storage | Skipped · Need S3 engine |
| `s3.amazon` | S3 storage | Skipped · Need S3 engine |
| `s3.arguments` | S3 storage | Skipped · Need S3 engine |
| `s3.backup` | S3 storage | Skipped · Need S3 engine |
| `s3.basic` | S3 storage | Skipped · Need S3 engine |
| `s3.clone` | S3 storage | Skipped · Need S3 engine |
| `s3.debug` | S3 storage | Skipped · Need S3 engine |
| `s3.discovery` | S3 storage | Skipped · Need S3 engine |
| `s3.encryption` | S3 storage | Skipped · Need S3 engine |
| `s3.innodb` | S3 storage | Skipped · Need S3 engine |
| `s3.mysqldump` | S3 storage | Skipped · Need S3 engine |
| `s3.no_s3` | S3 storage | Skipped · Need S3 engine |
| `s3.partition` | S3 storage | Skipped · Need S3 engine |
| `s3.partition_create_fail` | S3 storage | Skipped · Need S3 engine |
| `s3.partition_move` | S3 storage | Skipped · Need S3 engine |
| `s3.replication_delayed` | S3 storage | Skipped · Need S3 engine |
| `s3.replication_mixed` | S3 storage | Skipped · Need S3 engine |
| `s3.replication_partition` | S3 storage | Skipped · Need S3 engine |
| `s3.replication_stmt` | S3 storage | Skipped · Need S3 engine |
| `s3.select` | S3 storage | Skipped · Need S3 engine |
| `s3.unsupported` | S3 storage | Skipped · Need S3 engine |

</details>

<a id="run-13"></a>

### mariadb-test-run.pl · Runner self-tests · 10 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=mtr-,mtr2- --xml-report=/tmp/tester/xml/run-13.xml'
```

<details>
<summary>Command output · exit 0</summary>

```text
Logging: ./mariadb-test-run.pl  --parallel=4 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=mtr-,mtr2- --xml-report=/tmp/tester/xml/run-13.xml
VS config: 
vardir: /mtr/var
Checking leftover processes...
Removing old var directory...
Creating var directory '/mtr/var'...
Checking supported features...
MariaDB Version 11.8.10-MariaDB
 - SSL connections supported
Using suites: mtr-,mtr2-
Collecting tests...
Installing system database...

==============================================================================

TEST                                  WORKER RESULT   TIME (ms) or COMMENT
--------------------------------------------------------------------------

worker[01] Using MTR_BUILD_THREAD 300, with reserved ports 19000..19029
worker[03] Using MTR_BUILD_THREAD 302, with reserved ports 19060..19089
worker[02] Using MTR_BUILD_THREAD 301, with reserved ports 19030..19059
worker[04] Using MTR_BUILD_THREAD 303, with reserved ports 19090..19119
mtr.simple 'c1,s2'                       w4 [ pass ]      2
mtr.simple 'c1,s1'                       w3 [ pass ]      1
mtr2-heap.single '2nd'                   w1 [ pass ]      1
mtr2-heap.single '1st'                   w2 [ pass ]      1
mtr.test2 'c1'                           w4 [ pass ]      1
mtr-example.newcomb 'new'                w3 [ pass ]       
mtr-example.test2 'c2'                   w1 [ pass ]      1
mtr.simple 'c2,s2'                       w2 [ pass ]      2
mtr-example.over 'c2'                    w3 [ pass ]      1
mtr2-myisam.single '2nd'                 w1 [ pass ]       
mtr.simple 'c2,s1'                       w4 [ pass ]      1
mtr2.single '2nd'                        w2 [ pass ]      2
mtr.test2 'c2'                           w3 [ pass ]      1
mtr-example.simple 'c3o,s2'              w2 [ pass ]       
mtr2.single '1st'                        w1 [ pass ]       
mtr-example.test2 'c3o'                  w4 [ pass ]       
mtr-example.simple 'c3o,s1'              w3 [ pass ]       
mtr-example.over 'c3o'                   w2 [ pass ]       
mtr-example.self                         w1 [ pass ]      1
mtr.self                                 w4 [ pass ]       
mtr.testsh                               w3 [ pass ]      2
mtr.single                               w4 [ pass ]       
mtr.newcomb                              w3 [ pass ]      1
mtr.source                               w4 [ pass ]       
mtr-example.testsh                       w1 [ pass ]      1
mtr-example.source                       w2 [ pass ]      1
--------------------------------------------------------------------------
The servers were restarted 18 times
Spent 0.020 of 75 seconds executing testcases

Completed: All 26 tests were successful.

```

</details>

**Test scripts** · 10 passed

<details>
<summary>MTR option combinations and results</summary>

| Case | Purpose | Result |
| --- | --- | --- |
| `mtr-example.newcomb 'new'` | Runner self-tests | Passed |
| `mtr-example.over 'c2'` | Runner self-tests | Passed |
| `mtr-example.over 'c3o'` | Runner self-tests | Passed |
| `mtr-example.self` | Runner self-tests | Passed |
| `mtr-example.simple 'c3o,s1'` | Runner self-tests | Passed |
| `mtr-example.simple 'c3o,s2'` | Runner self-tests | Passed |
| `mtr-example.source` | Runner self-tests | Passed |
| `mtr-example.test2 'c2'` | Runner self-tests | Passed |
| `mtr-example.test2 'c3o'` | Runner self-tests | Passed |
| `mtr-example.testsh` | Runner self-tests | Passed |
| `mtr.newcomb` | Runner self-tests | Passed |
| `mtr.self` | Runner self-tests | Passed |
| `mtr.simple 'c1,s1'` | Runner self-tests | Passed |
| `mtr.simple 'c1,s2'` | Runner self-tests | Passed |
| `mtr.simple 'c2,s1'` | Runner self-tests | Passed |
| `mtr.simple 'c2,s2'` | Runner self-tests | Passed |
| `mtr.single` | Runner self-tests | Passed |
| `mtr.source` | Runner self-tests | Passed |
| `mtr.test2 'c1'` | Runner self-tests | Passed |
| `mtr.test2 'c2'` | Runner self-tests | Passed |
| `mtr.testsh` | Runner self-tests | Passed |
| `mtr2-heap.single '1st'` | Runner self-tests | Passed |
| `mtr2-heap.single '2nd'` | Runner self-tests | Passed |
| `mtr2-myisam.single '2nd'` | Runner self-tests | Passed |
| `mtr2.single '1st'` | Runner self-tests | Passed |
| `mtr2.single '2nd'` | Runner self-tests | Passed |

</details>

<a id="overlay"></a>

### mariadb-test-run.pl · SQL discovery wrappers · 6 test scripts

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=2 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=main main.create main.drop main.mdl_sync main.partition_disabled main.plugin main.rename --xml-report=/tmp/tester/xml/run-O01.xml'
```

<details>
<summary>Command output · exit 0</summary>

```text
Logging: ./mariadb-test-run.pl  --parallel=2 --force --retry=1 --max-test-fail=0 --max-save-core=0 --max-save-datadir=0 --suite-timeout=1440 --vardir=/mtr/var --suite=main main.create main.drop main.mdl_sync main.partition_disabled main.plugin main.rename --xml-report=/tmp/tester/xml/run-O01.xml
VS config: 
vardir: /mtr/var
Checking leftover processes...
Removing old var directory...
Creating var directory '/mtr/var'...
Checking supported features...
===========================================================
WARNING:The mysqltest binary is fetched from /bundle/overlay-client.py
===========================================================
MariaDB Version 11.8.10-MariaDB
 - SSL connections supported
Collecting tests...
Installing system database...

==============================================================================

TEST                                  WORKER RESULT   TIME (ms) or COMMENT
--------------------------------------------------------------------------

worker[02] Using MTR_BUILD_THREAD 300, with reserved ports 19000..19029
worker[01] Using MTR_BUILD_THREAD 301, with reserved ports 19030..19059
main.mdl_sync                            w2 [ skipped ]  Test requires test_sql_discovery engine
main.drop                                w1 [ skipped ]  Test requires test_sql_discovery engine
main.partition_disabled                  w2 [ skipped ]  Test requires test_sql_discovery engine
main.plugin                              w1 [ skipped ]  Test requires test_sql_discovery engine
main.create                              w2 [ skipped ]  Test requires test_sql_discovery engine
main.rename                              w1 [ skipped ]  Test requires test_sql_discovery engine
--------------------------------------------------------------------------
The servers were restarted 4 times
Spent 0.000 of 75 seconds executing testcases

Completed: All 0 tests were successful.

6 tests were skipped, 6 by the test itself.

```

</details>

**Test scripts** · 6 skipped

All six wrappers require the `test_sql_discovery` engine, which was inactive.

<details>
<summary>Overlay launcher · /bundle/overlay-client.py</summary>

```python
#!/usr/bin/python3
"""Use each installed SQL discovery wrapper as an overlay of its own main test."""
import json, os, sys
from pathlib import Path
root=Path('/usr/share/mariadb-test')
overlay=root/'plugin/test_sql_discovery/main'
args=sys.argv[1:]
for i,s in enumerate(args):
 if not s.startswith('--test-file='):continue
 test=Path(s.split('=',1)[1]).absolute()
 if test.parent!=root/'main' or test.stem not in {'create','drop','mdl_sync','partition_disabled','plugin','rename'}:continue
 file=overlay/'t'/test.name
 assert file.exists() and ('--source '+test.name) in file.read_text()
 assert '--record' not in args
 expected=next(x.split('=',1)[1] for x in args if x.startswith('--result-file='))
 assert Path(expected).absolute()==test.with_suffix('.result') and Path(expected).is_file()
 assert '--suite-dir='+str(root/'main')+'/' in args
 args[i]='--test-file='+str(file)
 args.append('--overlay-dir='+str(overlay)+'/')
 Path('/tmp/tester/xml/'+test.stem+'.json').write_text(json.dumps(args,indent=2))
 break
os.execv('/usr/bin/mariadb-test',['/usr/bin/mariadb-test']+args)
```

</details>

<details>
<summary>MTR option combinations and results</summary>

| Case | Purpose | Result |
| --- | --- | --- |
| `main.create` |  | Skipped · Test requires test_sql_discovery engine |
| `main.drop` |  | Skipped · Test requires test_sql_discovery engine |
| `main.mdl_sync` |  | Skipped · Test requires test_sql_discovery engine |
| `main.partition_disabled` | Table partitioning | Skipped · Test requires test_sql_discovery engine |
| `main.plugin` |  | Skipped · Test requires test_sql_discovery engine |
| `main.rename` |  | Skipped · Test requires test_sql_discovery engine |

</details>

<a id="connect"></a>

## 2. test-connect-t · PASS

```sh
sh /bundle/smoke.sh
```

<details>
<summary>Command output · exit 0</summary>

```text
Installing MariaDB/MySQL system tables in '/tmp/tester/smoke-db' ...
OK

To start mariadbd at boot time you have to copy
support-files/mariadb.service to the right place for your system


PLEASE REMEMBER TO SET A PASSWORD FOR THE MariaDB root USER !
To do so, start the server, then issue the following command:

'/usr/bin/mariadb-secure-installation'

which will also give you the option of removing the test
databases and anonymous user created by default.  This is
strongly recommended for production servers.

See the MariaDB Documentation at https://mariadb.com/docs

You can start the MariaDB daemon with:
cd '/usr' ; /usr/bin/mariadbd-safe --datadir='/tmp/tester/smoke-db'

You can test the MariaDB daemon with mariadb-test-run.pl
cd '/usr/share/mariadb-test' ; perl mariadb-test-run.pl

Please report any problems at https://mariadb.org/jira

The latest information about MariaDB is available at https://mariadb.org/.

Consider joining MariaDB's strong and vibrant community:
https://mariadb.org/get-involved/

Running /usr/bin/test-connect-t on private loopback 127.0.0.1:13316
test-connect-t exit=0
2026-12-30  2:37:08 0 [Note] Starting MariaDB 11.8.10-MariaDB source revision d04ba7c69bc7fa1719cfc4b8c6393a6d8529b755 server_uid WlPO1c2PcZioKfdzXdFuyMNbWZo= as process 125
2026-12-30  2:37:08 0 [Note] InnoDB: Compressed tables use zlib 1.3.1.zlib-ng
2026-12-30  2:37:08 0 [Note] InnoDB: Number of transaction pools: 1
2026-12-30  2:37:08 0 [Note] InnoDB: Using AVX512 instructions
2026-12-30  2:37:08 0 [Note] InnoDB: Using Linux native AIO
2026-12-30  2:37:08 0 [Note] InnoDB: innodb_buffer_pool_size_max=8388608m, innodb_buffer_pool_size=64m
2026-12-30  2:37:08 0 [Note] InnoDB: Completed initialization of buffer pool
2026-12-30  2:37:08 0 [Note] InnoDB: Buffered log writes (block size=512 bytes)
2026-12-30  2:37:08 0 [Note] InnoDB: End of log at LSN=45789
2026-12-30  2:37:08 0 [Note] InnoDB: Opened 3 undo tablespaces
2026-12-30  2:37:08 0 [Note] InnoDB: 128 rollback segments in 3 undo tablespaces are active.
2026-12-30  2:37:08 0 [Note] InnoDB: Setting file './ibtmp1' size to 12.000MiB. Physically writing the file full; Please wait ...
2026-12-30  2:37:08 0 [Note] InnoDB: File './ibtmp1' size is now 12.000MiB.
2026-12-30  2:37:08 0 [Note] InnoDB: log sequence number 45789; transaction id 14
2026-12-30  2:37:08 0 [Note] Plugin 'FEEDBACK' is disabled.
2026-12-30  2:37:08 0 [Note] Plugin 'wsrep-provider' is disabled.
2026-12-30  2:37:08 0 [Note] InnoDB: Loading buffer pool(s) from /tmp/tester/smoke-db/ib_buffer_pool
2026-12-30  2:37:08 0 [Note] InnoDB: Buffer pool(s) load completed at 261230  2:37:08
2026-12-30  2:37:08 0 [Note] Server socket created on IP: '127.0.0.1', port: '13316'.
2026-12-30  2:37:08 0 [Note] mariadbd: Event Scheduler: Loaded 0 events
2026-12-30  2:37:08 0 [Note] mariadbd: ready for connections.
Version: '11.8.10-MariaDB'  socket: '/tmp/tester/run/test.sock'  port: 13316  MariaDB package
2026-12-30  2:37:09 0 [Note] mariadbd (initiated by: root[root] @ localhost []): Normal shutdown
2026-12-30  2:37:09 0 [Note] InnoDB: FTS optimize thread exiting.
2026-12-30  2:37:09 0 [Note] InnoDB: Starting shutdown...
2026-12-30  2:37:09 0 [Note] InnoDB: Dumping buffer pool(s) to /tmp/tester/smoke-db/ib_buffer_pool
2026-12-30  2:37:09 0 [Note] InnoDB: Buffer pool(s) dump completed at 261230  2:37:09
2026-12-30  2:37:09 0 [Note] InnoDB: Removed temporary tablespace data file: "./ibtmp1"
2026-12-30  2:37:09 0 [Note] Shutdown completed; log sequence number 45789; transaction id 15
2026-12-30  2:37:09 0 [Note] mariadbd: Shutdown complete
```

</details>

<details>
<summary>Server setup and test command · /bundle/smoke.sh</summary>

```sh
set -eu
cd /tmp/tester
db=/tmp/tester/smoke-db
sock=/tmp/tester/run/test.sock
mariadb-install-db --no-defaults --basedir=/usr --datadir="$db" --auth-root-authentication-method=normal
mariadbd --no-defaults --datadir="$db" --socket="$sock" --pid-file=/tmp/tester/run/server.pid --bind-address=127.0.0.1 --port=13316 --log-error=/tmp/tester/server.log --innodb-buffer-pool-size=64M &
p=$!
finish_server() {
 if kill -0 "$p" 2>/dev/null; then kill -TERM "$p"; wait "$p" || true; fi
 cat /tmp/tester/server.log || true
}
trap finish_server EXIT
i=0
until mariadb-admin --no-defaults -uroot --protocol=SOCKET --socket="$sock" ping >/dev/null 2>&1; do
 kill -0 "$p"
 i=$((i+1))
 test "$i" -le 90
 sleep 1
done
export MYSQL_TEST_HOST=127.0.0.1 MASTER_MYPORT=13316 MYSQL_TEST_USER=root
printf 'Running /usr/bin/test-connect-t on private loopback %s:%s\n' "$MYSQL_TEST_HOST" "$MASTER_MYPORT"
/usr/bin/test-connect-t
echo 'test-connect-t exit=0'
mariadb-admin --no-defaults -uroot --protocol=SOCKET --socket="$sock" shutdown
wait "$p"
```

</details>

The connection test passed against the private server on `127.0.0.1:13316`. This standalone program is counted only under Entries.
