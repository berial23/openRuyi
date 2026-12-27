# mariadb · riscv64

**OFF · Build failed**

**ON · 2 entries (1 passed, 1 failed) · 19 cases (19 passed)**

*Scope · Proposed changes outside the current PR.*

OFF left ten test manual pages unpackaged. ON installed successfully. The default run stopped at the missing SST scripts. All 19 SQL cases passed.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "HOME": "/tmp/tester",
    "LANG": "C",
    "LC_ALL": "C",
    "USER": "tester",
    "LOGNAME": "tester"
  }
}
```

</details>

<a id="on-1"></a>

## 1. mariadb-test-run.pl · FAIL

Run the default MariaDB test suites.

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

The default runner stopped before any case ran. Its wsrep check requires wsrep_sst_rsync, which the SPEC removes with the other Galera helpers.

<a id="on-2"></a>

## 2. main (19 SQL cases) · 19 passed

```sh
sh -ec 'cd /usr/share/mariadb-test && exec perl ./mariadb-test-run.pl --parallel=2 --force --retry=1 --vardir=/tmp/tester/independent-var --suite=main create alter_table insert select update delete truncate distinct order_by limit join group_by having subselect union view commit rollback show'
```

<details>
<summary>Command output · exit 0</summary>

```text
Logging: ./mariadb-test-run.pl  --parallel=2 --force --retry=1 --vardir=/tmp/tester/independent-var --suite=main create alter_table insert select update delete truncate distinct order_by limit join group_by having subselect union view commit rollback show
VS config: 
vardir: /tmp/tester/independent-var
Removing old var directory...
Creating var directory '/tmp/tester/independent-var'...
Checking supported features...
MariaDB Version 11.8.10-MariaDB
 - SSL connections supported
Collecting tests...
Installing system database...

==============================================================================

TEST                                  WORKER RESULT   TIME (ms) or COMMENT
--------------------------------------------------------------------------

worker[02] Using MTR_BUILD_THREAD 301, with reserved ports 19030..19059
worker[01] Using MTR_BUILD_THREAD 300, with reserved ports 19000..19029
main.delete                              w2 [ pass ]    603
main.update                              w2 [ pass ]    865
main.view                                w1 [ pass ]   2512
main.union                               w1 [ pass ]    875
main.alter_table                         w2 [ pass ]   2422
main.commit                              w2 [ pass ]     71
main.distinct                            w2 [ pass ]    358
main.order_by                            w1 [ pass ]   3113
main.group_by                            w2 [ pass ]    615
main.join                                w2 [ pass ]   1016
main.subselect                           w2 [ pass ]   2451
main.show                                w2 [ pass ]     47
main.truncate                            w2 [ pass ]     27
main.having                              w2 [ pass ]    165
main.create                              w1 [ pass ]   5461
main.insert                              w2 [ pass ]    943
main.limit                               w1 [ pass ]     23
main.rollback                            w2 [ pass ]      5
main.select 'nm'                         w1 [ pass ]   2715
--------------------------------------------------------------------------
The servers were restarted 7 times
Spent 24.287 of 32 seconds executing testcases

Completed: All 19 tests were successful.

```

</details>

| Case | Purpose | Result |
|---|---|---|
| `main.delete` | Remove matching rows | PASS |
| `main.update` | Change existing rows and check their values | PASS |
| `main.view` | Create and query views | PASS |
| `main.union` | Combine query results | PASS |
| `main.alter_table` | Change a table definition and verify the result | PASS |
| `main.commit` | Retain committed changes | PASS |
| `main.distinct` | Eliminate duplicate rows | PASS |
| `main.order_by` | Check the ordering of query results | PASS |
| `main.group_by` | Group rows for aggregation | PASS |
| `main.join` | Combine rows from related tables | PASS |
| `main.subselect` | Evaluate nested queries | PASS |
| `main.show` | Check the metadata returned by SHOW | PASS |
| `main.truncate` | Empty a table with TRUNCATE | PASS |
| `main.having` | Filter groups after aggregation | PASS |
| `main.create` | Create tables and check their definitions | PASS |
| `main.insert` | Insert new rows and check stored values | PASS |
| `main.limit` | Apply limits and offsets to query results | PASS |
| `main.rollback` | Undo uncommitted changes | PASS |
| `main.select 'nm'` | Read rows and compare the returned data | PASS |
