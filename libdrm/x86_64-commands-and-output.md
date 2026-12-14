# libdrm — x86_64 individual commands and output

[Return to the reviewer report](README.md#test-results).

Every executed installed-test entry is recorded below, including its exact arguments, environment, final result, exit status, prerequisites and the complete output excerpt retained in the original report. No entry is hidden behind numbered pages. The main report separately lists every unexecuted entry, candidate command and missing prerequisite; those entries have no process output.

**3 executed entries:** 3 passed.

Execution UID: **0** unless an entry explicitly records another UID.

## Individual command records

Expand a named entry to read its command and output. Failed entries are expanded by default.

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

[Saved scripts, complete logs and original filename mapping](appendix.md).
