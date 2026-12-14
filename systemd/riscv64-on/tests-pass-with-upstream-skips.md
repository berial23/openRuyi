# Passed with upstream skips — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/lib/systemd/tests/unit-tests/test-bus-chat</code>](#entry-1) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-bus-chat</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-cgroup-setup</code>](#entry-2) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-setup</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-cgroup-util</code>](#entry-3) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-devnum-util</code>](#entry-4) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-devnum-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-journal-flush</code>](#entry-5) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-journal-flush</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-kexec</code>](#entry-6) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-kexec</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-load-fragment</code>](#entry-7) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-load-fragment</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-localed-util</code>](#entry-8) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-localed-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-loop-util</code>](#entry-9) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-loop-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-namespace</code>](#entry-10) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-namespace</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-nsresource</code>](#entry-11) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-nsresource</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-oomd-util</code>](#entry-12) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-oomd-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-parse-util</code>](#entry-13) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-parse-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-pressure</code>](#entry-14) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-pressure</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu</code>](#entry-15) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-qrcode-util</code>](#entry-16) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-qrcode-util</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-reread-partition-table</code>](#entry-17) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-reread-partition-table</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-seccomp</code>](#entry-18) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-seccomp</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-time-util</code>](#entry-19) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-time-util</code> | 0 | Command completed; upstream skip output is shown below. |

---

<a id="entry-1"></a>

## test-bus-chat

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-bus-chat</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-chat
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (44 total output lines):

```text
/* test_chat */
Peer ID is a39fcc324b85d0cc9186c0dc6b1b7dfe.
Unique ID: :1.0
Can send file handles: 1
Initialized...
server: Got message! member=NameAcquired pid=134 label=kernel
server: Match triggered! destination=n/a interface=org.freedesktop.DBus member=NameOwnerChanged
[root] root
  [type]
    [value] <4>
      [interface]
        [value] <org.freedesktop.DBus>
          [member]
            [value] <NameOwnerChanged>
              [leaf] 0x2aaad3d4ea/(nil)
        [value] <foo.bar>
            [value] <NotifyTo>
            [value] <Notify>
```

Upstream skip output:

```text
1 × test-bus-chat: Running with dbus-daemon, which doesn't support fd passing with truncation, skipping tests.
```

Original output member: <code>runtime/entry-00454.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## test-cgroup-setup

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-setup</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-setup
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (7 total output lines):

```text
/* test_cg_create */
Paths for test:
/test-a
/test-b
Failed to trim cgroup '/test-a': Read-only file system
Failed to trim cgroup '/test-b': Read-only file system
test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system
```

Upstream skip output:

```text
1 × test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system
```

Original output member: <code>runtime/entry-00480.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## test-cgroup-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (149 total output lines):

```text
/* test_cgroupid */
/* test_bfq_weight_conversion */
/* test_cg_get_keyed_attribute */
test-cgroup-util: /init.scope/cpu.stat not accessible, skipping tests: No such file or directory
/* systemd not booted, skipping test_mask_supported */
/* test_shift_path */
/* test_slice_to_path */
unit: foobar.slice
check_p_g_u: /system.slice/getty####@tty6.service/xxx → (null) -6 expected (null) -6
check_p_g_u: /system.slice/system-waldo.slice/foobar.service/sdfdsaf → foobar.service 0 expected foobar.service 0
check_p_g_u: /system.slice/system-waldo.slice/_cpu.service/sdfdsaf → cpu.service 0 expected cpu.service 0
check_p_g_u: /user.slice/user-1000.slice/user@1000.service/server.service → user@1000.service 0 expected user@1000.service 0
check_p_g_u: /user.slice/user-1000.slice/user@.service/server.service → (null) -6 expected (null) -6
check_p_d_u: getty@tty2.service → getty@tty2.service 0 expected getty@tty2.service 0
check_p_d_u: getty@tty2.service/ → getty@tty2.service 0 expected getty@tty2.service 0
check_p_d_u: getty@tty2.service/xxx → getty@tty2.service 0 expected getty@tty2.service 0
check_p_d_u: getty@.service/ → (null) -6 expected (null) -6
check_p_d_u: getty@.service → (null) -6 expected (null) -6
check_p_d_u: getty.service → getty.service 0 expected getty.service 0
check_p_d_u: getty → (null) -6 expected (null) -6
check_p_d_u: getty/waldo → (null) -6 expected (null) -6
check_p_d_u: _cpu.service → cpu.service 0 expected cpu.service 0
```

Upstream skip output:

```text
1 × test-cgroup-util: /init.scope/cpu.stat not accessible, skipping tests: No such file or directory
```

Original output member: <code>runtime/entry-00481.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-4"></a>

## test-devnum-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-devnum-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-devnum-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (11 total output lines):

```text
/* test_devnum_to_ptr */
/* test_devnum_format_str */
/* test_device_path_make_canonical */
Device /dev/null cannot be resolved, skipping test
Device /dev/zero cannot be resolved, skipping test
Device /dev/full cannot be resolved, skipping test
Device /dev/random cannot be resolved, skipping test
Device /dev/urandom cannot be resolved, skipping test
Device /dev/tty cannot be resolved, skipping test
/* test_device_major_minor_valid */
/* test_parse_devnum */
```

Upstream skip output:

```text
1 × Device /dev/null cannot be resolved, skipping test
1 × Device /dev/zero cannot be resolved, skipping test
1 × Device /dev/full cannot be resolved, skipping test
1 × Device /dev/random cannot be resolved, skipping test
1 × Device /dev/urandom cannot be resolved, skipping test
1 × Device /dev/tty cannot be resolved, skipping test
```

Original output member: <code>runtime/entry-00508.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-5"></a>

## test-journal-flush

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-journal-flush</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-flush
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (4 total output lines):

```text
/* test_journal_flush_compact */
test-journal-flush: No journal entry found, skipping tests.
/* test_journal_flush */
```

Upstream skip output:

```text
2 × test-journal-flush: No journal entry found, skipping tests.
```

Original output member: <code>runtime/entry-00600.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-6"></a>

## test-kexec

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-kexec</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-kexec
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (11 total output lines):

```text
/* test_system_kernel */
test-kexec: No kernel image found on this system, skipping tests: No such file or directory
/* test_zboot_synthetic */
Loaded shared library 'libz.so.1' via dlopen().
gzip compression finished (512 -> 26 bytes, 5.1%)
Detected ZBOOT image '/tmp/test-kexec-zboot.BmKFZa' (compression=gzip, offset=64, size=26)
/* test_gzip_round_trip */
gzip compression finished (4096 -> 40 bytes, 1.0%)
Detected gzip-compressed kernel '/tmp/test-kexec-gz.FlO0l8', decompressing.
gzip decompression finished (40 -> 4096 bytes, 10240.0%)
/* test_passthrough_unrecognized */
```

Upstream skip output:

```text
1 × test-kexec: No kernel image found on this system, skipping tests: No such file or directory
```

Original output member: <code>runtime/entry-00615.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-7"></a>

## test-load-fragment

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-load-fragment</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-load-fragment
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (1953 total output lines):

```text
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/* test_config_parse_rlimit */
fake:1: Failed to parse LimitNOFILE=10:20:30, ignoring: Invalid argument
fake:1: Failed to parse LimitNOFILE=wat:wat, ignoring: Invalid argument
fake:1: Failed to parse LimitNOFILE=66:wat, ignoring: Invalid argument
fake:1: Soft resource limit chosen higher than hard limit, ignoring: 200:100
/* test_config_parse_capability_set */
FinalKillSignal=SIGNAL
WatchdogSignal=SIGNAL
RuntimeMaxSec=SECONDS
RuntimeRandomizedExtraSec=SECONDS
TimeoutStopSec=SECONDS
OOMPolicy=OTHER

[Install]
Alias=OTHER
WantedBy=OTHER
RequiredBy=OTHER
UpheldBy=OTHER
Also=OTHER
DefaultInstance=OTHER
```

Original output member: <code>runtime/entry-00626.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-8"></a>

## test-localed-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-localed-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-localed-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (47 total output lines):

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
/* test_x11_context_normalize */
/* test_x11_convert_to_vconsole */
/* test empty layout (:) */
/* test leading-comma layout */
/* test without variant, new mapping (es:) */
Found legacy keymap es with score 12
/* test with unknown variant, new mapping (es:foobar) */
/* test leading-dash keymap */
/* test with known variant, new mapping (es:dvorak) */
/* test with old mapping (fr:latin9) */
/* test with a compound mapping (ru,us) */
/* test with a simple mapping (us) */
/* test with a converted keymap (gh:) */
test-localed-util: keymaps are not installed, skipping tests.
/* test_find_legacy_keymap */
Found legacy keymap pl2 with score 12
Found legacy keymap pl2 with score 7
/* test_find_converted_keymap */
/* test_find_language_fallback */
```

Upstream skip output:

```text
2 × test-localed-util: keymaps are not installed, skipping tests.
```

Original output member: <code>runtime/entry-00629.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-9"></a>

## test-loop-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-loop-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-loop-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (72 total output lines):

```text
Fri 2026-12-11 04:40:47 UTC (1277) /* test_partscan_required_for_nested_mbr */
Fri 2026-12-11 04:40:47 UTC (1277) Found container virtualization podman.
Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
Fri 2026-12-11 04:40:47 UTC (1277) /* test_partscan_required_for_nested_gpt */
Fri 2026-12-11 04:40:47 UTC (1277) /* test_partscan_not_needed_without_partition_table */
Fri 2026-12-11 04:40:47 UTC (1277) /* test_partscan_required */
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator swap: encrypted+encryptedwithintegrity+unprotected+unused.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator root-verity: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator usr-verity: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator root-verity-sig: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator usr-verity-sig: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator tmp: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Found for designator var: absent.
Fri 2026-12-11 04:40:48 UTC (1277) Failed to flush block device cache, ignoring: Inappropriate ioctl for device
Fri 2026-12-11 04:40:48 UTC (1277) No type detected on partition /var/tmp/.#sfdisk35f454e2c430456c4
Fri 2026-12-11 04:40:48 UTC (1277) No type detected on partition /var/tmp/.#sfdisk35f454e2c430456c5
Fri 2026-12-11 04:40:48 UTC (1277) No type detected on partition /var/tmp/.#sfdisk35f454e2c430456c3
Fri 2026-12-11 04:40:48 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
```

Upstream skip output:

```text
5 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
2 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, skipping tests.
1 × Fri 2026-12-11 04:40:48 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
```

Original output member: <code>runtime/entry-00637.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-10"></a>

## test-namespace

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-namespace</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-namespace
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (24 total output lines):

```text
/* test_detach_mount_namespace_harder */
/* test_namespace_get_leader */
PID hierarchy: 1330 ← 1333 ← 1334
/* test_process_is_owned_by_uid */
/* test_namespace_open_by_id */
test-namespace: not in initial user namespace or missing CAP_SYS_ADMIN, skipping tests.
/* test_userns_get_base_uid */
/* test_namespace_is_init */
In root namespace of type 'net': yes
In root namespace of type 'mnt': don't know
In root namespace of type 'pid': no
In root namespace of type 'user': yes
In root namespace of type 'uts': no
In root namespace of type 'time': yes
/* test_idmapping_supported */
/* test_protect_kernel_logs */
test-namespace: in container, skipping tests.
/* test_fd_is_namespace */
/* test_ipcns */
/* test_netns */
/* test_tmpdir */
/* test_namespace_cleanup_tmpdir */
```

Upstream skip output:

```text
1 × test-namespace: not in initial user namespace or missing CAP_SYS_ADMIN, skipping tests.
1 × test-namespace: in container, skipping tests.
```

Original output member: <code>runtime/entry-00655.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-11"></a>

## test-nsresource

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-nsresource</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-nsresource
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (6 total output lines):

```text
/* test_delegatetap */
Successfully forked off '(sd-mkuserns)' as PID 1957.
PR_SET_MM_ARG_START failed: Operation not permitted
json-stream: Failed to connect to /run/systemd/io.systemd.NamespaceResource: No such file or directory
Failed to connect to namespace resource manager: No such file or directory
test-nsresource: systemd-nsresourced cannot be reached, skipping tests: No such file or directory
```

Upstream skip output:

```text
1 × test-nsresource: systemd-nsresourced cannot be reached, skipping tests: No such file or directory
```

Original output member: <code>runtime/entry-00671.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-12"></a>

## test-oomd-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-oomd-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-oomd-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (50 total output lines):

```text
/* test_oomd_fetch_cgroup_oom_preference */
test-oomd-util: system does not support pressure, skipping tests.
/* test_oomd_sort_cgroups */
Failed to get owner/group from /boop.slice: No such file or directory
Failed to get owner/group from /herp.slice: No such file or directory
Failed to get owner/group from /herp.slice/derp.scope/sheep.service: No such file or directory
Failed to get owner/group from /omitted.slice: No such file or directory
Failed to get owner/group from /avoid.slice: No such file or directory
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.7 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.7 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
test-oomd-util: Failed to enter a test cgroup scope, skipping tests: Read-only file system
test-oomd-util: Failed to enter cgroup root, skipping tests: Read-only file system
/* test_oomd_cgroup_kill */
```

Upstream skip output:

```text
2 × test-oomd-util: system does not support pressure, skipping tests.
1 × test-oomd-util: Failed to enter a test cgroup scope, skipping tests: Read-only file system
1 × test-oomd-util: Failed to enter cgroup root, skipping tests: Read-only file system
```

Original output member: <code>runtime/entry-00677.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-13"></a>

## test-parse-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-parse-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (23 total output lines):

```text
/* test_safe_atolli */
/* test_safe_atou_bounded */
/* test_parse_range */
/* test_parse_size_si */
/* test_parse_size_iec */
/* test_parse_mode */
/* test_parse_pid */
/* test_parse_boolean */
/* test_parse_errno */
/* test_parse_nice */
/* test_safe_atod */
test-parse-util: locale de_DE.utf8 not found, skipping tests: No such file or directory
/* test_safe_atoux64 */
/* test_safe_atoi64 */
/* test_safe_atou64 */
/* test_safe_atoux16 */
/* test_safe_atoi16 */
/* test_safe_atou16 */
/* test_parse_capability_set */
/* test_nft_identifier_valid */
/* test_parse_loadavg_fixed_point */
/* test_parse_mtu */
```

Upstream skip output:

```text
1 × test-parse-util: locale de_DE.utf8 not found, skipping tests: No such file or directory
```

Original output member: <code>runtime/entry-00685.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-14"></a>

## test-pressure

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-pressure</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-pressure
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (50 total output lines):

```text
/* test_real_io_pressure */
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.15 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.17 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
test-pressure: can't issue transient unit call, skipping tests: Input/output error
Bus n/a: changing state RUNNING → CLOSED
/* test_fake_io_pressure */
pressure event: fifo event source
pressure event: socket event source
/* test_fake_cpu_pressure */
/* test_fake_memory_pressure */
Trimmed 3.9K from memory pool 0x3fb1c92c20. (0B left)
Trimmed 3.9K from memory pool 0x3fb1c92c40. (0B left)
```

Upstream skip output:

```text
3 × test-pressure: can't issue transient unit call, skipping tests: Input/output error
```

Original output member: <code>runtime/entry-00695.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-15"></a>

## test-qmp-client-qemu

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (6 total output lines):

```text
/* test_qmp_client_qemu_add_fd */
test-qmp-client-qemu: QEMU not found, skipping tests.
/* test_qmp_client_qemu_query_status */
/* test_qmp_client_qemu_handshake_and_schema */
```

Upstream skip output:

```text
3 × test-qmp-client-qemu: QEMU not found, skipping tests.
```

Original output member: <code>runtime/entry-00705.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-16"></a>

## test-qrcode-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-qrcode-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-qrcode-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (1 total output lines):

```text
[0;1;39mtest-qrcode-util: not supported, skipping tests.[0m
```

Upstream skip output:

```text
1 × [0;1;39mtest-qrcode-util: not supported, skipping tests.[0m
```

Original output member: <code>runtime/entry-00706.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-17"></a>

## test-reread-partition-table

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-reread-partition-table</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-reread-partition-table
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (3 total output lines):

```text
/* test_rereadpt */
Found container virtualization podman.
test-reread-partition-table: test not available in container, skipping tests.
```

Upstream skip output:

```text
1 × test-reread-partition-table: test not available in container, skipping tests.
```

Original output member: <code>runtime/entry-00713.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-18"></a>

## test-seccomp

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-seccomp</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-seccomp
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (766 total output lines):

```text
/* test_seccomp_suppress_sync */
Loaded shared library 'libseccomp.so.2' via dlopen().
Successfully forked off '(suppress-sync)' as PID 2126.
Skipping PR_SET_MM, as we don't have privileges.
Failed to add filter for system call sync_file_range2, ignoring: Numerical argument out of domain
Failed to add filter for open: Numerical argument out of domain
'(suppress-sync)' succeeded.
seccomp-arch: mips64-n32 → 0xa0000008 → mips64-n32
seccomp-arch: mips-le → 0x40000008 → mips-le
seccomp-arch: mips64-le → 0xc0000008 → mips64-le
seccomp-arch: mips64-le-n32 → 0xe0000008 → mips64-le-n32
seccomp-arch: parisc → 0xf → parisc
seccomp-arch: parisc64 → 0x8000000f → parisc64
seccomp-arch: ppc → 0x14 → ppc
seccomp-arch: ppc64 → 0x80000015 → ppc64
seccomp-arch: ppc64-le → 0xc0000015 → ppc64-le
seccomp-arch: riscv64 → 0xc00000f3 → riscv64
seccomp-arch: s390 → 0x16 → s390
seccomp-arch: s390x → 0x80000016 → s390x
/* test_seccomp_arch_to_string */
/* test_parse_syscall_and_errno */
```

Upstream skip output:

```text
1 × (memory-deny-write-execute): shmat() is already disabled, skipping tests: Permission denied
3 × test-seccomp: Running in container, skipping tests.
```

Original output member: <code>runtime/entry-00731.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-19"></a>

## test-time-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-time-util</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-time-util
```

Recorded environment:

```json
{
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

Key recorded output (42 total output lines):

```text
realtime=1796964082918731
monotonic=1358740352853
boottime=1358740352853
/* test_parse_birth_date */
/* test_parse_calendar_date */
/* test_mktime_or_timegm_usec */
/* test_timezone_offset_change */
TZ=Africa/Casablanca, tzname[0]=+00, tzname[1]=+00
/* test_usec_sub_unsigned */
/* test_usec_add */
/* test_get_timezones */
/* test_timezone_is_valid */
/* test_verify_timezone */
/* test_format_timespan */
/* test_format_timespan_accuracy accuracy=1 */
/* test_format_timespan_accuracy accuracy=1000 */
/* test_format_timespan_accuracy accuracy=1000000 */
/* test_parse_nsec */
/* test_parse_time */
/* test_parse_sec_def_infinity */
/* test_parse_sec_fix_0 */
/* test_parse_sec */
```

Upstream skip output:

```text
2 × test-time-util: slow tests are disabled, skipping tests.
```

Original output member: <code>runtime/entry-00762.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
