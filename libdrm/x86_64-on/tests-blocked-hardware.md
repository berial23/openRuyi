# Hardware prerequisites missing — x86_64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/bin/amdgpu_stress</code>](#entry-1) | Not executed | <code>/usr/bin/amdgpu_stress</code> | — | No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/etnaviv_2d_test</code>](#entry-2) | Not executed | <code>/usr/bin/etnaviv_2d_test</code> | — | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/etnaviv_bo_cache_test</code>](#entry-3) | Not executed | <code>/usr/bin/etnaviv_bo_cache_test</code> | — | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/etnaviv_cmd_stream_test</code>](#entry-4) | Not executed | <code>/usr/bin/etnaviv_cmd_stream_test</code> | — | No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/exynos_fimg2d_event</code>](#entry-5) | Not executed | <code>/usr/bin/exynos_fimg2d_event</code> | — | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/exynos_fimg2d_perf</code>](#entry-6) | Not executed | <code>/usr/bin/exynos_fimg2d_perf</code> | — | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/exynos_fimg2d_test</code>](#entry-7) | Not executed | <code>/usr/bin/exynos_fimg2d_test</code> | — | No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-gr2d-fill</code>](#entry-8) | Not executed | <code>/usr/bin/tegra-gr2d-fill</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-openclose</code>](#entry-9) | Not executed | <code>/usr/bin/tegra-openclose</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-syncpt-timeout</code>](#entry-10) | Not executed | <code>/usr/bin/tegra-syncpt-timeout</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-syncpt-wait</code>](#entry-11) | Not executed | <code>/usr/bin/tegra-syncpt-wait</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-vic-blit</code>](#entry-12) | Not executed | <code>/usr/bin/tegra-vic-blit</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-vic-clear</code>](#entry-13) | Not executed | <code>/usr/bin/tegra-vic-clear</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/tegra-vic-flip</code>](#entry-14) | Not executed | <code>/usr/bin/tegra-vic-flip</code> | — | No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. |
| [<code>/usr/bin/vbltest</code>](#entry-15) | Executed | <code>/usr/bin/vbltest</code> | 255 | The accessible vmwgfx card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target. |

---

<a id="entry-1"></a>

## amdgpu_stress

- File / descriptor: <code>/usr/bin/amdgpu_stress</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- AMD AMDGPU DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/amdgpu_stress
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-2"></a>

## etnaviv_2d_test

- File / descriptor: <code>/usr/bin/etnaviv_2d_test</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Vivante etnaviv DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/etnaviv_2d_test
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-3"></a>

## etnaviv_bo_cache_test

- File / descriptor: <code>/usr/bin/etnaviv_bo_cache_test</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Vivante etnaviv DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/etnaviv_bo_cache_test
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-4"></a>

## etnaviv_cmd_stream_test

- File / descriptor: <code>/usr/bin/etnaviv_cmd_stream_test</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Vivante etnaviv DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/etnaviv_cmd_stream_test
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-5"></a>

## exynos_fimg2d_event

- File / descriptor: <code>/usr/bin/exynos_fimg2d_event</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Samsung Exynos FIMD/G2D DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/exynos_fimg2d_event
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-6"></a>

## exynos_fimg2d_perf

- File / descriptor: <code>/usr/bin/exynos_fimg2d_perf</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Samsung Exynos FIMD/G2D DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/exynos_fimg2d_perf
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-7"></a>

## exynos_fimg2d_test

- File / descriptor: <code>/usr/bin/exynos_fimg2d_test</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- Samsung Exynos FIMD/G2D DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/exynos_fimg2d_test
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-8"></a>

## tegra-gr2d-fill

- File / descriptor: <code>/usr/bin/tegra-gr2d-fill</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-gr2d-fill
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-9"></a>

## tegra-openclose

- File / descriptor: <code>/usr/bin/tegra-openclose</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-openclose
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-10"></a>

## tegra-syncpt-timeout

- File / descriptor: <code>/usr/bin/tegra-syncpt-timeout</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-syncpt-timeout
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-11"></a>

## tegra-syncpt-wait

- File / descriptor: <code>/usr/bin/tegra-syncpt-wait</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-syncpt-wait
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-12"></a>

## tegra-vic-blit

- File / descriptor: <code>/usr/bin/tegra-vic-blit</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-vic-blit
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-13"></a>

## tegra-vic-clear

- File / descriptor: <code>/usr/bin/tegra-vic-clear</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-vic-clear
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-14"></a>

## tegra-vic-flip

- File / descriptor: <code>/usr/bin/tegra-vic-flip</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment.

Prerequisites / supplied fixture requirements:

- NVIDIA Tegra DRM/VIC DRM device and matching kernel driver
- read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

Recorded candidate command (not executed for this result):

```sh
/usr/bin/tegra-vic-flip
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-15"></a>

## vbltest

- File / descriptor: <code>/usr/bin/vbltest</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Executed
- Recorded exit code: 255
- Execution UID: 0

The accessible vmwgfx card fails the actual drmWaitVBlank ioctl; opening/enumerating the node does not provide a working VBlank test target.

Prerequisites / supplied fixture requirements:

- active CRTC/display with working VBlank interrupts
- DRM driver/card supporting drmWaitVBlank; actual failed ioctl output retained

Recorded command and arguments:

```sh
/usr/bin/vbltest
```

Key recorded output (3 total output lines):

```text
trying to open device '/dev/dri/card0'... done
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
drmWaitVBlank (relative) failed ret: -1
```

Original output member: <code>runtime/entry-00018.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
