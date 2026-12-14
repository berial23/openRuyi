# Passed — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/bin/drmdevice</code>](#entry-1) | Executed | <code>/usr/bin/drmdevice</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/bin/modeprint</code>](#entry-2) | Executed | <code>/usr/bin/modeprint spacemit</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/bin/modetest</code>](#entry-3) | Executed | <code>/usr/bin/modetest -M spacemit -c</code> | 0 | Recorded command completed successfully. |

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

Key recorded output (29 total output lines):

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
/usr/bin/modeprint spacemit
```

Key recorded output (36 total output lines):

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
/usr/bin/modetest -M spacemit -c
```

Key recorded output (28 total output lines):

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

Original output member: <code>runtime/entry-00009.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
