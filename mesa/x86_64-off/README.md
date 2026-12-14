# mesa 26.3.1 — x86_64 / tests OFF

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
  /bundle/rpms/libgbm-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-dril-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-drirc-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-gallium-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-gl-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-va-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-layers-26.3.1-1.nor.it20261211off.x86_64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.3 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package              Arch   Version                      Repository        Size
Installing:
 libgbm              x86_64 0:26.3.1-1.nor.it20261211off @commandline  22.1 KiB
 mesa-dril           x86_64 0:26.3.1-1.nor.it20261211off @commandline 118.9 KiB
 mesa-drirc          noarch 0:26.3.1-1.nor.it20261211off @commandline  82.1 KiB
[22/33] Installing libXxf86vm-0:1.1.6-7 100% | 545.1 KiB/s |  24.5 KiB |  00m00s
[23/33] Installing xcb-util-keysyms-0:0 100% |  67.9 KiB/s |  17.4 KiB |  00m00s
[24/33] Installing libpng-0:1.6.58-10.1 100% |   9.8 MiB/s | 241.6 KiB |  00m00s
[25/33] Installing libdisplay-info-0:0. 100% |  12.4 MiB/s | 278.3 KiB |  00m00s
[26/33] Installing lm_sensors-libs-0:3. 100% |   4.0 MiB/s |  89.6 KiB |  00m00s
[27/33] Installing mesa-gallium-0:26.3. 100% | 142.6 MiB/s |  43.8 MiB |  00m00s
[28/33] Installing mesa-gl-0:26.3.1-1.n 100% |  26.3 MiB/s | 970.1 KiB |  00m00s
[29/33] Installing mesa-dril-0:26.3.1-1 100% |   4.4 MiB/s | 126.3 KiB |  00m00s
[30/33] Installing mesa-va-0:26.3.1-1.n 100% |  49.6 KiB/s | 812.0   B |  00m00s
[31/33] Installing mesa-vulkan-drivers- 100% | 188.4 MiB/s | 107.0 MiB |  00m01s
[32/33] Installing mesa-vulkan-layers-0 100% |  40.8 MiB/s |   2.3 MiB |  00m00s
[33/33] Installing mesa-gl-ext-headers- 100% |  30.6 KiB/s |  21.9 KiB |  00m01s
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
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/harness.py) |
| <code>native-build.py</code> | Builds the unchanged recipe and records build stages and outputs. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/native-build.py) |
| <code>native-host-driver.py</code> | Prepares matching build dependencies and runs the OFF/ON native containers. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/native-host-driver.py) |
| <code>runtime-host-driver.py</code> | Runs fresh installation/test containers and records cleanup. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/runtime-host-driver.py) |
| <code>stage-runtime-rpms.py</code> | Stages the exact RPM files and checks their SHA256 values. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/scripts/stage-runtime-rpms.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>78a3c527b4561326d06fee310ec4cf1482487cec</code>
- SPEC SHA256: <code>798e96efc5669083cc03c89d410d76448c0ecd183589c5236955e08df6d955bb</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2100](https://github.com/openRuyi-Project/openRuyi/pull/2100)
- PR head checked for this documentation: <code>2545a548efc51ec89d49df9fd85a5f1f8bd09e67</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>libgbm-26.3.1-1.nor.it20261211off.x86_64</code> | <code>bc13689af5821ec4db77be9bfb5a2e9e6efd30ec625f8949376b24e39584a3a3</code> |
| <code>mesa-dril-26.3.1-1.nor.it20261211off.x86_64</code> | <code>65a158eddeb7ac641aac3addd102f438e31bfaeb69fa6d502f312e9f2b145dcd</code> |
| <code>mesa-drirc-26.3.1-1.nor.it20261211off.noarch</code> | <code>524e2edfa39ebcebcfe2d226383e36b4b2e409bdc325ade284e118a116216ec6</code> |
| <code>mesa-gallium-26.3.1-1.nor.it20261211off.x86_64</code> | <code>aadf9cea97c1955a53716010b7747ab03e1eceec5ce4df51294e016d32357b33</code> |
| <code>mesa-gl-26.3.1-1.nor.it20261211off.x86_64</code> | <code>6445e7e5b2cff2e32e4d46db512559d2a95d801481d64b481977d6fa1533b386</code> |
| <code>mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch</code> | <code>90f612aa0c3234919d21b3adb934c298c2d3acc536af739c2dcb746f7d54dd03</code> |
| <code>mesa-va-26.3.1-1.nor.it20261211off.x86_64</code> | <code>e6e3468f969bdcce417dbbe39695791cfd2a928b1b42f631c5925e8e61c53baa</code> |
| <code>mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.x86_64</code> | <code>bd0ff5b3a9b78eef3f9bc2a6f8bbcd290d2659e7fcf9fc96ea508ce331097777</code> |
| <code>mesa-vulkan-layers-26.3.1-1.nor.it20261211off.x86_64</code> | <code>c3b13cf8c71b87b6f70365641c8a1cbc8bbe207f4e29f7ff3c00b6c58844dfed</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-off/results.json)
