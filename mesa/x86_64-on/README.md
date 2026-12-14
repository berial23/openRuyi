# mesa 26.3.1 — x86_64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 9 hardware prerequisites missing |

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
| Hardware prerequisites missing | 9 | Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. |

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
  /bundle/rpms/libgbm-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-dril-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-drirc-26.3.1-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/mesa-gallium-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-gl-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-gl-ext-headers-26.3.1-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/mesa-va-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-drivers-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-layers-26.3.1-1.nor.it20261211on.x86_64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  13.9 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package              Arch   Version                     Repository        Size
Installing:
 libgbm              x86_64 0:26.3.1-1.nor.it20261211on @commandline  22.1 KiB
 mesa-dril           x86_64 0:26.3.1-1.nor.it20261211on @commandline 118.9 KiB
 mesa-drirc          noarch 0:26.3.1-1.nor.it20261211on @commandline  82.1 KiB
[22/33] Installing libXxf86vm-0:1.1.6-7 100% | 533.3 KiB/s |  24.5 KiB |  00m00s
[23/33] Installing xcb-util-keysyms-0:0 100% |  69.5 KiB/s |  17.4 KiB |  00m00s
[24/33] Installing libpng-0:1.6.58-10.1 100% |  19.7 MiB/s | 241.6 KiB |  00m00s
[25/33] Installing libdisplay-info-0:0. 100% |  13.6 MiB/s | 278.3 KiB |  00m00s
[26/33] Installing lm_sensors-libs-0:3. 100% |   4.4 MiB/s |  89.6 KiB |  00m00s
[27/33] Installing mesa-gallium-0:26.3. 100% | 317.2 MiB/s |  43.8 MiB |  00m00s
[28/33] Installing mesa-gl-0:26.3.1-1.n 100% |  39.5 MiB/s | 970.1 KiB |  00m00s
[29/33] Installing mesa-dril-0:26.3.1-1 100% |   3.1 MiB/s | 126.3 KiB |  00m00s
[30/33] Installing mesa-va-0:26.3.1-1.n 100% |  37.8 KiB/s | 812.0   B |  00m00s
[31/33] Installing mesa-vulkan-drivers- 100% | 308.9 MiB/s | 116.8 MiB |  00m00s
[32/33] Installing mesa-vulkan-layers-0 100% |  65.3 MiB/s |   2.3 MiB |  00m00s
[33/33] Installing mesa-gl-ext-headers- 100% |  28.8 KiB/s |  21.9 KiB |  00m01s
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

9 hardware prerequisites missing. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

10 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/harness.py) |
| <code>native-build.py</code> | Builds the unchanged recipe and records build stages and outputs. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/native-build.py) |
| <code>native-host-driver.py</code> | Prepares matching build dependencies and runs the OFF/ON native containers. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/native-host-driver.py) |
| <code>runtime-host-driver.py</code> | Runs fresh installation/test containers and records cleanup. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/runtime-host-driver.py) |
| <code>stage-runtime-rpms.py</code> | Stages the exact RPM files and checks their SHA256 values. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/scripts/stage-runtime-rpms.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>78a3c527b4561326d06fee310ec4cf1482487cec</code>
- SPEC SHA256: <code>798e96efc5669083cc03c89d410d76448c0ecd183589c5236955e08df6d955bb</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2100](https://github.com/openRuyi-Project/openRuyi/pull/2100)
- PR head checked for this documentation: <code>2545a548efc51ec89d49df9fd85a5f1f8bd09e67</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>libgbm-26.3.1-1.nor.it20261211on.x86_64</code> | <code>c5f129a05c9853e5f04a31e1e75c12ca73b6c10304812552257f0b56908e4194</code> |
| <code>mesa-dril-26.3.1-1.nor.it20261211on.x86_64</code> | <code>407cbe8f4eece3488e08fda5cc3198d610b2d0d673e1b6215967dc60c1ccbf1d</code> |
| <code>mesa-drirc-26.3.1-1.nor.it20261211on.noarch</code> | <code>34ac595e42791574c62fcca69c06b330bc80744f5ad731ac96df7d13634dd798</code> |
| <code>mesa-gallium-26.3.1-1.nor.it20261211on.x86_64</code> | <code>4709ca0a4834953ff090c5c95953aa240626d6b70d6084d4385591948b2671ca</code> |
| <code>mesa-gl-26.3.1-1.nor.it20261211on.x86_64</code> | <code>98efb7d638de4f01ee0463ac355cbb651d0d6934aed0da7f4173f6fa7b385635</code> |
| <code>mesa-gl-ext-headers-26.3.1-1.nor.it20261211on.noarch</code> | <code>5c322201020a7b0340125c117b5cf014a1a189863f5cf19adc4eb71a948680eb</code> |
| <code>mesa-va-26.3.1-1.nor.it20261211on.x86_64</code> | <code>843cbb3a5c5faed7711265d6da4e855ee8c7172c65b8e9fd8863bf8ab814e040</code> |
| <code>mesa-vulkan-drivers-26.3.1-1.nor.it20261211on.x86_64</code> | <code>b45404b85c9887678a10be883ee1045bb287bb916e7e272223415b268903061a</code> |
| <code>mesa-vulkan-layers-26.3.1-1.nor.it20261211on.x86_64</code> | <code>0414fd40d7a9f9fee2c4f5bcde7f975785cdea23e9b2ae78744cc196c0aedcb7</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/x86_64-on/results.json)
