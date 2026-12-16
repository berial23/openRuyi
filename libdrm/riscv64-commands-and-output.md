# libdrm — riscv64 individual commands and output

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
| Architecture | riscv64 |
| Test container | openRuyi Creek |
| Host | openRuyi Creek |
| Platform | SpacemiT K3 Pico-ITX |
| Kernel | 7.3.4-2.0_561.1.or |
| Podman | 5.8.2 |
| Firmware | 2022.10-g1f3cd97b |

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
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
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
/usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
[  168s] 17/20 libdrm:drmdevice               SKIP            0.02s   exit status 77
[  168s] 19/20 libdrm:threaded                SKIP            0.29s   exit status 77
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

<details>
<summary>tests ON — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j4 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
[  143s] 17/20 libdrm:drmdevice               SKIP            0.01s   exit status 77
[  143s] 19/20 libdrm:threaded                SKIP            0.28s   exit status 77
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
+-> available_nodes 0x01
+-> nodes
|   +-> nodes[0] /dev/dri/card0
+-> bustype 0002
--- Opening device node /dev/dri/card0 ---
--- Retrieving device info, for node /dev/dri/card0 ---
|   +-> platform
|       +-> fullname	/soc/dpu@c0440000
+-> deviceinfo
    +-> platform
        +-> compatible
                    spacemit,k3-saturn-dpu
```

</details>

<a id="command-2"></a>

<details>
<summary>modeprint — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/bin/modeprint</code>
**Command and arguments:**

```sh
/usr/bin/modeprint spacemit
```

**Output:**

```text
Starting test
Resources

count_connectors : 1
count_encoders   : 1
count_crtcs      : 1
count_fbs        : 0
Ok
	type   :0
	possible_crtcs  :0x1
	possible_clones :0x1
Crtc
	id             : 39
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x2aeb6575cc
	gamma size     : 256
```

</details>

<a id="command-3"></a>

<details>
<summary>modetest — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/bin/modetest</code>
**Command and arguments:**

```sh
/usr/bin/modetest -M spacemit -c
```

**Output:**

```text
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
41	0	disconnected	DP-1           	0x0		0	40
  props:
	1 EDID:
		flags: immutable blob
		blobs:
	5 link-status:
		flags: enum
		enums: Good=0 Bad=1
		value: 0
	7 non-desktop:
		flags: immutable range
		values: 0 1
	4 TILE:

		value:
```

</details>

[Saved scripts and complete original logs](appendix.md).
