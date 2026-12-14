# rtkit 0.14 — riscv64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 1 passed |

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
  /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.riscv64.rpm \
  dbus-tools
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.4 MiB/s |  23.6 MiB |  00m01s
Repositories loaded.
Package                       Arch    Version                     Repository        Size
Upgrading:
 systemd-libs                 riscv64 0:262.2-29.2.or             Base           2.1 MiB
   replacing systemd-libs     riscv64 0:261.1-25.2.or             Base           2.0 MiB
Installing:
>>> Creating group 'polkitd' with GID 993.
>>> Creating user 'polkitd' (User for polkitd) with UID 993 and GID 993.
>>> 
[25/27] Installing polkit-0:126-8.1.or. 100% | 520.7 KiB/s | 457.7 KiB |  00m01s
>>> Running %pre scriptlet: rtkit-0:0.14-3.1.nor.it20261201on.riscv64
>>> Finished %pre scriptlet: rtkit-0:0.14-3.1.nor.it20261201on.riscv64
>>> Scriptlet output:
>>> Creating group 'rtkit' with GID 992.
>>> Creating user 'rtkit' (RealtimeKit) with UID 992 and GID 992.
[26/27] Installing rtkit-0:0.14-3.1.nor 100% |   1.2 MiB/s | 176.4 KiB |  00m00s
[27/27] Removing systemd-libs-0:261.1-2 100% |  19.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```
### smoke-0

```sh
/usr/bin/rtkitctl --version
```

Exit: **0**.

```text
rtkitctl 0.14
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

1 passed. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

1 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/harness.py) |
| <code>runtime-host-driver.py</code> | Runs fresh installation/test containers and records cleanup. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/runtime-host-driver.py) |
| <code>stage-runtime-rpms.py</code> | Stages the exact RPM files and checks their SHA256 values. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/scripts/stage-runtime-rpms.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>6aa0dc14de399866805b9841617a1cea6998689c</code>
- SPEC SHA256: <code>55e559acbbbb4ccd15efd4804228b4af29db06a3288f6f7b6a707c05116aa277</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2101](https://github.com/openRuyi-Project/openRuyi/pull/2101)
- PR head checked for this documentation: <code>b9c1785805d4fbdcf828088584d350690d6f94a4</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>rtkit-0.14-3.1.nor.it20261201on.riscv64</code> | <code>30bd68bf8ecfa7545c65ab985369cb780e769c3847f64f37ce5d0ff6de7a6202</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/rtkit/riscv64-on/results.json)
