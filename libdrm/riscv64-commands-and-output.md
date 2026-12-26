# libdrm 2.4.134 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/libdrm)

Probe DRM device discovery, display modes and driver-specific operations.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/libdrm/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/libdrm/_log?nostream=1) | PASS | present | PASS | 19 entries (3 passed, 16 limited) |

The driver-specific tools require compatible DRM devices. The vblank ioctl failed and proptest needs operator-selected display objects.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 18, fail 0, skipped 2.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/libdrm/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 18, fail 0, skipped 2.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/libdrm/appendix.md)

### Installed tests · ON

4 of 19 entries invoked. Only entry results were reported.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>amdgpu_stress</code>](#on-1) | BLOCKED | — | — | Stress an AMDGPU device |
| [<code>drmdevice</code>](#on-2) | PASS | — | — | Enumerate DRM devices |
| [<code>etnaviv_2d_test</code>](#on-3) | BLOCKED | — | — | Exercise Etnaviv 2D operations |
| [<code>etnaviv_bo_cache_test</code>](#on-4) | BLOCKED | — | — | Check Etnaviv buffer caching |
| [<code>etnaviv_cmd_stream_test</code>](#on-5) | BLOCKED | — | — | Submit Etnaviv commands |
| [<code>exynos_fimg2d_event</code>](#on-6) | BLOCKED | — | — | Receive Exynos 2D events |
| [<code>exynos_fimg2d_perf</code>](#on-7) | BLOCKED | — | — | Measure Exynos 2D performance |
| [<code>exynos_fimg2d_test</code>](#on-8) | BLOCKED | — | — | Exercise Exynos 2D operations |
| [<code>modeprint</code>](#on-9) | PASS | — | — | Read display modes |
| [<code>modetest</code>](#on-10) | PASS | — | — | Inspect connectors and modes |
| [<code>proptest</code>](#on-11) | BLOCKED | — | — | Inspect or change a display property |
| [<code>tegra-gr2d-fill</code>](#on-12) | BLOCKED | — | — | Fill a surface with Tegra GR2D |
| [<code>tegra-openclose</code>](#on-13) | BLOCKED | — | — | Open and close a Tegra device |
| [<code>tegra-syncpt-timeout</code>](#on-14) | BLOCKED | — | — | Check syncpoint timeouts |
| [<code>tegra-syncpt-wait</code>](#on-15) | BLOCKED | — | — | Wait on a Tegra syncpoint |
| [<code>tegra-vic-blit</code>](#on-16) | BLOCKED | — | — | Copy pixels with Tegra VIC |
| [<code>tegra-vic-clear</code>](#on-17) | BLOCKED | — | — | Clear a surface with Tegra VIC |
| [<code>tegra-vic-flip</code>](#on-18) | BLOCKED | — | — | Flip an image with Tegra VIC |
| [<code>vbltest</code>](#on-19) | BLOCKED | — | — | Wait for vertical blanking |

<a id="on-1"></a>

### 1. amdgpu_stress

**BLOCKED** · not run

Installed path · <code>/usr/bin/amdgpu_stress</code>

No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-2"></a>

### 2. drmdevice

**PASS** · exit 0 · UID 0 · <code>entry-00001.log</code>

```sh
/usr/bin/drmdevice
```

<a id="on-3"></a>

### 3. etnaviv_2d_test

**BLOCKED** · not run

Installed path · <code>/usr/bin/etnaviv_2d_test</code>

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-4"></a>

### 4. etnaviv_bo_cache_test

**BLOCKED** · not run

Installed path · <code>/usr/bin/etnaviv_bo_cache_test</code>

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-5"></a>

### 5. etnaviv_cmd_stream_test

**BLOCKED** · not run

Installed path · <code>/usr/bin/etnaviv_cmd_stream_test</code>

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-6"></a>

### 6. exynos_fimg2d_event

**BLOCKED** · not run

Installed path · <code>/usr/bin/exynos_fimg2d_event</code>

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-7"></a>

### 7. exynos_fimg2d_perf

**BLOCKED** · not run

Installed path · <code>/usr/bin/exynos_fimg2d_perf</code>

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-8"></a>

### 8. exynos_fimg2d_test

**BLOCKED** · not run

Installed path · <code>/usr/bin/exynos_fimg2d_test</code>

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-9"></a>

### 9. modeprint

**PASS** · exit 0 · UID 0 · <code>entry-00008.log</code>

```sh
/usr/bin/modeprint spacemit
```

<a id="on-10"></a>

### 10. modetest

**PASS** · exit 0 · UID 0 · <code>entry-00009.log</code>

```sh
/usr/bin/modetest -M spacemit -c
```

<a id="on-11"></a>

### 11. proptest

**BLOCKED** · not run

Installed path · <code>/usr/bin/proptest</code>

Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration.

<a id="on-12"></a>

### 12. tegra-gr2d-fill

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-gr2d-fill</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-13"></a>

### 13. tegra-openclose

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-openclose</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-14"></a>

### 14. tegra-syncpt-timeout

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-syncpt-timeout</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-15"></a>

### 15. tegra-syncpt-wait

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-syncpt-wait</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-16"></a>

### 16. tegra-vic-blit

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-vic-blit</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-17"></a>

### 17. tegra-vic-clear

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-vic-clear</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-18"></a>

### 18. tegra-vic-flip

**BLOCKED** · not run

Installed path · <code>/usr/bin/tegra-vic-flip</code>

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

<a id="on-19"></a>

### 19. vbltest

**BLOCKED** · exit 255 · UID 0 · <code>entry-00018.log</code>

```sh
/usr/bin/vbltest
```

The accessible vmwgfx card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target.

The command ran but could not complete the requested operation.


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-4.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V libdrm
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

</details>


<a id="command-1"></a><a id="command-2"></a><a id="command-3"></a><a id="probe-vbltest"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/libdrm/riscv64-commands-and-output.md). These historical records are excluded from the current counts.
