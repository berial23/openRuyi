# mesa 26.3.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for mesa 26.3.1, disabled by default. The macro controls `-Dinstall-intel-gpu-tests`, the required `-Dbuild-tests=true` setting when enabled, and the test files and conditional license in the existing Vulkan drivers subpackage.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

[Results](#results) · [Findings](#findings) · [Environment](#environment) · [Installed files](#installed-files) · [Commands and results](#test-results)

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 9 hardware prerequisites missing |
| riscv64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | FAIL (native openRuyi container rpmbuild) | NOT RUN / NOT RUN / NOT RUN | NOT RUN: build failed |

<a id="findings"></a>

## Findings and limits

**riscv64 ON failed during `%check`; its installation and installed-test execution did not run.** `lp_test_arit` returned 1: `round.v1` and `round.v4` at ±0.5 expected signed zero but produced ±1. Build-time checks recorded 105 OK, one failed and one skipped. The other three builds and installations passed.

The x86_64 ON package installed nine Intel MI-builder tests. They were not executed because no compatible accessible Intel GPU was available. The riscv64 ON column below is explicitly untested, not inferred from x86_64.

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

OBS was dependency-blocked in all four profiles: x86_64 had Meson's Python ABI 3.14 requirement against Python 3.15, while riscv64 had a Python ABI 3.15/packaging requirement from `python3-rpm-generators` against Python 3.14. Native openRuyi container builds used the unchanged SPEC, existing patches and checksum-verified source with matching build dependencies; the table records their actual outcomes.

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test data / configuration | 1 | 0 | Input files, expected output, fixtures and configuration |
| Test program or descriptor | 9 | 0 | Independent test programs / installed test entries |

The riscv64 ON build failed, so **no ON installation or path-presence check ran** for that profile.

Helpers, data, descriptors and their executables are not counted as extra successful tests.

<details>
<summary>x86_64 tests ON — every installed file name</summary>

### Test data / configuration (1)

```text
/usr/share/licenses/mesa-vulkan-drivers/gtest-all.cc
```

### Test program or descriptor (9)

```text
/usr/bin/intel_gfx11_mi_builder_test
/usr/bin/intel_gfx125_mi_builder_test
/usr/bin/intel_gfx12_mi_builder_test
/usr/bin/intel_gfx20_mi_builder_test
/usr/bin/intel_gfx30_mi_builder_test
/usr/bin/intel_gfx7_mi_builder_test
/usr/bin/intel_gfx8_mi_builder_test
/usr/bin/intel_gfx9_mi_builder_test
/usr/bin/intel_hsw_mi_builder_test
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
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/mesa/mesa.spec
```

Exit: **0**.

Build-time checks: <code>{&quot;Ok&quot;: 20, &quot;Fail&quot;: 0, &quot;Skipped&quot;: null}</code>.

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

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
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
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/mesa/mesa.spec
```

Exit: **0**.

Build-time checks: <code>{&quot;Ok&quot;: 108, &quot;Fail&quot;: 0, &quot;Skipped&quot;: 1}</code>.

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

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

Exit: **0**.

</details>

<a id="riscv64-off"></a>

<details>
<summary>riscv64 / tests OFF — build, install and smoke commands</summary>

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
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 6' \
  /bundle/mesa/mesa.spec
```

Exit: **0**.

Build-time checks: <code>{&quot;Ok&quot;: 20, &quot;Fail&quot;: 0, &quot;Skipped&quot;: null}</code>.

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

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

Exit: **0**.

</details>

<a id="riscv64-on"></a>

<details>
<summary>riscv64 / tests ON — build, install and smoke commands</summary>

**Build:** FAIL (native openRuyi container rpmbuild).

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
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 6' \
  /bundle/mesa/mesa.spec
```

Exit: **1**.

Build-time checks: <code>{&quot;Ok&quot;: 105, &quot;Fail&quot;: 1, &quot;Skipped&quot;: 1}</code>.

Installation / payload / smoke: **NOT RUN — build failed**.

</details>

<a id="test-results"></a>

## Installed-test commands and results

**Architecture logs, including unexecuted commands and build-time skips/failures:** [x86_64 log](x86_64-commands-and-output.md) · [riscv64 log](riscv64-commands-and-output.md).

[riscv64 ON: build commands and failing check output](riscv64-build-output.md).

<details>
<summary>riscv64 ON — failing build-time arithmetic cases</summary>



```text
command:      MESON_TEST_ITERATION=1 MSAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1 ASAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1 MALLOC_PERTURB_=90 UBSAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1 /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/src/gallium/drivers/llvmpipe/lp_test_arit
----------------------------------- stdout -----------------------------------
round.v1(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v1(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
round.v4(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v4(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
==============================================================================

=================================== 97/107 ===================================
test:         zink - mesa:zink_format_test
```

</details>

The columns below contain the **actual recorded commands and arguments**, including per-command environment overrides. Commands under **not executed** are candidates, not executed tests. Exit 0 means command completion; the separate upstream-skip labels are preserved.

<details>
<summary>NOT RUN: hardware — 9 named entries</summary>

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx11_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx11_mi_builder_test</code> | <code>/usr/bin/intel_gfx11_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx125_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx125_mi_builder_test</code> | <code>/usr/bin/intel_gfx125_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx12_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx12_mi_builder_test</code> | <code>/usr/bin/intel_gfx12_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx20_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx20_mi_builder_test</code> | <code>/usr/bin/intel_gfx20_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx30_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx30_mi_builder_test</code> | <code>/usr/bin/intel_gfx30_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx7_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx7_mi_builder_test</code> | <code>/usr/bin/intel_gfx7_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx8_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx8_mi_builder_test</code> | <code>/usr/bin/intel_gfx8_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_gfx9_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_gfx9_mi_builder_test</code> | <code>/usr/bin/intel_gfx9_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

**1 entries — prerequisite:** Intel MI builder requires a compatible accessible Intel GPU; the recorded DRM environment has none. Required setup: Intel GPU generation matching intel_hsw_mi_builder_test; matching Intel kernel DRM driver and accessible card/render node

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/bin/intel_hsw_mi_builder_test</code> | <code>/usr/bin/intel_hsw_mi_builder_test</code> | NOT RUN: hardware | NOT RUN: build failed |

</details>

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

- Existing PR: [2100](https://github.com/openRuyi-Project/openRuyi/pull/2100).
- Checked PR head: `2545a548efc51ec89d49df9fd85a5f1f8bd09e67`. Its package directory matches the tested inputs.
- Tested commit(s): `78a3c527b4561326d06fee310ec4cf1482487cec`.

[All six package reports](../README.md).
