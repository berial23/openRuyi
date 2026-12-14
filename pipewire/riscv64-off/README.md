# pipewire 1.5.84 — riscv64 / tests OFF

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS_ABSENT | PASS | Tests OFF: optional files absent |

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

Installation: **PASS**. Test files: **PASS_ABSENT**. Smoke: **PASS**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/pipewire-jack-1.5.84-3.1.nor.it20261201off.riscv64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.2 MiB/s |  24.0 MiB |  00m01s
Repositories loaded.
Package                       Arch    Version                        Repository        Size
Upgrading:
 systemd-libs                 riscv64 0:262.2-29.2.or                Base           2.1 MiB
   replacing systemd-libs     riscv64 0:261.1-25.2.or                Base           2.0 MiB
Installing:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire.socket' → '/usr/lib/systemd/user/pipewire.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire-pulse.service' → '/usr/lib/systemd/user/pipewire-pulse.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire-pulse.socket' → '/usr/lib/systemd/user/pipewire-pulse.socket'.
>>> 
[116/117] Installing pipewire-jack-0:1. 100% |  26.9 MiB/s | 496.4 KiB |  00m00s
[117/117] Removing systemd-libs-0:261.1 100% |   1.0   B/s |  16.0   B |  00m08s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'pipewire' with GID 989.
>>> Creating user 'pipewire' (PipeWire System Daemon) with UID 989 and GID 989.
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```
### smoke-0

```sh
/usr/bin/pipewire --version
```

Exit: **0**.

```text
/usr/bin/pipewire
Compiled with libpipewire 1.5.84
Linked with libpipewire 1.5.84
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

No installed test entries recorded. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

0 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/harness.py) |
| <code>runtime-host-driver.py</code> | Runs fresh installation/test containers and records cleanup. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/runtime-host-driver.py) |
| <code>stage-runtime-rpms.py</code> | Stages the exact RPM files and checks their SHA256 values. | [View saved file](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/scripts/stage-runtime-rpms.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>bb74102b8a1c663f3171e134b67b050cd7f7e5db</code>
- SPEC SHA256: <code>225ccbed4686cbc623039f43c75fd2517683fe701daa45c798544a5b7b218cb1</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2102](https://github.com/openRuyi-Project/openRuyi/pull/2102)
- PR head checked for this documentation: <code>f7f02d924bb16cba6dcaebc03f9fd7c24c670314</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>pipewire-1.5.84-3.1.nor.it20261201off.riscv64</code> | <code>0abfd3d096e6de7c43cdf1f56c52d95d89112d7a3acb92299c2166ffc8840b5d</code> |
| <code>pipewire-jack-1.5.84-3.1.nor.it20261201off.riscv64</code> | <code>a6be33f98b10df47508cb7beaaa77db05e628e0474f1041633c4a8810852322d</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/0053765c166821021e925f3c638efc9b6d36f1c8/pipewire/riscv64-off/results.json)
