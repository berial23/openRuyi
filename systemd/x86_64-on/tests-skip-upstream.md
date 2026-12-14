# Skipped by upstream — x86_64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/lib/systemd/tests/unit-tests/test-barrier</code>](#entry-1) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-barrier</code> | 77 | test-barrier: slow tests are disabled, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-boot-timestamps</code>](#entry-2) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-boot-timestamps</code> | 77 | test-boot-timestamps: access to firmware variables not possible, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-bpf-devices</code>](#entry-3) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-bpf-devices</code> | 77 | test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system |
| [<code>/usr/lib/systemd/tests/unit-tests/test-bpf-firewall</code>](#entry-4) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-bpf-firewall</code> | 77 | test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs</code>](#entry-5) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs</code> | 77 | test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs</code>](#entry-6) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs</code> | 77 | test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-btrfs</code>](#entry-7) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-btrfs</code> | 77 | test-btrfs: /var/tmp is not on btrfs, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-cgroup-mask</code>](#entry-8) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-mask</code> | 77 | The upstream test reported a skip; see its recorded output below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-copy</code>](#entry-9) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-copy</code> | 77 | test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device; test-copy: slow tests are disabled, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-execute</code>](#entry-10) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-execute</code> | 77 | test-execute: /sys is mounted read-only, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-path</code>](#entry-11) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-path</code> | 77 | test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.; test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.; test-path: Failed to start service path-modified.service: failed/resources, skipping tests.; test-path: Failed to start service path-changed.service: failed/resources, skipping tests.; test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.; test-path: Failed to start service path-exists.service: failed/resources, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-pe-binary</code>](#entry-12) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-pe-binary</code> | 77 | test-pe-binary: slow tests disabled, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-procfs-util</code>](#entry-13) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-procfs-util</code> | 77 | test-procfs-util: can't set tasks limit, skipping tests: Read-only file system |
| [<code>/usr/lib/systemd/tests/unit-tests/test-recurse-dir</code>](#entry-14) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-recurse-dir</code> | 77 | test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor</code>](#entry-15) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor</code> | 77 | test-sd-device-monitor: Running in container, skipping tests. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-udev.py</code>](#entry-16) | Executed | <code>python3 /usr/lib/systemd/tests/unit-tests/test-udev.py</code> | 77 | The upstream test reported a skip; see its recorded output below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-unit-name</code>](#entry-17) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-unit-name</code> | 77 | The upstream test reported a skip; see its recorded output below. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-watch-pid</code>](#entry-18) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-watch-pid</code> | 77 | test-watch-pid: cgroupfs not available, skipping tests: Read-only file system |
| [<code>/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio</code>](#entry-19) | Executed | <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio</code> | 77 | test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests. |

---

<a id="entry-1"></a>

## test-barrier

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-barrier</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-barrier: slow tests are disabled, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-barrier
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
test-barrier: slow tests are disabled, skipping tests.
```

Upstream skip output:

```text
1 × test-barrier: slow tests are disabled, skipping tests.
```

Original output member: <code>runtime/entry-00437.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## test-boot-timestamps

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-boot-timestamps</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-boot-timestamps: access to firmware variables not possible, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-boot-timestamps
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

Key recorded output (5 total output lines):

```text
Failed to read ACPI FPDT: No such file or directory
Found container virtualization podman.
Failed to read EFI loader data: Operation not supported
Failed to read variables: Operation not supported
test-boot-timestamps: access to firmware variables not possible, skipping tests.
```

Upstream skip output:

```text
1 × test-boot-timestamps: access to firmware variables not possible, skipping tests.
```

Original output member: <code>runtime/entry-00444.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## test-bpf-devices

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-bpf-devices</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-devices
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

Key recorded output (14 total output lines):

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.0 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.0 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system
```

Upstream skip output:

```text
1 × test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system
```

Original output member: <code>runtime/entry-00447.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-4"></a>

## test-bpf-firewall

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-bpf-firewall</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-firewall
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

Key recorded output (2 total output lines):

```text
Found container virtualization podman.
test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

Upstream skip output:

```text
1 × test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

Original output member: <code>runtime/entry-00448.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-5"></a>

## test-bpf-foreign-programs

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs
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

Key recorded output (2 total output lines):

```text
Found container virtualization podman.
test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

Upstream skip output:

```text
1 × test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

Original output member: <code>runtime/entry-00449.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-6"></a>

## test-bpf-restrict-fs

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs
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

Key recorded output (220 total output lines):

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.1 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Failed to determine whether '/run/credentials/proc-asound.mount' is the root file system: No such file or directory
proc-asound.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-sysrq\x2dtrigger.mount' is the root file system: No such file or directory
proc-sysrq\x2dtrigger.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-fs.mount' is the root file system: No such file or directory
proc-fs.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-keys.mount' is the root file system: No such file or directory
proc-keys.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/run-podman\x2dinit.mount' is the root file system: No such file or directory
run-podman\x2dinit.mount: Changed dead -> mounted
test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.
Failed to determine whether '/tmp/systemd-temporary-ts2h5x/generator' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-ts2h5x/generator.early' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-ts2h5x/generator.late' is the root file system: No such file or directory
```

Upstream skip output:

```text
1 × test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.
```

Original output member: <code>runtime/entry-00450.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-7"></a>

## test-btrfs

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-btrfs</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-btrfs: /var/tmp is not on btrfs, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-btrfs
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
test-btrfs: /var/tmp is not on btrfs, skipping tests.
```

Upstream skip output:

```text
1 × test-btrfs: /var/tmp is not on btrfs, skipping tests.
```

Original output member: <code>runtime/entry-00451.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-8"></a>

## test-cgroup-mask

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-cgroup-mask</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

The upstream test reported a skip; see its recorded output below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-mask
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
/* test_cgroup_device_permissions */
/* test_cg_mask_to_string */
/* systemd not booted, skipping test_cgroup_mask */
```

Original output member: <code>runtime/entry-00479.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-9"></a>

## test-copy

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-copy</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device; test-copy: slow tests are disabled, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-copy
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

Key recorded output (26 total output lines):

```text
/* test_copy_times_clamp */
/* test_copy_with_verity */
test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device
/* test_copy_verify_linked */
/* test_copy_lock */
/* test_copy_holes_with_gaps */
/* test_copy_holes */
/* test_copy_proc */
test_copy_bytes_regular_file_one max_bytes=32000
/* test_copy_bytes */
/* test_copy_tree_fifo_chmod_symlink_race */
test-copy: slow tests are disabled, skipping tests.
/* test_copy_tree_at_symlink */
/* test_copy_tree */
Failed to determine whether '/tmp/test-copy_tree-copy/' is the root file system: No such file or directory
Failed to determine whether '/tmp/test-copy_tree/' is the root file system: No such file or directory
denycontents is in the denylist, not recursing
ignore/file is in the denylist, ignoring
/* test_copy_file_fd */
/* test_copy_tree_replace_dirs */
/* test_copy_tree_replace_file */
/* test_copy_file */
```

Upstream skip output:

```text
1 × test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device
1 × test-copy: slow tests are disabled, skipping tests.
```

Original output member: <code>runtime/entry-00495.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-10"></a>

## test-execute

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-execute</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-execute: /sys is mounted read-only, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-execute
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

Key recorded output (14 total output lines):

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.5 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.5 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
test-execute: /sys is mounted read-only, skipping tests.
```

Upstream skip output:

```text
1 × test-execute: /sys is mounted read-only, skipping tests.
```

Original output member: <code>runtime/entry-00551.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-11"></a>

## test-path

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-path</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.; test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.; test-path: Failed to start service path-modified.service: failed/resources, skipping tests.; test-path: Failed to start service path-changed.service: failed/resources, skipping tests.; test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.; test-path: Failed to start service path-exists.service: failed/resources, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-path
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

Key recorded output (108 total output lines):

```text
/* test_path_makedirectory_directorymode */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
/* test_path_directorynotempty */
line 162: path-exists.path: state = running; result = success (left: 29998940)
line 162: path-exists.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-exists.service: Failed to spawn 'start' task: Read-only file system
path-exists.service: Failed with result 'resources'.
line 162: path-exists.path: state = running; result = success (left: 29997957)
line 162: path-exists.service: state = failed; result = resources
test-path: Failed to start service path-exists.service: failed/resources, skipping tests.
```

Upstream skip output:

```text
1 × test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-modified.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-changed.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-exists.service: failed/resources, skipping tests.
```

Original output member: <code>runtime/entry-00686.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-12"></a>

## test-pe-binary

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-pe-binary</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-pe-binary: slow tests disabled, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-pe-binary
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

Key recorded output (41 total output lines):

```text
/* test_uki_hash_empty_pe_does_not_reject */
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_uki_hash_one_bad_among_many_rejected */
Hashing 16 @ 408 → 424
Section .linux with SHA256 is 374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb.
Hashing 0 @ 0 → 0
Section VirtualSize exceeds SizeOfRawData by 67108865 bytes (cap 67108864); refusing to hash.
/* test_uki_hash_canonical_42344_reproducer_pattern */
/* test_pe_load_sections_multi_all_valid */
/* test_pe_load_sections_zero_sections */
/* test_pe_load_sections_uint32_overflow_sum */
PE section raw data exceeds file size.
/* test_pe_load_sections_size_zero_pointer_zero */
/* test_pe_load_sections_size_zero_with_huge_pointer */
/* test_pe_load_sections_pointer_way_past_eof */
/* test_pe_load_sections_section_past_eof_by_one */
/* test_pe_load_sections_section_exactly_fills_file */
/* test_pe_load_sections_valid_in_bounds */
/* test_pe_load_headers_optional_header_too_small */
Optional header too small.
```

Upstream skip output:

```text
1 × test-pe-binary: slow tests disabled, skipping tests.
```

Original output member: <code>runtime/entry-00689.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-13"></a>

## test-procfs-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-procfs-util</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-procfs-util: can't set tasks limit, skipping tests: Read-only file system

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-procfs-util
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

Key recorded output (9 total output lines):

```text
Current system CPU time: 12h 5min 42.890000s
Current CPU ticks: user=1551632 nice=66724 system=957160 idle=291533603 iowait=225979 irq=1417150 softirq=361623 steal=0
Current memory usage: 1.9G
Current number of tasks: 834
kernel.pid_max: 4194304
kernel.threads-max: 62587
Limit of tasks: 62587
Reducing limit by one to 62586…
test-procfs-util: can't set tasks limit, skipping tests: Read-only file system
```

Upstream skip output:

```text
1 × test-procfs-util: can't set tasks limit, skipping tests: Read-only file system
```

Original output member: <code>runtime/entry-00701.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-14"></a>

## test-recurse-dir

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-recurse-dir</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-recurse-dir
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

Key recorded output (2 total output lines):

```text
/* test_must_be_flags */
test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.
```

Upstream skip output:

```text
1 × test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.
```

Original output member: <code>runtime/entry-00711.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-15"></a>

## test-sd-device-monitor

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-sd-device-monitor: Running in container, skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor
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
test-sd-device-monitor: Running in container, skipping tests.
```

Upstream skip output:

```text
1 × test-sd-device-monitor: Running in container, skipping tests.
```

Original output member: <code>runtime/entry-00726.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-16"></a>

## test-udev.py

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-udev.py</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

The upstream test reported a skip; see its recorded output below.

Recorded command and arguments:

```sh
python3 /usr/lib/systemd/tests/unit-tests/test-udev.py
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
Running in a container, skipping the test
```

Original output member: <code>runtime/entry-00775.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-17"></a>

## test-unit-name

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-unit-name</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

The upstream test reported a skip; see its recorded output below.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-name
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

Key recorded output (125 total output lines):

```text
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/* test_unit_name_prefix_equal */
/* test_unit_name_from_dbus_path */
/* test_unit_name_to_prefix */
/* test_unit_name_path_unescape */
/* test_unit_name_template */
/* test_unit_name_escape */
-.mount
/
n/a
foo-bar.mount
/foo/bar
waldoaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa_7736d9ed33c2ec55.mount
foo@waldo.service
```

Original output member: <code>runtime/entry-00782.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-18"></a>

## test-watch-pid

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-watch-pid</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-watch-pid: cgroupfs not available, skipping tests: Read-only file system

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-watch-pid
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

Key recorded output (14 total output lines):

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.21 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.21 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
test-watch-pid: cgroupfs not available, skipping tests: Read-only file system
```

Upstream skip output:

```text
1 × test-watch-pid: cgroupfs not available, skipping tests: Read-only file system
```

Original output member: <code>runtime/entry-00802.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-19"></a>

## test-console-stdio

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 77
- Execution UID: 0

test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio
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

Key recorded output (2 total output lines):

```text
/* test_make_console_stdio */
test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
```

Upstream skip output:

```text
1 × test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
```

Original output member: <code>runtime/entry-00807.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
