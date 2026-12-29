# libdrm · riscv64

**Installed tests** · With `--with tests`, the main RPM installs only `drmdevice`, `modeprint` and `modetest` in `/usr/bin`.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – |
| x86_64 | 1 (on) | 3 | 3 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – |
| riscv64 | 1 (on) | 3 | 3 | 0 | 0 |

The SpacemiT driver reported one connector. DP-1 was disconnected, so the query returned no display modes.

<a id="on-1"></a><a id="on-3"></a><a id="on-4"></a><a id="on-5"></a><a id="on-6"></a><a id="on-7"></a><a id="on-8"></a><a id="on-11"></a><a id="on-12"></a><a id="on-13"></a><a id="on-14"></a><a id="on-15"></a><a id="on-16"></a><a id="on-17"></a><a id="on-18"></a><a id="on-19"></a><a id="probe-vbltest"></a>
<a id="riscv64-off"></a>
<a id="riscv64-on"></a>

<a id="on-2"></a><a id="command-1"></a>

## 1. drmdevice · PASS

Enumerate DRM devices and inspect their device nodes.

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

<a id="on-9"></a><a id="command-2"></a>

## 2. modeprint · PASS

List connectors, encoders, display controllers and available modes.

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
	mode           : 0x2af89de5cc
	gamma size     : 256

Ok
```

</details>

<a id="on-10"></a><a id="command-3"></a>

## 3. modetest · PASS

Query connector status and display modes without setting a mode.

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
