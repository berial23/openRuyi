# libdrm · riscv64

**19 entries (3 passed, 16 limited)**

The driver-specific tools require compatible DRM devices. The vblank ioctl failed and proptest needs operator-selected display objects.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

Only program outcomes were recorded.

<a id="on-1"></a>

## 1. amdgpu_stress · BLOCKED

Stress an AMDGPU device.

Not run. No accessible AMD AMDGPU device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-2"></a>

## 2. drmdevice · PASS

Enumerate DRM devices.

```sh
/usr/bin/drmdevice
```

<details>
<summary>Command output · exit 0</summary>

```text
--- Checking the number of DRM device available ---
--- Devices reported 1 ---
--- Retrieving devices information (PCI device revision is ignored) ---
device[0]
+-> available_nodes 0x01
+-> nodes
|   +-> nodes[0] /dev/dri/card0
+-> bustype 0002
|   +-> platform
|       +-> fullname	/soc/dpu@c0440000
+-> deviceinfo
    +-> platform
        +-> compatible
                    spacemit,k3-saturn-dpu

--- Opening device node /dev/dri/card0 ---
--- Retrieving device info, for node /dev/dri/card0 ---
device[0]
+-> available_nodes 0x01
+-> nodes
|   +-> nodes[0] /dev/dri/card0
+-> bustype 0002
|   +-> platform
|       +-> fullname	/soc/dpu@c0440000
+-> deviceinfo
    +-> platform
        +-> compatible
                    spacemit,k3-saturn-dpu

```

</details>

<a id="on-3"></a>

## 3. etnaviv_2d_test · BLOCKED

Exercise Etnaviv 2D operations.

Not run. No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-4"></a>

## 4. etnaviv_bo_cache_test · BLOCKED

Check Etnaviv buffer caching.

Not run. No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-5"></a>

## 5. etnaviv_cmd_stream_test · BLOCKED

Submit Etnaviv commands.

Not run. No accessible Vivante etnaviv device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-6"></a>

## 6. exynos_fimg2d_event · BLOCKED

Receive Exynos 2D events.

Not run. No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-7"></a>

## 7. exynos_fimg2d_perf · BLOCKED

Measure Exynos 2D performance.

Not run. No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-8"></a>

## 8. exynos_fimg2d_test · BLOCKED

Exercise Exynos 2D operations.

Not run. No accessible Samsung Exynos FIMD/G2D device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-9"></a>

## 9. modeprint · PASS

Read display modes.

```sh
/usr/bin/modeprint spacemit
```

<details>
<summary>Command output · exit 0</summary>

```text
Starting test
Resources

count_connectors : 1
count_encoders   : 1
count_crtcs      : 1
count_fbs        : 0

Connector: DP-1
	id             : 41
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 5
	props          : 1 2 5 7 4
	count_encoders : 1
	encoders       : 40

Encoder: none
	id     :40
	crtc_id   :0
	type   :0
	possible_crtcs  :0x1
	possible_clones :0x1

Crtc
	id             : 39
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x2b0b7745cc
	gamma size     : 256

Ok
```

</details>

<a id="on-10"></a>

## 10. modetest · PASS

Inspect connectors and modes.

```sh
/usr/bin/modetest -M spacemit -c
```

<details>
<summary>Command output · exit 0</summary>

```text
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
41	0	disconnected	DP-1           	0x0		0	40
  props:
	1 EDID:
		flags: immutable blob
		blobs:

		value:
	2 DPMS:
		flags: enum
		enums: On=0 Standby=1 Suspend=2 Off=3
		value: 0
	5 link-status:
		flags: enum
		enums: Good=0 Bad=1
		value: 0
	7 non-desktop:
		flags: immutable range
		values: 0 1
		value: 0
	4 TILE:
		flags: immutable blob
		blobs:

		value:

```

</details>

<a id="on-11"></a>

## 11. proptest · BLOCKED

Inspect or change a display property.

Not run. Property mutation test needs an operator-selected DRM object/property/value and an exclusive disposable display configuration.

<a id="on-12"></a>

## 12. tegra-gr2d-fill · BLOCKED

Fill a surface with Tegra GR2D.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-13"></a>

## 13. tegra-openclose · BLOCKED

Open and close a Tegra device.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-14"></a>

## 14. tegra-syncpt-timeout · BLOCKED

Check syncpoint timeouts.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-15"></a>

## 15. tegra-syncpt-wait · BLOCKED

Wait on a Tegra syncpoint.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-16"></a>

## 16. tegra-vic-blit · BLOCKED

Copy pixels with Tegra VIC.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-17"></a>

## 17. tegra-vic-clear · BLOCKED

Clear a surface with Tegra VIC.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-18"></a>

## 18. tegra-vic-flip · BLOCKED

Flip an image with Tegra VIC.

Not run. No accessible NVIDIA Tegra DRM/VIC device with a matching driver; actual card/permission probe is recorded in drm_environment..

<a id="on-19"></a>

## 19. vbltest · BLOCKED

Wait for vertical blanking.

```sh
/usr/bin/vbltest
```

<details>
<summary>Command output · exit 255</summary>

```text
trying to open device '/dev/dri/card0'... done
opened device `SpacemiT SoC DRM driver` on driver `spacemit` (version 1.0.0 at 0)
drmWaitVBlank (relative) failed ret: -1
```

</details>

The vmwgfx driver rejected drmWaitVBlank.

The command ran but could not complete the requested operation.

<a id="command-1"></a><a id="command-2"></a><a id="command-3"></a><a id="probe-vbltest"></a>
