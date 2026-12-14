# Passed — x86_64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/bin/drmdevice</code>](#entry-1) | Executed | <code>/usr/bin/drmdevice</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/bin/modeprint</code>](#entry-2) | Executed | <code>/usr/bin/modeprint vmwgfx</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/bin/modetest</code>](#entry-3) | Executed | <code>/usr/bin/modetest -M vmwgfx -c</code> | 0 | Recorded command completed successfully. |

---

<a id="entry-1"></a>

## drmdevice

- File / descriptor: <code>/usr/bin/drmdevice</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/bin/drmdevice
```

Key recorded output (64 total output lines):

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

Original output member: <code>runtime/entry-00001.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## modeprint

- File / descriptor: <code>/usr/bin/modeprint</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/bin/modeprint vmwgfx
```

Key recorded output (239 total output lines):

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

Original output member: <code>runtime/entry-00008.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## modetest

- File / descriptor: <code>/usr/bin/modetest</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/bin/modetest -M vmwgfx -c
```

Key recorded output (289 total output lines):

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

Original output member: <code>runtime/entry-00009.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
