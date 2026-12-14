# dbus 1.16.6 — riscv64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 14 passed with upstream skips; 6 skipped by upstream; 43 passed; 1 manual interaction required; 1 failed |

| Read this section | What it shows |
|---|---|
| [Build details](build.md) | Actual build command/method, outcome, check output and build failure if any |
| [Installation / smoke commands](commands.md) | Exact installation, ownership, dependency, fixture and smoke commands with exit status and key output |
| [Every installed test file](files.md) | Complete named file lists, ownership, permissions, roles, and test-entry links |
| [Every test command and result](tests.md) | Commands, arguments, execution status, output, and failure/skip/prerequisite reasons |
| [Archive file guide](artifact-guide.md) | Meaning of every file in the retained original archive; downloading is optional |

<a id="failure-explanations"></a>

## Failure and prerequisite explanations

- [<code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code>](tests-fail.md#entry-1): ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)

| Not-executed / prerequisite group | Entries | Why |
|---|---:|---|
| Manual interaction required | 1 | Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required. |

Named entries, candidate commands and exact prerequisites are in [the complete result lists](tests.md).

## Test environment

| Item | Recorded value |
|---|---|
| Architecture | riscv64 |
| Test container | openRuyi Creek |
| Host | openRuyi Creek |
| Platform | SpacemiT K3 Pico-ITX |
| Kernel | Linux openruyi 7.3.4-2.0_561.1.or #1 SMP PREEMPT_DYNAMIC Wed Nov 11 12:08:11 UTC 2026 riscv64 GNU/Linux |
| Podman | 5.8.2 |
| Firmware | 2022.10-g1f3cd97b |

The exact container image, mounts, capabilities and isolation options are recorded in [the execution configuration](#scripts-and-files).
<a id="build"></a>

## Build

**PASS** — OBS. [Command, checks and output](build.md).

<a id="installation"></a>

## Installation, file checks and smoke

Installation: **PASS**. Test files: **PASS**. Smoke: **PASS**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.1.nor.it20261201on.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.1.nor.it20261201on.riscv64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  25.5 MiB/s |  36.1 MiB |  00m01s
Repositories loaded.
Package                   Arch    Version                       Repository        Size
Upgrading:
 systemd-libs             riscv64 0:262.2-29.2.or               Base           2.1 MiB
   replacing systemd-libs riscv64 0:261.1-25.2.or               Base           2.0 MiB
Installing:
[ 6/17] Installing systemd-sysusers-0:2 100% |   1.1 MiB/s |  65.5 KiB |  00m00s
[ 7/17] Installing mpfr-0:4.2.2-3.25.or 100% |   6.1 MiB/s | 501.0 KiB |  00m00s
[ 8/17] Installing gawk-0:5.4.0-7.9.or. 100% |  23.5 MiB/s |   3.0 MiB |  00m00s
[ 9/17] Installing audit-0:4.2.1-9.2.or 100% |  11.9 MiB/s | 941.4 KiB |  00m00s
[10/17] Installing dbus-broker-0:37-7.2 100% |   2.4 MiB/s | 209.6 KiB |  00m00s
[11/17] Installing systemd-pam-0:262.2- 100% |  26.3 MiB/s |   1.1 MiB |  00m00s
[12/17] Installing update-alternatives- 100% |   1.2 MiB/s |  57.9 KiB |  00m00s
[13/17] Installing systemd-0:262.2-29.2 100% |  10.8 MiB/s |  10.5 MiB |  00m01s
[14/17] Installing dbus-tools-0:1.16.6- 100% |   7.8 MiB/s | 385.6 KiB |  00m00s
[15/17] Installing dbus-0:1.16.6-1.1.no 100% |  18.2 MiB/s |   2.6 MiB |  00m00s
[16/17] Installing dbus-common-0:1.16.6 100% | 271.8 KiB/s |  19.6 KiB |  00m00s
[17/17] Removing systemd-libs-0:261.1-2 100% |  11.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```
### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

```text
method return time=1796963794.925589 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
   ]
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

14 passed with upstream skips; 6 skipped by upstream; 43 passed; 1 manual interaction required; 1 failed. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

238 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/config.json) |
| <code>fd-limits/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/fd-limits/base-harness.py) |
| <code>fd-limits/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/fd-limits/command.json) |
| <code>fd-limits/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/fd-limits/config.json) |
| <code>fd-limits/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/fd-limits/harness.py) |
| <code>fd-limits/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/fd-limits/request.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/harness.py) |
| <code>normal-thread-scenario/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/normal-thread-scenario/base-harness.py) |
| <code>normal-thread-scenario/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/normal-thread-scenario/command.json) |
| <code>normal-thread-scenario/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/normal-thread-scenario/config.json) |
| <code>normal-thread-scenario/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/normal-thread-scenario/harness.py) |
| <code>normal-thread-scenario/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/normal-thread-scenario/request.json) |
| <code>private-fixtures/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/private-fixtures/base-harness.py) |
| <code>private-fixtures/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/private-fixtures/command.json) |
| <code>private-fixtures/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/private-fixtures/config.json) |
| <code>private-fixtures/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/private-fixtures/harness.py) |
| <code>private-fixtures/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/private-fixtures/request.json) |
| <code>privileged-cases/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/privileged-cases/base-harness.py) |
| <code>privileged-cases/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/privileged-cases/command.json) |
| <code>privileged-cases/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/privileged-cases/config.json) |
| <code>privileged-cases/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/privileged-cases/harness.py) |
| <code>privileged-cases/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/scripts/privileged-cases/request.json) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>15b70e2bde11d2b505b111a9f9139427e517990a</code>
- SPEC SHA256: <code>2aba7efdebf532e8601b4e6026d047ec038637d3a7ef04b59866e38d92d9e824</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2002](https://github.com/openRuyi-Project/openRuyi/pull/2002)
- PR head checked for this documentation: <code>773e40a2ce5cfe6d54b14248ad3289f1d224825e</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>dbus-1.16.6-1.1.nor.it20261201on.riscv64</code> | <code>1f3e12433568da2ba1727ce8ea3b9bbd19119a23d3e1b8216b777349950477a5</code> |
| <code>dbus-common-1.16.6-1.1.nor.it20261201on.noarch</code> | <code>44b2655b1dfafb0be8952598938da4c6aa45b513f4391d00f2d78475851b5286</code> |
| <code>dbus-tools-1.16.6-1.1.nor.it20261201on.riscv64</code> | <code>df090448ee2ee832a91a6add5dec97bc8175bf7c68580fc99987a9605d3dafad</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/riscv64-on/results.json)
