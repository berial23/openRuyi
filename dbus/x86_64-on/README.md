# dbus 1.16.6 — x86_64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 14 passed with upstream skips; 6 skipped by upstream; 44 passed; 1 manual interaction required |

| Read this section | What it shows |
|---|---|
| [Build details](build.md) | Actual build command/method, outcome, check output and build failure if any |
| [Installation / smoke commands](commands.md) | Exact installation, ownership, dependency, fixture and smoke commands with exit status and key output |
| [Every installed test file](files.md) | Complete named file lists, ownership, permissions, roles, and test-entry links |
| [Every test command and result](tests.md) | Commands, arguments, execution status, output, and failure/skip/prerequisite reasons |
| [Archive file guide](artifact-guide.md) | Meaning of every file in the retained original archive; downloading is optional |

<a id="failure-explanations"></a>

## Failure and prerequisite explanations

No failed installed-test entry was recorded for this profile.

| Not-executed / prerequisite group | Entries | Why |
|---|---:|---|
| Manual interaction required | 1 | Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required. |

Named entries, candidate commands and exact prerequisites are in [the complete result lists](tests.md).

## Test environment

| Item | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | Linux fedora 7.3.6-200.fc44.x86_64 #1 SMP PREEMPT_DYNAMIC Mon Nov 23 20:01:19 UTC 2026 x86_64 GNU/Linux |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

The exact container image, mounts, capabilities and isolation options are recorded in [the execution configuration](#scripts-and-files).
<a id="build"></a>

## Build

**PASS** — native openRuyi container rpmbuild. [Command, checks and output](build.md).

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
  /bundle/rpms/dbus-1.16.6-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.nor.it20261211on.x86_64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.0 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                   Arch   Version                     Repository              Size
Upgrading:
 systemd-libs             x86_64 0:262.2-29.5.or             Base                 2.4 MiB
   replacing systemd-libs x86_64 0:262.2-29.1.or             openruyi-bootstrap   2.4 MiB
Installing:
>>> Creating group 'systemd-journal' with GID 997.
>>> Creating group 'systemd-coredump' with GID 996.
>>> Creating user 'systemd-coredump' (systemd Core Dumper) with UID 996 and GID 996.
>>> Creating group 'systemd-imds' with GID 995.
>>> Creating user 'systemd-imds' (systemd Instance Metadata) with UID 995 and GID 995.
>>> Creating group 'systemd-oom' with GID 994.
>>> Creating user 'systemd-oom' (systemd Userspace OOM Killer) with UID 994 and GID 994.
>>> 
[14/17] Installing dbus-tools-0:1.16.6- 100% |  13.6 MiB/s | 361.8 KiB |  00m00s
[15/17] Installing dbus-0:1.16.6-1.nor. 100% |  15.7 MiB/s |   2.5 MiB |  00m00s
[16/17] Installing dbus-common-0:1.16.6 100% | 287.8 KiB/s |  19.6 KiB |  00m00s
[17/17] Removing systemd-libs-0:262.2-2 100% |  48.0   B/s |  14.0   B |  00m00s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```
### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

```text
method return time=1796963897.211454 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
   ]
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

14 passed with upstream skips; 6 skipped by upstream; 44 passed; 1 manual interaction required. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

238 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/config.json) |
| <code>fd-limits/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/fd-limits/base-harness.py) |
| <code>fd-limits/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/fd-limits/command.json) |
| <code>fd-limits/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/fd-limits/config.json) |
| <code>fd-limits/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/fd-limits/harness.py) |
| <code>fd-limits/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/fd-limits/request.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/harness.py) |
| <code>native-build-host-driver.py</code> | Execution helper/configuration for the recorded private fixture scenario. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/native-build-host-driver.py) |
| <code>native-build.py</code> | Builds the unchanged recipe and records build stages and outputs. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/native-build.py) |
| <code>private-fixtures/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/private-fixtures/base-harness.py) |
| <code>private-fixtures/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/private-fixtures/command.json) |
| <code>private-fixtures/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/private-fixtures/config.json) |
| <code>private-fixtures/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/private-fixtures/harness.py) |
| <code>private-fixtures/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/private-fixtures/request.json) |
| <code>privileged-cases/base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/privileged-cases/base-harness.py) |
| <code>privileged-cases/command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/privileged-cases/command.json) |
| <code>privileged-cases/config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/privileged-cases/config.json) |
| <code>privileged-cases/harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/privileged-cases/harness.py) |
| <code>privileged-cases/request.json</code> | Selects the private fixture scenario and installed entries used by this execution. | [View saved file](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/scripts/privileged-cases/request.json) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>15b70e2bde11d2b505b111a9f9139427e517990a</code>
- SPEC SHA256: <code>2aba7efdebf532e8601b4e6026d047ec038637d3a7ef04b59866e38d92d9e824</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2002](https://github.com/openRuyi-Project/openRuyi/pull/2002)
- PR head checked for this documentation: <code>773e40a2ce5cfe6d54b14248ad3289f1d224825e</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>dbus-1.16.6-1.nor.it20261211on.x86_64</code> | <code>d2c6f56c57a33299546b222304470937900997e9a7a4931749571ca5760347a9</code> |
| <code>dbus-common-1.16.6-1.nor.it20261211on.noarch</code> | <code>027d4b1a5d8c29ab23bc2827f4dec965c74317a3bb07e730905cf2e2d1eb3841</code> |
| <code>dbus-tools-1.16.6-1.nor.it20261211on.x86_64</code> | <code>81def504e9059cd9feed7153dbb4c0ac55f14c9a2128aa190f92317c7f3cee2d</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/9981ca465418b7e910e64939b695d5631baaed55/dbus/x86_64-on/results.json)
