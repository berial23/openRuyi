# libdrm · x86_64

**19 entries (3 passed, 16 limited)**

The driver-specific tools require compatible DRM devices. The vblank ioctl failed and proptest needs operator-selected display objects.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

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
        +-> revision_id   IGNORED

--- Opening device node /dev/dri/card0 ---
--- Retrieving device info, for node /dev/dri/card0 ---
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

--- Opening device node /dev/dri/renderD128 ---
--- Retrieving device info, for node /dev/dri/renderD128 ---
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
/usr/bin/modeprint vmwgfx
```

<details>
<summary>Command output · exit 0</summary>

```text
Starting test
Resources

count_connectors : 8
count_encoders   : 8
count_crtcs      : 8
count_fbs        : 0

Connector: Virtual-1
	id             : 44
	encoder id     : 0
	conn           : connected
	size           : 0x0 (mm)
	count_modes    : 35
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 45
Mode: "1280x773" 1280x773 60
Mode: "4096x2160" 4096x2160 60
Mode: "4096x2160" 4096x2160 60
Mode: "2560x1600" 2560x1600 60
Mode: "2560x1600" 2560x1600 60
Mode: "1920x1440" 1920x1440 60
Mode: "1856x1392" 1856x1392 60
Mode: "1792x1344" 1792x1344 60
Mode: "2048x1152" 2048x1152 60
Mode: "1920x1200" 1920x1200 60
Mode: "1920x1200" 1920x1200 60
Mode: "1920x1080" 1920x1080 60
Mode: "1600x1200" 1600x1200 60
Mode: "1680x1050" 1680x1050 60
Mode: "1680x1050" 1680x1050 60
Mode: "1400x1050" 1400x1050 60
Mode: "1400x1050" 1400x1050 60
Mode: "1600x900" 1600x900 60
Mode: "1280x1024" 1280x1024 60
Mode: "1440x900" 1440x900 60
Mode: "1440x900" 1440x900 60
Mode: "1280x960" 1280x960 60
Mode: "1366x768" 1366x768 60
Mode: "1366x768" 1366x768 60
Mode: "1360x768" 1360x768 60
Mode: "1280x800" 1280x800 60
Mode: "1280x800" 1280x800 60
Mode: "1280x768" 1280x768 60
Mode: "1280x768" 1280x768 60
Mode: "1280x720" 1280x720 60
Mode: "1024x768" 1024x768 60
Mode: "800x600" 800x600 60
Mode: "800x600" 800x600 56
Mode: "848x480" 848x480 60
Mode: "640x480" 640x480 60
Connector: Virtual-2
	id             : 55
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 56
Connector: Virtual-3
	id             : 66
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 67
Connector: Virtual-4
	id             : 77
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 78
Connector: Virtual-5
	id             : 88
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 89
Connector: Virtual-6
	id             : 99
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 100
Connector: Virtual-7
	id             : 110
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 111
Connector: Virtual-8
	id             : 121
	encoder id     : 0
	conn           : disconnected
	size           : 0x0 (mm)
	count_modes    : 0
	count_props    : 7
	props          : 2 5 7 4 37 35 36
	count_encoders : 1
	encoders       : 122

Encoder: Virtual
	id     :45
	crtc_id   :0
	type   :5
	possible_crtcs  :0x1
	possible_clones :0x1
Encoder: Virtual
	id     :56
	crtc_id   :0
	type   :5
	possible_crtcs  :0x2
	possible_clones :0x2
Encoder: Virtual
	id     :67
	crtc_id   :0
	type   :5
	possible_crtcs  :0x4
	possible_clones :0x4
Encoder: Virtual
	id     :78
	crtc_id   :0
	type   :5
	possible_crtcs  :0x8
	possible_clones :0x8
Encoder: Virtual
	id     :89
	crtc_id   :0
	type   :5
	possible_crtcs  :0x10
	possible_clones :0x10
Encoder: Virtual
	id     :100
	crtc_id   :0
	type   :5
	possible_crtcs  :0x20
	possible_clones :0x20
Encoder: Virtual
	id     :111
	crtc_id   :0
	type   :5
	possible_crtcs  :0x40
	possible_clones :0x40
Encoder: Virtual
	id     :122
	crtc_id   :0
	type   :5
	possible_crtcs  :0x80
	possible_clones :0x80

Crtc
	id             : 46
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 57
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 68
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 79
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 90
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 101
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 112
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256
Crtc
	id             : 123
	x              : 0
	y              : 0
	width          : 0
	height         : 0
	mode           : 0x55b2a035464c
	gamma size     : 256

Ok
```

</details>

<a id="on-10"></a>

## 10. modetest · PASS

Inspect connectors and modes.

```sh
/usr/bin/modetest -M vmwgfx -c
```

<details>
<summary>Command output · exit 0</summary>

```text
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
Connectors:
id	encoder	status		name		size (mm)	modes	encoders
44	0	connected	Virtual-1      	0x0		35	45
  modes:
	index name refresh (Hz) hdisp hss hse htot vdisp vss vse vtot
  #0 1280x773 60.00 1280 1330 1380 1430 773 823 873 923 79188 flags: nhsync, pvsync; type: preferred, driver
  #1 4096x2160 60.00 4096 4104 4136 4176 2160 2208 2216 2222 556744 flags: phsync, nvsync; type: driver
  #2 4096x2160 59.94 4096 4104 4136 4176 2160 2208 2216 2222 556188 flags: phsync, nvsync; type: driver
  #3 2560x1600 59.99 2560 2752 3032 3504 1600 1603 1609 1658 348500 flags: nhsync, pvsync; type: driver
  #4 2560x1600 59.97 2560 2608 2640 2720 1600 1603 1609 1646 268500 flags: phsync, nvsync; type: driver
  #5 1920x1440 60.00 1920 2048 2256 2600 1440 1441 1444 1500 234000 flags: nhsync, pvsync; type: driver
  #6 1856x1392 60.00 1856 1952 2176 2528 1392 1393 1396 1439 218250 flags: nhsync, pvsync; type: driver
  #7 1792x1344 60.00 1792 1920 2120 2448 1344 1345 1348 1394 204750 flags: nhsync, pvsync; type: driver
  #8 2048x1152 60.00 2048 2074 2154 2250 1152 1153 1156 1200 162000 flags: phsync, pvsync; type: driver
  #9 1920x1200 59.88 1920 2056 2256 2592 1200 1203 1209 1245 193250 flags: nhsync, pvsync; type: driver
  #10 1920x1200 59.95 1920 1968 2000 2080 1200 1203 1209 1235 154000 flags: phsync, nvsync; type: driver
  #11 1920x1080 60.00 1920 2008 2052 2200 1080 1084 1089 1125 148500 flags: nhsync, nvsync; type: driver
  #12 1600x1200 60.00 1600 1664 1856 2160 1200 1201 1204 1250 162000 flags: phsync, pvsync; type: driver
  #13 1680x1050 59.95 1680 1784 1960 2240 1050 1053 1059 1089 146250 flags: nhsync, pvsync; type: driver
  #14 1680x1050 59.88 1680 1728 1760 1840 1050 1053 1059 1080 119000 flags: phsync, nvsync; type: driver
  #15 1400x1050 59.98 1400 1488 1632 1864 1050 1053 1057 1089 121750 flags: nhsync, pvsync; type: driver
  #16 1400x1050 59.95 1400 1448 1480 1560 1050 1053 1057 1080 101000 flags: phsync, nvsync; type: driver
  #17 1600x900 60.00 1600 1624 1704 1800 900 901 904 1000 108000 flags: phsync, pvsync; type: driver
  #18 1280x1024 60.02 1280 1328 1440 1688 1024 1025 1028 1066 108000 flags: phsync, pvsync; type: driver
  #19 1440x900 59.89 1440 1520 1672 1904 900 903 909 934 106500 flags: nhsync, pvsync; type: driver
  #20 1440x900 59.90 1440 1488 1520 1600 900 903 909 926 88750 flags: phsync, nvsync; type: driver
  #21 1280x960 60.00 1280 1376 1488 1800 960 961 964 1000 108000 flags: phsync, pvsync; type: driver
  #22 1366x768 59.79 1366 1436 1579 1792 768 771 774 798 85500 flags: phsync, pvsync; type: driver
  #23 1366x768 60.00 1366 1380 1436 1500 768 769 772 800 72000 flags: phsync, pvsync; type: driver
  #24 1360x768 60.02 1360 1424 1536 1792 768 771 777 795 85500 flags: phsync, pvsync; type: driver
  #25 1280x800 59.81 1280 1352 1480 1680 800 803 809 831 83500 flags: nhsync, pvsync; type: driver
  #26 1280x800 59.91 1280 1328 1360 1440 800 803 809 823 71000 flags: phsync, nvsync; type: driver
  #27 1280x768 59.87 1280 1344 1472 1664 768 771 778 798 79500 flags: nhsync, pvsync; type: driver
  #28 1280x768 59.99 1280 1328 1360 1440 768 771 778 790 68250 flags: phsync, nvsync; type: driver
  #29 1280x720 60.00 1280 1390 1430 1650 720 725 730 750 74250 flags: phsync, pvsync; type: driver
  #30 1024x768 60.00 1024 1048 1184 1344 768 771 777 806 65000 flags: nhsync, nvsync; type: driver
  #31 800x600 60.32 800 840 968 1056 600 601 605 628 40000 flags: phsync, pvsync; type: driver
  #32 800x600 56.25 800 824 896 1024 600 601 603 625 36000 flags: phsync, pvsync; type: driver
  #33 848x480 60.00 848 864 976 1088 480 486 494 517 33750 flags: phsync, pvsync; type: driver
  #34 640x480 59.94 640 656 752 800 480 490 492 525 25175 flags: nhsync, nvsync; type: driver
  props:
	2 DPMS:
		flags: enum
		enums: On=0 Standby=1 Suspend=2 Off=3
		value: 3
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
55	0	disconnected	Virtual-2      	0x0		0	56
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
66	0	disconnected	Virtual-3      	0x0		0	67
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
77	0	disconnected	Virtual-4      	0x0		0	78
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
88	0	disconnected	Virtual-5      	0x0		0	89
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
99	0	disconnected	Virtual-6      	0x0		0	100
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
110	0	disconnected	Virtual-7      	0x0		0	111
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0
121	0	disconnected	Virtual-8      	0x0		0	122
  props:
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
	37 hotplug_mode_update:
		flags: immutable range
		values: 0 1
		value: 1
	35 suggested X:
		flags: immutable range
		values: 0 4294967295
		value: 0
	36 suggested Y:
		flags: immutable range
		values: 0 4294967295
		value: 0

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
opened device `Linux drm driver for VMware graphics devices` on driver `vmwgfx` (version 2.21.0 at 0)
drmWaitVBlank (relative) failed ret: -1
```

</details>

The vmwgfx driver rejected drmWaitVBlank.

The command ran but could not complete the requested operation.

<a id="command-1"></a><a id="command-2"></a><a id="command-3"></a><a id="probe-vbltest"></a>
