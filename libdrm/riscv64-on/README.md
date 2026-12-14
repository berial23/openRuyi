# libdrm 2.4.134 — riscv64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| PASS | PASS | PASS | PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required |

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
| Hardware prerequisites missing | 1 | No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| Hardware prerequisites missing | 3 | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| Hardware prerequisites missing | 3 | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| Manual interaction required | 1 | Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration. |
| Hardware prerequisites missing | 7 | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| Hardware prerequisites missing | 1 | The accessible vmwgfx card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target. |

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
  /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201on.riscv64.rpm
```

Exit: **0**.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 MiB/s |  23.4 MiB |  00m01s
Repositories loaded.
Package             Arch    Version                        Repository        Size
Installing:
 libdrm             riscv64 0:2.4.134-3.1.nor.it20261201on @commandline 945.7 KiB
Installing dependencies:
 hwdata             noarch  0:0.407-9.11.or                Base           9.9 MiB
--------------------------------------------------------------------------------
[6/6] Total                             100% |  10.6 MiB/s |   2.4 MiB |  00m00s
Running transaction
[1/9] Verify package files              100% | 466.0   B/s |   7.0   B |  00m00s
[2/9] Prepare transaction               100% | 145.0   B/s |   7.0   B |  00m00s
[3/9] Installing libpkgconf8-0:3.0.11-9 100% |   5.1 MiB/s | 103.5 KiB |  00m00s
[4/9] Installing pkgconf-0:3.0.11-9.1.o 100% |   7.8 MiB/s | 207.5 KiB |  00m00s
[5/9] Installing pkgconf-m4-0:3.0.11-9. 100% |   1.0 MiB/s |  15.1 KiB |  00m00s
[6/9] Installing pkgconf-pkg-config-0:3 100% | 100.0 KiB/s |   2.2 KiB |  00m00s
[7/9] Installing hwdata-0:0.407-9.11.or 100% | 157.3 MiB/s |   9.9 MiB |  00m00s
[8/9] Installing libpciaccess-0:0.18-5. 100% |   1.5 MiB/s |  40.0 KiB |  00m00s
[9/9] Installing libdrm-0:2.4.134-3.1.n 100% |  10.6 KiB/s | 951.5 KiB |  01m29s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```
### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Exit: **0**.

```text
libdrm load OK
```

[Complete installation, dependency, ownership and fixture command ledger](commands.md).
<a id="test-results"></a>

## Installed test results

15 hardware prerequisites missing; 3 passed; 1 manual interaction required. [Every command, parameter, output and explanation](tests.md).

<a id="files"></a>

## Installed test files

19 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>base-harness.py</code> | Shared RPM installation, ownership checks and process execution functions. | [View saved file](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/scripts/base-harness.py) |
| <code>command.json</code> | Recorded container invocation, image, permissions and mounts. | [View saved file](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/scripts/command.json) |
| <code>config.json</code> | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. | [View saved file](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/scripts/config.json) |
| <code>harness.py</code> | Performs this profile’s installation, file checks, smoke commands and installed-test execution. | [View saved file](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/scripts/harness.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>66bf3b1dccf5cfe230ce96bd406a67393af82d64</code>
- SPEC SHA256: <code>376591e882d15085e4fd810f194a218c9b93ed6dd3a149b05ff25c9622a452cf</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2099](https://github.com/openRuyi-Project/openRuyi/pull/2099)
- PR head checked for this documentation: <code>fc22ac1a4561443d22af57972facd005439bad05</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|
| <code>libdrm-2.4.134-3.1.nor.it20261201on.riscv64</code> | <code>23ddeb3ae26ec0c6697584e8399971d32c97fe7dc6f8c6bf31f2cbbebe867f1a</code> |

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/build-logs.tar.gz)
- [Original installation output](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/installation.log)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/742b4940f1802e8af6c1fb1390ee026b5417c00b/libdrm/riscv64-on/results.json)
