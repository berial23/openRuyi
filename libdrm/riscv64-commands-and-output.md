# libdrm — riscv64 individual commands and output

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

[Saved scripts, complete logs and original filename mapping](appendix.md).
