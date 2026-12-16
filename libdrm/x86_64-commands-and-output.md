# libdrm — x86_64 individual commands and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **19 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Manual interaction required | 1 | 0 | 1 |
| Passed | 3 | 3 | 0 |
| Hardware prerequisites missing | 15 | 1 | 14 |

Prerequisite-limited entries with a recorded probe retain that probe’s actual exit and output; the final prerequisite assessment is preserved.

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | 7.3.6-200.fc44.x86_64 |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

</details>

This architecture log includes every installed entry: successful commands, upstream skips, failures, hardware-limited probes and commands not run because prerequisites were missing. Recorded output is retained when a process ran; entries not executed explicitly have no process output. No result is hidden behind numbered pages.

**19 installed entries:** 15 hardware prerequisites missing; 3 passed; 1 manual interaction required.

Recorded process runs: **4** (including **1** prerequisite-limited probes); not executed: **15**.

Execution UID: **0** unless an entry explicitly records another UID.

## Skipped, prerequisite-limited and failed entries

15 hardware prerequisites missing; 1 manual interaction required.

### Attempted prerequisite-limited probe

<a id="probe-vbltest"></a>

<details open>
<summary>vbltest — hardware-limited probe (exit 255)</summary>

- Installed entry: <code>/usr/bin/vbltest</code>
- Final assessment: **Hardware prerequisites missing**
- Attempt: **probe executed**; raw exit code: **255**

- Execution UID: **0**

The accessible DRM card failed the actual `drmWaitVBlank` ioctl; opening the device is insufficient for a working VBlank test. The recorded process failure is retained with the hardware-limited final assessment.

**Command and arguments:**

```sh
/usr/bin/vbltest
```

**Recorded output:**

```text
trying to open device '/dev/dri/card0'... done
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
drmWaitVBlank (relative) failed ret: -1
```

</details>

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**1 entries — Hardware prerequisites missing:** No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: AMD AMDGPU DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/amdgpu_stress</code> |

**3 entries — Hardware prerequisites missing:** No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: Vivante etnaviv DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/etnaviv_2d_test</code> |
| <code>/usr/bin/etnaviv_bo_cache_test</code> |
| <code>/usr/bin/etnaviv_cmd_stream_test</code> |

**3 entries — Hardware prerequisites missing:** No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: Samsung Exynos FIMD/G2D DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/exynos_fimg2d_event</code> |
| <code>/usr/bin/exynos_fimg2d_perf</code> |
| <code>/usr/bin/exynos_fimg2d_test</code> |

**1 entries — Manual interaction required:** Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration. Required setup: DRM object ID, property ID and valid property value for the selected connector/CRTC; exclusive display access and observation of the requested change

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/proptest</code> |

**7 entries — Hardware prerequisites missing:** No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment. Required setup: NVIDIA Tegra DRM/VIC DRM device and matching kernel driver; read/write access to /dev/dri card/render nodes; KMS/flip tests require an exclusive display/CRTC

| Candidate command and arguments — not executed |
|---|
| <code>/usr/bin/tegra-gr2d-fill</code> |
| <code>/usr/bin/tegra-openclose</code> |
| <code>/usr/bin/tegra-syncpt-timeout</code> |
| <code>/usr/bin/tegra-syncpt-wait</code> |
| <code>/usr/bin/tegra-vic-blit</code> |
| <code>/usr/bin/tegra-vic-clear</code> |
| <code>/usr/bin/tegra-vic-flip</code> |

</details>

## Build-time skipped and failed checks

<details>
<summary>tests OFF — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
18/20 libdrm:threaded                SKIP            0.44s   exit status 77
19/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

<details>
<summary>tests ON — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
18/20 libdrm:threaded                SKIP            0.55s   exit status 77
19/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

## Passed command records

The original successful command records and their output excerpts are retained below.

<a id="command-1"></a>

<details>
<summary>drmdevice — PASS (exit 0)</summary>

**Command and arguments:**

```sh
/usr/bin/drmdevice
```

**Output:**

```text
--- Checking the number of DRM device available ---
--- Devices reported 1 ---
--- Retrieving devices information (PCI device revision is ignored) ---
device[0]
+-> available_nodes 0x05
+-> nodes
|   +-> nodes[0] /dev/dri/card0
|   +-> nodes[2] /dev/dri/renderD128
+-> bustype 0000
|   +-> pci
|       +-> domain 0000
|       +-> bus    00
|       +-> dev    0f
|       +-> func   0
+-> deviceinfo
    +-> pci
        +-> vendor_id     15ad
        +-> device_id     0405
        +-> subvendor_id  15ad
        +-> subdevice_id  0405
        +-> revision_id   00
```

</details>

<a id="command-2"></a>

<details>
<summary>modeprint — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/bin/modeprint</code>
**Command and arguments:**

```sh
/usr/bin/modeprint vmwgfx
```

**Output:**

```text
Starting test
Resources

count_connectors : 8
count_encoders   : 8
count_crtcs      : 8
count_fbs        : 0
Ok
	width          : 0
	height         : 0
	mode           : 0x5568ef1c764c
	gamma size     : 256
Crtc
	id             : 123
	x              : 0
	y              : 0
```

</details>

<a id="command-3"></a>

<details>
<summary>modetest — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/bin/modetest</code>
**Command and arguments:**

```sh
/usr/bin/modetest -M vmwgfx -c
```

**Output:**

```text
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
44	0	connected	Virtual-1      	0x0		35	45
  modes:
	index name refresh (Hz) hdisp hss hse htot vdisp vss vse vtot
  #0 1280x773 60.00 1280 1330 1380 1430 773 823 873 923 79188 flags: nhsync, pvsync; type: preferred, driver
  #1 4096x2160 60.00 4096 4104 4136 4176 2160 2208 2216 2222 556744 flags: phsync, nvsync; type: driver
		value:
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		values: 0 4294967295
		value: 0
	36 suggested Y:
```

</details>

[Saved scripts and complete original logs](appendix.md).
