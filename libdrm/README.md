# libdrm 2.4.134 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for libdrm 2.4.134, disabled by default. RPMs were built and installed with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstall-test-programs` and the test-program file list in the main package. Existing `-Dtests=true` build-time checks remain enabled in both modes.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

[Results](#results) · [Findings](#findings) · [Environment](#environment) · [Installed files](#installed-files) · [Commands and results](#test-results)

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required |

<a id="findings"></a>

## Findings and limits

All four builds and installations passed. Each ON profile completed three CPU-only entries; 15 entries require compatible DRM/GPU devices and drivers, and the DRI3/X11 entry requires its manual display scenario. These prerequisites were unavailable in the isolated containers.

<a id="environment"></a>

## Environment

Fresh native openRuyi Creek containers were used for installation and runtime tests. Host package inventories were unchanged and the test containers were removed.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |
| Kernel | 7.3.6-200.fc44.x86_64 | 7.3.4-2.0_561.1.or |
| Podman | 5.8.9 | 5.8.2 |
| Firmware | VMW201.00V.21805430.B64.2305221830 | 2022.10-g1f3cd97b |

The riscv64 OFF/ON RPMs were built by OBS. The x86_64 OFF/ON RPMs used native openRuyi container builds from the identical committed SPEC and checksum-verified source: OBS could not resolve Meson's Python ABI 3.14 dependency because its x86_64 repository offered Python 3.15. The native builds ran normal `rpmbuild -ba` stages, including the existing build-time checks, with matching Python 3.14 dependencies.

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test program or descriptor | 19 | 19 | Independent test programs / installed test entries |

Helpers, data, descriptors and their executables are not counted as extra successful tests.

<details>
<summary>Both architectures: identical installed path lists — every installed file name</summary>

### Test program or descriptor (19)

```text
/usr/bin/amdgpu_stress
/usr/bin/drmdevice
/usr/bin/etnaviv_2d_test
/usr/bin/etnaviv_bo_cache_test
/usr/bin/etnaviv_cmd_stream_test
/usr/bin/exynos_fimg2d_event
/usr/bin/exynos_fimg2d_perf
/usr/bin/exynos_fimg2d_test
/usr/bin/modeprint
/usr/bin/modetest
/usr/bin/proptest
/usr/bin/tegra-gr2d-fill
/usr/bin/tegra-openclose
/usr/bin/tegra-syncpt-timeout
/usr/bin/tegra-syncpt-wait
/usr/bin/tegra-vic-blit
/usr/bin/tegra-vic-clear
/usr/bin/tegra-vic-flip
/usr/bin/vbltest
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

The exact commands and exit codes are retained below. OFF profiles verify the optional test payload is absent; ON profiles verify its complete file list, ownership and permissions.

<a id="x86_64-off"></a>

<details>
<summary>x86_64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211off' \
  --define \
  'bcond_override_default_tests 0' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/libdrm' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/libdrm/libdrm.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/libdrm-2.4.134-1.nor.it20261211off.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Exit: **0**.

</details>

<a id="x86_64-on"></a>

<details>
<summary>x86_64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/libdrm' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/libdrm/libdrm.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/libdrm-2.4.134-1.nor.it20261211on.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Exit: **0**.

</details>

<a id="riscv64-off"></a>

<details>
<summary>riscv64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201off.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Exit: **0**.

</details>

<a id="riscv64-on"></a>

<details>
<summary>riscv64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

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

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Exit: **0**.

</details>

<a id="test-results"></a>

## Installed-test commands and results

The complete command/result comparison remains below. **Individual command records, with all original output excerpts:** [x86_64: every command, argument and output](x86_64-commands-and-output.md) · [riscv64: every command, argument and output](riscv64-commands-and-output.md). These architecture logs include skipped and failed command/output records, attempted prerequisite-limited probes, and every unexecuted candidate command with its reason and explicit output status.

Successful commands and upstream skips are itemized below; full captured output is retained in the optional appendix.

The columns below contain the **actual recorded commands and arguments**, including per-command environment overrides. Commands under **not executed** are candidates, not executed tests. Exit 0 means command completion; the separate upstream-skip labels are preserved.

### PASS — 3 named entries

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/bin/drmdevice</code> | <code>/usr/bin/drmdevice</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/bin/modeprint</code> | x86_64: <code>/usr/bin/modeprint vmwgfx</code><br>riscv64: <code>/usr/bin/modeprint spacemit</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/bin/modetest</code> | x86_64: <code>/usr/bin/modetest -M vmwgfx -c</code><br>riscv64: <code>/usr/bin/modetest -M spacemit -c</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |

<details>
<summary>Hardware-limited — 15 named entries, including a recorded probe</summary>

**1 entries — prerequisite:** No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: AMD AMDGPU DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/amdgpu_stress</code> | <code>/usr/bin/amdgpu_stress</code> | NOT RUN: hardware | NOT RUN: hardware |

**3 entries — prerequisite:** No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: Vivante etnaviv DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/etnaviv_2d_test</code> | <code>/usr/bin/etnaviv_2d_test</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/etnaviv_bo_cache_test</code> | <code>/usr/bin/etnaviv_bo_cache_test</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/etnaviv_cmd_stream_test</code> | <code>/usr/bin/etnaviv_cmd_stream_test</code> | NOT RUN: hardware | NOT RUN: hardware |

**3 entries — prerequisite:** No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: Samsung Exynos FIMD/G2D DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/exynos_fimg2d_event</code> | <code>/usr/bin/exynos_fimg2d_event</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/exynos_fimg2d_perf</code> | <code>/usr/bin/exynos_fimg2d_perf</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/exynos_fimg2d_test</code> | <code>/usr/bin/exynos_fimg2d_test</code> | NOT RUN: hardware | NOT RUN: hardware |

**7 entries — prerequisite:** No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: NVIDIA Tegra DRM/VIC DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/tegra-gr2d-fill</code> | <code>/usr/bin/tegra-gr2d-fill</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-openclose</code> | <code>/usr/bin/tegra-openclose</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-syncpt-timeout</code> | <code>/usr/bin/tegra-syncpt-timeout</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-syncpt-wait</code> | <code>/usr/bin/tegra-syncpt-wait</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-vic-blit</code> | <code>/usr/bin/tegra-vic-blit</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-vic-clear</code> | <code>/usr/bin/tegra-vic-clear</code> | NOT RUN: hardware | NOT RUN: hardware |
| <code>/usr/bin/tegra-vic-flip</code> | <code>/usr/bin/tegra-vic-flip</code> | NOT RUN: hardware | NOT RUN: hardware |

**1 entries — prerequisite:** The accessible DRM card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target. Required setup: active CRTC/display with working VBlank interrupts; DRM driver/card supporting drmWaitVBlank; actual failed ioctl output retained

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/vbltest</code> | <code>/usr/bin/vbltest</code> | Hardware-limited; probe exit 255 | Hardware-limited; probe exit 255 |

</details>

### NOT RUN: manual — 1 named entries

**1 entries — prerequisite:** Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration. Required setup: DRM object ID, property ID and valid property value for the selected connector/CRTC; exclusive display access and observation of the requested change

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/proptest</code> | <code>/usr/bin/proptest</code> | NOT RUN: manual | NOT RUN: manual |

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. It is not needed to read the validation conclusions above.

<a id="source-and-artifacts"></a>

## Source binding

- Existing PR: [2099](https://github.com/openRuyi-Project/openRuyi/pull/2099).
- Checked PR head: `fc22ac1a4561443d22af57972facd005439bad05`. Its package directory matches the tested inputs.
- Tested commit(s): `66bf3b1dccf5cfe230ce96bd406a67393af82d64`.

[All six package reports](../README.md).
