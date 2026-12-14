# mesa 26.3.1 — riscv64 / tests OFF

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

**PASS** — native openRuyi container rpmbuild. [Command, checks and output](build.md).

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
  /bundle/rpms/libgbm-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-dril-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-drirc-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-gallium-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-gl-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-va-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-vulkan-layers-26.3.1-1.nor.it20261211off.riscv64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  21.6 MiB/s |  43.3 MiB |  00m02s
Repositories loaded.
Package              Arch    Version                      Repository        Size
Installing:
 libgbm              riscv64 0:26.3.1-1.nor.it20261211off @commandline  17.8 KiB
 mesa-dril           riscv64 0:26.3.1-1.nor.it20261211off @commandline 118.5 KiB
 mesa-drirc          noarch  0:26.3.1-1.nor.it20261211off @commandline  82.1 KiB
[23/34] Installing libXxf86vm-0:1.1.6-7 100% | 396.6 KiB/s |  20.2 KiB |  00m00s
[24/34] Installing xcb-util-keysyms-0:0 100% | 204.4 KiB/s |  13.1 KiB |  00m00s
[25/34] Installing libpng-0:1.6.58-10.8 100% |   2.4 MiB/s | 201.4 KiB |  00m00s
[26/34] Installing libdisplay-info-0:0. 100% |   3.0 MiB/s | 269.8 KiB |  00m00s
[27/34] Installing lm_sensors-libs-0:3. 100% | 924.1 KiB/s |  81.3 KiB |  00m00s
[28/34] Installing mesa-gallium-0:26.3. 100% | 156.4 MiB/s |  39.1 MiB |  00m00s
[29/34] Installing mesa-gl-0:26.3.1-1.n 100% |   9.5 MiB/s | 729.0 KiB |  00m00s
[30/34] Installing mesa-dril-0:26.3.1-1 100% |   1.7 MiB/s | 126.0 KiB |  00m00s
[31/34] Installing mesa-va-0:26.3.1-1.n 100% |  13.9 KiB/s | 812.0   B |  00m00s
[32/34] Installing mesa-vulkan-drivers- 100% | 232.5 MiB/s |  98.8 MiB |  00m00s
[33/34] Installing mesa-vulkan-layers-0 100% |  24.9 MiB/s |   2.1 MiB |  00m00s
[34/34] Installing mesa-gl-ext-headers- 100% |   1.9 KiB/s |  21.9 KiB |  00m12s
Warning: skipped OpenPGP checks for 9 packages from repository: @commandline
Complete!
```
### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

Exit: **0**.

```text
GBM/Mesa EGL/lavapipe load OK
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
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/harness.py) |
| <code>native-build.py</code> | Builds the unchanged recipe and records build stages and outputs. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/native-build.py) |
| <code>native-host-driver.py</code> | Prepares matching build dependencies and runs the OFF/ON native containers. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/native-host-driver.py) |
| <code>runtime-host-driver.py</code> | Runs fresh installation/test containers and records cleanup. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/runtime-host-driver.py) |
| <code>stage-runtime-rpms.py</code> | Stages the exact RPM files and checks their SHA256 values. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/scripts/stage-runtime-rpms.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>78a3c527b4561326d06fee310ec4cf1482487cec</code>
- SPEC SHA256: <code>798e96efc5669083cc03c89d410d76448c0ecd183589c5236955e08df6d955bb</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2100](https://github.com/openRuyi-Project/openRuyi/pull/2100)
- PR head checked for this documentation: <code>2545a548efc51ec89d49df9fd85a5f1f8bd09e67</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>libgbm-26.3.1-1.nor.it20261211off.riscv64</code> | <code>118e20f2dfc4e047710640cd7554e8e0ea2b29a42367c23247df521213341b3c</code> |
| <code>mesa-dril-26.3.1-1.nor.it20261211off.riscv64</code> | <code>d76687d99db3a4bd32770b5e0f0f763e8229a07d3b198a7716d003258b0cd3b0</code> |
| <code>mesa-drirc-26.3.1-1.nor.it20261211off.noarch</code> | <code>db0cf844dcbdcc4d838a6c6b10baf66a220fe0c2cc7819f30d8230a59ff107a2</code> |
| <code>mesa-gallium-26.3.1-1.nor.it20261211off.riscv64</code> | <code>24c984c8d1089388ae37177ae95986cf4474abfc610da96534b93e5a93f3683c</code> |
| <code>mesa-gl-26.3.1-1.nor.it20261211off.riscv64</code> | <code>50140ae06184fabcf6fb3449d230cdadeb038c23731817204a8523402fb84b9c</code> |
| <code>mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch</code> | <code>d00f4664e2096f6e371ff2747f7d3623a3654af281357158fae9372878e71870</code> |
| <code>mesa-va-26.3.1-1.nor.it20261211off.riscv64</code> | <code>30f89d0e815c65aabd5dca3f498c4727186dc00a43f46846696ba834169569c6</code> |
| <code>mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.riscv64</code> | <code>29da4b030516de81918fd73ccf6081b23c57b41f07b33ba3e69c9e58b4ee28d7</code> |
| <code>mesa-vulkan-layers-26.3.1-1.nor.it20261211off.riscv64</code> | <code>75b016e479d85f70e9c76b32de53e4b2fa0508e07a8f2db6c09f477860106c71</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-off/results.json)
