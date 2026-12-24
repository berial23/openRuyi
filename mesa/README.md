# Mesa 26.3.2 — installation validation

Add `%bcond tests 0` to Mesa 26.3.2. Test installation is off by default. Enabling tests sets `-Dbuild-tests=true` and `-Dinstall-intel-gpu-tests=true`. The existing `mesa-vulkan-drivers` subpackage then includes the Intel MI builder programs and the GoogleTest license.

<a id="results"></a>

## Final results

| Architecture | Tests | Native build | %check passed / skipped / failed | Install / files / smoke | Installed tests |
|---|---|---|---|---|---|
| x86_64 | OFF | [PASS](#x86_64-off) | 20 / 0 / 0 | [PASS / PASS_ABSENT / PASS](appendix.md#x86_64-off) | [Test files absent, verified](x86_64-commands-and-output.md#x86_64-off) |
| x86_64 | ON | [PASS](#x86_64-on) | 108 / 1 / 0 | [PASS / PASS / PASS](appendix.md#x86_64-on) | [9 programs blocked by hardware, 220 setup failures](x86_64-commands-and-output.md#x86_64-on) |
| riscv64 | OFF | [PASS](#riscv64-off) | 20 / 0 / 0 | [PASS / PASS_ABSENT / PASS](appendix.md#riscv64-off) | [Test files absent, verified](riscv64-commands-and-output.md#riscv64-off) |
| riscv64 | ON | [PASS](#riscv64-on) | 106 / 1 / 0 | [PASS / PASS / PASS](appendix.md#riscv64-on) | [9 programs blocked by hardware, 220 setup failures](riscv64-commands-and-output.md#riscv64-on) |

<a id="findings"></a>

## Findings and limits

Keep the four Mesa 26.3.2 patches and backport [Mesa !46048, commit `924b0c27`](https://gitlab.freedesktop.org/mesa/mesa/-/merge_requests/46048) as `Patch5`. It corrects the expected result for fallback rounding in `lp_test_arit` without changing runtime rounding or the `%check` command.

OBS credentials were unavailable, so all four builds used native openRuyi Creek containers with LLVM 23.1.7. In both ON builds, `lp_test_arit` passed and Meson skipped only `nvk_rs`. [riscv64 ON build output](riscv64-build-output.md)

On each architecture, all nine programs listed their tests successfully, then exited with status 1 when run. All 220 cases per architecture failed in `SetUp` with `Failed to find a DRM device`. Neither host exposed a compatible Intel GPU, so no GPU assertions ran.

Each profile verified the SHA256 hashes of 13 RPM artifacts and installed all 11 regular binary packages. Package versions, dependencies, RPM file verification and loading GBM, Mesa EGL and lavapipe all passed. The host package lists stayed unchanged, and the test containers were removed.

<a id="environment"></a>

## Environment

Each installation used a fresh openRuyi Creek container.

- **x86_64** — VMware20,1 VM running Fedora 44
- **riscv64** — SpacemiT K3 Pico-ITX running openRuyi Creek

<a id="installed-files"></a>

## Installed test files

Both ON packages add nine executables and one license file to `mesa-vulkan-drivers`. Both OFF packages omit all ten files. The license field is `MIT` for OFF and `MIT AND BSD-3-Clause` for ON.

<details>
<summary>Full installed paths</summary>

### License (1)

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


<a id="x86_64-off"></a>

### x86_64 · tests OFF

[Build and installation logs](appendix.md#x86_64-off) · [20 passed](x86_64-commands-and-output.md#x86_64-off)

<details>
<summary>Build, install, verify and load libraries</summary>

```sh
rpmbuild -ba --define 'autorelease 1%{?dist}' --define 'autochangelog %{nil}' --define 'dist .nor.it20261223off' --define 'bcond_override_default_tests 0' --define '_topdir /tmp/rpmbuild' --define '_sourcedir /bundle/mesa' --define '_smp_build_ncpus 2' /bundle/mesa/mesa.spec
```

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

```text
Ok:                20
Fail:              0
```

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/libgbm-devel-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-dril-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-dril-devel-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-drirc-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-gallium-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-gl-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-gl-ext-headers-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-va-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-vulkan-drivers-26.3.2-1.nor.it20261223off.x86_64.rpm /bundle/rpms/mesa-vulkan-layers-26.3.2-1.nor.it20261223off.x86_64.rpm
```

```sh
dnf check
```

```sh
rpm -V libgbm libgbm-devel mesa-dril mesa-dril-devel mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

```text
GBM/Mesa EGL/lavapipe load OK
```

</details>

<a id="x86_64-on"></a>

### x86_64 · tests ON

[Build and installation logs](appendix.md#x86_64-on) · [108 passed, 1 skipped](x86_64-commands-and-output.md#x86_64-on)

<details>
<summary>Build, install, verify and load libraries</summary>

```sh
rpmbuild -ba --define 'autorelease 1%{?dist}' --define 'autochangelog %{nil}' --define 'dist .nor.it20261223on' --define 'bcond_override_default_tests 1' --define '_topdir /tmp/rpmbuild' --define '_sourcedir /bundle/mesa' --define '_smp_build_ncpus 2' /bundle/mesa/mesa.spec
```

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

```text
 81/109 nouveau - mesa:nvk_rs                                 SKIP             0.01s
 84/109 llvmpipe - mesa:lp_test_arit                          OK               0.57s
Ok:                108
Fail:              0
Skipped:           1
```

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/libgbm-devel-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-dril-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-dril-devel-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-drirc-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-gallium-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-gl-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-gl-ext-headers-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-va-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-vulkan-drivers-26.3.2-1.nor.it20261223on.x86_64.rpm /bundle/rpms/mesa-vulkan-layers-26.3.2-1.nor.it20261223on.x86_64.rpm
```

```sh
dnf check
```

```sh
rpm -V libgbm libgbm-devel mesa-dril mesa-dril-devel mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

```text
GBM/Mesa EGL/lavapipe load OK
```

</details>

<a id="riscv64-off"></a>

### riscv64 · tests OFF

[Build and installation logs](appendix.md#riscv64-off) · [20 passed](riscv64-commands-and-output.md#riscv64-off)

<details>
<summary>Build, install, verify and load libraries</summary>

```sh
rpmbuild -ba --define 'autorelease 1%{?dist}' --define 'autochangelog %{nil}' --define 'dist .nor.it20261223off' --define 'bcond_override_default_tests 0' --define '_topdir /tmp/rpmbuild' --define '_sourcedir /bundle/mesa' --define '_smp_build_ncpus 6' /bundle/mesa/mesa.spec
```

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
Ok:                20
Fail:              0
```

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/libgbm-devel-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-dril-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-dril-devel-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-drirc-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-gallium-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-gl-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-gl-ext-headers-26.3.2-1.nor.it20261223off.noarch.rpm /bundle/rpms/mesa-va-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-vulkan-drivers-26.3.2-1.nor.it20261223off.riscv64.rpm /bundle/rpms/mesa-vulkan-layers-26.3.2-1.nor.it20261223off.riscv64.rpm
```

```sh
dnf check
```

```sh
rpm -V libgbm libgbm-devel mesa-dril mesa-dril-devel mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

```text
GBM/Mesa EGL/lavapipe load OK
```

</details>

<a id="riscv64-on"></a>

### riscv64 · tests ON

[Build and installation logs](appendix.md#riscv64-on) · [106 passed, 1 skipped](riscv64-commands-and-output.md#riscv64-on)

<details>
<summary>Build, install, verify and load libraries</summary>

```sh
rpmbuild -ba --define 'autorelease 1%{?dist}' --define 'autochangelog %{nil}' --define 'dist .nor.it20261223on' --define 'bcond_override_default_tests 1' --define '_topdir /tmp/rpmbuild' --define '_sourcedir /bundle/mesa' --define '_smp_build_ncpus 6' /bundle/mesa/mesa.spec
```

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.02s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
```

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/libgbm-devel-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-dril-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-dril-devel-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-drirc-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-gallium-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-gl-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-gl-ext-headers-26.3.2-1.nor.it20261223on.noarch.rpm /bundle/rpms/mesa-va-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-vulkan-drivers-26.3.2-1.nor.it20261223on.riscv64.rpm /bundle/rpms/mesa-vulkan-layers-26.3.2-1.nor.it20261223on.riscv64.rpm
```

```sh
dnf check
```

```sh
rpm -V libgbm libgbm-devel mesa-dril mesa-dril-devel mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

```text
GBM/Mesa EGL/lavapipe load OK
```

</details>

<a id="test-results"></a>

## Installed-test commands and results

- [x86_64 — every command, argument and output](x86_64-commands-and-output.md)
- [riscv64 — every command, argument and output](riscv64-commands-and-output.md)

<a id="scripts-and-files"></a>

## Saved scripts and logs

[Scripts, build and installation logs, runtime output and SHA256 checksums](appendix.md)

<a id="source-and-artifacts"></a>

## Source binding

[PR #2100](https://github.com/openRuyi-Project/openRuyi/pull/2100) · [Tested commit `63210b0ef7c3`](https://github.com/berial23/openRuyi/commit/63210b0ef7c39d853bbcdf01bfd4099e16087294) · [Source and RPM identities](appendix.md#tested-source-identity)
