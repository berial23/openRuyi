# mesa 26.3.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for mesa 26.3.1, disabled by default. The macro controls `-Dinstall-intel-gpu-tests`, the required `-Dbuild-tests=true` setting when enabled, and the test files and conditional license in the existing Vulkan drivers subpackage.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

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

Fresh native openRuyi Creek containers were used for installation and runtime tests.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test data / configuration | 1 | 0 | Input files, expected output, fixtures and configuration |
| Test program or descriptor | 9 | 0 | Independent test programs / installed test entries |

The riscv64 ON build failed, so **no ON installation or path-presence check ran** for that profile.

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

The exact build and install commands are retained below.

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

**Individual command records, with all original output excerpts:**

[x86_64: every command, argument and output](x86_64-commands-and-output.md)

[riscv64: every command, argument and output](riscv64-commands-and-output.md).

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. 

<a id="source-and-artifacts"></a>

## Source binding

[PR #2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) · [Package source](https://github.com/berial23/openRuyi/tree/2545a548efc51ec89d49df9fd85a5f1f8bd09e67/SPECS/mesa) · [Source identity](../artifacts/mesa/source.json)
