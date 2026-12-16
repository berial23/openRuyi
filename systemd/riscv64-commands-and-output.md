# systemd — riscv64 individual commands and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **810 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Environment prerequisites missing | 399 | 0 | 399 |
| Manual interaction required | 16 | 0 | 16 |
| Passed | 356 | 356 | 0 |
| Hardware prerequisites missing | 1 | 0 | 1 |
| Skipped by upstream | 19 | 19 | 0 |
| Passed with upstream skips | 19 | 19 | 0 |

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

**810 installed entries:** 399 environment prerequisites missing; 16 manual interaction required; 356 passed; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips.

Recorded process runs: **394** (including **0** prerequisite-limited probes); not executed: **416**.

Execution UID: **0** unless an entry explicitly records another UID.

## Recorded environments

Repeated overrides are defined once; each command names its environment below.

### E1

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

### E2

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
  "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
  "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
  "SYSTEMD_LOG_LEVEL": "info",
  "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
}
```

## Skipped, prerequisite-limited and failed entries

399 environment prerequisites missing; 16 manual interaction required; 1 hardware prerequisites missing; 19 skipped by upstream; 19 passed with upstream skips.

### Executed commands with upstream skips or failures

Each record below shows its command, full arguments, raw exit and corresponding captured output.

<a id="command-22"></a>

<details open>
<summary>test-barrier — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-barrier: slow tests are disabled, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-barrier
```

**Output:**

```text
test-barrier: slow tests are disabled, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-barrier: slow tests are disabled, skipping tests.
```

</details>

<a id="command-29"></a>

<details open>
<summary>test-boot-timestamps — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-boot-timestamps: access to firmware variables not possible, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-boot-timestamps
```

**Output:**

```text
Failed to read ACPI FPDT: No such file or directory
Found container virtualization podman.
Failed to read EFI loader data: Operation not supported
Failed to read variables: Operation not supported
test-boot-timestamps: access to firmware variables not possible, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-boot-timestamps: access to firmware variables not possible, skipping tests.
```

</details>

<a id="command-32"></a>

<details open>
<summary>test-bpf-devices — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-devices
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-bpf-devices: Failed to prepare cgroup subtree, skipping tests: Read-only file system
```

</details>

<a id="command-33"></a>

<details open>
<summary>test-bpf-firewall — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-firewall
```

**Output:**

```text
Found container virtualization podman.
test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

</details>

<a id="command-34"></a>

<details open>
<summary>test-bpf-foreign-programs — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs
```

**Output:**

```text
Found container virtualization podman.
test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

</details>

<a id="command-35"></a>

<details open>
<summary>test-bpf-restrict-fs — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs
```

**Output:**

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.1 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Failed to determine whether '/run/credentials/proc-scsi.mount' is the root file system: No such file or directory
proc-scsi.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/bundle.mount' is the root file system: No such file or directory
bundle.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/sys-firmware.mount' is the root file system: No such file or directory
sys-firmware.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/tmp.mount' is the root file system: No such file or directory
tmp.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-keys.mount' is the root file system: No such file or directory
proc-keys.mount: Changed dead -> mounted
test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.
Failed to determine whether '/tmp/systemd-temporary-mNH8Xh/generator' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-mNH8Xh/generator.early' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-mNH8Xh/generator.late' is the root file system: No such file or directory
```

**Upstream skip messages:**

```text
1 × test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.
```

</details>

<a id="command-36"></a>

<details open>
<summary>test-btrfs — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-btrfs: /var/tmp is not on btrfs, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-btrfs
```

**Output:**

```text
test-btrfs: /var/tmp is not on btrfs, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-btrfs: /var/tmp is not on btrfs, skipping tests.
```

</details>

<a id="command-39"></a>

<details open>
<summary>test-bus-chat — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-bus-chat: Running with dbus-daemon, which doesn't support fd passing with truncation, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-chat
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-bus-chat: Running with dbus-daemon, which doesn't support fd passing with truncation, skipping tests.
```

</details>

<a id="command-64"></a>

<details open>
<summary>test-cgroup-mask — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

The recorded output reports an upstream skip.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-mask
```

**Output:**

```text
/* test_cgroup_device_permissions */
/* test_cg_mask_to_string */
/* systemd not booted, skipping test_cgroup_mask */
```

</details>

<a id="command-65"></a>

<details open>
<summary>test-cgroup-setup — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-setup
```

**Output:**

```text
/* test_cg_create */
Paths for test:
/test-a
/test-b
Failed to trim cgroup '/test-a': Read-only file system
Failed to trim cgroup '/test-b': Read-only file system
test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system
```

**Upstream skip messages:**

```text
1 × test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system
```

</details>

<a id="command-66"></a>

<details open>
<summary>test-cgroup-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-cgroup-util: /init.scope/cpu.stat not accessible, skipping tests: No such file or directory

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-util
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-cgroup-util: /init.scope/cpu.stat not accessible, skipping tests: No such file or directory
```

</details>

<a id="command-80"></a>

<details open>
<summary>test-copy — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device
1 × test-copy: slow tests are disabled, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-copy
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device
1 × test-copy: slow tests are disabled, skipping tests.
```

</details>

<a id="command-93"></a>

<details open>
<summary>test-devnum-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × Device /dev/null cannot be resolved, skipping test
1 × Device /dev/zero cannot be resolved, skipping test
1 × Device /dev/full cannot be resolved, skipping test
1 × Device /dev/random cannot be resolved, skipping test
1 × Device /dev/urandom cannot be resolved, skipping test
1 × Device /dev/tty cannot be resolved, skipping test

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-devnum-util
```

**Output:**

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

**Upstream skip messages:**

```text
1 × Device /dev/null cannot be resolved, skipping test
1 × Device /dev/zero cannot be resolved, skipping test
1 × Device /dev/full cannot be resolved, skipping test
1 × Device /dev/random cannot be resolved, skipping test
1 × Device /dev/urandom cannot be resolved, skipping test
1 × Device /dev/tty cannot be resolved, skipping test
```

</details>

<a id="command-136"></a>

<details open>
<summary>test-execute — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-execute: /sys is mounted read-only, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-execute
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-execute: /sys is mounted read-only, skipping tests.
```

</details>

<a id="command-185"></a>

<details open>
<summary>test-journal-flush — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

2 × test-journal-flush: No journal entry found, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-flush
```

**Output:**

```text
/* test_journal_flush_compact */
test-journal-flush: No journal entry found, skipping tests.
/* test_journal_flush */
```

**Upstream skip messages:**

```text
2 × test-journal-flush: No journal entry found, skipping tests.
```

</details>

<a id="command-200"></a>

<details open>
<summary>test-kexec — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-kexec: No kernel image found on this system, skipping tests: No such file or directory

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-kexec
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-kexec: No kernel image found on this system, skipping tests: No such file or directory
```

</details>

<a id="command-211"></a>

<details open>
<summary>test-load-fragment — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

The recorded output reports an upstream skip.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-load-fragment
```

**Output:**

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

</details>

<a id="command-214"></a>

<details open>
<summary>test-localed-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

2 × test-localed-util: keymaps are not installed, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-localed-util
```

**Output:**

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

**Upstream skip messages:**

```text
2 × test-localed-util: keymaps are not installed, skipping tests.
```

</details>

<a id="command-222"></a>

<details open>
<summary>test-loop-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

5 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
2 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, skipping tests.
1 × Fri 2026-12-11 04:40:48 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-loop-util
```

**Output:**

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

**Upstream skip messages:**

```text
5 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
2 × Fri 2026-12-11 04:40:47 UTC (1277) test-loop-util: Test not supported in a container/chroot, skipping tests.
1 × Fri 2026-12-11 04:40:48 UTC (1277) test-loop-util: Test not supported in a container/chroot, requires udev/uevent notifications, skipping tests.
```

</details>

<a id="command-240"></a>

<details open>
<summary>test-namespace — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-namespace: not in initial user namespace or missing CAP_SYS_ADMIN, skipping tests.
1 × test-namespace: in container, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-namespace
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-namespace: not in initial user namespace or missing CAP_SYS_ADMIN, skipping tests.
1 × test-namespace: in container, skipping tests.
```

</details>

<a id="command-256"></a>

<details open>
<summary>test-nsresource — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-nsresource: systemd-nsresourced cannot be reached, skipping tests: No such file or directory

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-nsresource
```

**Output:**

```text
/* test_delegatetap */
Successfully forked off '(sd-mkuserns)' as PID 1957.
PR_SET_MM_ARG_START failed: Operation not permitted
json-stream: Failed to connect to /run/systemd/io.systemd.NamespaceResource: No such file or directory
Failed to connect to namespace resource manager: No such file or directory
test-nsresource: systemd-nsresourced cannot be reached, skipping tests: No such file or directory
```

**Upstream skip messages:**

```text
1 × test-nsresource: systemd-nsresourced cannot be reached, skipping tests: No such file or directory
```

</details>

<a id="command-262"></a>

<details open>
<summary>test-oomd-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

2 × test-oomd-util: system does not support pressure, skipping tests.
1 × test-oomd-util: Failed to enter a test cgroup scope, skipping tests: Read-only file system
1 × test-oomd-util: Failed to enter cgroup root, skipping tests: Read-only file system

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-oomd-util
```

**Output:**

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

**Upstream skip messages:**

```text
2 × test-oomd-util: system does not support pressure, skipping tests.
1 × test-oomd-util: Failed to enter a test cgroup scope, skipping tests: Read-only file system
1 × test-oomd-util: Failed to enter cgroup root, skipping tests: Read-only file system
```

</details>

<a id="command-270"></a>

<details open>
<summary>test-parse-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-parse-util: locale de_DE.utf8 not found, skipping tests: No such file or directory

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-util
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-parse-util: locale de_DE.utf8 not found, skipping tests: No such file or directory
```

</details>

<a id="command-271"></a>

<details open>
<summary>test-path — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-modified.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-changed.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-exists.service: failed/resources, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-path
```

**Output:**

```text
/* test_path_makedirectory_directorymode */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/* test_path_directorynotempty */
line 339: path-directorynotempty.path: state = running; result = success (left: 29998540)
line 339: path-directorynotempty.service: state = dead; result = success
/* test_path_exists */
line 162: path-exists.path: state = running; result = success (left: 29998561)
line 162: path-exists.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-exists.service: Failed to spawn 'start' task: Read-only file system
path-exists.service: Failed with result 'resources'.
line 162: path-exists.path: state = running; result = success (left: 29997614)
line 162: path-exists.service: state = failed; result = resources
test-path: Failed to start service path-exists.service: failed/resources, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-modified.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-changed.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.
1 × test-path: Failed to start service path-exists.service: failed/resources, skipping tests.
```

</details>

<a id="command-274"></a>

<details open>
<summary>test-pe-binary — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-pe-binary: slow tests disabled, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pe-binary
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-pe-binary: slow tests disabled, skipping tests.
```

</details>

<a id="command-280"></a>

<details open>
<summary>test-pressure — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

3 × test-pressure: can't issue transient unit call, skipping tests: Input/output error

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pressure
```

**Output:**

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

**Upstream skip messages:**

```text
3 × test-pressure: can't issue transient unit call, skipping tests: Input/output error
```

</details>

<a id="command-286"></a>

<details open>
<summary>test-procfs-util — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-procfs-util: can't set tasks limit, skipping tests: Read-only file system

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-procfs-util
```

**Output:**

```text
Current system CPU time: 2d 4h 54min 58.680000s
Current CPU ticks: user=13999053 nice=420 system=4700256 idle=1069696201 iowait=910696 irq=235399 softirq=114740 steal=0
Current memory usage: 694.7M
Current number of tasks: 245
kernel.pid_max: 4194304
kernel.threads-max: 256991
Limit of tasks: 256991
Reducing limit by one to 256990…
test-procfs-util: can't set tasks limit, skipping tests: Read-only file system
```

**Upstream skip messages:**

```text
1 × test-procfs-util: can't set tasks limit, skipping tests: Read-only file system
```

</details>

<a id="command-290"></a>

<details open>
<summary>test-qmp-client-qemu — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

3 × test-qmp-client-qemu: QEMU not found, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu
```

**Output:**

```text
/* test_qmp_client_qemu_add_fd */
test-qmp-client-qemu: QEMU not found, skipping tests.
/* test_qmp_client_qemu_query_status */
/* test_qmp_client_qemu_handshake_and_schema */
```

**Upstream skip messages:**

```text
3 × test-qmp-client-qemu: QEMU not found, skipping tests.
```

</details>

<a id="command-291"></a>

<details open>
<summary>test-qrcode-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × [0;1;39mtest-qrcode-util: not supported, skipping tests.[0m

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-qrcode-util
```

**Output:**

```text
[0;1;39mtest-qrcode-util: not supported, skipping tests.[0m
```

**Upstream skip messages:**

```text
1 × [0;1;39mtest-qrcode-util: not supported, skipping tests.[0m
```

</details>

<a id="command-296"></a>

<details open>
<summary>test-recurse-dir — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-recurse-dir
```

**Output:**

```text
/* test_must_be_flags */
test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.
```

</details>

<a id="command-298"></a>

<details open>
<summary>test-reread-partition-table — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × test-reread-partition-table: test not available in container, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-reread-partition-table
```

**Output:**

```text
/* test_rereadpt */
Found container virtualization podman.
test-reread-partition-table: test not available in container, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-reread-partition-table: test not available in container, skipping tests.
```

</details>

<a id="command-311"></a>

<details open>
<summary>test-sd-device-monitor — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-sd-device-monitor: Running in container, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor
```

**Output:**

```text
test-sd-device-monitor: Running in container, skipping tests.
```

**Upstream skip messages:**

```text
1 × test-sd-device-monitor: Running in container, skipping tests.
```

</details>

<a id="command-316"></a>

<details open>
<summary>test-seccomp — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

1 × (memory-deny-write-execute): shmat() is already disabled, skipping tests: Permission denied
3 × test-seccomp: Running in container, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-seccomp
```

**Output:**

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

**Upstream skip messages:**

```text
1 × (memory-deny-write-execute): shmat() is already disabled, skipping tests: Permission denied
3 × test-seccomp: Running in container, skipping tests.
```

</details>

<a id="command-347"></a>

<details open>
<summary>test-time-util — PASS + upstream skips (exit 0)</summary>

- Environment: **E1**

2 × test-time-util: slow tests are disabled, skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-time-util
```

**Output:**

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

**Upstream skip messages:**

```text
2 × test-time-util: slow tests are disabled, skipping tests.
```

</details>

<a id="command-360"></a>

<details open>
<summary>test-udev.py — UPSTREAM SKIP (exit 77)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-udev.py</code>
- Environment: **E1**

The recorded output reports an upstream skip.

**Command and arguments:**

```sh
python3 /usr/lib/systemd/tests/unit-tests/test-udev.py
```

**Output:**

```text
Running in a container, skipping the test
```

</details>

<a id="command-367"></a>

<details open>
<summary>test-unit-name — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

The recorded output reports an upstream skip.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-name
```

**Output:**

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

</details>

<a id="command-387"></a>

<details open>
<summary>test-watch-pid — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-watch-pid: cgroupfs not available, skipping tests: Read-only file system

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-watch-pid
```

**Output:**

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

**Upstream skip messages:**

```text
1 × test-watch-pid: cgroupfs not available, skipping tests: Read-only file system
```

</details>

<a id="command-392"></a>

<details open>
<summary>test-console-stdio — UPSTREAM SKIP (exit 77)</summary>

- Environment: **E1**

1 × test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio
```

**Output:**

```text
/* test_make_console_stdio */
test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
```

**Upstream skip messages:**

```text
1 × test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
```

</details>

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**73 entries — Environment prerequisites missing:** This installed integration entry must run in a disposable booted systemd test image; this private container does not boot systemd as PID 1 and has no delegated system cgroup/device namespace. Required setup: Booted disposable VM/image with systemd PID 1; mkosi/integration wrapper and matching systemd image; delegated cgroup v2 and virtual block/network devices; TPM tests additionally need swtpm/TPM

These are suite definitions; an executable integration-harness invocation was not recorded.

| Installed suite-definition file — not launched |
|---|
| <code>/usr/lib/systemd/tests/integration-tests/TEST-01-BASIC/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-02-UNITTESTS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-03-JOBS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-04-JOURNAL/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-05-RLIMITS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-06-SELINUX/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-07-PID1/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-08-INITRD/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-09-REBOOT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-10-MOUNT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-13-NSPAWN/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-15-DROPIN/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-16-EXTEND-TIMEOUT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-17-UDEV/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-18-FAILUREACTION/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-19-CGROUP/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-21-DFUZZER/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-22-TMPFILES/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-24-CRYPTSETUP/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-25-IMPORT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-26-SYSTEMCTL/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-29-PORTABLE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-30-ONCLOCKCHANGE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-31-DEVICE-ENUMERATION/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-32-OOMPOLICY/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-34-DYNAMICUSERMIGRATE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-35-LOGIN/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-36-NUMAPOLICY/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-38-FREEZER/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-43-PRIVATEUSER-UNPRIV/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-44-LOG-NAMESPACE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-45-TIMEDATE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-46-HOMED/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-50-DISSECT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-52-HONORFIRSTSHUTDOWN/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-53-TIMER/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-54-CREDS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-55-OOMD/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-58-REPART/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-59-RELOADING-RESTART/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-60-MOUNT-RATELIMIT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-62-RESTRICT-IFACES/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-63-PATH/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-64-UDEV-STORAGE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-65-ANALYZE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-66-DEVICE-ISOLATION/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-67-INTEGRITY/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-68-PROPAGATE-EXIT-STATUS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-69-SHUTDOWN/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-70-TPM2/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-71-HOSTNAME/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-72-SYSUPDATE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-73-LOCALE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-74-AUX-UTILS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-75-RESOLVED/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-78-SIGQUEUE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-79-PRESSURE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-80-NOTIFYACCESS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-81-GENERATORS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-82-SOFTREBOOT/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-84-STORAGETM/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-85-NETWORK/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-86-MULTI-PROFILE-UKI/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-87-AUX-UTILS-VM/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-88-UPGRADE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-89-RESOLVED-MDNS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-90-RESTRICT-FSACCESS/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-91-LIVEUPDATE/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-92-TPM2-SWTPM/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-93-CLONESETUP/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-94-COCO/meson.build</code> |
| <code>/usr/lib/systemd/tests/integration-tests/TEST-95-DBUS-RECONNECT/meson.build</code> |

**324 entries — Environment prerequisites missing:** This installed integration entry must run in a disposable booted systemd test image; this private container does not boot systemd as PID 1 and has no delegated system cgroup/device namespace. Required setup: Booted disposable VM/image with systemd PID 1; mkosi/integration wrapper and matching systemd image; delegated cgroup v2 and virtual block/network devices; TPM tests additionally need swtpm/TPM

| Candidate command and arguments — not executed |
|---|
| <code>sh /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-ExtraFileDescriptors-child.sh</code> |
| <code>sh /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-oneshot-restartforce.sh</code> |
| <code>sh /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-openfile-child.sh</code> |
| <code>sh /usr/lib/systemd/tests/integration-tests/TEST-23-UNIT-FILE/TEST-23-UNIT-FILE.units/TEST-23-UNIT-FILE-short-lived.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.LogFilterPatterns.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.SYSTEMD_JOURNAL_COMPRESS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.bsod.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.cat.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.corrupted-journals.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.fss.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.invocation.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-append.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-corrupt.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-gatewayd.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal-remote.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journal.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-metrics.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.journalctl-varlink.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.reload.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stopped-socket-activation.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.stream-restore.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.effective-limit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.rlimit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.DeferReactivation.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-corruption.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.alias-rename.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.attach_processes.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.concurrency.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.delegate-namespaces.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-context.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-deserialization.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.exec-timestamps.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-14566.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-16115.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-1981.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-2467.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-27953.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-30412.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3166.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-3171.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-31752.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-33672.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-34104.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-35882.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-38320.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-40916.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43645.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.issue-43700.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.main-PID-change.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mask.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mount-invalid-chars.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.mqueue-ownership.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.multi-units-transaction.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.nft.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.poll-limit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.pr-31351.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.prefix-shell.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-bpf.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-network.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-pids.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-users.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-control-groups.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.protect-hostname.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.quota.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reload-count.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.reloading-signal.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-defer.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-final-sigterm.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-max-connection.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-on-failure.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.socket-pass-fds.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.start-limit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.startv.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.subgroup-kill.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.thp-disable.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transaction-collect-garbage.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient-unit-container.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.transient.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.type-exec-parallel.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.user-namespace-path.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.working-directory.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.journal.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.importctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.machined.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn-oci.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nspawn.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.nss-mymachines.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.pull-oci.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.unpriv.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.IMPORT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_ALIAS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS-escape.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.SYSTEMD_WANTS_vs_StopWhenUnneeded.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.TAG.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.buffer-size.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.credentials.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.database.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.diskseq.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.failed-event.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.global-property.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.hwdb.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.irq-affinity.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.issue-43442.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.link-property.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.loop-own.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-INTERFACE-property.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.netif-altname.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.owner-and-mode.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.queued-events-serialization.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.rename-netif.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sanity-check.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.symlink-query.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.verify.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.watch.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.ExitType-cgroup.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.IPAddressAllow-Deny.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.SocketBindAllow-Deny.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.abort-on-cgroup-creation-failure.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.cleanup-slice.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.delegate.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.keyed-properties.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.tasks-max-scale.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.01.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.02.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.03.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.04.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.05.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.06.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.07.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.08.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.09.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.10.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.11.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.12.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.13.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.14.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.15.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.16.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.17.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.18.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.19.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.20.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.21.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.22.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.23.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecReload.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExecStopPost.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.ExtraFileDescriptors.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.JoinsNamespaceOf.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.RuntimeDirectory.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.StandardOutput.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.Upholds.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.clean-unit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.exec-command-ex.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.oneshot-restart.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.openfile.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.percentj-wantedby.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.runtime-bind-paths.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.start-stop-no-reload.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.statedir.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.success-failure.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.type-exec.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.utmp.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.verify-unit-files.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.whoami.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.directory.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.image.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.user.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.DDI.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.dissect.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.encrypted.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.mountfsd.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.sysext.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.usr-gpt-auto-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-persistent.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.RandomizedDelaySec-reload.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.clock-change.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.issue-16347.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.restart-trigger.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.sh</code> |
| <code>python3 /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.py</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.creds.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptenroll.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup-measure.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.cryptsetup.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.measure.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.nvpcr.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrextend.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.pcrlock.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.report-sign.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.tpm2-setup.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ask-password.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.battery-check.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.busctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.capsule.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgls.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.cgtop.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.delta.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.detect-virt.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.escape.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.firstboot.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.id128.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.imds.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.introspect-cli.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.keyutil.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-id-setup.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.machine-tags.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mount.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.mute-console.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.network-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.networkctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.path.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.pty-forward.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.report.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.run.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sbsign.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-activate.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-proxyd.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.socket-xattr.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.ssh.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.sysusers.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.userdbctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-job.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-list-sockets.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-metrics.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-network.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl-unit.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.varlinkctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.vpick.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.debug-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.environment-d-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.fstab-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.getty-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.run-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.system-update-generator.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bind-volume.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.bootctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.coredump.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.detect-virt.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.modules-load.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.mount.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.pstore.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.replace-storage.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.storagectl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysctl.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.sysinstall.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.validatefs.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-drives.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn-nvram.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.vmspawn.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.config.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.dm-verity-keyring.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.enforce.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.sh</code> |
| <code>sh /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.sh</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: network interface name and IPv4 address in an isolated address-conflict scenario. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-acd</code> |

**4 entries — Manual interaction required:** Upstream manual-test entry: booted logind/homed session, an interactive terminal and operator responses. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-ask-password-api</code> |
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-homectl-prompts</code> |
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-inhibit</code> |
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-session-properties</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: BPF LSM-capable kernel, privileged isolated policy and an attach/check/mmap target path. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-bpf-restrict-fsaccess</code> |

**1 entries — Environment prerequisites missing:** Required fixture/environment: quota-enabled disposable filesystem, a selected user and known quota limits; this container overlay has no quota test filesystem.

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-display-quota</code> |

**1 entries — Environment prerequisites missing:** Required fixture/environment: a booted systemd-resolved service with DNSSEC enabled on system D-Bus and reachable upstream public DNSSEC test domains.

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-dnssec-complex</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: a supervising systemd service with NOTIFY_SOCKET and a store/check/listen/exit scenario. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-fdstore</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: a booted homed service on system D-Bus and disposable home/credential setup. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-homed-regression-31896</code> |

**3 entries — Manual interaction required:** Upstream manual-test entry: isolated network interface/peer and explicit network address or packet scenario. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-ipv4ll-manual</code> |
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-ndisc-send</code> |
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-netlink-manual</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: a booted disposable live-update environment and store/check mode. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-luo</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: an isolated nftables namespace, family/table/set and all six command arguments. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-nft-set</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: disposable chroot/project trees and namespace privileges. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-ns</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: input QCOW2 and reference raw image paths. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-qcow2</code> |

**1 entries — Hardware prerequisites missing:** Required fixture/environment: a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed.

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual</code> |

**1 entries — Manual interaction required:** Upstream manual-test entry: a selected device/syspath and corresponding udev rules. Required setup: The previous default invocation, where attempted, remains in historical evidence

| Candidate command and arguments — not executed |
|---|
| <code>/usr/lib/systemd/tests/unit-tests/manual/test-udev-rule-runner</code> |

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
[ 1876s]  719/1952 ukify - systemd:test-ukify                                               SKIP             0.30s   exit status 77
[ 1887s] 1111/1952 test - systemd:test-acl-util                                             SKIP             0.04s   exit status 77
[ 1887s] 1113/1952 test - systemd:test-boot-timestamps                                      SKIP             0.03s   exit status 77
[ 1887s] 1114/1952 test - systemd:test-btrfs                                                SKIP             0.03s   exit status 77
[ 1891s] 1129/1952 test - systemd:test-loopback                                             SKIP             0.03s   exit status 77
[ 1892s] 1135/1952 test - systemd:test-pe-binary                                            SKIP             0.05s   exit status 77
[ 1892s] 1150/1952 core - systemd:test-bpf-devices                                          SKIP             0.04s   exit status 77
[ 1892s] 1152/1952 core - systemd:test-bpf-firewall                                         SKIP             0.06s   exit status 77
[ 1892s] 1153/1952 core - systemd:test-bpf-foreign-programs                                 SKIP             0.06s   exit status 77
[ 1892s] 1154/1952 core - systemd:test-bpf-restrict-fs                                      SKIP             0.06s   exit status 77
[ 1892s] 1156/1952 core - systemd:test-cgroup-mask                                          SKIP             0.06s   exit status 77
[ 1892s] 1157/1952 core - systemd:test-chown-rec                                            SKIP             0.06s   exit status 77
[ 1892s] 1160/1952 core - systemd:test-engine                                               SKIP             0.06s   exit status 77
[ 1892s] 1162/1952 core - systemd:test-execute                                              SKIP             0.06s   exit status 77
[ 1892s] 1164/1952 core - systemd:test-load-fragment                                        SKIP             0.03s   exit status 77
[ 1897s] 1168/1952 core - systemd:test-namespace                                            SKIP             0.07s   exit status 77
[ 1897s] 1169/1952 core - systemd:test-path                                                 SKIP             0.05s   exit status 77
[ 1897s] 1170/1952 core - systemd:test-sched-prio                                           SKIP             0.09s   exit status 77
[ 1897s] 1171/1952 core - systemd:test-unit-name                                            SKIP             0.08s   exit status 77
[ 1897s] 1173/1952 core - systemd:test-unit-serialize                                       SKIP             0.12s   exit status 77
[ 1897s] 1177/1952 core - systemd:test-watch-pid                                            SKIP             0.09s   exit status 77
[ 1897s] 1187/1952 libsystemd - systemd:test-bus-creds                                      SKIP             0.06s   exit status 77
[ 1898s] 1190/1952 libsystemd - systemd:test-bus-match                                      SKIP             0.07s   exit status 77
[ 1898s] 1193/1952 libsystemd - systemd:test-sd-device-monitor                              SKIP             0.06s   exit status 77
[ 1899s] 1208/1952 libsystemd - systemd:test-login                                          SKIP             0.04s   exit status 77
[ 1900s] 1223/1952 test - systemd:test-barrier                                              SKIP             0.37s   exit status 77
[ 1901s] 1235/1952 test - systemd:test-cgroup-setup                                         SKIP             0.11s   exit status 77
[ 1901s] 1243/1952 test - systemd:test-copy                                                 SKIP             0.08s   exit status 77
[ 1901s] 1247/1952 test - systemd:test-dev-setup                                            SKIP             0.04s   exit status 77
[ 1903s] 1289/1952 test - systemd:test-firewall-util                                        SKIP             1.04s   exit status 77
[ 1904s] 1342/1952 test - systemd:test-procfs-util                                          SKIP             0.07s   exit status 77
[ 1906s] 1396/1952 libsystemd - systemd:test-bus-cleanup                                    SKIP             0.05s   exit status 77
[ 1906s] 1397/1952 libsystemd - systemd:test-bus-marshal                                    SKIP             0.05s   exit status 77
[ 1906s] 1403/1952 libsystemd - systemd:test-bus-track                                      SKIP             0.05s   exit status 77
[ 1917s] 1532/1952 boot - systemd:test-bootctl-json                                         SKIP             0.05s   exit status 77
[ 1920s] 1540/1952 udev - systemd:test-udev                                                 SKIP             0.33s   exit status 77
[ 1921s] 1545/1952 dist - systemd:parse-hwdb                                                SKIP             0.15s   exit status 77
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
[ 1928s]  718/1952 ukify - systemd:test-ukify                                               SKIP             0.29s   exit status 77
[ 1939s] 1111/1952 test - systemd:test-acl-util                                             SKIP             0.04s   exit status 77
[ 1939s] 1113/1952 test - systemd:test-boot-timestamps                                      SKIP             0.03s   exit status 77
[ 1939s] 1114/1952 test - systemd:test-btrfs                                                SKIP             0.03s   exit status 77
[ 1943s] 1129/1952 test - systemd:test-loopback                                             SKIP             0.03s   exit status 77
[ 1943s] 1135/1952 test - systemd:test-pe-binary                                            SKIP             0.05s   exit status 77
[ 1943s] 1150/1952 core - systemd:test-bpf-devices                                          SKIP             0.05s   exit status 77
[ 1943s] 1152/1952 core - systemd:test-bpf-firewall                                         SKIP             0.06s   exit status 77
[ 1943s] 1153/1952 core - systemd:test-bpf-foreign-programs                                 SKIP             0.07s   exit status 77
[ 1943s] 1154/1952 core - systemd:test-bpf-restrict-fs                                      SKIP             0.06s   exit status 77
[ 1944s] 1156/1952 core - systemd:test-cgroup-mask                                          SKIP             0.06s   exit status 77
[ 1944s] 1157/1952 core - systemd:test-chown-rec                                            SKIP             0.06s   exit status 77
[ 1944s] 1160/1952 core - systemd:test-engine                                               SKIP             0.07s   exit status 77
[ 1944s] 1162/1952 core - systemd:test-execute                                              SKIP             0.06s   exit status 77
[ 1944s] 1164/1952 core - systemd:test-load-fragment                                        SKIP             0.03s   exit status 77
[ 1948s] 1168/1952 core - systemd:test-namespace                                            SKIP             0.07s   exit status 77
[ 1948s] 1169/1952 core - systemd:test-path                                                 SKIP             0.05s   exit status 77
[ 1948s] 1170/1952 core - systemd:test-sched-prio                                           SKIP             0.09s   exit status 77
[ 1948s] 1171/1952 core - systemd:test-unit-name                                            SKIP             0.08s   exit status 77
[ 1948s] 1173/1952 core - systemd:test-unit-serialize                                       SKIP             0.12s   exit status 77
[ 1949s] 1177/1952 core - systemd:test-watch-pid                                            SKIP             0.09s   exit status 77
[ 1949s] 1187/1952 libsystemd - systemd:test-bus-creds                                      SKIP             0.06s   exit status 77
[ 1949s] 1190/1952 libsystemd - systemd:test-bus-match                                      SKIP             0.07s   exit status 77
[ 1949s] 1193/1952 libsystemd - systemd:test-sd-device-monitor                              SKIP             0.07s   exit status 77
[ 1950s] 1208/1952 libsystemd - systemd:test-login                                          SKIP             0.03s   exit status 77
[ 1952s] 1223/1952 test - systemd:test-barrier                                              SKIP             0.37s   exit status 77
[ 1952s] 1235/1952 test - systemd:test-cgroup-setup                                         SKIP             0.11s   exit status 77
[ 1952s] 1243/1952 test - systemd:test-copy                                                 SKIP             0.08s   exit status 77
[ 1952s] 1247/1952 test - systemd:test-dev-setup                                            SKIP             0.04s   exit status 77
[ 1954s] 1289/1952 test - systemd:test-firewall-util                                        SKIP             1.04s   exit status 77
[ 1956s] 1342/1952 test - systemd:test-procfs-util                                          SKIP             0.07s   exit status 77
[ 1957s] 1396/1952 libsystemd - systemd:test-bus-cleanup                                    SKIP             0.05s   exit status 77
[ 1957s] 1397/1952 libsystemd - systemd:test-bus-marshal                                    SKIP             0.05s   exit status 77
[ 1957s] 1403/1952 libsystemd - systemd:test-bus-track                                      SKIP             0.05s   exit status 77
[ 1968s] 1532/1952 boot - systemd:test-bootctl-json                                         SKIP             0.05s   exit status 77
[ 1971s] 1539/1952 udev - systemd:test-udev                                                 SKIP             0.32s   exit status 77
[ 1972s] 1546/1952 dist - systemd:parse-hwdb                                                SKIP             0.16s   exit status 77
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

## Passed command records

The original successful command records and their output excerpts are retained below.

<a id="command-1"></a>

<details>
<summary>test-bus-benchmark — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys
p=sys.argv[1]
for args in [[p,'chart','direct','1ms'],['dbus-run-session','--',p,'chart','legacy','1ms']]:
 print('SCENARIO',args,flush=True);subprocess.run(args,check=True)
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark"
]
```

**Output:**

```text
SCENARIO ['/usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark', 'chart', 'direct', '1ms']
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus on fds 3/3 (socket:[2827893], socket:[2827893])...
Bus n/a: changing state OPENING → AUTHENTICATING
sd-bus: starting bus on fds 4/4 (socket:[2827894], socket:[2827894])...
Bus n/a: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=99 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=99 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=99 reply_cookie=99 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=99 reply_cookie=99 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=100 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=100 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=100 reply_cookie=100 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=100 reply_cookie=100 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=101 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=101 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=101 reply_cookie=101 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=101 reply_cookie=101 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Exit cookie=102 reply_cookie=0 signature=t error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Exit  cookie=102 reply_cookie=0 signature=t error-name=n/a error-message=n/a
```

</details>

<a id="command-2"></a>

<details>
<summary>test-chase-manual — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-chase-manual</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('/tmp/chase-acceptance');root.mkdir();target=root/'input';target.write_text('fixture');link=root/'link';link.symlink_to('input')
for args in [[p,'--open',str(link)],[p,'--nofollow',str(link)],[p,str(root/'..'/'chase-acceptance'/'input')]]:
 r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);print(r.stdout,flush=True);assert r.returncode==0 and 'failed:' not in r.stdout.lower() and str(root) in r.stdout
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-chase-manual"
]
```

**Output:**

```text
/tmp/chase-acceptance/link → /tmp/chase-acceptance/input

/tmp/chase-acceptance/link → /tmp/chase-acceptance/link
/tmp/chase-acceptance/../chase-acceptance/input → /tmp/chase-acceptance/input
```

</details>

<a id="command-3"></a>

<details>
<summary>test-coredump-vacuum — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys,pathlib,time
root=pathlib.Path('/var/lib/systemd/coredump');root.mkdir(parents=True,exist_ok=True)
for i in range(10):(root/('core.acceptance.0.0123456789abcdef0123456789abcdef.1.%d'%i)).write_bytes(b'x'*16384)
subprocess.run([sys.argv[1]],check=True);remaining=sum(p.stat().st_blocks*512 for p in root.iterdir() if p.is_file());print('remaining allocated bytes',remaining,flush=True);assert remaining<=70*1024
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum"
]
```

**Output:**

```text
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.0.
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.1.
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.2.
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.3.
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.4.
Removed old coredump core.acceptance.0.0123456789abcdef0123456789abcdef.1.5.
remaining allocated bytes 65536
```

</details>

<a id="command-4"></a>

<details>
<summary>test-hostname-pick-word — PASS (exit 0)</summary>

- Environment: **E1**

Checked output: name=100 selections from the supplied wordlist; passed=True

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word
```

**Output:**

```text
birch
iris
fern
grove
cedar
elm
hazel
amber
delta
juniper
```

</details>

<a id="command-5"></a>

<details>
<summary>test-install — PASS (exit 0)</summary>

- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-install
```

**Output:**

```text
Found unit dbus-org.freedesktop.resolve1.service at /usr/lib/systemd/system/systemd-resolved.service (regular file)
Found unit ctrl-alt-del.target at /usr/lib/systemd/system/reboot.target (regular file)
Found unit autovt@.service at /usr/lib/systemd/system/getty@.service (regular file)
Found unit dbus-org.freedesktop.network1.service at /usr/lib/systemd/system/systemd-networkd.service (regular file)
Found unit dnf-automatic.timer at /usr/lib/systemd/system/dnf5-automatic.timer (regular file)
Found unit dnf5-makecache.service at /usr/lib/systemd/system/dnf5-makecache.service (regular file)
Found unit dnf5-automatic.service at /usr/lib/systemd/system/dnf5-automatic.service (regular file)
Found unit rpmconfigcheck.service at /usr/lib/systemd/system/rpmconfigcheck.service (regular file)
rm '/etc/systemd/system/avahi-daemon.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/test.service'
ln -s '/usr/lib/systemd/system/avahi-daemon.service' '/etc/systemd/system/multi-user.target.wants/avahi-daemon.service'
```

</details>

<a id="command-6"></a>

<details>
<summary>test-journal-append — PASS (exit 0)</summary>

- Environment: **E2**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.

Checked output: name=full unchanged default 100-iteration workload; passed=True; iterations_completed=100

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-journal-append
```

**Output:**

```text
Iteration #0, step: 1
Start offset: 3000293, corrupt-step: 31
Failed to write to the journal: Cannot assign requested address
Iteration #1, step: 1
Start offset: 1663404, corrupt-step: 31
Failed to write to the journal: Bad message
Iteration #2, step: 1
Start offset: 2567122, corrupt-step: 31
Start offset: 4476842, corrupt-step: 31
Iteration #96, step: 1
Start offset: 1375867, corrupt-step: 31
Iteration #97, step: 1
Start offset: 6513431, corrupt-step: 31
Iteration #98, step: 1
Start offset: 2049632, corrupt-step: 31
Iteration #99, step: 1
Start offset: 4275245, corrupt-step: 31
```

</details>

<a id="command-7"></a>

<details>
<summary>test-journal-dump — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-journal-dump</code>
- Environment: **E1**
- Prerequisites: Private same-RPM binary journal accepted by journalctl --verify

Checked output: name=verified journal header is printed; passed=True

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-journal-dump /var/tmp/journal-2iEDMO/test.journal
```

**Output:**

```text
File path: /var/tmp/journal-2iEDMO/test.journal
File ID: b35816e698bf4d62a342929f94e90856
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: 572fc956a0a745b5a0c155139d06e52b
Sequential number ID: b35816e698bf4d62a342929f94e90856
State: OFFLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Head realtime timestamp: Fri 2026-12-11 04:37:18 UTC (662543f4333b6)
Tail realtime timestamp: Fri 2026-12-11 04:37:18 UTC (662543f4333b6)
Tail monotonic timestamp: 2w 1d 17h 21min 35.841s (13c4ca97dc0)
Objects: 6
Entry objects: 1
Data objects: 1
Data hash table fill: 0.0%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 1
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
```

</details>

<a id="command-8"></a>

<details>
<summary>test-shift-uid — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-shift-uid</code>
- Environment: **E1**
- Prerequisites: Disposable rootful-container UID/GID tree; verify shifts and restored ownership, modes, file bytes and symlink
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import os,pathlib,stat,subprocess,sys
root=pathlib.Path('/tmp/tester/uid-shift-fixture');root.mkdir();payload=root/'payload';payload.write_bytes(b'private uid fixture\n');os.chown(payload,1,2);payload.chmod(0o6751)
directory=root/'nested';directory.mkdir();os.chown(directory,3,4)
link=root/'link';link.symlink_to('payload');os.lchown(link,5,6)
paths=[root,payload,directory,link];before={str(p):(p.lstat().st_uid,p.lstat().st_gid,stat.S_IMODE(p.lstat().st_mode)) for p in paths}
for shift in [65536,0]:
 subprocess.run([sys.argv[1],str(root),str(shift),'65536'],check=True)
 for p in paths:
  st=p.lstat();uid,gid,mode=before[str(p)];assert (st.st_uid,st.st_gid)==(uid+shift,gid+shift);assert stat.S_IMODE(st.st_mode)==mode
 assert payload.read_bytes()==b'private uid fixture\n' and os.readlink(link)=='payload'
 print('verified ownership, modes, payload and symlink',shift,flush=True)
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-shift-uid"
]
```

**Output:**

```text
Loaded shared library 'libacl.so.1' via dlopen().
Changed: yes
verified ownership, modes, payload and symlink 65536
verified ownership, modes, payload and symlink 0
```

</details>

<a id="command-9"></a>

<details>
<summary>test-sleep — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-sleep</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-sleep 1ms
```

**Output:**

```text

```

</details>

<a id="command-10"></a>

<details>
<summary>test-tar — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-tar</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('/tmp/tar-acceptance');root.mkdir();src=root/'source';src.mkdir();(src/'payload').write_bytes(b'installed tar roundtrip\n'*128);archive=root/'data.tar';dst=root/'restored'
for args in [[p,'-c',str(archive),str(src)],[p,'-x',str(archive),str(dst)]]:subprocess.run(args,check=True)
assert (dst/'payload').read_bytes()==(src/'payload').read_bytes();print('create/extract payload bytes matched',flush=True)
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-tar"
]
```

**Output:**

```text
Loaded shared library 'libarchive.so.13' via dlopen().
Archiving '.'...
Loaded shared library 'libacl.so.1' via dlopen().
Archiving './payload'...
inner sparse block 0…3072 (3072)
create/extract payload bytes matched
```

</details>

<a id="command-11"></a>

<details>
<summary>test-thp — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-thp</code>
- Environment: **E1**
- Prerequisites: Disposable container-only files and process settings; exact command and assertions are recorded.
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys,ctypes,errno
libc=ctypes.CDLL(None,use_errno=True)
for mode,flag,advised in [('no-disable',0,0),('disable',1,0),('madvise',1,2)]:
 child=subprocess.run(['python3','-c','import ctypes,os,sys;libc=ctypes.CDLL(None,use_errno=True);r=libc.prctl(41,int(sys.argv[2]),int(sys.argv[4]),0,0);print("prctl",r,"errno",ctypes.get_errno(),flush=True);sys.exit(77) if r<0 else os.execv(sys.argv[1],[sys.argv[1],sys.argv[3]])',sys.argv[1],str(flag),mode,str(advised)])
 if child.returncode==77:print('test skipped: kernel does not support THP mode '+mode,flush=True)
 else:assert child.returncode==0,(mode,child.returncode)
```

Arguments after the program (in order):

```json
[
  "/usr/lib/systemd/tests/unit-tests/manual/test-thp"
]
```

**Output:**

```text
prctl 0 errno 0
```

</details>

<a id="command-12"></a>

<details>
<summary>test-acl-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-acl-util
```

**Output:**

```text
/* test_fd_acl_make_read_only */
# file: /tmp/test-empty.pQeui5
# owner: root
# group: root
user::rw-
user:bin:rwx
group::---
mask::rwx
group::r--
mask::r--
other::---

-rw-r-----+ 1 root root 0 Dec 11 05:12 /tmp/test-empty.apYzd1
# file: /tmp/test-empty.apYzd1
user:nobody:r--
```

</details>

<a id="command-13"></a>

<details>
<summary>test-af-list — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-af-list
```

**Output:**

```text
/* test_af_list */
```

</details>

<a id="command-14"></a>

<details>
<summary>test-alloc-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-alloc-util
```

**Output:**

```text
/* test_malloc_size_safe */
requested=18844 vs. malloc_size=18856 vs. gcc_size=18446744073709551615
requested=125352 vs. malloc_size=125352 vs. gcc_size=18446744073709551615
requested=92912 vs. malloc_size=92920 vs. gcc_size=18446744073709551615
requested=116752 vs. malloc_size=116760 vs. gcc_size=18446744073709551615
requested=78784 vs. malloc_size=78792 vs. gcc_size=18446744073709551615
requested=55824 vs. malloc_size=55832 vs. gcc_size=18446744073709551615
requested=26448 vs. malloc_size=26456 vs. gcc_size=18446744073709551615
p1: 0x3fff42a380 p2: 0x3fff42a378
/* test_cleanup_order */
x1: 0x3fff42a384
x2: 0x3fff42a380
y: 0x3fff42a378
z: 0x3fff42a37c
cleanup2(0x3fff42a378)
cleanup3(0x3fff42a37c)
cleanup1(0x3fff42a380)
cleanup1(0x3fff42a384)
/* test_bool_assign */
/* test_memdup_multiply_and_greedy_realloc */
/* test_GREEDY_REALLOC */
/* test_alloca */
```

</details>

<a id="command-15"></a>

<details>
<summary>test-architecture — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-architecture
```

**Output:**

```text
virtualization=container id=podman
uname architecture=riscv64
native architecture=riscv64
primary library architecture=riscv64-linux-gnu
Good for inclusion in .v/ filenames: alpha
Good for inclusion in .v/ filenames: arc
Good for inclusion in .v/ filenames: arc-be
Good for inclusion in .v/ filenames: arm
Good for inclusion in .v/ filenames: ppc64
Good for inclusion in .v/ filenames: ppc64-le
Good for inclusion in .v/ filenames: ppc-le
Good for inclusion in .v/ filenames: riscv32
Good for inclusion in .v/ filenames: riscv64
Good for inclusion in .v/ filenames: s390
Good for inclusion in .v/ filenames: s390x
Good for inclusion in .v/ filenames: sh
Good for inclusion in .v/ filenames: sh64
Good for inclusion in .v/ filenames: sparc
Good for inclusion in .v/ filenames: sparc64
Good for inclusion in .v/ filenames: tilegx
Good for inclusion in .v/ filenames: x86
Good for inclusion in .v/ filenames: x86-64
```

</details>

<a id="command-16"></a>

<details>
<summary>test-argv-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-argv-util
```

**Output:**

```text
/* test_rename_process */
/* test_rename_process_one(foo) */
/* test_rename_process_now(foo) */
cmdline = <foo> (not verified, Running in unprivileged container?)
/* test_rename_process_one(this is a really really long process name, followed by some more words) */
/* test_rename_process_now(this is a really really long process name, followed by some more words) */
cmdline = <this is> (not verified, Running in unprivileged container?)
/* test_rename_process_one(1234567) */
/* test_rename_process_now(1234567) */
cmdline = <1234567> (not verified, Running in unprivileged container?)
/* test_rename_process_multi */
/* test_rename_process_now(one) */
cmdline = <one> (not verified, Running in unprivileged container?)
/* test_rename_process_now(more) */
cmdline = <mor> (not verified, Running in unprivileged container?)
/* test_rename_process_now(time!) */
cmdline = <tim> (not verified)
/* test_rename_process_now(0) */
cmdline = <0> (not verified)
/* test_rename_process_invalid */
```

</details>

<a id="command-17"></a>

<details>
<summary>test-arphrd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-arphrd-util
```

**Output:**

```text
/* test_arphrd */
0: NETROM
1: ETHER
2: EETHER
3: AX25
4: PRONET
5: CHAOS
6: IEEE802
801: IEEE80211
802: IEEE80211_PRISM
803: IEEE80211_RADIOTAP
804: IEEE802154
805: IEEE802154_MONITOR
820: PHONET
821: PHONET_PIPE
822: CAIF
823: IP6GRE
824: NETLINK
825: 6LOWPAN
826: VSOCKMON
65534: NONE
65535: VOID
```

</details>

<a id="command-18"></a>

<details>
<summary>test-ask-password-agent — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ask-password-agent
```

**Output:**

```text
/* test_prompt_fields_are_safe */
```

</details>

<a id="command-19"></a>

<details>
<summary>test-async — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-async
```

**Output:**

```text
/* test_asynchronous_rm_rf */
Successfully forked off intermediary '(sd-rmrf)' as PID 176.
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(subreaper)' as PID 178.
Successfully forked off '(sd-rmrf)' as PID 179.
'(subreaper)' succeeded.
/* test_asynchronous_close */
Successfully forked off '(subreaper)' as PID 182.
/* test_asynchronous_sync */
Successfully forked off '(sd-sync)' as PID 184.
```

</details>

<a id="command-20"></a>

<details>
<summary>test-audit-type — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-audit-type
```

**Output:**

```text
/* test_audit_type */
0 → (null) → AUDIT0000
1 → (null) → AUDIT0001
2 → (null) → AUDIT0002
3 → (null) → AUDIT0003
4 → (null) → AUDIT0004
5 → (null) → AUDIT0005
6 → (null) → AUDIT0006
1987 → (null) → AUDIT1987
1988 → (null) → AUDIT1988
1989 → (null) → AUDIT1989
1990 → (null) → AUDIT1990
1991 → (null) → AUDIT1991
1992 → (null) → AUDIT1992
1993 → (null) → AUDIT1993
1994 → (null) → AUDIT1994
1995 → (null) → AUDIT1995
1996 → (null) → AUDIT1996
1997 → (null) → AUDIT1997
1998 → (null) → AUDIT1998
1999 → (null) → AUDIT1999
2000 → KERNEL → KERNEL
```

</details>

<a id="command-21"></a>

<details>
<summary>test-audit-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-audit-util
```

**Output:**

```text
/* test_audit_loginuid_from_pid */
```

</details>

<a id="command-23"></a>

<details>
<summary>test-battery-capacity — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-battery-capacity
```

**Output:**

```text
/* test_fetch_batteries_capacity_by_name */
fetch_batteries_capacity_by_name: 0 entries
0: get_total_suspend_interval: No such file or directory
1: get_total_suspend_interval: No such file or directory
```

</details>

<a id="command-24"></a>

<details>
<summary>test-bcd — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bcd
```

**Output:**

```text
/* test_argv_bcds */
/* test_bad_bcd */
/* test_offset_bounds */
/* test_base_block */
/* test_get_bcd_title */
/* test_get_bcd_title_one(test-bcd/win10.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/description-bad-type.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/description-empty.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/description-missing.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/description-too-small.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/displayorder-bad-name.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/displayorder-bad-size.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/displayorder-bad-type.bcd.zst) */
/* test_get_bcd_title_one(test-bcd/empty.bcd.zst) */
```

</details>

<a id="command-25"></a>

<details>
<summary>test-binfmt-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-binfmt-util
```

**Output:**

```text
/* test_binfmt_mounted_and_writable */
```

</details>

<a id="command-26"></a>

<details>
<summary>test-bitfield — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bitfield
```

**Output:**

```text
/* test_bits */
```

</details>

<a id="command-27"></a>

<details>
<summary>test-bitmap — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bitmap
```

**Output:**

```text

```

</details>

<a id="command-28"></a>

<details>
<summary>test-blockdev-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-blockdev-util
```

**Output:**

```text
/* test_blockdev_zero_out */
/* test_partition_node_of */
/dev/sda with 2 → /dev/sda2
sda with 3 → sda3
/dev/nvme0n1 with 7 → /dev/nvme0n1p7
nvme0n1 with 8 → nvme0n1p8
/dev/loop1 with 3 → /dev/loop1p3
/sda with 1 → /sda1
/* test_partscan_enabled */
Found block device '/dev/sda' which we cannot open, skipping: No such file or directory
Found block device '/dev/sda1' which we cannot open, skipping: No such file or directory
Found block device '/dev/sda2' which we cannot open, skipping: No such file or directory
Found block device '/dev/loop0' which we cannot open, skipping: No such file or directory
/* test_path_is_encrypted */
/* test_path_is_encrypted (sd_booted=0) */
/home encrypted: no
/var encrypted: no
/ encrypted: no
/proc encrypted: no
/sys encrypted: no
/dev encrypted: no
```

</details>

<a id="command-30"></a>

<details>
<summary>test-bootspec — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bootspec
```

**Output:**

```text
/* test_bootspec_boot_config_find_entry */
/* test_bootspec_extract_tries */
/* test_bootspec_sort */
```

</details>

<a id="command-31"></a>

<details>
<summary>test-bootspec-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bootspec-util
```

**Output:**

```text
/* test_boot_entry_commit_filename */
```

</details>

<a id="command-37"></a>

<details>
<summary>test-build-path — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-build-path
```

**Output:**

```text
Not run from build dir.
```

</details>

<a id="command-38"></a>

<details>
<summary>test-bus-address — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-address
```

**Output:**

```text
/* test_bus_set_address_system_remote */
"host" → 0, "unixexec:path=ssh,argv1=-xT,argv2=--,argv3=host,argv4=systemd-stdio-bridge"
"host:123" → 0, "unixexec:path=ssh,argv1=-xT,argv2=-p,argv3=123,argv4=--,argv5=host,argv6=systemd-stdio-bridge"
"host:123:123" → -22, "n/a"
"host:" → -22, "n/a"
"user@host" → 0, "unixexec:path=ssh,argv1=-xT,argv2=--,argv3=user%40host,argv4=systemd-stdio-bridge"
"user@host@host" → -22, "n/a"
"[::1]" → 0, "unixexec:path=ssh,argv1=-xT,argv2=--,argv3=%3a%3a1,argv4=systemd-stdio-bridge"
"user@[::1]" → 0, "unixexec:path=ssh,argv1=-xT,argv2=--,argv3=user%40%3a%3a1,argv4=systemd-stdio-bridge"
"user@[::1]:99" → 0, "unixexec:path=ssh,argv1=-xT,argv2=-p,argv3=99,argv4=--,argv5=user%40%3a%3a1,argv6=systemd-stdio-bridge"
"user@[::1]:" → -22, "n/a"
"user@[::1:" → -22, "n/a"
"user@" → -22, "n/a"
"user@@" → -22, "n/a"
```

</details>

<a id="command-40"></a>

<details>
<summary>test-bus-cleanup — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-cleanup
```

**Output:**

```text

```

</details>

<a id="command-41"></a>

<details>
<summary>test-bus-creds — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-creds
```

**Output:**

```text
Found container virtualization podman.
sd_bus_creds_new_from_pid: Success
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.2 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
          cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service 
          cap_net_admin cap_sys_chroot cap_sys_ptrace cap_sys_admin 
          cap_mknod cap_setfcap
  InheritableCapabilities=
  BoundingCapabilities=cap_chown cap_dac_override cap_dac_read_search 
          cap_fowner cap_fsetid cap_kill cap_setgid 

  PID=211  PIDFD=yes
  EUID=0  SupplementaryGIDs=0
  Label=kernel
  UniqueName=:1.2
```

</details>

<a id="command-42"></a>

<details>
<summary>test-bus-error — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-error
```

**Output:**

```text
----- errno mappings ------
org.freedesktop.custom-dbus-error-3 -> 33/EDOM
org.freedesktop.custom-dbus-error-4 -> 44/ECHRNG
org.freedesktop.custom-dbus-error-33 -> 333/333
org.freedesktop.custom-dbus-error -> 5/EIO
org.freedesktop.custom-dbus-error-2 -> 52/EBADE
org.freedesktop.systemd1.NoSuchUnit -> 2/ENOENT
org.freedesktop.systemd1.NoSuchProcess -> 3/ESRCH
org.freedesktop.DBus.Error.UnknownInterface -> 53/EBADR
org.freedesktop.DBus.Error.UnknownProperty -> 53/EBADR
org.freedesktop.DBus.Error.PropertyReadOnly -> 30/EROFS
org.freedesktop.DBus.Error.UnixProcessIdUnknown -> 3/ESRCH
org.freedesktop.DBus.Error.InvalidSignature -> 22/EINVAL
org.freedesktop.DBus.Error.InconsistentMessage -> 74/EBADMSG
org.freedesktop.DBus.Error.TimedOut -> 110/ETIMEDOUT
org.freedesktop.DBus.Error.MatchRuleNotFound -> 2/ENOENT
org.freedesktop.DBus.Error.MatchRuleInvalid -> 22/EINVAL
org.freedesktop.DBus.Error.InteractiveAuthorizationRequired -> 13/EACCES
org.freedesktop.DBus.Error.InvalidFileContent -> 22/EINVAL
org.freedesktop.DBus.Error.SELinuxSecurityContextUnknown -> 3/ESRCH
org.freedesktop.DBus.Error.ObjectPathInUse -> 16/EBUSY
---------------------------
```

</details>

<a id="command-43"></a>

<details>
<summary>test-bus-fiber — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-fiber
```

**Output:**

```text
/* test_fiber_method_errors */
errors: Scheduling fiber
errors: Bus server: changing state UNSET → OPENING
errors: sd-bus: starting bus server on fds 3/3 (socket:[2825151], socket:[2825151])...
errors: Bus server: changing state OPENING → AUTHENTICATING
errors: Bus client: changing state UNSET → OPENING
errors: sd-bus: starting bus client on fds 4/4 (socket:[2825152], socket:[2825152])...
errors: Bus client: changing state OPENING → AUTHENTICATING
Concurrent: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=2 reply_cookie=2 signature=n/a error-name=n/a error-message=n/a
Concurrent: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
call-a: Scheduling fiber
call-a: Fiber finished executing
concurrency: Scheduling fiber
concurrency: Fiber suspended execution
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=2 reply_cookie=2 signature=n/a error-name=n/a error-message=n/a
call-b: Scheduling fiber
call-b: Fiber finished executing
concurrency: Bus client: changing state RUNNING → CLOSED
concurrency: Bus server: changing state RUNNING → CLOSED
concurrency: Fiber finished executing
```

</details>

<a id="command-44"></a>

<details>
<summary>test-bus-introspect — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-introspect
```

**Output:**

```text
/* test_manual_introspection */
/* test_manual_introspection_one */
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.foo">
  <method name="Hello">
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
 </interface>
 <interface name="org.foo.bar">
</node>
```

</details>

<a id="command-45"></a>

<details>
<summary>test-bus-marshal — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-marshal
```

**Output:**

```text
message size = 534, contents =
l\001\000\001~\001\000\000g\022\000\000\203\000\000\000\001\001o\000\001\000\000\000/\000\000\000\000\000\000\000\003\001s\000\004\000\000\000Piep\000\000\000\000\002\001s\000\f\000\000\000foobar.waldo\000\000\000\000\006\001s\000\f\000\000\000foobar.waldo\000\000\000\000\b\001g\000-ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)\000\000\000\000\000\000\b\000\000\000a string\000\000\000\000\000\000\000\000\000\000\000\000\036\000\000\000\t\000\000\000string #1\000\000\000\t\000\000\000string #2\000\tsba(tt)ss\000\000\000\000\006\000\000\000foobar\000\0000\000\000\000\003\000\000\000foo\000\003\000\000\000bar\000\005\000\000\000waldo\000\000\000\004\000\000\000piep\000\000\000\000\003\000\000\000pap\000\005\000\000\000after\000\000\000\036\000\000\000\003\001s\000\003\000\000\000foo\000\000\000\000\000\005\001s\000\005\000\000\000waldo\000\b\000\t\003\000\000\000\000\000\000\a\t\000\000\000\000\000\000M\000\000\000\000\000\000\000a\036\000\000\000\000\000\000\n\000\000\000\001\000\000\000.\000\000\000\000\000\000\000\003\000\000\000aaa\000\001\000\000\0001\000\000\000\003\000\000\000bbb\000\001\000\000\0002\000\000\000\003\000\000\000ccc\000\001\000\000\0003\000\000\000\026\000\000\00
‣ Type=method_call  Endian=l  Flags=0  Version=1 Cookie=4711  Timestamp="Fri 2026-12-11 04:39:32.699846 UTC"
  Destination=foobar.waldo  Path=/  Interface=foobar.waldo  Member=Piep
  MESSAGE "ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)" {
          STRING "a string";
          STRING "";
          ARRAY "s" {
All fd truncation tests passed
        };
        ARRAY "u" {
        ARRAY "(stdo)" {
                STRUCT "stdo" {
                        STRING "foo";
                        UINT64 815;
                        DOUBLE 47;
                        OBJECT_PATH "/";
                };
};

>
```

</details>

<a id="command-46"></a>

<details>
<summary>test-bus-match — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-match
```

**Output:**

```text
Ran 15
Ran 16
Ran 17
Ran 12
Ran 10
Ran 9
Ran 13
Ran 14
              [arg3]
                [value] <test>
                  [leaf] 0x2ac0d8db10/0x4
        [value] <4>
          [interface]
            [value] <bar.x>
                  [leaf] 0x2ac0d8db10/0x3
              [arg2]
                [value] <wal'do2>
                  [leaf] 0x2ac0d8db10/0x2
                [value] <wal'do>
                  [leaf] 0x2ac0d8db10/0x1
```

</details>

<a id="command-47"></a>

<details>
<summary>test-bus-objects — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-objects
```

**Output:**

```text
Bus n/a: changing state UNSET → CLOSED
server: Scheduling fiber
server: Bus n/a: changing state UNSET → OPENING
server: sd-bus: starting bus on fds 3/3 (socket:[2830583], socket:[2830583])...
server: Bus n/a: changing state OPENING → AUTHENTICATING
server: Entering event loop on server
server: Loop!
server: Fiber suspended execution
  };

‣ Type=signal  Endian=l  Flags=1  Version=1 Cookie=35  Timestamp="Fri 2026-12-11 04:39:32.921730 UTC"
  Path=/value/a  Interface=org.freedesktop.DBus.ObjectManager  Member=InterfacesRemoved
  MESSAGE "oas" {
          OBJECT_PATH "/value/a/x";
          ARRAY "s" {
                  STRING "org.freedesktop.DBus.Peer";
                  STRING "org.freedesktop.DBus.Introspectable";
                  STRING "org.freedesktop.DBus.Properties";
                  STRING "org.freedesktop.systemd.ValueTest";
          };
```

</details>

<a id="command-48"></a>

<details>
<summary>test-bus-peersockaddr — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-peersockaddr
```

**Output:**

```text
/* test_description */
PID=218
PIDFD=yes
EUID=0
EGID=0
SupplementaryGIDs=
Comm=test-bus-peerso
Description=wuffwuff
```

</details>

<a id="command-49"></a>

<details>
<summary>test-bus-queue-ref-cycle — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-queue-ref-cycle
```

**Output:**

```text

```

</details>

<a id="command-50"></a>

<details>
<summary>test-bus-server — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-server
```

**Output:**

```text
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[2825163], socket:[2825163])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[2825164], socket:[2825164])...
client: Fiber suspended execution
Processing of bus failed, closing down: Operation not permitted
Bus client: changing state AUTHENTICATING → CLOSING
client: Bus client: changing state CLOSING → CLOSED
client: Fiber failed with error: Permission denied
server: Bus server: changing state AUTHENTICATING → CLOSING
server: Bus server: changing state CLOSING → CLOSED
server: Got message! member=Disconnected
server: Failed to process requests: Connection reset by peer
server: Fiber failed with error: Connection reset by peer
```

</details>

<a id="command-51"></a>

<details>
<summary>test-bus-signature — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-signature
```

**Output:**

```text
</>
</xxx/yyy>
</xxx>
```

</details>

<a id="command-52"></a>

<details>
<summary>test-bus-track — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-track
```

**Output:**

```text
TRACK CB X
TRACK CB Y
```

</details>

<a id="command-53"></a>

<details>
<summary>test-bus-unit-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-unit-util
```

**Output:**

```text
/* test_bus_dump_transient_settings */
==================== service ====================
DevicePolicy
Slice
ManagedOOMSwap
ManagedOOMMemoryPressure
ManagedOOMPreference
OOMRules
AssertPathExistsGlob
AssertPathIsDirectory
AssertPathIsSymbolicLink
AssertPathIsMountPoint
AssertPathIsReadWrite
AssertPathIsEncrypted
AssertPathIsSocket
AssertDirectoryNotEmpty
AssertFileNotEmpty
AssertFileIsExecutable
AssertUser
AssertGroup
AssertControlGroupController
AssertKernelModuleLoaded
```

</details>

<a id="command-54"></a>

<details>
<summary>test-bus-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-util
```

**Output:**

```text
/* test_map_all_properties_set_callback_type_confusion */
Unexpected type for property 'List': expected 'as', got 't', ignoring.
/* test_map_all_properties_correct_type */
/* test_map_all_properties_array_type_confusion */
Unexpected type for property 'List': expected 'as', got 'ao', ignoring.
/* test_map_all_properties_pointer_type_confusion */
/* test_map_all_properties_numeric_type_confusion */
Unexpected type for property 'Value': expected 'u', got 't', ignoring.
/* test_destroy_callback */
Bus test-bus: changing state UNSET → OPENING
sd-bus: starting bus test-bus by connecting to /tmp/tester/private-system-bus...
Bus test-bus: changing state OPENING → AUTHENTICATING
Bus test-bus: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=RequestName cookie=2 reply_cookie=0 signature=su error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.3 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus test-bus: changing state HELLO → RUNNING
Bus test-bus: changing state RUNNING → CLOSED
```

</details>

<a id="command-55"></a>

<details>
<summary>test-bus-vtable — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-vtable
```

**Output:**

```text
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.freedesktop.DBus.Peer">
  <method name="Ping"/>
  <method name="GetMachineId">
   <arg type="s" name="machine_uuid" direction="out"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
  </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
 </interface>
</node>
```

</details>

<a id="command-56"></a>

<details>
<summary>test-bus-vtable-cc — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-vtable-cc
```

**Output:**

```text

```

</details>

<a id="command-57"></a>

<details>
<summary>test-bus-watch-bind — PASS (exit 0)</summary>

- Execution UID: 2000
- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-watch-bind
```

**Output:**

```text
server: Scheduling fiber
server: Initializing server
server: Fiber suspended execution
client-1: Scheduling fiber
client-1: Initializing client1
client-1: Bus client1: changing state UNSET → OPENING
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-IaoB7k/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
request-exit: Fiber suspended execution
server: Got message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got Exit() call
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSING
server: Bus server: changing state CLOSING → CLOSED
server: Bus connection disconnected, exiting.
server: Server done
server: Fiber finished executing
request-exit: Scheduling fiber
request-exit: Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
request-exit: Bus request-exit: changing state RUNNING → CLOSED
request-exit: Fiber finished executing
```

</details>

<a id="command-58"></a>

<details>
<summary>test-busctl-introspect — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-busctl-introspect
```

**Output:**

```text
/* test_introspect_on_path */
/* parse_xml_introspect("/") */
/* parse_xml_introspect("/org") */
/* parse_xml_introspect("/org/freedesktop") */
/* parse_xml_introspect("/org/freedesktop/LogControl1") */
/* parse_xml_introspect("/org/freedesktop/network1") */
/* parse_xml_introspect("/org/freedesktop/network1/network") */
/* parse_xml_introspect("/org/freedesktop/network1/network/0") */
/* parse_xml_introspect("/org/freedesktop/network1/network/7") */
/* parse_xml_introspect("/org/freedesktop/network1/network/8") */
/* parse_xml_introspect("/org/freedesktop/network1/network/9") */
/* parse_xml_introspect("/org/freedesktop/network1/network/10") */
/* parse_xml_introspect("/org/freedesktop/network1/network/11") */
/* parse_xml_introspect("/org/freedesktop/network1/network/12") */
/* parse_xml_introspect("/org/freedesktop/network1/network/13") */
/* parse_xml_introspect("/org/freedesktop/network1/network/14") */
/* parse_xml_introspect("/org/freedesktop/network1/network/15") */
/* parse_xml_introspect("/org/freedesktop/network1/network/16") */
/* parse_xml_introspect("/org/freedesktop/network1/network/17") */
/* parse_xml_introspect("/org/freedesktop/network1/network/18") */
/* parse_xml_introspect("/org/freedesktop/network1/network/19") */
/* parse_xml_introspect("/org/freedesktop/network1/network/20") */
```

</details>

<a id="command-59"></a>

<details>
<summary>test-calendarspec — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-calendarspec
```

**Output:**

```text
/* test_calendar_spec_weekday_conflict */
/* test_calendar_spec_from_string */
/* test_calendar_spec_next */
line 190: "2016-03-27 03:17:00" new_tz=
At: Sun 2016-03-27 03:17:00.000000 UTC
line 191: "2016-03-27 03:17:00" new_tz=:Europe/Berlin
At: Sun 2016-03-27 03:17:00.000000 CEST
line 192: "2016-03-27 03:17:00" new_tz=:Europe/Helsinki
Next: No such file or directory
line 184: "@0 UTC" → "1970-01-01 00:00:00 UTC"
line 185: "*:05..05" → "*-*-* *:05:00"
Next: Fri 2026-12-11 05:05:00 UTC
line 186: "*:05..10/6" → "*-*-* *:05:00"
/* test_hourly_bug_4031 */
Now: Fri 2026-12-11 04:39:35.042695 UTC (1796963975042695)
Next hourly: Fri 2026-12-11 05:00:00.000000 UTC (1796965200000000)
Next hourly: Fri 2026-12-11 06:00:00.000000 UTC (1796968800000000)
/* test_timestamp */
Fri 2026-12-11 04:39:35.042822 UTC
```

</details>

<a id="command-60"></a>

<details>
<summary>test-capability-list — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-capability-list
```

**Output:**

```text
/* test_capability_set_to_string_negative */
cap_dac_override cap_fowner cap_kill cap_setuid cap_setpcap cap_net_bind_service cap_net_admin cap_net_raw cap_ipc_owner cap_sys_chroot cap_sys_ptrace cap_sys_nice cap_sys_resource cap_mknod cap_audit_control cap_perfmon (220) → same
cap_dac_override cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_net_raw cap_ipc_lock cap_ipc_owner cap_sys_ptrace cap_sys_boot cap_sys_nice cap_sys_resource cap_sys_tty_config cap_mknod cap_audit_write cap_setfcap cap_mac_admin cap_syslog cap_checkpoint_restore (289) → same
cap_chown cap_dac_override cap_fsetid cap_setpcap cap_net_broadcast cap_net_raw cap_ipc_owner cap_sys_module cap_sys_pacct cap_sys_boot cap_sys_nice cap_sys_tty_config cap_lease cap_mac_override cap_syslog cap_audit_read (220) → same
cap_chown cap_dac_read_search cap_fowner cap_fsetid cap_setpcap cap_linux_immutable cap_net_admin cap_net_raw cap_sys_module cap_sys_rawio cap_sys_ptrace cap_sys_admin cap_sys_resource cap_lease cap_audit_control cap_mac_admin cap_syslog cap_wake_alarm cap_perfmon (264) → same
cap_chown cap_dac_override cap_kill cap_setgid cap_linux_immutable cap_net_broadcast cap_net_admin cap_net_raw cap_sys_ptrace cap_sys_admin cap_sys_resource cap_audit_write cap_audit_control cap_mac_override cap_mac_admin cap_syslog cap_audit_read cap_perfmon cap_bpf (267) → same
cap_chown cap_dac_read_search cap_fowner cap_kill cap_setgid cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_ipc_lock cap_ipc_owner cap_sys_chroot cap_sys_pacct cap_sys_boot cap_sys_nice cap_lease cap_setfcap cap_mac_override cap_mac_admin cap_syslog cap_wake_alarm cap_perfmon cap_bpf (312) → ~cap_dac_override cap_fsetid cap_setuid cap_net_admin cap_net_raw cap_sys_module cap_sys_rawio cap_sys_ptrace cap_sys_admin cap_sys_resource cap_sys_time cap_sys_tty_config cap_mknod cap_audit_write cap_audit_control cap_block_suspend cap_audit_read cap_checkpoint_restore (272)
cap_dac_override cap_fowner cap_fsetid cap_kill cap_setgid cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_net_admin cap_net_raw cap_sys_module cap_sys_chroot cap_sys_ptrace cap_sys_pacct cap_sys_boot cap_sys_nice cap_sys_resource cap_sys_tty_config cap_audit_control cap_syslog cap_audit_read cap_bpf (316) → ~cap_chown cap_dac_read_search cap_setuid cap_setpcap cap_ipc_lock cap_ipc_owner cap_sys_rawio cap_sys_admin cap_sys_time cap_mknod cap_lease cap_audit_write cap_setfcap cap_mac_override cap_mac_admin cap_wake_alarm cap_block_suspend cap_perfmon cap_checkpoint_restore (268)
cap_mknod = 27
cap_lease = 28
cap_audit_write = 29
cap_audit_control = 30
cap_setfcap = 31
cap_mac_override = 32
cap_mac_admin = 33
cap_syslog = 34
cap_wake_alarm = 35
cap_block_suspend = 36
cap_audit_read = 37
cap_perfmon = 38
cap_bpf = 39
cap_checkpoint_restore = 40
```

</details>

<a id="command-61"></a>

<details>
<summary>test-capability-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-capability-util
```

**Output:**

```text
Capabilities:e=cap_chown cap_dac_override cap_dac_read_search cap_fowner cap_fsetid cap_kill cap_setgid cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_admin cap_sys_chroot cap_sys_ptrace cap_sys_admin cap_mknod cap_setfcap p=cap_chown cap_dac_override cap_dac_read_search cap_fowner cap_fsetid cap_kill cap_setgid cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_admin cap_sys_chroot cap_sys_ptrace cap_sys_admin cap_mknod cap_setfcap, i=
/* test_pidref_get_capability */
/* test_capability_get_ambient */
Successfully forked off '(getambient)' as PID 235.
Skipping PR_SET_MM, as we don't have privileges.
'(getambient)' succeeded.
/* test_ensure_cap_64_bit */
/* test_apply_ambient_caps */
'test-cap' succeeded.
/* test_have_effective_cap */
Successfully forked off 'test-cap' as PID 237.
/* test_drop_privileges */
Successfully forked off 'test-cap' as PID 238.
Failed to drop auxiliary groups list: Operation not permitted
Failed to change group ID: Operation not permitted
/* test_last_cap_probe */
/* test_last_cap_file */
```

</details>

<a id="command-62"></a>

<details>
<summary>test-catalog — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-catalog
```

**Output:**

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Using catalog directory '/usr/lib/systemd/catalog'
Skipping catalog item 42424242424242424242424242424242 with out-of-bounds string offset.
[/tmp/test-catalog.WVnfA9:1] Got payload before ID.
[/tmp/test-catalog.QCnT4z:1] language too long.
kernel.

Note that the memory pressure might or might not have been caused by @UNIT@.
>>>Subject: Process @COREDUMP_PID@ (@COREDUMP_COMM@) dumped core
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel
Documentation: man:core(5)
Process @COREDUMP_PID@ (@COREDUMP_COMM@) crashed and dumped core.
This usually indicates a programming error in the crashing program and
should be reported to its vendor as a bug.
<<<
```

</details>

<a id="command-63"></a>

<details>
<summary>test-cgroup-cpu — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-cpu
```

**Output:**

```text
/* test_group_cpu_adjust_period */
```

</details>

<a id="command-67"></a>

<details>
<summary>test-chase — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-chase
```

**Output:**

```text
/* test_chaseat */
/* test_chase_and_open */
/* test_chase */
/* test_use_chase_as_mkdir_p */
/* test_trailing_dot_dot_below_root */
/* test_trailing_dot_dot */
/* test_chaseat_prefix_root */
/* test_chaseat_separate_root_and_dir */
```

</details>

<a id="command-68"></a>

<details>
<summary>test-chid — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-chid
```

**Output:**

```text
/* test_chid */
```

</details>

<a id="command-69"></a>

<details>
<summary>test-chid-match — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-chid-match
```

**Output:**

```text
/* test_chid_match */
```

</details>

<a id="command-70"></a>

<details>
<summary>test-chown-rec — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-chown-rec
```

**Output:**

```text
/* test_chown_recursive */
```

</details>

<a id="command-71"></a>

<details>
<summary>test-clock — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-clock
```

**Output:**

```text
/* test_clock_is_localtime_system */
/* test_clock_is_localtime */
adjtime test file: /tmp/test-adjtime.aCqQnR
scenario #0:, expected result 0
0.0 0 0
0
UTC
scenario #1:, expected result 1
scenario #4:, expected result 0
scenario #5:, expected result 0
FOO
scenario #6:, expected result 0
scenario #7:, expected result 0
scenario #8:, expected result 0
```

</details>

<a id="command-72"></a>

<details>
<summary>test-color-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-color-util
```

**Output:**

```text
/* test_rgb_to_hsv */
/* test_hsv_to_rgb */
```

</details>

<a id="command-73"></a>

<details>
<summary>test-compare-operator — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-compare-operator
```

**Output:**

```text
/* test_version_or_fnmatch_compare */
/* test_test_order */
/* test_parse_compare_operator */
```

</details>

<a id="command-74"></a>

<details>
<summary>test-compare-versions.sh — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-compare-versions.sh</code>
- Environment: **E1**
**Command and arguments:**

```sh
sh /usr/lib/systemd/tests/unit-tests/test-compare-versions.sh
```

**Output:**

```text
1 < 2
2 == 2
2 > 1
```

</details>

<a id="command-75"></a>

<details>
<summary>test-compress — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-compress
```

**Output:**

```text
/* test_decompressor_push_output_buffer_boundary */
/* testing xz decompressor push at output buffer boundary */
Loaded shared library 'liblzma.so.5' via dlopen().
Detected compression type: xz
zstd compression finished (3 -> 16 bytes, 533.3%)
/* test_decompress_blob_zstd_frame_at_buffer_boundary */
zstd compression finished (262152 -> 70 bytes, 0.0%)
/* test_compress_decompress_blob */
/* testing xz text blob compression/decompression */
/* testing xz random blob compression/decompression */
/* testing lz4 text blob compression/decompression */
/* testing lz4 random blob compression/decompression */
/* testing zstd text blob compression/decompression */
/* testing zstd random blob compression/decompression */
/* testing gzip text blob compression/decompression */
/* testing gzip random blob compression/decompression */
/* testing bzip2 text blob compression/decompression */
/* testing bzip2 random blob compression/decompression */
```

</details>

<a id="command-76"></a>

<details>
<summary>test-compress-benchmark — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-compress-benchmark
```

**Output:**

```text
/* test_benchmark */
xz/zeros: compressed & decompressed 1660443 bytes in 0.03s (53.01MiB/s), mean compression 99.96%, skipped 0 bytes
lz4/zeros: compressed & decompressed 11658955 bytes in 0.02s (552.87MiB/s), mean compression 99.60%, skipped 0 bytes
zstd/zeros: compressed & decompressed 23061905 bytes in 0.02s (1095.57MiB/s), mean compression 99.99%, skipped 0 bytes
gzip/zeros: compressed & decompressed 5706381 bytes in 0.02s (236.29MiB/s), mean compression 99.90%, skipped 0 bytes
bzip2/zeros: compressed & decompressed 1049191 bytes in 0.02s (48.03MiB/s), mean compression 99.99%, skipped 0 bytes
xz/simple: compressed & decompressed 1660443 bytes in 0.03s (57.32MiB/s), mean compression 99.96%, skipped 0 bytes
lz4/simple: compressed & decompressed 13802398 bytes in 0.02s (637.93MiB/s), mean compression 99.60%, skipped 0 bytes
zstd/simple: compressed & decompressed 25156583 bytes in 0.02s (1185.92MiB/s), mean compression 99.98%, skipped 0 bytes
gzip/simple: compressed & decompressed 5706381 bytes in 0.02s (237.75MiB/s), mean compression 99.75%, skipped 0 bytes
bzip2/simple: compressed & decompressed 528068 bytes in 0.23s (2.16MiB/s), mean compression 99.97%, skipped 0 bytes
xz/random: compressed & decompressed 528068 bytes in 0.08s (6.26MiB/s), mean compression 39.95%, skipped 0 bytes
lz4/random: compressed & decompressed 20104007 bytes in 0.02s (940.25MiB/s), mean compression 45.00%, skipped 130390 bytes
zstd/random: compressed & decompressed 8974192 bytes in 0.02s (422.16MiB/s), mean compression 45.84%, skipped 81021 bytes
gzip/random: compressed & decompressed 1049191 bytes in 0.03s (34.47MiB/s), mean compression 40.14%, skipped 0 bytes
bzip2/random: compressed & decompressed 528068 bytes in 0.11s (4.62MiB/s), mean compression 40.06%, skipped 0 bytes
```

</details>

<a id="command-77"></a>

<details>
<summary>test-condition — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-condition
```

**Output:**

```text
/* test_print_securities */
------ enabled security technologies ------
SELinux: no
AppArmor: no
Tomoyo: no
IMA: no
SMACK: no
Loaded shared library 'libaudit.so.1' via dlopen().
ConditionVirtualization=private-users → 0
ConditionVirtualization=kvm → 0
ConditionVirtualization=amazon → 0
ConditionVirtualization=qemu → 0
ConditionVirtualization=bochs → 0
ConditionVirtualization=xen → 0
ConditionVirtualization=uml → 0
ConditionVirtualization=vmware → 0
ConditionVirtualization=oracle → 0
ConditionVirtualization=microsoft → 0
ConditionVirtualization=zvm → 0
ConditionVirtualization=parallels → 0
ConditionVirtualization=bhyve → 0
ConditionVirtualization=vm_other → 0
```

</details>

<a id="command-78"></a>

<details>
<summary>test-conf-files — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-conf-files
```

**Output:**

```text
/* test_conf_files_list */
Failed to chase '/tmp/test-conf-files-cJgbLi/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-cJgbLi/dir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-cJgbLidir1/mm.conf' is a mask (symlink to /dev/null).
/tmp/test-conf-files-cJgbLi/dir2/aa.conf
/tmp/test-conf-files-cJgbLi/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-cJgbLi/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-cJgbLi/dir1/b.conf
/tmp/test-conf-files-cJgbLi/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-cJgbLi/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-cJgbLi/dir1/a.conf
/tmp/test-conf-files-cJgbLi/dir4/x.conf
```

</details>

<a id="command-79"></a>

<details>
<summary>test-conf-parser — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-conf-parser
```

**Output:**

```text
/* test_config_parse_standard_file_with_dropins_full */
/* test_config_parse */
== test_config_parse_one[0] ==
== test_config_parse_one[1] ==
== test_config_parse_one[2] ==
== test_config_parse_one[3] ==
== test_config_parse_one[4] ==
== test_config_parse_one[5] ==
filename:1: Failed to parse lvalue=-982, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=49874444198739873000000G, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_iec_size */
/* test_config_parse_log_facility */
/* test_config_parse_log_level */
/* test_config_parse_path */
filename:1: lvalue= path is not absolute, ignoring: not_absolute/path
filename:1: String is not UTF-8 clean, ignoring assignment: /path/�
```

</details>

<a id="command-81"></a>

<details>
<summary>test-core-unit — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-core-unit
```

**Output:**

```text
/* test_unit_concat_strv */
test_unit_concat_strv_one: [a_b_c] → [\"a\" \"b\" \"c\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$\" \"$$\" \"\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$$\" \"$$$$\" \"\"]
test_unit_escape_setting_one: [\"] → [\\\"]
test_unit_escape_setting_one: [\t] → [\t]
test_unit_escape_setting_one: [\t] → [\\t]
test_unit_escape_setting_one: [ ] → [ ]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\'\"\t\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$$;\'\\\"\\t\\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\'\\\"\\t\\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\\\'\\\"\\t\\n]
```

</details>

<a id="command-82"></a>

<details>
<summary>test-coredump-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-coredump-util
```

**Output:**

```text
/* test_parse_auxv */
Parsing resolved.arm32…
Parsing bash.riscv64…
Parsing sleep.i686…
Parsing sleep32.i686…
Parsing sleep64.amd64…
Parsing sudo.aarch64…
Parsing sudo.amd64…
Parsing dbus-broker-launch.amd64…
Parsing dbus-broker-launch.aarch64…
Parsing polkitd.aarch64…
/* test_coredump_filter_mask_from_string */
/* test_coredump_filter_to_from_string */
0x1	private-anonymous
0x2	shared-anonymous
0x4	private-file-backed
0x8	shared-file-backed
0x10	elf-headers
0x20	private-huge
0x40	shared-huge
0x80	private-dax
0x100	shared-dax
```

</details>

<a id="command-83"></a>

<details>
<summary>test-cpu-set-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-cpu-set-util
```

**Output:**

```text
/* test_cpus_online */
Number of CPUs currently online: 8
/* test_cpu_set_add_range */
test-cpu-set-util: ../src/shared/cpu-set-util.c:190: cpu_set_add_range: Assertion `start <= end' failed.
/* test_cpu_set_add */
/* test_print_cpu_alloc_size */
CPU_ALLOC_SIZE(1) = 8
CPU_ALLOC_SIZE(9) = 8
cpu_set_to_mask_string: f0f
cpu_set_to_string: 0 1 2 3 4 5 6 7 8 9 10 11
cpu_set_to_range_string: 0-11
cpu_set_to_mask_string: fff
cpu_set_to_string: 0 2 4 5 6 7 8 9 10 11
cpu_set_to_range_string: 0 2 4-11
cpu_set_to_mask_string: ff5
Invalid CPU range (3 > 0): 3-0
Failed to parse CPU range: garbage
Failed to parse CPU range: 8-garbage
Failed to parse CPU set: 0 1 2 3 "4 5 6 7 
cpu_set_to_string: 8000 8001 8002 8003 8004 8005 8006 8007 8008 8009 8010 8011 8012 8013 8014 8015 8016 8017 8018 8019 8020 8021 8022 8023 8024 8025 8026 8027 8028 8029 8030 8031 8032 8033 8034 8035 8036 8037 8038 8039 8040 8041 8042 8043 8044 8045 8046 8047 8048 8049 8050 8051 8052 8053 8054 8055 8056 8057 8058 8059 8060 8061 8062 8063 8064 8065 8066 8067 8068 8069 8070 8071 8072 8073 8074 8075 8076 8077 8078 8079 8080 8081 8082 8083 8084 8085 8086 8087 8088 8089 8090 8091 8092 8093 8094 8095 8096 8097 8098 8099 8100 8101 8102 8103 8104 8105 8106 8107 8108 8109 8110 8111 8112 8113 8114 8115 8116 8117 8118 8119 8120 8121 8122 8123 8124 8125 8126 8127 8128 8129 8130 8131 8132 8133 8134 8135 8136 8137 8138 8139 8140 8141 8142 8143 8144 8145 8146 8147 8148 8149 8150 8151 8152 8153 8154 8155 8156 8157 8158 8159 8160 8161 8162 8163 8164 8165 8166 8167 8168 8169 8170 8171 8172 8173 8174 8175 8176 8177 8178 8179 8180 8181 8182 8183 8184 8185 8186 8187 8188 8189 8190 8191
cpu_set_to_range_string: 8000-8191
cpu_set_to_mask_string: ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,000000
```

</details>

<a id="command-84"></a>

<details>
<summary>test-creds — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-creds
```

**Output:**

```text
/* test_credentials_varlink_error */
/* test_mime_type_matches */
/* test_credential_boot_policy */
/* test_credential_encrypt_decrypt */
Running encryption/decryption test with mode 058469daf6f54324800549da0f8ea2fb.
Including credential name 'foo' in encrypted credential.
Loaded shared library 'libcrypto.so.4' via dlopen().
Input of 29 bytes grew to output of 156 bytes (+437%).
<match type="string" value="VbntHThZTUOoMZ0uuzMqx" offset="0"/>
<match type="string" value="DHzAexF2RZGcSwvqCLwg/" offset="0"/>
<match type="string" value="+vfrk0HjQSyhpDb5Wik2L" offset="0"/>
<match type="string" value="k6iUCUh0RJCQyvL8k8q1U" offset="0"/>
<match type="string" value="70rBNnmpSA6n22iJf58WX" offset="0"/>
<match type="string" value="r0lQqEkTTrGnOEYwT/MMB" offset="0"/>
<match type="string" value="rbxMo++2QgG6iBtvLkCV6" offset="0"/>
<match type="string" value="1AYt+3GtTIaAS0DvEYDx/" offset="0"/>
<match type="string" value="Xi1cdgNyTq+EPG+19kCY9" offset="0"/>
<match type="string" value="FBQliBiiQM2QC86GLbXHu" offset="0"/>
<match type="string" value="Kh+HekJ1Qxqz+e0fXY9mA" offset="0"/>
<match type="string" value="r7/qrOtqSjeVQZ0TXEfze" offset="0"/>
<match type="string" value="FuSSlJ+UQAKGdY+Ut8Urx" offset="0"/>
<match type="string" value="BYRp2vb1QySABUnaD46i+" offset="0"/>
```

</details>

<a id="command-85"></a>

<details>
<summary>test-crypto-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-crypto-util
```

**Output:**

```text
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_string_hashsum */
/* test_ecc_ecdh */
/* test_openssl_cipher */
/* test_kdf_hkdf_derive */
/* test_kdf_ss_derive */
/* test_kdf_kb_hmac_derive */
/* test_hmac_many */
/* test_digest_many */
/* test_digest_size */
Digest algorithm 'invalid.alg' not supported.
/* test_invalid */
Failed to parse PEM: error:0308010C:digital envelope routines::unsupported
Failed to parse PEM: error:1E08010C:DECODER routines::unsupported
/* test_ecc_pkey_curve_x_y_p521 */
/* test_ecc_pkey_curve_x_y_leading_zero */
/* test_ecc_pkey_curve_x_y */
/* test_rsa_pkey_n_e */
/* test_openssl_pkey_from_pem */
```

</details>

<a id="command-86"></a>

<details>
<summary>test-curl-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-curl-util
```

**Output:**

```text
Loaded shared library 'libcurl.so.4' via dlopen().
/* test_curl_glue_start_latency */
* shutting down connection #0
4 transfers took 5ms
/* test_curl_concurrent */
* shutting down connection #1
* shutting down connection #2
/* test_curl_perform_cancel */
/* test_curl_perform_slot */
/* test_curl_perform_floating */
/* test_curl_glue_make */
/* test_curl_glue_lifecycle */
```

</details>

<a id="command-87"></a>

<details>
<summary>test-daemon — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-daemon
```

**Output:**

```text

```

</details>

<a id="command-88"></a>

<details>
<summary>test-data-fd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-data-fd-util
```

**Output:**

```text
/* test_copy_data_fd */
Successfully forked off '(sd-pipe)' as PID 316.
Skipping PR_SET_MM, as we don't have privileges.
```

</details>

<a id="command-89"></a>

<details>
<summary>test-date — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-date
```

**Output:**

```text
Test: 17:41
"17:41" → "Fri 2026-12-11 17:41:00.000000 UTC"
13h left
Test: 17:41 UTC
"17:41 UTC" → "Fri 2026-12-11 17:41:00.000000 UTC"
Test: 18:42:44
"18:42:44" → "Fri 2026-12-11 18:42:44.000000 UTC"
parse_timestamp() returns -22 (expected)
Test: now Asia/Seoul
Test: +2d Asia/Seoul
Test: @1395716396 Asia/Seoul
Test: 9999-12-30 23:59:59 UTC
"9999-12-30 23:59:59 UTC" → "Thu 9999-12-30 23:59:59.000000 UTC"
7972 years 10 months left
Test: 9999-12-31 00:00:00 UTC
Test: 10000-01-01 00:00:00 UTC
```

</details>

<a id="command-90"></a>

<details>
<summary>test-dev-setup — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dev-setup
```

**Output:**

```text

```

</details>

<a id="command-91"></a>

<details>
<summary>test-device-nodes — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-device-nodes
```

**Output:**

```text
/* test_encode_devnode_name_truncated */
/* test_encode_devnode_name */
systemd\x20sucks
pinkiepie
valíd\x5cųtf8
s\x2fash\x2fng
\x2f
\x21
QEMU\x20\x20\x20\x20
```

</details>

<a id="command-92"></a>

<details>
<summary>test-device-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-device-util
```

**Output:**

```text
/* test_device_in_subsystem_devtype_sysname_startswith */
/* test_log_device_full */
lo: test level=3: Success
lo: test level=3 errno=EUCLEAN: Structure needs cleaning
lo: test level=3 errno=0: Success
lo: test level=3 errno=S(ENODATA).
lo: test level=4: Success
lo: test level=4 errno=EUCLEAN: Structure needs cleaning
lo: test level=4 errno=0: Success
lo: test level=4 errno=S(ENODATA).
lo: test level=5: Success
lo: test level=5 errno=EUCLEAN: Structure needs cleaning
lo: test level=5 errno=0: Success
lo: test level=5 errno=S(ENODATA).
lo: test level=6: Success
lo: test level=6 errno=EUCLEAN: Structure needs cleaning
lo: test level=6 errno=0: Success
lo: test level=6 errno=S(ENODATA).
```

</details>

<a id="command-94"></a>

<details>
<summary>test-dhcp-client — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-client
```

**Output:**

```text
/* test_discover_attempt */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=1
discover_attempt_io_handler: count=2
basic_io_handler: count=8
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: rebinding -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 11h 59min 59s
basic_client_handler: count=8, event=4
DHCPv4 client: RELEASE
DHCPv4 client: STOPPED
basic_client_handler: count=9, event=0
DHCPv4 client: State changed: bound -> stopped
basic_io_handler: count=9
DHCPv4 client: FREE
```

</details>

<a id="command-95"></a>

<details>
<summary>test-dhcp-client-id — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-client-id
```

**Output:**

```text
/* test_client_id_hash */
```

</details>

<a id="command-96"></a>

<details>
<summary>test-dhcp-duid — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-duid
```

**Output:**

```text
/* test_dhcp_identifier_set_iaid */
```

</details>

<a id="command-97"></a>

<details>
<summary>test-dhcp-message — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-message
```

**Output:**

```text
/* test_dump_vendor */
/* test_dnr */
/* test_domains */
/* test_6rd_zero_prefixlen */
/* test_dhcp_message */
Options:
CODE NAME                                           DATA
  43 vendor-specific information                    See below.
                                      192.0.2.20
 121 classless static route           10.0.0.0/8 via 192.0.2.33
                                      172.16.0.0/16 via 192.0.2.34
                                      192.168.0.0/24 via 192.0.2.35
 212 6rd                              ipv4masklen: 24, prefix: 2001:db8::/64, br_addresses: 192.0.2.49, 192.0.2.50, 192.0.2.51
 249 (private) classless static route 10.0.0.0/8 via 192.0.2.33

Vendor-Specific Information:
CODE DATA
   1 2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a
   2 2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b
   3 2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c
```

</details>

<a id="command-98"></a>

<details>
<summary>test-dhcp-relay — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-relay
```

**Output:**

```text
/* test_forwarding */
test-downstream: DHCPv4 relay: Received BOOTREQUEST (0x3039)
test-upstream: DHCPv4 relay: Forwarded BOOTREQUEST (0x3039) to 198.51.100.1 (UDP).
fake_server_handler: count=1
test-upstream: DHCPv4 relay: Received BOOTREPLY (0x3039)
test-downstream: DHCPv4 relay: Forwarded BOOTREPLY (0x3039) to 120.86.52.18 (L2 unicast).
test-downstream: DHCPv4 relay: Could not process message, ignoring: Bad message
test-upstream: DHCPv4 relay: Could not process message, ignoring: Bad message
fake_client_handler: count=2
test-upstream: DHCPv4 relay: Could not process message, ignoring: No such device
test-downstream: DHCPv4 relay: Forwarded BOOTREPLY (0x3039) to 255.255.255.255 (UDP).
fake_server_handler: count=3
fake_client_handler: count=3
/* test_sd_dhcp_relay_ref_unref */
```

</details>

<a id="command-99"></a>

<details>
<summary>test-dhcp-server — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-server
```

**Output:**

```text
/* test_sd_dhcp_server_set_domain_name */
/* test_sd_dhcp_server_set_static_lease */
/* test_dhcp_server_static_lease_special_addresses */
/* test_dhcp_server_static_lease_client_id_change */
DHCPv4 server: STARTED
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
/* test_basic */
Assertion '!server->event' failed at src/libsystemd-network/sd-dhcp-server.c:196, function sd_dhcp_server_attach_event(), ignoring.
Assertion 'server->address != ((unsigned long int) 0x00000000)' failed at src/libsystemd-network/sd-dhcp-server.c:333, function sd_dhcp_server_start(), ignoring.
Assertion 'address->s_addr != ((unsigned long int) 0x00000000)' failed at src/libsystemd-network/sd-dhcp-server.c:57, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'prefixlen <= 32' failed at src/libsystemd-network/sd-dhcp-server.c:58, function sd_dhcp_server_configure_pool(), ignoring.
DHCPv4 server: STOPPED
```

</details>

<a id="command-100"></a>

<details>
<summary>test-dhcp6-client — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp6-client
```

**Output:**

```text
/* test_dhcp6_client */
DHCPv6 client: Starting in Information request mode
DHCPv6 client: State changed: stopped -> information-request
/* dhcp6_network_send_udp_socket(count=0) */
/* test_client_verify_information_request */
DHCPv6 client: Sent Information Request
DHCPv6 client: Next retransmission in 950ms
DHCPv6 client: Received rapid commit option with an invalid length (1), ignoring.
/* test_client_parse_message_issue_24002 */
DHCPv6 client: Ignoring 1 invalid byte(s) at the end of the packet
/* test_client_parse_message_issue_22099 */
DHCPv6 client: Failed to parse NTP server option, ignoring: Bad message
/* test_option_status */
DHCPv6 client: Received an IA option with a different IAID from the one chosen by the client, ignoring.
DHCPv6 client: Received an IA option with non-zero status: Unspecified failure
DHCPv6 client: Received an IA address or PD prefix option with non-zero status: Unspecified failure
DHCPv6 client: Received an IA option without valid IA addresses or PD prefixes, ignoring.
DHCPv6 client: Received a PD prefix with invalid prefix length 0, ignoring.
/* test_option */
/* test_parse_domain */
/* test_client_basic */
```

</details>

<a id="command-101"></a>

<details>
<summary>test-dirent-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dirent-util
```

**Output:**

```text
/* test_test_dirent_is_file_with_suffix */
/* test_test_dirent_is_file */
/* test_test_dirent_ensure_type */
```

</details>

<a id="command-102"></a>

<details>
<summary>test-dlopen-so — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dlopen-so
```

**Output:**

```text
Loaded shared library 'libbz2.so.1' via dlopen().
libbpf support is not compiled in, cgroup BPF features disabled.
Loaded shared library 'libcryptsetup.so.12' via dlopen().
Loaded shared library 'libcurl.so.4' via dlopen().
Loaded shared library 'libdw.so.1' via dlopen().
Loaded shared library 'libelf.so.1' via dlopen().
Loaded shared library 'libfdisk.so.1' via dlopen().
Loaded shared library 'libgnutls.so.30' via dlopen().
Shared library 'libcrypt.so.2' is not available: libcrypt.so.2: cannot open shared object file: No such file or directory
libselinux support is not compiled in.
Loaded shared library 'libcrypto.so.4' via dlopen().
Loaded shared library 'libssl.so.4' via dlopen().
Loaded shared library 'liblzma.so.5' via dlopen().
Loaded shared library 'liblz4.so.1' via dlopen().
Loaded shared library 'libmicrohttpd.so.12' via dlopen().
Loaded shared library 'libp11-kit.so.0' via dlopen().
libpasswdqc support is not compiled in.
Loaded shared library 'libpcre2-8.so.0' via dlopen().
Loaded shared library 'libpwquality.so.1' via dlopen().
libqrencode support is not compiled in.
TPM2 support is not compiled in.
Loaded shared library 'libz.so.1' via dlopen().
Loaded shared library 'libzstd.so.1' via dlopen().
```

</details>

<a id="command-103"></a>

<details>
<summary>test-dns-answer — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-answer
```

**Output:**

```text
/* test_dns_answer_order_by_scope */
/* test_dns_answer_dump */
/* test_dns_answer_has_dname_for_cname */
/* test_dns_answer_move_by_key */
/* test_dns_answer_copy_by_key */
/* test_dns_answer_remove_by_answer_keys */
/* test_dns_answer_remove_shared */
/* test_dns_answer_remove_by_rr */
/* test_dns_answer_remove_by_key */
/* test_dns_answer_extend */
/* test_dns_answer_merge */
/* test_dns_answer_find_soa_multi */
/* test_dns_answer_find_soa */
/* test_dns_answer_match_key_multiple */
/* test_dns_answer_match_key_single */
/* test_dns_answer_add_a */
```

</details>

<a id="command-104"></a>

<details>
<summary>test-dns-browse-services — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-browse-services
```

**Output:**

```text
/* test_mdns_answer_contains_service_ifindex */
/* test_dns_service_match_and_update_error */
/* test_dns_service_match_and_update_ifindex_list */
/* test_dns_service_match_and_update_ifindex */
/* test_dns_service_match_and_update_goodbye_and_expiry */
```

</details>

<a id="command-105"></a>

<details>
<summary>test-dns-cache — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-cache
```

**Output:**

```text
/* test_dns_cache_stale_retention_honored_for_unicast */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 3601s on lo/INET/1.2.3.4
/* test_dns_cache_prune */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 1s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for ns2.example.com IN A 3s on lo/INET/1.2.3.4
Removing cache entry for ns1.example.com IN A (expired 1s ago)
Removing cache entry for ns2.example.com IN A (expired 1s ago)
/* test_dns_cache_lookup_mdns_multiple_unshared_responses_are_not_cached */
Added positive unauthenticated confidential cache entry for unshared.example.com IN A 2400s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for dns.example.com IN A 2400s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_different_key */
Added positive unauthenticated confidential cache entry for ns2.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_same_key_different_owner */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_same_key_and_owner */
/* test_dns_cache_stale_retention_ignored_for_llmnr */
Added positive unauthenticated confidential cache entry for ns1.local IN A 2s on lo/INET/1.2.3.4
/* test_dns_cache_stale_retention_ignored_for_mdns_goodbye */
Added positive unauthenticated confidential shared cache entry for ns1.example.local IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_stale_retention_ignored_for_mdns */
Added positive unauthenticated confidential shared cache entry for ns1.example.local IN A 2s on lo/INET/1.2.3.4
```

</details>

<a id="command-106"></a>

<details>
<summary>test-dns-domain — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-domain
```

**Output:**

```text
/* test_dns_name_parent */
/* test_dns_name_dot_suffixed */
/* test_dns_name_is_valid_or_address */
/* test_dns_name_apply_idna */
Loaded shared library 'libidn2.so.0' via dlopen().
idn2_lookup_u8:  → 
dns_name_apply_idna: "" → 1/"" (expected 1/"")
idn2_lookup_u8: foo → foo
., , 20, →0/0
.., , 20, →-22/-22
.foobar, , 20, →-22/-22
foobar., foobar, 20, →6/6
foobar.., foobar, 20, →-22/-22
foo-bar, foo-bar, 20, →7/7
foo-, foo-, 20, →4/-22
-foo, -foo, 20, →4/-22
-foo-, -foo-, 20, →5/-22
foo-., foo-, 20, →4/-22
foo.-, foo, 20, →3/3
foo\032, foo , 20, →4/-22
foo\045, foo-, 20, →4/-22
głąb, głąb, 20, →6/-22
```

</details>

<a id="command-107"></a>

<details>
<summary>test-dns-packet — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet
```

**Output:**

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
============== /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts canonical ==============
kyhwana.org IN DNSKEY 256 3 RSASHA512 AwEAAd94QUYhtdH3FyT0FlxaV1Og2Fb3ZiWaHQeNfS
                                      snYG2/LYElI0jtIife093V36VsXJZ/8itbnDu8Zww6
                                      jHLMfSvnTQhVjBvcPgAM/Feh/Oyo0/KsYyahEL1Faz
                                      joeNlniHoq6DvUoavMaDa8wlyZaLhlBZysJLASSL4n
                                      aP8zXW4DeWL5ikFxtK3A2efzlBWfcYPkzrE8OC+zNj
                                       Y0F3oz8AMcuF8gw9McCw+BoC2YxWaiTpNPuxjSNhU
                                       lBtcJmcdkz3/r7PIn0oDf14ept1Y9pdPh8SbIBIWx
                                       50ZPfVRlj8oQXv2Y6yKiQik7bi3MT37zMRU2kw2oy
                                       3cgrsGAzGN4s/C6SFYon5N1Q2O4hGDbeOq538kATO
                                       y0GFELjuauV9guX/431msYu4Rgb5lLuQ3Mx5FSIxX
                                       pI/RaAn2mhM4nEZ/5IeRPKZVGydcuLBS8GZlxW4qb
                                       b8MgRZ8bwMg0pqWRHmhirGmJIt3UuzvN1pSFBfX7y
                                       sI9PPhSnwXCNDXk0kk0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 17883
org IN DS 17883 7 1 38c5cf93b369c7557e0515faaa57060f1bfb12c1
org IN DS 17883 7 2 d889cad790f01979e860d6627b58f85ab554e0e491fe06515f35548d1eb4e6ee
org IN DS 9795 7 1 364dfab3daf254cab477b5675b10766ddaa24982
org IN DS 9795 7 2 3922b31b6f3a4ea92b19eb7b52120f031fd8e05ff0b03bafcf9f891bfe7ff8e5
```

</details>

<a id="command-108"></a>

<details>
<summary>test-dns-packet-append — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet-append
```

**Output:**

```text
/* test_packet_append_name_past_compression_offset_max */
/* test_packet_append_name_at_compression_offset_max */
/* test_packet_append_name_beyond_compression_pointer_range */
/* test_packet_read_name_rejects_reserved_label_types */
/* test_packet_append_key_name_too_long */
r = -22, size = 12
key name = <www.aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.com>
packet bytes: 0 2a 1 0 0 1 0 0 0 0 0 0
/* test_packet_append_key_cache_flush_mdns_query */
/* test_packet_append_key_cache_flush_dns */
/* test_packet_append_key_cache_flush_mdns */
/* test_packet_append_key_single_soa_any_class */
/* test_packet_append_key_single_a */
/* test_packet_new_query_checking_disabled */
/* test_packet_new_query_checking_enabled */
/* test_packet_set_flags_mdns_truncated */
/* test_packet_set_flags_mdns_not_truncated */
/* test_packet_set_flags_llmnr */
/* test_packet_set_flags_dns_checking_disabled */
/* test_packet_set_flags_dns_checking_enabled */
/* test_packet_append_name_rolls_back_on_failure */
/* test_packet_append_rr_beyond_compression_pointer_range */
```

</details>

<a id="command-109"></a>

<details>
<summary>test-dns-packet-extract — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet-extract
```

**Output:**

```text
/* test_packet_query_bad_compression_4 */
/* test_packet_query_bad_compression_3 */
/* test_packet_query_bad_compression_2 */
/* test_packet_query_bad_compression */
/* test_packet_query_extra_question */
Trailing garbage in packet, suppressing OPT.
/* test_packet_query_missing_question */
/* test_packet_query_single_domain_missing_root */
/* test_compression_pointer_chain_per_name_cap_boundary */
/* test_compression_pointer_chain_exceeds_per_name_cap */
/* test_overlong_domain */
/* test_format_dns_svc_param_key */
/* test_format_dns_ede_rcode */
/* test_format_dns_rcode */
/* test_dns_ede_rcode_is_dnssec */
/* test_packet_equal_no_match */
/* test_packet_equal_match */
/* test_packet_reply_svcb_service_mode_bad_ipv6hint */
/* test_packet_reply_svcb_service_mode_bad_ipv4hint */
/* test_packet_reply_svcb_service_mode_port_too_short */
/* test_packet_reply_svcb_service_mode_port_too_long */
/* test_packet_reply_svcb_service_mode_bad_no_default_alpn */
```

</details>

<a id="command-110"></a>

<details>
<summary>test-dns-query — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-query
```

**Output:**

```text
/* test_dns_query_go */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Looking up RR for www.example.com IN A.
Switching to fallback DNS server 127.0.0.1:53#localhost.
Regular transaction 65222 for <www.example.com IN A> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Freeing transaction 65222.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
New scope on link (null), protocol dns, family AF_INET, origin link, delegate n/a
/* test_dns_query_new_different_utf8_and_idna */
idn2_lookup_u8: www.🎼.com → www.xn--tl8h.com
Looking up RR for www.😱.com IN A.
Looking up IDNA RR for www.xn--tl8h.com IN A.
/* test_dns_query_new_same_utf8_and_idna */
idn2_lookup_u8: www.😱.com → www.xn--s38h.com
Looking up IDNA RR for www.xn--s38h.com IN A.
/* test_dns_query_new_multi_question_different_domain */
/* test_dns_query_new_multi_question_same_domain */
Looking up RR for www.example.com IN AAAA.
/* test_dns_query_new_single_question */
```

</details>

<a id="command-111"></a>

<details>
<summary>test-dns-question — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-question
```

**Output:**

```text
/* test_dns_question_merge_empty_first */
/* test_dns_question_first_name */
/* test_dns_question_dump */
/* test_dns_question_cname_redirect */
/* test_dns_question_is_equal */
/* test_dns_question_is_valid_for_query */
/* test_dns_question_matches_cname_or_dname */
/* test_dns_question_matches_rr */
/* test_dns_question_new_service */
Loaded shared library 'libidn2.so.0' via dlopen().
idn2_lookup_u8: 😱.com → xn--s38h.com
/* test_dns_question_new_reverse */
/* test_dns_question_new_address_convert_idna */
idn2_lookup_u8: www.😱.com → www.xn--s38h.com
/* test_dns_question_new_address */
/* test_dns_question_add */
```

</details>

<a id="command-112"></a>

<details>
<summary>test-dns-rr — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-rr
```

**Output:**

```text
/* test_dns_resource_record_to_json_openpgpkey */
/* test_dns_resource_record_to_json_soa */
/* test_dns_resource_record_to_string_soa */
/* test_dns_resource_record_to_string_cname */
/* test_dns_resource_record_to_string_ns */
/* test_dns_resource_record_to_string_aaaa */
/* test_dns_resource_record_to_string_a */
/* test_dns_resource_record_equal_svcb_param_different */
Trying to parse as JSON RR: {"key":{"name":"a.a","type":1},"address":[1,2,3,4]}
Trying to parse as JSON RR: {"key":{"name":"a..a","type":1},"address":[1,2,3,4]}
/* test_dns_resource_record_clamp_ttl_copy */
/* test_dns_resource_record_clamp_ttl_in_place */
/* test_dns_resource_record_is_synthetic */
/* test_dns_resource_record_source */
/* test_dns_resource_record_is_signer */
/* test_dns_resource_record_signer */
/* test_dns_resource_record_to_wire_format */
/* test_dns_resource_record_to_string_svcb */
/* test_dns_resource_record_to_string_srv */
/* test_dns_resource_record_to_string_mx */
/* test_dns_resource_record_to_string_hinfo */
/* test_dns_resource_record_to_string_ptr */
```

</details>

<a id="command-113"></a>

<details>
<summary>test-dns-scope — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-scope
```

**Output:**

```text
/* test_dns_scope_check_conflicts_mdns_own_record */
Checking for conflicts...
Verifying RR host.local IN A 192.0.2.100
Freeing transaction 1520.
/* test_dns_scope_check_conflicts_mdns_nsec_no_advisory */
Added positive unauthenticated non-confidential cache entry for host.local IN NSEC 120s on */INET/192.0.2.1
/* test_dns_scope_check_conflicts_mdns_no_advisory */
Added positive unauthenticated non-confidential cache entry for host.local IN A 120s on */INET/192.0.2.1
/* test_dns_scope_check_conflicts_llmnr_sends_advisory */
Sending query packet with id 24149 on interface 1/AF_INET of size 44.
```

</details>

<a id="command-114"></a>

<details>
<summary>test-dns-search-domain — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-search-domain
```

**Output:**

```text
/* test_dns_search_domain_find */
/* test_dns_search_domain_unlink_marked */
/* test_dns_search_domain_move_back_and_unmark */
/* test_dns_search_domain_mark_all */
/* test_dns_search_domain_unlink_link */
/* test_dns_search_domain_unlink_system */
/* test_dns_search_domain_new_link_limit */
/* test_dns_search_domain_new_link */
/* test_dns_search_domain_new_system_limit */
/* test_dns_search_domain_new_system */
```

</details>

<a id="command-115"></a>

<details>
<summary>test-dns-server — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-server
```

**Output:**

```text
/* test_dns_server_grace_period_restarts_on_rcode_downgrade */
Verified we get a response at feature level UDP+EDNS0+DO from DNS server 192.0.2.1:53.
Downgrading transaction feature level fixed an RCODE error, downgrading server 192.0.2.1:53 too.
/* test_dns_server_grace_period_counts_from_feature_level_change */
Lost too many UDP packets, downgrading feature level...
Using degraded feature set UDP+EDNS0 instead of UDP+EDNS0+DO for DNS server 192.0.2.1:53.
Verified we get a response at feature level UDP+EDNS0 from DNS server 192.0.2.1:53.
Grace period over, resuming full feature set (UDP+EDNS0+DO) for DNS server 192.0.2.1:53.
```

</details>

<a id="command-116"></a>

<details>
<summary>test-dns-stub — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-stub
```

**Output:**

```text
/* test_patch_bypass_reply_packet_trailing_garbage */
Trailing garbage in packet, suppressing OPT.
Artificially truncating stub response, as advertised size of client is smaller than upstream one.
Reading RR at offset 21 of 464
Reading RR at offset 237 of 464
Reading RR at offset 453 of 464
/* test_patch_bypass_reply_packet_truncated_sections */
Client payload size 512
/* test_patch_bypass_reply_packet_truncated_no_edns */
Reading RR at offset 21 of 453
Reading RR at offset 237 of 453
/* test_patch_bypass_reply_packet_truncated_large_opt */
/* test_patch_bypass_reply_packet_truncated */
```

</details>

<a id="command-117"></a>

<details>
<summary>test-dns-synthesize — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-synthesize
```

**Output:**

```text
/* test_dns_synthesize_answer_onion */
/* test_dns_synthesize_answer_address_local_dns_proxy */
/* test_dns_synthesize_answer_address_local_dns_stub */
/* test_dns_synthesize_answer_address_local_hostname */
/* test_dns_synthesize_answer_address */
/* test_dns_synthesize_answer_localhost_ptr */
/* test_dns_synthesize_answer_stub */
/* test_dns_synthesize_answer_own_hostname */
/* test_dns_synthesize_answer_localhost */
/* test_dns_synthesize_answer_reverse */
/* test_dns_synthesize_answer_empty */
/* test_dns_synthesize_family_and_protocol */
```

</details>

<a id="command-118"></a>

<details>
<summary>test-dns-transaction — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-transaction
```

**Output:**

```text
/* test_dns_transaction_process_reply_do_cached_auxiliary */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Announcing packet size 1472 in egress EDNS(0) packet.
Processing incoming packet of size 60 on transaction 2335 (rcode=SUCCESS).
Requesting DS to validate transaction 2335 (www.example.com, unsigned non-SOA/NS RRset <www.example.com IN A 192.0.2.2>).
Validating response from transaction 2335 (www.example.com IN A).
Looking at www.example.com IN A 192.0.2.2: no-signature
Found verdict for lookup www.example.com IN A: insecure
Regular transaction 3145 for <www.example.com IN DS> on scope dns on */INET now complete with <network-down> from none (unsigned; non-confidential).
Auxiliary DNSSEC RR query failed with network-down
DNSSEC validation failed for question www.example.com IN A: failed-auxiliary
Regular transaction 57297 for <www.example.com IN A> on scope dns on */INET now complete with <dnssec-failed> from network (unsigned; non-confidential).
Freeing transaction 57297.
Freeing transaction 3145.
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_transaction_process_reply_no_do_allow_downgrade */
Processing incoming packet of size 49 on transaction 21742 (rcode=SUCCESS).
Not validating response for 21742, the server does not support DNSSEC, or the query or an auxiliary one was sent without DO.
Regular transaction 21742 for <www.example.com IN A> on scope dns on */INET now complete with <success> from network (unsigned; non-confidential).
Freeing transaction 21742.
```

</details>

<a id="command-119"></a>

<details>
<summary>test-dns-zone — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-zone
```

**Output:**

```text
/* test_dns_zone_remove_rrs_by_key */
New scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
Removing scope on link *, protocol dns, family AF_INET, origin global, delegate n/a
/* test_dns_zone_remove_rr_different_payload */
/* test_dns_zone_remove_rr_match_one */
/* test_dns_zone_lookup_match_any_apex */
/* test_dns_zone_lookup_match_any */
/* test_dns_zone_lookup_match_cname */
/* test_dns_zone_lookup_match_a */
```

</details>

<a id="command-120"></a>

<details>
<summary>test-dnssec — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dnssec
```

**Output:**

```text
/* test_dnssec_nsec3_hash */
NSEC3: PJ8S08RR45VIQDAQGE7EN3VHKNROTBMM.eurid.eu. IN NSEC3 1 1 1 b01dface GG82CKU9V96OAR4NGBH8VNPDBQ3MJH2I (  )
/* test_dnssec_verify_rrset3 */
MX: kodapan.se IN MX 1 ASPMX.L.GOOGLE.COM
MX: kodapan.se IN MX 5 ALT2.ASPMX.L.GOOGLE.COM
MX: kodapan.se IN MX 10 ASPMX2.GOOGLEMAIL.COM
MX: kodapan.se IN MX 10 ASPMX3.GOOGLEMAIL.COM
RRSIG: kodapan.se IN RRSIG MX RSASHA256 2 900 20200305051340 20200220051340 44028 kodapan.se.
/* test_dnssec_verify_dns_key */
DS1: nasa.gov IN DS 47857 8 1 468bc8ddc7e8270340bb8a1f3b2e459d80671401
DS2: NASA.GOV IN DS 47857 8 2 8aee8047055f83d148ba8ff6dda760ce94f7c75e524cf2e950b92ecbef96b998
DNSKEY: nasa.GOV IN DNSKEY 257 3 RSASHA256 AwEAAagS2k/SfVQUDsxbXkWclpjAwIWBsUeMfeg5UMzF0
                                   PIAgWd59sydrWy7e29IlxUc/Qv+09d9n4Em08VlSc9GYr
                                   BVbkfHMO9R+z7G794nP/pXLacdgEaaXxSzsCy+csrfsv8
                                   2W0/sWI6NAemp37VgrVJN/Kk+jTWVs04PykUb9+86iCUI
                                   x04GwWIazth3vQJl+En7zvaoCfzesgmdOfhjnDJCfKAwh
                                   nJ6SsbUsy0k75Y/wtrT8hVv2mVLgSho9P4+cU9QlnJYoY
                                   ndAWE5OcZ2pNoCcD3A3I1wcgSQedTsZc9JNSU6FBpFIOs
                                   xr5K6INPNpxNE3M/wJzS55yRvc+fqdwM=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 47857
DNSKEY keytag: 47857
```

</details>

<a id="command-121"></a>

<details>
<summary>test-dnssec-crypto — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-dnssec-crypto
```

**Output:**

```text
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_dnssec_ecdsa_verify_raw */
Failed to load EC public key from raw data: error:030000EA:digital envelope routines::provider signature failure
        0xb8, 0xa1, 0xf6, 0xc9, 0x0d, 0x6d, 0x22, 0xa4,
        0x01, 0xa2, 0x9d, 0xdf, 0x68, 0x67, 0x25, 0xfa,
        0x60, 0x0e, 0xad, 0xb5, 0xe1, 0xf5, 0x0e, 0xa4,
        0xb1, 0x94, 0xb8, 0x9e, 0x90, 0x51, 0x9a, 0xaa,
        0x46, 0x1e, 0x4c, 0x8a, 0x1b, 0xc7, 0x6c, 0x5f,
        0xf3, 0xed, 0x87, 0x85, 0x5d, 0xc4, 0x93, 0xb7,
        0xa6, 0x2a, 0x8a, 0x42, 0xa8, 0x2a, 0xca, 0x17,
        0x26, 0x58, 0xad, 0x3d, 0xa3, 0x1a, 0x6f, 0xb9,
        0xdc, 0x53, 0x92, 0xf0, 0x13, 0x55, 0x04, 0x4f,
        0xc5, 0xb6, 0x29, 0x25, 0x12, 0xb1, 0xd0, 0x31,
        0x37, 0xa6, 0x8a, 0xdb, 0xa2, 0xd3, 0x1e, 0x68,
        0xc6, 0xaa, 0x96, 0xe6, 0xff, 0x04, 0xf5, 0x7b,
};
```

</details>

<a id="command-122"></a>

<details>
<summary>test-efi-string — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-efi-string
```

**Output:**

```text
/* test_efi_fnmatch */
/* test_startswith8 */
/* test_xstrn16_to_ascii */
/* test_xstrn8_to_16 */
/* test_xstrdup16 */
/* test_xstrndup16 */
/* test_xstrdup8 */
/* test_xstrndup8 */
0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
/* test_printf_one(%0*i) -> "0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000" */
/* test_hexdump */
/* test_line_get_key_value */
/* test_parse_boolean */
/* test_parse_number16 */
/* test_parse_number8 */
NAME = openRuyi
PRETTY_NAME = openRuyi Creek
ID = openruyi
ID_LIKE = openruyi
LOGO = openRuyi
VERSION_ID = Creek
```

</details>

<a id="command-123"></a>

<details>
<summary>test-ellipsize — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ellipsize
```

**Output:**

```text
/* test_ellipsize_esc_infinite_loop */
/* test_ellipsize_ansi_two_byte */
/* test_ellipsize_ansi_cats */
/* test_ellipsize_ansi */
…M🐱🐱M
abMcdM
01[0m23
ab[0mcd
…
L…
L….
Lo….
Lo…m.
shórt

…t
s…t
s…rt
```

</details>

<a id="command-124"></a>

<details>
<summary>test-emergency-action — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-emergency-action
```

**Output:**

```text
/* test_parse_emergency_action */
```

</details>

<a id="command-125"></a>

<details>
<summary>test-engine — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-engine
```

**Output:**

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.4 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
		Active Enter Timestamp: n/a
		Active Exit Timestamp: n/a
		Inactive Enter Timestamp: n/a
		May GC: yes
		Need Daemon Reload: no
		Transient: no
		Perpetual: no
		Garbage Collection Mode: inactive
		Slice: n/a
		CGroup: n/a
		ConflictedBy: sysinit.target (destination-file)
		After: sysinit.target (destination-file)
		ReferencedBy: sysinit.target (destination-file)
Test12: (Trivial cycle, Unfixable)
```

</details>

<a id="command-126"></a>

<details>
<summary>test-env-file — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-env-file
```

**Output:**

```text
/* test_load_env_file_pairs */
/* test_merge_env_file_invalid */
/tmp/test-fileio-cPwMXu:3: invalid syntax (around "unset one"), ignoring.
/tmp/test-fileio-cPwMXu:4: invalid variable name "unset one", ignoring.
/tmp/test-fileio-cPwMXu:6: invalid syntax (around "one"), ignoring.
/tmp/test-fileio-cPwMXu:7: invalid syntax (around "one two"), ignoring.
/tmp/test-fileio-cPwMXu:8: invalid syntax (around "two"), ignoring.
/* test_merge_env_file */
/* test_parse_multiline_env_file */
/* test_parse_env_file */
/* test_write_and_load_env_file */
/* test_load_env_file_invalid_utf8 */
/tmp/test-load-env-file.SZJIfc:1: invalid UTF-8 in key 'fo���o', ignoring.
/tmp/test-load-env-file.yEDxZ9:1: invalid UTF-8 value for key foo: 'b���ar', ignoring.
/tmp/test-load-env-file.AKAgW9:1: invalid UTF-8 value for key baz: 'hello world���', ignoring.
/* test_load_env_file_6 */
/* test_load_env_file_5 */
/* test_load_env_file_4 */
/* test_load_env_file_3 */
/* test_load_env_file_2 */
/* test_load_env_file_1 */
```

</details>

<a id="command-127"></a>

<details>
<summary>test-env-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-env-util
```

**Output:**

```text
/* test_replace_env_argv_unterminated */
/* test_strv_env_get_merged */
/* test_getenv_path_list */
Path '' is not absolute, refusing.
Path ' ' is not absolute, refusing.
Path '.' is not absolute, refusing.
/* test_replace_env1(braceless=yes) */
/* test_replace_env2(extended=no) */
/* test_replace_env2(extended=yes) */
/* test_env_strv_get_n */
/* test_strv_env_assign_many */
/* test_strv_env_assignf */
/* test_strv_env_assign */
/* test_strv_env_replace_strdup_passthrough */
/* test_strv_env_replace_strdup */
/* test_strv_env_merge */
/* test_strv_env_unset */
/* test_strv_env_pairs_get */
/* test_strv_env_get */
/* test_strv_env_delete */
```

</details>

<a id="command-128"></a>

<details>
<summary>test-errno-list — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-errno-list
```

**Output:**

```text
/* test_ERRNO_NAME_FULL */
/* test_errno_name_full */
/* test_errno_name_no_fallback */
```

</details>

<a id="command-129"></a>

<details>
<summary>test-errno-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-errno-util
```

**Output:**

```text
/* test_ERRNO_IS_TRANSIENT */
/* test_RET_GATHER */
/* test_UNPROTECT_ERRNO */
/* test_PROTECT_ERRNO */
/* test_STRERROR_OR_EOF */
STRERROR_OR_EOF(0, "EOF") → Unexpected EOF
STRERROR_OR_EOF(EPERM, "EOF") → Operation not permitted
STRERROR_OR_EOF(-EPERM, "EOF") → Operation not permitted
/* test_STRERROR */
STRERROR(200) → Unknown error 200
STRERROR(201) → Unknown error 201
STRERROR(200), STRERROR(201) → Unknown error 200, Unknown error 201
STRERROR(2147483647) → Unknown error 2147483647
/* test_strerror_not_threadsafe */
strerror(200) → Unknown error 200
strerror(201) → Unknown error 201
strerror(2147483647) → Unknown error 2147483647
strerror(200), strerror(201) → 0x2b0b862400, 0x2b0b8623e0
```

</details>

<a id="command-130"></a>

<details>
<summary>test-escape — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-escape
```

**Output:**

```text
/* test_decescape */
decescape("(null)") → "" (expected: "")
decescape("foo") → "foo" (expected: "foo")
decescape("foo") → "\102oo" (expected: "\102oo")
decescape("foo") → "f\111\111" (expected: "f\111\111")
decescape("go"bb\ledygook
") → "go\034bb\092ledyg\003ook\013\010" (expected: "go\034bb\092ledyg\003ook\013\010")
decescape("\xff�f") → "\092x\102\102\255\102" (expected: "\092x\102\102\255\102")
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
54: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
55: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
56: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
57: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
58: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��>
59: <a\x62c\x5c"\x08\x0c\x0a\x0d\x09\x0b\x07\x03��...>
/* test_xescape */
/* test_cescape */
```

</details>

<a id="command-131"></a>

<details>
<summary>test-ether-addr-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ether-addr-util
```

**Output:**

```text
/* test_parse_hw_addr */
/* test_HW_ADDR_TO_STRING */
null: 00:00:00:00:00:00
null×2: 00:00:00:00:00:00, 00:00:00:00:00:00
null×3: 00:00:00:00:00:00, 00:00:00:00:00:00, 00:00:00:00:00:00
infiniband: 01:02:03:04:05:06:07:08:09:0a:0b:0c:0d:0e:0f:10:11:12:13:14
infiniband×3: 00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00
              01:02:03:04:05:06:07:08:09:0a:0b:0c:0d:0e:0f:10:11:12:13:14
              00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00:00
joint: 00:00:00:00:00:00, 00:00:00:00:00:00
/* test_ether_addr_helpers */
```

</details>

<a id="command-132"></a>

<details>
<summary>test-event — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-event
```

**Output:**

```text
/* test_child_autoreap_ebusy */
Successfully forked off '(child-autoreaping-ebusy)' as PID 376.
/* test_defer_fair_scheduling */
/* test_exit_on_idle_no_sources */
/* test_exit_on_idle */
/* test_child_pidfd_wnowait */
/* test_child_wnowait */
/* test_ratelimit_expire_with_pending */
preparing c
preparing a
got timer on c
got IO on a
got post handler
got defer on d
got signal on e
got child on f
got quit handler on g
```

</details>

<a id="command-133"></a>

<details>
<summary>test-event-future — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-event-future
```

**Output:**

```text
/* test_sd_event_run_timer */
run-suspend-timer: Scheduling fiber
run-suspend-timer: Fiber suspended execution
run-suspend-timer: Fiber finished executing
/* test_sd_event_run_loop */
run-suspend-loop: Scheduling fiber
run-suspend-loop: Fiber suspended execution
/* test_sd_event_run_fiber_timeout */
event-timeout: Scheduling fiber
event-timeout: Fiber suspended execution
event-timeout: Fiber finished executing
/* test_sd_event_loop_fiber */
event-runner: Scheduling fiber
event-runner: Fiber suspended execution
event-runner: Fiber finished executing
```

</details>

<a id="command-134"></a>

<details>
<summary>test-exec-directory — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-exec-directory
```

**Output:**

```text
/* test_executor_directory_roundtrip */
```

</details>

<a id="command-135"></a>

<details>
<summary>test-exec-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-exec-util
```

**Output:**

```text
/* test_exec_command_flags_to_strv */
/* test_exec_command_flags_from_strv */
/* test_error_catching */
Successfully forked off '(test_error_catching)' as PID 386.
Skipping PR_SET_MM, as we don't have privileges.
About to execute /tmp/test-exec-util.XGcNJZH/10-foo
Successfully forked off '(exec-inner)' as PID 387.
a
About to execute /tmp/test-exec-util.hi.XeoOj0a/script2
Successfully forked off '(exec-inner)' as PID 422.
shell-init: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
Executing /tmp/test-exec-util.hi.XeoOj0a/overridden
Executing /tmp/test-exec-util.lo.XJ1YtYu/script
'/tmp/test-exec-util.hi.XeoOj0a/overridden' succeeded.
Executing /tmp/test-exec-util.hi.XeoOj0a/script2
job-working-directory: error retrieving current directory: getcwd: cannot access parent directories: No such file or directory
'/tmp/test-exec-util.hi.XeoOj0a/script2' succeeded.
'/tmp/test-exec-util.lo.XJ1YtYu/script' succeeded.
'(test)' succeeded.
```

</details>

<a id="command-137"></a>

<details>
<summary>test-execve — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-execve
```

**Output:**

```text

```

</details>

<a id="command-138"></a>

<details>
<summary>test-exit-status — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-exit-status
```

**Output:**

```text
/* test_exit_status_NUMA_POLICY */
/* test_exit_status_from_string */
/* test_exit_status_to_string */
-1: -
0: SUCCESS (libc)
1: FAILURE (libc)
2: INVALIDARGUMENT (LSB)
3: NOTIMPLEMENTED (LSB)
243: CREDENTIALS (systemd)
244: BPF (systemd)
245: KSM (systemd)
246: MEMORY_THP (systemd)
247: -
248: -
249: -
250: -
251: -
252: -
253: -
254: -
255: EXCEPTION (systemd)
256: -
```

</details>

<a id="command-139"></a>

<details>
<summary>test-extract-word — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-extract-word
```

**Output:**

```text
/* test_extract_many_words */
/* test_extract_first_word_and_warn */
fake:1: Unbalanced quoting, ignoring: """
fake:1: Unbalanced quoting, ignoring: "'"
fake:1: Unbalanced quoting, ignoring: "'fooo"
fake:1: Ignoring unknown escape sequences: "fooo\"
fake:1: Unbalanced quoting, ignoring: ""foo\"
fake:1: Ignoring unknown escape sequences: "fooo\ bar"
fake:1: Ignoring unknown escape sequences: "\w+@\K[\d.]+"
fake:1: Ignoring unknown escape sequences: "\w+"
/* test_extract_first_word */
```

</details>

<a id="command-140"></a>

<details>
<summary>test-fd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fd-util
```

**Output:**

```text
/* test_fd_is_writable */
Assertion 'fd >= 0' failed at src/basic/fd-util.c:988, function fd_is_writable(). Aborting.
/* test_fd_vet_accmode */
/* test_fd_get_path */
/* test_fds_inode_and_mount_same */
/* test_path_is_root_at */
Bind-mounting / on / (MS_BIND|MS_REC "")...
/* test_path_is_root_at: bind mount("/", "/") */
nr-open: 2147483584
/* test_rearrange_stdio */
Successfully forked off 'rearrange' as PID 438.
Skipping PR_SET_MM, as we don't have privileges.
'rearrange' succeeded.
/* test_fd_move_above_stdio */
/* test_open_serialization_file */
Serializing test to memfd.
/* test_open_serialization_fd */
/* test_same_fd */
/* test_fd_validate */
/* test_close_nointr */
/* test_close_many */
```

</details>

<a id="command-141"></a>

<details>
<summary>test-fdset — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fdset
```

**Output:**

```text
/* test_fdset_new_array */
/* test_fdset_steal_first */
/* test_fdset_isempty */
/* test_fdset_iterate */
/* test_fdset_remove */
/* test_fdset_close_others */
/* test_fdset_cloexec */
/* test_fdset_put_dup */
/* test_fdset_new_fill */
```

</details>

<a id="command-142"></a>

<details>
<summary>test-fiber — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber
```

**Output:**

```text
/* test_fiber_stack_guard */
Successfully forked off '(stack-overflow)' as PID 441.
Skipping PR_SET_MM, as we don't have privileges.
overflow: Scheduling fiber
/* test_fiber_log_context_per_fiber */
log-waiter: Scheduling fiber
log-waiter: Fiber suspended execution
log-peer: Scheduling fiber
counting-3: Scheduling fiber
counting-3: Fiber finished executing
counting-4: Scheduling fiber
counting-4: Fiber finished executing
counting-2: Scheduling fiber
counting-2: Fiber finished executing
/* test_fiber_single_yield */
yielding: Scheduling fiber
yielding: Fiber yielded execution
yielding: Fiber finished executing
/* test_fiber_simple */
simple: Scheduling fiber
simple: Fiber finished executing
```

</details>

<a id="command-143"></a>

<details>
<summary>test-fiber-io — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber-io
```

**Output:**

```text
/* test_fiber_io_connect_blocking */
connect-blocking: Scheduling fiber
connect-blocking: Fiber finished executing
/* test_fiber_io_blocking_fd_preserved */
blocking-fd-preserve: Scheduling fiber
blocking-fd-preserve: Fiber finished executing
/* test_fiber_io_same_fd_multiple_fibers */
shared-fd-read: Scheduling fiber
concurrent-read: Scheduling fiber
concurrent-read: Fiber finished executing
/* test_fiber_io_read_write */
pipe-read: Scheduling fiber
pipe-read: Fiber suspended execution
pipe-write: Scheduling fiber
pipe-write: Fiber finished executing
pipe-read: Fiber finished executing
/* test_fiber_io_basic */
```

</details>

<a id="command-144"></a>

<details>
<summary>test-fiber-ops — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fiber-ops
```

**Output:**

```text
/* test_loop_read_write_fallback */
/* test_loop_read_no_poll_blocking */
loop-read-np-blk: Scheduling fiber
loop-read-np-blk: Fiber suspended execution
loop-write-np-blk: Scheduling fiber
loop-write-np-blk: Fiber finished executing
loop-read-np-blk: Fiber finished executing
wait-multiple: Successfully forked off '(test-child)' as PID 449.
wait-multiple: Fiber suspended execution
wait-multiple: Skipping PR_SET_MM, as we don't have privileges.
wait-multiple: Scheduling fiber
wait-multiple: Fiber finished executing
/* test_wait_for_terminate_fiber_basic */
wait-simple: Scheduling fiber
wait-simple: Successfully forked off '(test-child)' as PID 450.
wait-simple: Fiber suspended execution
wait-simple: Skipping PR_SET_MM, as we don't have privileges.
wait-simple: Fiber finished executing
```

</details>

<a id="command-145"></a>

<details>
<summary>test-fido-id-desc — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fido-id-desc
```

**Output:**

```text
/* test_is_fido_security_token_desc__invalid */
/* test_is_fido_security_token_desc__non_fido */
/* test_is_fido_security_token_desc__fido */
```

</details>

<a id="command-146"></a>

<details>
<summary>test-fiemap — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fiemap
```

**Output:**

```text
/* test_fiemap */
/* test_fiemap_one */
extent map information for /usr/lib/systemd/tests/unit-tests/test-fiemap:
	 start: 0
	 length: 14624
	 flags: 1
	 number of mapped extents: 1
	 extent count: 1
	 first extent location: 14599147
```

</details>

<a id="command-147"></a>

<details>
<summary>test-fileio — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fileio
```

**Output:**

```text
/* test_read_boolean_file */
/* test_read_one_line_file_at_xat_fdroot */
Successfully forked off '(server)' as PID 454.
Skipping PR_SET_MM, as we don't have privileges.
'(server)' succeeded.
/* test_write_data_file_atomic_at */
/* test_fdopen_independent */
/* test_read_virtual_file */
/* test_reaad_line_one_file_2 */
/* test_read_line_one_file_1 */
/* test_safe_fgetc */
/* test_search_and_fopen_nulstr */
/* test_search_and_fopen */
/* test_write_string_file_verify */
/* test_write_string_file_no_create */
/* test_write_string_file */
/* test_write_string_stream */
/* test_read_one_line_file */
/* test_get_proc_field */
/* test_script_get_shebang_interpreter */
32810616
990540
```

</details>

<a id="command-148"></a>

<details>
<summary>test-firewall-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-firewall-util
```

**Output:**

```text
/* test_v4 */
/* test_v6 */
```

</details>

<a id="command-149"></a>

<details>
<summary>test-firstboot-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-firstboot-util
```

**Output:**

```text
/* test_firstboot_mode_from_string */
```

</details>

<a id="command-150"></a>

<details>
<summary>test-format-table — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-format-table
```

**Output:**

```text
/* test_table_ansi */
/* test_table_bps */
/* test_dup_cell */
/* test_path_basename */
/* test_vertical */
/* test_unsigned_integers */
FOO   BAR            BAZ    KKK
hallo knuerzredgreen noansi thisisgrey
           cell
NAME                             VALUE
aaaaaa/* test_invalid_utf8_cell */
/* test_issue_9549 */
aa	b                1
wide enough to pad the tab cell  2

NAME           VALUE
aaaaaaaa…bbbbb 1
short          2
NAME  TYPE RO  USAGE CREATED                    MODIFIED
foooo raw  no 673.6M Wed 2018-07-11 00:10:33 J… Wed 2018-07-11 00:16:00 JST
```

</details>

<a id="command-151"></a>

<details>
<summary>test-format-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-format-util
```

**Output:**

```text
/* test_format_bytes */
```

</details>

<a id="command-152"></a>

<details>
<summary>test-fs-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fs-util
```

**Output:**

```text
/* test_xat_fdroot */
/* test_readlinkat_malloc */
/* test_linkat_replace */
/* test_xopenat_lock_full */
/* test_xopenat_auto_rw_ro */
/* test_xopenat_trigger_automount */
/* test_xopenat_socket */
/* test_xopenat_regular */
/* test_open_mkdir_at */
/* test_parse_cifs_service */
/* test_rmdir_parents */
/* test_conservative_rename */
/* test_chmod_and_chown */
/* test_rename_noreplace */
/* test_fsync_directory_of_file */
/* test_unlinkat_deallocate */
/* test_touch_file */
/* test_access_fd */
/* test_dot_or_dot_dot */
/* test_var_tmp */
/* test_get_files_in_directory */
/* test_readlink_and_make_absolute */
```

</details>

<a id="command-153"></a>

<details>
<summary>test-fsprg — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fsprg
```

**Output:**

```text
gcrypt support is not compiled in.
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_hmac */
/* test_fsprg */
```

</details>

<a id="command-154"></a>

<details>
<summary>test-fstab-generator.sh — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-fstab-generator.sh</code>
- Environment: **E1**
- Prerequisites: The immutable installed shell entry is invoked via a temporary symlink beside its RPM-owned testdata, as required by dirname($0) lookup.
**Command and arguments:**

```sh
bash /tmp/tester/test-fstab-generator.sh
```

**Output:**

```text
+ shopt -s nullglob
+ shopt -s globstar
+ [[ -n '' ]]
+ [[ -x /usr/lib/systemd/system-generators/systemd-fstab-generator ]]
+ generator=/usr/lib/systemd/system-generators/systemd-fstab-generator
++ dirname /tmp/tester/test-fstab-generator.sh
+ src=/tmp/tester/testdata/test-fstab-generator
+ PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/sbin
+ SYSTEMD_IN_INITRD=no
+ SYSTEMD_SYSFS_CHECK=no
++ cat /tmp/tester/testdata/test-fstab-generator/test-22-bind.input
+ SYSTEMD_PROC_CMDLINE='fstab=no root=bind:/run/machines/root'
+ /usr/lib/systemd/system-generators/systemd-fstab-generator /tmp/test-fstab-generator.hImx9lhToa /tmp/test-fstab-generator.hImx9lhToa /tmp/test-fstab-generator.hImx9lhToa
+ for i in "$out"/*/systemd-growfs@*.service "$out"/local-fs.target.wants/systemd-remount-fs.service
+ [[ -L /tmp/test-fstab-generator.hImx9lhToa/local-fs.target.wants/systemd-remount-fs.service ]]
+ continue
+ [[ test-22-bind.input =~ \.fstab\.input ]]
++ ls -A /tmp/test-fstab-generator.hImx9lhToa
+ [[ -z '' ]]
+ [[ ! -d /tmp/tester/testdata/test-fstab-generator/test-22-bind.expected.sysroot ]]
+ return 0
++ rm -rf /tmp/test-fstab-generator.hImx9lhToa
```

</details>

<a id="command-155"></a>

<details>
<summary>test-fstab-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-fstab-util
```

**Output:**

```text
/* test_fstab_node_to_udev_node */
/* test_fstab_yes_no_option */
/* test_fstab_find_pri */
/* test_fstab_filter_options */
1: "opt=0" → 1, "opt", "0", "", expected 1, "opt", "0", ""
2: "opt=0" → 1, "opt", "0", expected 1, "opt", "0"
3: "opt=0" → 1, "opt", expected 1, "opt"
-
1: "opt1=\\,opt2=\xff" → 1, "opt1", "\", "opt2=\xff", expected 1, "opt1", "\", "opt2=\xff"
2: "opt1=\\,opt2=\xff" → 1, "opt1", "\", expected 1, "opt1", "\"
3: "opt1=\\,opt2=\xff" → 1, "opt1", expected 1, "opt1"
1: "opt1=\\,opt2=\xff" → 1, "opt2", "\xff", "opt1=\\", expected 1, "opt2", "\xff", "opt1=\\"
2: "opt1=\\,opt2=\xff" → 1, "opt2", "\xff", expected 1, "opt2", "\xff"
3: "opt1=\\,opt2=\xff" → 1, "opt2", expected 1, "opt2"
/dev/disk/by-label/applé\x2fjack
/dev/disk/by-partlabel/pinkié\x20pie
/dev/disk/by-uuid/037b9d94-148e-4ee4-8d38-67bfe15bb535
/dev/disk/by-partuuid/037b9d94-148e-4ee4-8d38-67bfe15bb535
PONIES=awesome
/dev/xda1
```

</details>

<a id="command-156"></a>

<details>
<summary>test-glob-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-glob-util
```

**Output:**

```text
/* test_glob_non_glob */
/* test_safe_glob */
/* test_glob_exists */
/* test_glob_first */
```

</details>

<a id="command-157"></a>

<details>
<summary>test-gpt — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-gpt
```

**Output:**

```text
/* test_gpt_probe_ambiguous */
/* test_gpt_probe_sector_4096 */
/* test_gpt_probe_sector_512 */
/* test_gpt_probe_no_signature */
/* test_gpt_probe_too_short */
/* test_gpt_probe_empty */
/* test_override_architecture */
/* test_type_alias_same */
✗ usr-sparc-verity
✗ usr-sparc-verity-sig
✗ usr-sparc64
✗ usr-sparc64-verity
✗ usr-sparc64-verity-sig
✓ usr-tilegx
✓ usr-tilegx-verity
✓ usr-tilegx-verity-sig
✓ usr-x86
✓ usr-x86-verity
✓ usr-x86-verity-sig
✓ usr-x86-64
✓ usr-x86-64-verity
✓ usr-x86-64-verity-sig
```

</details>

<a id="command-158"></a>

<details>
<summary>test-group-record-nss — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-group-record-nss
```

**Output:**

```text
/* test_nss_group_alias_fuzzy_match */
/* test_nss_group_null_alias_noop */
/* test_nss_group_alias_same_as_canonical_noop */
/* test_nss_group_alias_realm */
/* test_nss_group_invalid_alias */
/* test_nss_group_alias */
```

</details>

<a id="command-159"></a>

<details>
<summary>test-gunicode — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-gunicode
```

**Output:**

```text
/* test_unichar_iswide */
```

</details>

<a id="command-160"></a>

<details>
<summary>test-hash-funcs — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hash-funcs
```

**Output:**

```text
/* test_path_hash_set */
```

</details>

<a id="command-161"></a>

<details>
<summary>test-hashmap — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hashmap
```

**Output:**

```text
/* test_path_hashmap */
/* test_hashmap_reserve */
/* test_hashmap_clear */
/* test_hashmap_steal_first */
/* test_hashmap_steal_first_key */
/* test_hashmap_first_key */
/* test_hashmap_first */
/* test_hashmap_free */
/* test_ordered_hashmap_remove_value */
/* test_ordered_hashmap_remove2 */
/* test_ordered_hashmap_remove1 */
/* test_ordered_hashmap_put */
/* test_ordered_hashmap_update */
/* test_ordered_hashmap_move */
/* test_ordered_hashmap_move_one */
/* test_ordered_hashmap_get_strv */
/* test_ordered_hashmap_copy */
/* test_ordered_hashmap_ensure_replace */
/* test_ordered_hashmap_replace */
/* test_ensure_extern_hashmap_tests */
/* test_hashmap_dump_sorted */
/* test_string_strv_hashmap */
```

</details>

<a id="command-162"></a>

<details>
<summary>test-hexdecoct — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hexdecoct
```

**Output:**

```text
/* test_base64withwithouturl */
/* test_hexdump */
/* test_unbase64mem */
/* test_base64_append */
/* test_base64mem_linebreak */
/* test_base64mem */
/* test_unbase32hexmem */
/* test_base32hexmem */
0000  66 0a 6f 62 61 72 00                              f.obar.         
0000  66 0a 6f 62 61 72                                 f.obar          
0000  78 78 78 78 78 78 78 78  78 78 78 78 78 78 78 78  xxxxxxxxxxxxxxxx
0010  78 78 78 78 79 7a 00                              xxxxyz.         
0000  00 02 04 06 08 0a 0c 0e  10 12 14 16 18 1a 1c 1e  ................
0010  20 22 24 26 28 2a 2c 2e  30 32 34 36 38 3a 3c 3e   "$&(*,.02468:<>
0020  40 42 44 46 48 4a 4c 4e  50 52 54 56 58 5a 5c 5e  @BDFHJLNPRTVXZ\^
0030  60 62 64 66 68 6a 6c 6e  70 72 74 76 78 7a 7c 7e  `bdfhjlnprtvxz|~
0040  80 82 84 86 88 8a 8c 8e  90 92 94 96 98 9a 9c 9e  ................
0050  a0 a2 a4 a6 a8 aa ac ae  b0 b2 b4 b6 b8 ba bc be  ................
0060  c0 c2 c4 c6 c8 ca cc ce  d0 d2 d4 d6 d8 da dc de  ................
0070  e0 e2 e4 e6 e8 ea ec ee  f0 f2 f4 f6 f8 fa fc fe  ................
0080  00 02 04 06 08 0a 0c 0e  10 12 14 16 18 1a 1c 1e  ................
0090  20 22                                              "
```

</details>

<a id="command-163"></a>

<details>
<summary>test-hmac — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hmac
```

**Output:**

```text
/* test_hmac */
```

</details>

<a id="command-164"></a>

<details>
<summary>test-hostname-setup — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hostname-setup
```

**Output:**

```text
/* test_pidref_gethostname_full */
Successfully forked off '(test-pidref-gethostname)' as PID 1107.
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(sd-gethostname)' as PID 1108.
Successfully forked off '(sd-gethostname)' as PID 1109.
/* test_default_hostname */
Successfully forked off '(test-rederive)' as PID 1110.
No hostname configured, leaving existing hostname <no-hint> in place.
No hostname configured, leaving existing hostname <stale-hint> in place.
Existing hostname <ours-dead> is the default we recorded earlier, re-derived it as <test-f587>.
Hostname set to <test-f587>.
Failed to substitute wildcards in hostname 'test-$': No such file or directory
Failed to re-derive default hostname, leaving existing hostname <ours-nolist> in place: No such file or directory
'(test-rederive)' succeeded.
/* test_hostname_substitute_wildcards_words */
hostname_substitute_wildcards("$-$"): → "jolly-octopus"
/* test_hostname_substitute_wildcards */
hostname_substitute_wildcards("hoge??hoge??foo?"): → "hogef5hoge87food"
/* test_read_etc_hostname */
```

</details>

<a id="command-165"></a>

<details>
<summary>test-hostname-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-hostname-util
```

**Output:**

```text
/* test_machine_tags_from_string */
/* test_machine_tag_list_is_valid */
/* test_machine_tag_is_valid */
/* test_split_user_at_host */
/* test_hostname_cleanup */
/* test_hostname_is_valid */
```

</details>

<a id="command-166"></a>

<details>
<summary>test-id128 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-id128
```

**Output:**

```text
/* test_ID128_REFUSE_NULL */
/* test_id128_at */
/* test_benchmark_sd_id128_get_machine_app_specific */
/* test_benchmark_sd_id128_get_machine_app_specific (1000 iterations) */
3.320000 μs each
/* test_sd_id128_get_invocation */
Failed to get invocation ID, ignoring: No such device or address
/* test_id128 */
random: 8fd146be8e7043e8a3f6369282004a0e
waldi: 0102030405060708090a0b0c0d0e0f10
waldi2: 0102030405060708090a0b0c0d0e0f10
waldi3: 01020304-0506-0708-090a-0b0c0d0e0f10
waldi4: 01020304-0506-0708-090a-0b0c0d0e0f10
```

</details>

<a id="command-167"></a>

<details>
<summary>test-image-filter — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-image-filter
```

**Output:**

```text
/* test_image_filter_test_verity_explicit */
/* test_image_filter_test_verity_fallback */
/* test_image_filter_test_basic */
/* test_image_filter */
```

</details>

<a id="command-168"></a>

<details>
<summary>test-image-policy — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-image-policy
```

**Output:**

```text
/* test_image_policy_new_from_dissected */
/* test_partition_policy_determine_fstype */
/* test_image_policy_ignore_designators */
- → - vs. -
* → root=ignore:=open vs. root=ignore:=open
* → root=ignore:usr=ignore:=open vs. root=ignore:usr=ignore:=open
~ → esp=ignore:var=ignore:=absent vs. esp=ignore:var=ignore:=absent
	root → n/a (exhaustively: open+erofs+vfat)
	usr → n/a (exhaustively: open+erofs+vfat)
	home → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	srv → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	esp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	xbootldr → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	swap → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	root-verity → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	usr-verity → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	root-verity-sig → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	usr-verity-sig → n/a (exhaustively: unprotected+unused+absent+erofs+vfat)
	tmp → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	var → n/a (exhaustively: encrypted+encryptedwithintegrity+unprotected+unused+absent+erofs+vfat)
	default → erofs+vfat
```

</details>

<a id="command-169"></a>

<details>
<summary>test-import-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-import-util
```

**Output:**

```text
/* test_import_url_change_suffix */
/* test_import_url_last_component */
```

</details>

<a id="command-170"></a>

<details>
<summary>test-in-addr-prefix-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-in-addr-prefix-util
```

**Output:**

```text
/* test_in_addr_prefixes */
/* test_config_parse_in_addr_prefixes() */
/* test_in_addr_prefixes_reduce() */
/* test_in_addr_to_string_prefix */
test_in_addr_prefix_to_string_one: 192.168.0.1/0 == 192.168.0.1/0
test_in_addr_prefix_to_string_one: 192.168.0.1/1 == 192.168.0.1/1
test_in_addr_prefix_to_string_one: 192.168.0.1/31 == 192.168.0.1/31
test_in_addr_prefix_to_string_one: 192.168.0.1/32 == 192.168.0.1/32
test_in_addr_prefix_to_string_one: 192.168.0.1/256 == 192.168.0.1/256
test_in_addr_prefix_to_string_one: 10.11.12.13/4294967295 == 10.11.12.13/4294967295
test_in_addr_prefix_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/0 == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/0
test_in_addr_prefix_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/4294967295 == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff/4294967295
test_in_addr_prefix_to_string_one: ::1/11 == ::1/11
test_in_addr_prefix_to_string_one: fe80::/33 == fe80::/33
```

</details>

<a id="command-171"></a>

<details>
<summary>test-in-addr-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-in-addr-util
```

**Output:**

```text
/* test_in_addr_prefix_covers_full */
/* test_in_addr_prefixlen_to_netmask */
test_in_addr_prefixlen_to_netmask: 0.0.0.0 == 0.0.0.0
test_in_addr_prefixlen_to_netmask: 128.0.0.0 == 128.0.0.0
test_in_addr_prefixlen_to_netmask: 192.0.0.0 == 192.0.0.0
test_in_addr_prefixlen_to_netmask: 224.0.0.0 == 224.0.0.0
test_in_addr_prefixlen_to_netmask: 240.0.0.0 == 240.0.0.0
test_in_addr_prefixlen_to_netmask: 248.0.0.0 == 248.0.0.0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ff00
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ff80
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffc0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffe0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fff0
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fff8
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fffc
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:fffe
test_in_addr_prefixlen_to_netmask: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff
test_in_addr_to_string_one: 192.168.0.1 == 192.168.0.1
test_in_addr_to_string_one: 10.11.12.13 == 10.11.12.13
test_in_addr_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff
test_in_addr_to_string_one: ::1 == ::1
test_in_addr_to_string_one: fe80:: == fe80::
```

</details>

<a id="command-172"></a>

<details>
<summary>test-initrd-cpio — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-initrd-cpio
```

**Output:**

```text
/* test_initrd_cpio_credentials_rejects_invalid_name */
Invalid credential name '../../etc/evil'.
/* test_initrd_cpio_credentials_basic */
2 blocks
```

</details>

<a id="command-173"></a>

<details>
<summary>test-install-file — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-install-file
```

**Output:**

```text
/* test_install_file */
```

</details>

<a id="command-174"></a>

<details>
<summary>test-install-root — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-install-root
```

**Output:**

```text
/* test_with_dropin */
/* test_static_instance */
/* test_preset_order */
/* test_revert */
/* test_preset_and_list */
/tmp/rootuYc5Ft/usr/lib/systemd/system-preset/test.preset:4: Couldn't parse line 'rvice'. Ignoring.
alias template4@inst.service ← goo.target.wants/template4@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.wants/service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain.socket: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@di.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/plain@inst.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/template4@foo.service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.requires/template4@inst.service: 0/Success (expected 0)
alias template4@inst.service ← goo.target.requires/service: -18/Invalid cross-device link (expected -18)
alias template4@inst.service ← goo.target.conf/plain.service: -18/Invalid cross-device link (expected -18)
/* test_preset_scope */
/* test_preset_multiple_instances */
/* test_with_dropin_template */
```

</details>

<a id="command-175"></a>

<details>
<summary>test-io-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-io-util
```

**Output:**

```text
/* test_pwrite_full */
/* test_pwritev_full */
/* test_sparse_write */
```

</details>

<a id="command-176"></a>

<details>
<summary>test-iovec-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-iovec-util
```

**Output:**

```text
/* test_iovec_done_and_memdup */
/* test_iovec_make_byte */
/* test_iovec_append */
/* test_iovec_set_and_valid */
/* test_iovec_memcmp */
/* test_iovec_inc_many */
Assertion 'k == 0' failed at src/basic/iovec-util.c:64, function iovec_inc_many(). Aborting.
/* test_iovec_inc */
/* test_iovec_shift */
```

</details>

<a id="command-177"></a>

<details>
<summary>test-iovec-wrapper — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-iovec-wrapper
```

**Output:**

```text
/* test_iovw_merge_and_iovec_split */
/* test_iovw_to_cstring */
/* test_iovw_concat */
/* test_iovw_size */
/* test_iovw_rebase */
/* test_iovw_put_string_field_free */
/* test_iovw_put_string_fieldf */
/* test_iovw_replace_string_field */
/* test_iovw_put_string_field */
/* test_iovw_isempty */
/* test_iovw_consume_iov */
/* test_iovw_consume */
/* test_iovw_extend_iovw */
/* test_iovw_extend_iov */
/* test_iovw_extend */
/* test_iovw_put_iovw */
/* test_iovw_put_iov */
/* test_iovw_put */
/* test_iovw_compare */
```

</details>

<a id="command-178"></a>

<details>
<summary>test-ip-protocol-list — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ip-protocol-list
```

**Output:**

```text
/* test_parse_ip_protocol_full */
/* test_parse_ip_protocol */
/* test_string */
/* test_integer */
```

</details>

<a id="command-179"></a>

<details>
<summary>test-ip-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ip-util
```

**Output:**

```text
/* test_udp_packet_build_and_verify */
UDP: to port 43, which is not the expected port (42), ignoring packet.
IPv4: packet (320 bytes) smaller than expected (321) by IP header, ignoring packet.
IPv4: packet is not IPv4, ignoring packet.
IPv4: IP header size (4 bytes) smaller than minimum (20 bytes), ignoring packet.
IPv4: packet size (1 bytes) by IP header is smaller than the IP header size (20), ignoring packet.
IPv4: packet (321 bytes) smaller than expected (322) by IP header, ignoring packet.
IPv4: not UDP, ignoring packet.
IPv4: invalid IP checksum, ignoring packet.
UDP: UDP datagram (1 bytes) smaller than UDP header (8 bytes), ignoring packet.
UDP: packet length by IP header (321 bytes) does not match with the one by UDP header (IP header 20 bytes + UDP 300 bytes = 320 bytes), ignoring packet.
UDP: packet length by IP header (321 bytes) does not match with the one by UDP header (IP header 20 bytes + UDP 302 bytes = 322 bytes), ignoring packet.
UDP: invalid UDP checksum, ignoring packet.
/* test_ip_checksum */
```

</details>

<a id="command-180"></a>

<details>
<summary>test-ipv4ll — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ipv4ll
```

**Output:**

```text
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:162, function sd_ipv4ll_attach_event(), ignoring.
Assertion '!acd->event' failed at src/libsystemd-network/sd-ipv4acd.c:527, function sd_ipv4acd_attach_event(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:168, function sd_ipv4ll_set_callback(), ignoring.
Assertion 'in4_addr_is_link_local_dynamic(address)' failed at src/libsystemd-network/sd-ipv4ll.c:219, function sd_ipv4ll_set_address(), ignoring.
Assertion 'll' failed at src/libsystemd-network/sd-ipv4ll.c:198, function sd_ipv4ll_set_address_seed(), ignoring.
lo: IPv4ACD: waiting-probe -> probing
lo: IPv4ACD: probing -> init
lo: IPv4ACD: STOPPED
Assertion '!ether_addr_is_null(&ll->mac)' failed at src/libsystemd-network/sd-ipv4ll.c:261, function ipv4ll_start_internal(), ignoring.
Assertion 'acd->ifindex > 0' failed at src/libsystemd-network/sd-ipv4acd.c:618, function sd_ipv4acd_start(), ignoring.
lo: IPv4ACD: init -> started
lo: IPv4ACD: Started on address 169.254.1.2 with a max timeout of 199ms
lo: IPv4ACD: started -> waiting-probe
lo: IPv4ACD: Probing 169.254.1.2
```

</details>

<a id="command-181"></a>

<details>
<summary>test-job-type — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-job-type
```

**Output:**

```text

With collapsing for service state dead
=========================================
start + start = start
start + start + start = start
start + start + verify-active = start
start + start + reload = start
start + start + restart = restart
restart + verify-active + verify-active = restart
restart + verify-active + reload = restart
restart + verify-active + restart = restart
Not mergeable: restart + stop
restart + reload = restart
restart + reload + start = restart
restart + reload + verify-active = restart
restart + reload + reload = restart
restart + reload + restart = restart
restart + restart = restart
restart + restart + start = restart
restart + restart + verify-active = restart
restart + restart + reload = restart
restart + restart + restart = restart
```

</details>

<a id="command-182"></a>

<details>
<summary>test-journal — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal
```

**Output:**

```text
/* test_enumerate_unique_field_list_cycle */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-Th7sOE/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-Th7sOE/test.journal.
Considering root directory '/var/tmp/journal-Th7sOE'.
Root directory /var/tmp/journal-Th7sOE added.
Tail realtime timestamp: Fri 2026-12-11 04:40:28 UTC (662544a9762a9)
Tail monotonic timestamp: 2w 1d 17h 24min 45.908s (13c57fdacb3)
Objects: 11
Entry objects: 3
Data objects: 2
Data hash table fill: 0.1%
Field objects: 2
Field hash table fill: 0.2%
Tag objects: 0
Entry array objects: 2
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
------------------------------------------------------------
```

</details>

<a id="command-183"></a>

<details>
<summary>test-journal-enum — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-enum
```

**Output:**

```text
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
```

</details>

<a id="command-184"></a>

<details>
<summary>test-journal-file — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-file
```

**Output:**

```text
/* test_journal_file_parse_uid_from_filename */
testing /var/log/journal/
testing /etc/password
testing system.journal
testing user-1000@0005d26980bdce6e-2f2a4939583822ef.journal~
testing user-1000@xxx-yyy-zzz.journal
testing user-1000.journal
testing user-foo.journal
testing user-65535.journal
```

</details>

<a id="command-186"></a>

<details>
<summary>test-journal-header-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-header-util
```

**Output:**

```text
/* test_compression_none_then_algorithm */
/* test_header_put */
```

</details>

<a id="command-187"></a>

<details>
<summary>test-journal-importer — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-importer
```

**Output:**

```text
/* test_bad_input */
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Closing importer (fd=3)
/* test_basic_parsing */
```

</details>

<a id="command-188"></a>

<details>
<summary>test-journal-init — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-init
```

**Output:**

```text
Running 100 loops
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
Considering root directory '/var/tmp/journal-stream-iMZl3Z'.
Root directory /var/tmp/journal-stream-iMZl3Z added.
Successfully forked off '(journal-fork-test)' as PID 1237.
Skipping PR_SET_MM, as we don't have privileges.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:2788, function sd_journal_get_realtime_usec(), ignoring.
Assertion '!journal_origin_changed(j)' failed at src/libsystemd/sd-journal/sd-journal.c:1532, function sd_journal_seek_tail(), ignoring.
'(journal-fork-test)' succeeded.
Root directory /var/tmp/journal-stream-iMZl3Z removed.
Assertion '(flags & ~(SD_JOURNAL_OS_ROOT | SD_JOURNAL_SYSTEM | SD_JOURNAL_CURRENT_USER | SD_JOURNAL_ASSUME_IMMUTABLE)) == 0' failed at src/libsystemd/sd-journal/sd-journal.c:2446, function sd_journal_open_directory(), ignoring.
```

</details>

<a id="command-189"></a>

<details>
<summary>test-journal-interleaving — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-interleaving
```

**Output:**

```text
/* test_open_and_follow_edge_cases */
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
seqnum=1
seqnum=2
seqnum=3
seqnum=4
seqnum=5
seqnum=6
```

</details>

<a id="command-190"></a>

<details>
<summary>test-journal-match — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-match
```

**Output:**

```text
Considering root directory '/run/log/journal'.
Considering root directory '/var/log/journal'.
Root directory /var/log/journal added.
Considering root directory '/var/log/journal/remote'.
mmap cache statistics: 0 category cache hit, 0 window list hit, 0 miss, 0 files, 0 windows, 0 unused
Root directory /var/log/journal removed.
resulting match expression is: (((L3=ok OR L3=yes) OR ((L4_2=ok OR L4_2=yes) AND (L4_1=ok OR L4_1=yes))) AND ((TWO=two AND (ONE=two OR ONE=one)) OR (PIFF=paff AND (QUUX=yyyyy OR QUUX=xxxxx OR QUUX=mmmm) AND (HALLO= OR HALLO=WALDO) AND B=C\000D AND A=\001\002)))
```

</details>

<a id="command-191"></a>

<details>
<summary>test-journal-send — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-send
```

**Output:**

```text
/* test_journal_send_huge */
/* test_journal_send */
/* test_journal_print */
```

</details>

<a id="command-192"></a>

<details>
<summary>test-journal-stream — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-stream
```

**Output:**

```text
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=no compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-stream-Gsrmjq/one.journal is synchronously transitioning to offline.
NUMBER=130
NUMBER=120
NUMBER=110
NUMBER=100
NUMBER=90
NUMBER=80
NUMBER=70
NUMBER=60
NUMBER=50
NUMBER=40
NUMBER=30
NUMBER=20
NUMBER=10
NUMBER=0
```

</details>

<a id="command-193"></a>

<details>
<summary>test-journal-verify — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-verify
```

**Output:**

```text
Generating a test journal
Reserving 1023 entries in field hash table.
Reserving 2047 entries in data hash table.
Journal effective settings seal=no keyed_hash=yes compress=zstd compress_threshold_bytes=512B
Journal file /var/tmp/journal-d3Kghm/test.journal is synchronously transitioning to offline.
Starting new synchronous offlining operation for journal file /var/tmp/journal-d3Kghm/test.journal.
Verifying with key: n/a
Type: field hash table 
Head realtime timestamp: Fri 2026-12-11 04:40:37 UTC (662544b19cd3a)
Tail realtime timestamp: Fri 2026-12-11 04:40:37 UTC (662544b1b11a4)
Tail monotonic timestamp: 2w 1d 17h 24min 54.538s (13c58815bad)
Objects: 6396
Entry objects: 6000
Data objects: 77
Data hash table fill: 3.8%
Field objects: 1
Field hash table fill: 0.1%
Tag objects: 0
Entry array objects: 316
Deepest field hash chain: 0
Deepest data hash chain: 1
Disk usage: 8M
```

</details>

<a id="command-194"></a>

<details>
<summary>test-journald-config — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-config
```

**Output:**

```text
/* test_config_forward_to_socket */
"/run/host/journal/socket" parsed as "/run/host/journal/socket", should be "/run/host/journal/socket"
socket_address_verify(&expected_addr, false) = 0
socket_address_verify(&conf, false) = 0
socket_address_family(&expected_addr) = 1
socket_address_family(&conf) = 1
expected_addr.size = 27
conf.size = 27
: Failed to parse =[-1:db8:4006:812::200e]:8080, ignoring: Invalid argument
: Failed to parse =[2001:db8:4006:812::200e]:-1, ignoring: Numerical result out of range
: Failed to parse =a/b/c, ignoring: Invalid argument
: Failed to parse =vsock:4294967296:1234, ignoring: Numerical result out of range
: Failed to parse =vsock:1234:4294967296, ignoring: Numerical result out of range
: Failed to parse =vsock:abcd:1234, ignoring: Invalid argument
: Failed to parse =vsock:1234:abcd, ignoring: Invalid argument
: Failed to parse =vsock:1234, ignoring: Invalid argument
: Failed to parse =ahh yes sockets, mmh, ignoring: Invalid argument
/* test_config_compress */
: Compress= ambiguously specified as 1, enabling compression with default threshold.
: Compress= ambiguously specified as 0, disabling compression.
: Failed to parse =-1, ignoring: Numerical result out of range
: Failed to parse =blah blah, ignoring: Invalid argument
```

</details>

<a id="command-195"></a>

<details>
<summary>test-journald-rate-limit — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-rate-limit
```

**Output:**

```text
/* test_journal_ratelimit_test */
```

</details>

<a id="command-196"></a>

<details>
<summary>test-journald-syslog — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-syslog
```

**Output:**

```text
/* test_syslog_socket_replaces_existing_event_source */
/* test_syslog_parse_priority */
/* test_syslog_parse_identifier */
```

</details>

<a id="command-197"></a>

<details>
<summary>test-journald-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-tables
```

**Output:**

```text
split_mode: -22 → (null) → -22
split_mode: -21 → (null) → -22
split_mode: -20 → (null) → -22
split_mode: -19 → (null) → -22
split_mode: -18 → (null) → -22
split_mode: -17 → (null) → -22
split_mode: -16 → (null) → -22
split_mode: -15 → (null) → -22
storage: -9 → (null) → -22
storage: -8 → (null) → -22
storage: -7 → (null) → -22
storage: -6 → (null) → -22
storage: -5 → (null) → -22
storage: -4 → (null) → -22
storage: -3 → (null) → -22
storage: -2 → (null) → -22
storage: -1 → (null) → -22
storage: 0 → auto → 0
storage: 1 → volatile → 1
storage: 2 → persistent → 2
storage: 3 → none → 3
storage: 4 → (null) → -22
```

</details>

<a id="command-198"></a>

<details>
<summary>test-json — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-json
```

**Output:**

```text
/* test_must_be */
/* test_json_variant_compare */
null vs "a" → -1 (expected -1)
(null) vs "a" → -1 (expected -1)
0 vs 1 → -1 (expected -1)
1 vs 0 → 1 (expected 1)
0 vs 0 → 0 (expected 0)
1 vs 1 → 0 (expected 0)
[waldo: 6: 1] 		4[0m,
[waldo: 7: 1] 		5[0m
              	],
[waldo: 8: 1] 	"miep[0m" : {
[waldo: 8:12] 		"hallo[0m" : 1[0m
              	},
[waldo:10: 1] 	"zzzzzz[0m" : [
[waldo:12: 3] 		[0;1;39mtrue[0m,
[waldo:13: 1] 		[0;1;39mfalse[0m,
[waldo:13: 8] 		7.500000000000000000000000000000000000e+00[0m,
[waldo:13:13] 		{}
              	]
              }
--- pretty end ---
```

</details>

<a id="command-199"></a>

<details>
<summary>test-kbd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-kbd-util
```

**Output:**

```text
Found keymap: 3l
Found keymap: ANSI-dvorak
Found keymap: adnw
Found keymap: amiga-de
Found keymap: amiga-us
Found keymap: apple-a1048-sv
Found keymap: apple-a1243-sv
Found keymap: apple-a1243-sv-fn-reverse
Found keymap: ttwin_ctrl-UTF-8
Found keymap: ua
Found keymap: ua-cp1251
Found keymap: ua-utf
Found keymap: ua-utf-ws
Found keymap: ua-ws
Found keymap: uk
Found keymap: unicode
Found keymap: us
Found keymap: us-acentos
Found keymap: us1
Found keymap: wangbe
Found keymap: wangbe2
Found keymap: windowkeys
```

</details>

<a id="command-201"></a>

<details>
<summary>test-label — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-label
```

**Output:**

```text
/* test_label_ops_post */
Error in getting file status =>: No such file or directory
Error in pathname =>: Permission denied
Error in pathname =>: Invalid argument
/* test_label_ops_pre */
Error in pathname =>: File name too long
/* test_label_ops_set */
```

</details>

<a id="command-202"></a>

<details>
<summary>test-libcrypt-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-libcrypt-util
```

**Output:**

```text
/* test_hash_password */
Shared library 'libcrypt.so.2' is not available: libcrypt.so.2: cannot open shared object file: No such file or directory
Loaded shared library 'libcrypt.so.1' via dlopen().
Generating salt for hash prefix: $y$
"abc123" → "$y$j9T$QAToCDPjk7ImOp3zLl.H31$rB.6FBeQgwvwZWo/sUwNPo4rOtsNJGDDSjrmj2CIoI6"
"h⸿sło" → "$y$j9T$2W.4V.VKmIs0hpSjDyPOG.$0N.udSyKL0hFIR6DlGoFfJdRpdJmvTitJyH9xAsmgk3"
/* test_make_salt */
$y$j9T$5jzB54lklKbGhwcFmdjhz/
$y$j9T$Rekkj2Wt2906R5EmRBqlB.
$y$j9T$EsIU6OrCwfHonKnuhyXRP/
$y$j9T$pxhGqx9fHY3ClSgINJV.4/
$y$j9T$GzAlJeBfQfwAeelg9PlJ31
$y$j9T$BtwptGfjXmxWxhHwWBu401
$y$j9T$p9l79rH4e1vn0X3cyIyOs1
```

</details>

<a id="command-203"></a>

<details>
<summary>test-libmount — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-libmount
```

**Output:**

```text
/* test_libmount_unescaping */
/* test_libmount_unescaping_one escaped space + utf8 */
Loaded shared library 'libmount.so.1' via dlopen().
from '729 38 0:59 / /tmp/\342\200\236zupa\\040z\304\231bowa\342\200\235 rw,relatime shared:395 - tmpfs die\\040Br\303\274he rw,seclabel'
source: 'die Brühe'
source: 'die Br\303\274he'
expected: 'die Brühe'
expected: '/tmp/emptysource'
/* test_libmount_unescaping_one foo\rbar */
from '790 38 0:61 / /tmp/foo\rbar rw,relatime shared:425 - tmpfs tmpfs rw,seclabel'
source: 'tmpfs'
expected: 'tmpfs'
target: '/tmp/foo
bar'
target: '/tmp/foo\rbar'
expected: '/tmp/foo
```

</details>

<a id="command-204"></a>

<details>
<summary>test-libsystemd-sym — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-libsystemd-sym
```

**Output:**

```text
From symbol file:
0x3f9d56c742: sd_booted
0x3f9d593068: sd_bus_add_fallback
0x3f9d5939b4: sd_bus_add_fallback_vtable
0x3f9d5a1af2: sd_bus_add_filter
0x3f9d5a4e38: sd_bus_add_match
0x3f9d5a4e56: sd_bus_add_match_async
0x3f9d5939cc: sd_bus_add_node_enumerator
0x3f9d5ccd3e: sd_varlink_set_allow_fd_passing_output
0x3f9d5cc8a8: sd_varlink_set_description
0x3f9d5ccdc0: sd_varlink_set_input_sensitive
0x3f9d5cc816: sd_varlink_set_relative_timeout
0x3f9d5cc408: sd_varlink_set_sentinel
0x3f9d5cc38a: sd_varlink_set_userdata
0x3f9d5ccb84: sd_varlink_take_fd
0x3f9d5c54a2: sd_varlink_unref
0x3f9d5c4a88: sd_varlink_wait
0x3f9d56c7b0: sd_watchdog_enabled

Found 887 symbols from symbol file.
Found 910 symbols from header files.
Found 887 symbols from source files.
```

</details>

<a id="command-205"></a>

<details>
<summary>test-libudev — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev
```

**Output:**

```text
/* test_device, device /sys//devices/virtual/mem/null */
*** device: 0x2ae0cab710 ***
syspath:   '/sys/devices/virtual/mem/null'
sysname:   'null'
devpath:   '/devices/virtual/mem/null'
subsystem: 'mem'
devname:   '/dev/null'
devnum:    1:3
device: '/sys/module/xhci_hcd' (module)
device: '/sys/module/xhci_pci' (module)
device: '/sys/module/xhci_plat_hcd' (module)
device: '/sys/module/xhci_rcar_hcd' (module)
device: '/sys/module/xz_dec' (module)
device: '/sys/module/zswap' (module)
found 698 devices
enumerate 'property IF_FS_*=filesystem'
found 0 devices
/* test_queue */
queue is empty
/* test_hwdb */
'ID_MODEL_FROM_DATABASE'='USB-Temp2 Thermometer'
'ID_VENDOR_FROM_DATABASE'='Cleware GmbH'
```

</details>

<a id="command-206"></a>

<details>
<summary>test-libudev-sym — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev-sym
```

**Output:**

```text
From symbol file:
0x3f865bf900: udev_device_get_action
0x3f865c0346: udev_device_get_current_tags_list_entry
0x3f865bf4e8: udev_device_get_devlinks_list_entry
0x3f865bf3ee: udev_device_get_devnode
0x3f865be498: udev_device_get_devnum
0x3f865bf10c: udev_device_get_devpath
0x3f865be794: udev_device_get_devtype
0x3f865c2dbe: udev_queue_get_udev_seqnum
0x3f865c2c6e: udev_queue_new
0x3f865c2caa: udev_queue_ref
0x3f865c2d0c: udev_queue_unref
0x3f865c31b2: udev_ref
0x3f865c3260: udev_set_log_fn
0x3f865c3288: udev_set_log_priority
0x3f865c316c: udev_set_userdata
0x3f865c3214: udev_unref
0x3f865c2fc0: udev_util_encode_string

Found 92 symbols from symbol file.
Found 92 symbols from header files.
Found 92 symbols from source files.
```

</details>

<a id="command-207"></a>

<details>
<summary>test-limits-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-limits-util
```

**Output:**

```text
/* test_system_tasks_max_scale */
/* test_system_tasks_max */
Max tasks: 2048
/* test_physical_memory_scale */
Memory original: 4294967296
Memory scaled by 50%: 2147483648
Memory divided by 2: 2147483648
Page size: 4096
/* test_physical_memory */
Memory: 4G (4294967296)
```

</details>

<a id="command-208"></a>

<details>
<summary>test-link — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-link
```

**Output:**

```text
/* test_tables */
/* test_link_config_load_reload */
Parsed configuration file "/tmp/test-link-config.jhLPSg"
Skipping file '/usr/lib/systemd/network/80-container-vb.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-namespace-ns-tun.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-namespace-ns.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-vz.network', suffix is not '.link'.
Skipping file '/usr/lib/systemd/network/80-container-host0.network', suffix is not '.link'.
irq_affinity_policy: -11 → (null) → -22
irq_affinity_policy: -10 → (null) → -22
irq_affinity_policy: -9 → (null) → -22
irq_affinity_policy: -8 → (null) → -22
irq_affinity_policy: -7 → (null) → -22
irq_affinity_policy: -6 → (null) → -22
irq_affinity_policy: -5 → (null) → -22
irq_affinity_policy: -4 → (null) → -22
irq_affinity_policy: -3 → (null) → -22
irq_affinity_policy: -2 → (null) → -22
irq_affinity_policy: -1 → (null) → -22
irq_affinity_policy: 0 → single → 0
irq_affinity_policy: 1 → spread → 1
irq_affinity_policy: 2 → (null) → -22
```

</details>

<a id="command-209"></a>

<details>
<summary>test-list — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-list
```

**Output:**

```text

```

</details>

<a id="command-210"></a>

<details>
<summary>test-lldp-rx — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-lldp-rx
```

**Output:**

```text
LLDP Rx: Started LLDP client
LLDP Rx: Invoking callback for 'added' event.
LLDP Rx: Successfully processed LLDP datagram.
LLDP Rx: Stopping LLDP client
LLDP Rx: One or more mandatory TLV missing in datagram. Ignoring.
```

</details>

<a id="command-212"></a>

<details>
<summary>test-local-addresses — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-local-addresses
```

**Output:**

```text
/* test_local_addresses_with_dummy */
Setting '/proc/sys/net/ipv6/conf/test-local-addr/disable_ipv6' to '0'
/* Local Addresses (ifindex:0, AF_UNSPEC) */
AF_INET ifindex=2 scope=0 priority=0 weight=0 address=10.88.0.12
AF_INET ifindex=3 scope=0 priority=0 weight=0 address=10.123.123.123
AF_INET6 ifindex=3 scope=0 priority=0 weight=0 address=2001:db8:0:123::123
AF_INET6 ifindex=3 scope=0 priority=0 weight=0 address=2001:db8:1:123::123
AF_INET6 ifindex=2 scope=253 priority=0 weight=0 address=fe80::a8dd:c6ff:fe8f:5205
/* Local Addresses(ifindex:0, AF_UNSPEC) */
/* Local Addresses(ifindex:1, AF_INET) */
AF_INET ifindex=1 scope=254 priority=0 weight=0 address=127.0.0.1
/* Local Addresses(ifindex:1, AF_INET6) */
AF_INET6 ifindex=1 scope=254 priority=0 weight=0 address=::1
/* Local Addresses(ifindex:1, AF_UNSPEC) */
/* Local Gateways */
AF_INET ifindex=2 scope=0 priority=100 weight=0 address=10.88.0.1
/* Local Outbounds */
```

</details>

<a id="command-213"></a>

<details>
<summary>test-locale-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-locale-util
```

**Output:**

```text
/* test_dump_glyphs */
is_locale_utf8: yes
GLYPH_TREE_VERTICAL: │ 
GLYPH_TREE_BRANCH: ├─
GLYPH_TREE_RIGHT: └─
GLYPH_TREE_SPACE:   
GLYPH_TREE_TOP: ┌─
GLYPH_VERTICAL_DOTTED: ┆
ua-utf
ua-utf-ws
ua-ws
uk
unicode
us
us-acentos
us1
wangbe
wangbe2
windowkeys
C.UTF-8
en_US.UTF-8
zh_CN.UTF-8
```

</details>

<a id="command-215"></a>

<details>
<summary>test-lock-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-lock-util
```

**Output:**

```text
/* test_lock_generic_with_timeout */
/* test_make_lock_file */
```

</details>

<a id="command-216"></a>

<details>
<summary>test-log — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-log
```

**Output:**

```text
/* test_log_target */
Waldo PID=1271 (no errno)
Waldo PID=1271: Invalid or incomplete multibyte or wide character (normal)
Waldo PID=1271: Invalid or incomplete multibyte or wide character (synthetic)
Foobar PID=1271
obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_obj_
filename:10: EINVAL: hogehoge: Invalid argument
ABC: Foobar PID=1271
ABC: filename:10: EINVAL: hogehoge: Invalid argument
ABC: filename:10: ENOENT: hogehoge: No such file or directory
ABC: filename:10: ENOTTY: hogehoge: Inappropriate ioctl for device
filename:10: ENOENT: hogehoge: No such file or directory
filename:10: ENOTTY: hogehoge: Inappropriate ioctl for device
```

</details>

<a id="command-217"></a>

<details>
<summary>test-logarithm — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-logarithm
```

**Output:**

```text
/* test_popcount */
/* test_log2i */
/* test_log2u */
/* test_log2u64 */
/* test_NONCONST_LOG2ULL */
/* test_CONST_LOG2ULL */
/* test_LOG2ULL */
```

</details>

<a id="command-218"></a>

<details>
<summary>test-login — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-login
```

**Output:**

```text
/* Information printed is from the live system */
/* test_monitor */
/* test_login */
sd_pid_get_unit(0, …) → ENODATA / "(null)"
sd_pid_get_user_unit(0, …) → ENODATA / "(null)"
sd_pid_get_slice(0, …) → OK / "-.slice"
sd_pid_get_owner_uid(0, …) → ENODATA / 4294967295
sd_pid_get_session(0, …) → ENODATA / "(null)"
sd_pidfd_get_unit(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_user_unit(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_slice(pidfd, …) → OK / "-.slice"
sd_pidfd_get_owner_uid(pidfd, …) → ENODATA / 4294967295
sd_pidfd_get_session(pidfd, …) → ENODATA / "(null)"
sd_pidfd_get_cgroup(pidfd, …) → OK / "/"
sd_uid_get_display(4294967295, …) → EINVAL / "(null)"
sd_uid_get_sessions(4294967295, …) → EINVAL ""
sd_uid_get_seats(4294967295, …) → EINVAL ""
sd_get_seats(…) → [0] ""
sd_seat_get_active(NULL, …) (active session on current seat) → ENODATA / "(null)"
sd_get_sessions(…) → [0] ""
sd_get_uids(…) → [0] {}
sd_get_machines(…) → [0] ""
```

</details>

<a id="command-219"></a>

<details>
<summary>test-login-shared — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-login-shared
```

**Output:**

```text
/* test_session_id_valid */
```

</details>

<a id="command-220"></a>

<details>
<summary>test-login-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-login-tables
```

**Output:**

```text
handle_action: -22 → (null) → -22
handle_action: -21 → (null) → -22
handle_action: -20 → (null) → -22
handle_action: -19 → (null) → -22
handle_action: -18 → (null) → -22
handle_action: -17 → (null) → -22
handle_action: -16 → (null) → -22
handle_action: -15 → (null) → -22
user_state: -7 → (null) → -22
user_state: -6 → (null) → -22
user_state: -5 → (null) → -22
user_state: -4 → (null) → -22
user_state: -3 → (null) → -22
user_state: -2 → (null) → -22
user_state: -1 → (null) → -22
user_state: 0 → offline → 0
user_state: 1 → opening → 1
user_state: 2 → lingering → 2
user_state: 3 → online → 3
user_state: 4 → active → 4
user_state: 5 → closing → 5
user_state: 6 → (null) → -22
```

</details>

<a id="command-221"></a>

<details>
<summary>test-login-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-login-util
```

**Output:**

```text
/* test_session_id_valid */
```

</details>

<a id="command-223"></a>

<details>
<summary>test-loopback — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-loopback
```

**Output:**

```text
/* test_loopback_setup */
> ipv6 main
sh: line 1: ip: command not found
> ipv6 local
> ipv4 main
> ipv4 local
```

</details>

<a id="command-224"></a>

<details>
<summary>test-machine-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-machine-tables
```

**Output:**

```text
kill_whom: -22 → (null) → -22
kill_whom: -21 → (null) → -22
kill_whom: -20 → (null) → -22
kill_whom: -19 → (null) → -22
kill_whom: -18 → (null) → -22
kill_whom: -17 → (null) → -22
kill_whom: -16 → (null) → -22
kill_whom: -15 → (null) → -22
machine_state: -10 → (null) → -22
machine_state: -9 → (null) → -22
machine_state: -8 → (null) → -22
machine_state: -7 → (null) → -22
machine_state: -6 → (null) → -22
machine_state: -5 → (null) → -22
machine_state: -4 → (null) → -22
machine_state: -3 → (null) → -22
machine_state: -2 → (null) → -22
machine_state: -1 → (null) → -22
machine_state: 0 → opening → 0
machine_state: 1 → running → 1
machine_state: 2 → closing → 2
machine_state: 3 → (null) → -22
```

</details>

<a id="command-225"></a>

<details>
<summary>test-machine-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-machine-util
```

**Output:**

```text
/* test_machine_storage_name_split */
/* test_bind_volume_parse_invalid */
/* test_bind_volume_parse_read_only */
/* test_bind_volume_parse_full */
/* test_bind_volume_parse_empty_config */
/* test_bind_volume_parse_with_config */
/* test_bind_volume_parse_minimal */
```

</details>

<a id="command-226"></a>

<details>
<summary>test-macro — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-macro
```

**Output:**

```text
/* test_once */
This should be logged only once.
/* test_u64_multiply_safe */
/* test_ROUND_UP */
/* test_FOREACH_ARRAY */
/* test_ALIGNED */
/* test_ISPOWEROF2 */
/* test_PTR_SUB1 */
/* test_flags */
/* test_align_offset */
/* test_align_down */
/* test_ALIGN_TO */
/* test_FOREACH_ARGUMENT */
/* test_IN_SET */
/* test_PTR_TO_INT */
/* test_DIV_ROUND_UP */
/* test_overflow_safe_math */
/* test_container_of */
/* test_ABS_DIFF */
/* test_MAX */
/* test_ALIGN_POWER2 */
/* test_saturate_add */
```

</details>

<a id="command-227"></a>

<details>
<summary>test-main-func — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-main-func
```

**Output:**

```text
/* test_event_exit_code */
test-main-func: Scheduling fiber
test-main-func: Fiber suspended execution
test-main-func: Fiber finished executing
/* test_nested */
test-main-func: Refusing to run a main fiber on a busy event loop.
/* test_result */
```

</details>

<a id="command-228"></a>

<details>
<summary>test-main-func-fiber — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-main-func-fiber
```

**Output:**

```text

```

</details>

<a id="command-229"></a>

<details>
<summary>test-math-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-math-util
```

**Output:**

```text
/* test_xexp10i */
/* test_fp_equal */
/* test_iszero_safe */
```

</details>

<a id="command-230"></a>

<details>
<summary>test-memfd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-memfd-util
```

**Output:**

```text
/* test_memfd_get_sealed */
```

</details>

<a id="command-231"></a>

<details>
<summary>test-memory-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-memory-util
```

**Output:**

```text
/* test_page_align */
/* test_cleanup_array */
/* test_eqzero */
```

</details>

<a id="command-232"></a>

<details>
<summary>test-mempool — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mempool
```

**Output:**

```text
/* test_mempool_trim */
Trimmed 0B from memory pool 0x2ae247f008. (0B left)
Trimmed 0B from memory pool 0x2ae247f008. (59.9K left)
Trimmed 59.9K from memory pool 0x2ae247f008. (0B left)
```

</details>

<a id="command-233"></a>

<details>
<summary>test-memstream-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-memstream-util
```

**Output:**

```text
/* test_memstream_dump */
first
second
/* test_memstream */
/* test_memstream_empty */
/* test_memstream_done */
```

</details>

<a id="command-234"></a>

<details>
<summary>test-mkdir — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mkdir
```

**Output:**

```text
/* test_mkdir_p_root_full */
/* test_mkdir_p_root */
/* test_mkdir_p_safe */
Path "/tmp/test-mkdir-9CUBiF/var/run" already exists and is not a directory, refusing.
Successfully forked off '(test-mkdir-no-cap)' as PID 1295.
Skipping PR_SET_MM, as we don't have privileges.
'(test-mkdir-no-cap)' succeeded.
```

</details>

<a id="command-235"></a>

<details>
<summary>test-mmap-cache — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mmap-cache
```

**Output:**

```text

```

</details>

<a id="command-236"></a>

<details>
<summary>test-modhex — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-modhex
```

**Output:**

```text
/* test_normalize_recovery_key_all */
```

</details>

<a id="command-237"></a>

<details>
<summary>test-mount-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mount-util
```

**Output:**

```text
/* test_mount_fd_clone */
Successfully forked off '(mount-fd-clone-setup)' as PID 1299.
Skipping PR_SET_MM, as we don't have privileges.
Mounting tmpfs (tmpfs) on /tmp/98o03U (0 "")...
'(mount-fd-clone-setup)' succeeded.
Successfully forked off '(sd-clonemnt)' as PID 1300.
'(sd-clonemnt)' succeeded.
flags: 0X8000 → 0/"MS_SILENT"
flags: 0X10000 → 0/"MS_POSIXACL"
flags: 0X20000 → 0/"MS_UNBINDABLE"
flags: 0X40000 → 0/"MS_PRIVATE"
flags: 0X80000 → 0/"MS_SLAVE"
flags: 0X100000 → 0/"MS_SHARED"
flags: 0X200000 → 0/"MS_RELATIME"
flags: 0X400000 → 0/"MS_KERNMOUNT"
flags: 0X800000 → 0/"MS_I_VERSION"
flags: 0X1000000 → 0/"MS_STRICTATIME"
flags: 0X2000000 → 0/"MS_LAZYTIME"
flags: 0X3000000 → 0/"MS_STRICTATIME|MS_LAZYTIME"
flags: 0XFFFFFFFF → 0/"MS_RDONLY|MS_NOSUID|MS_NODEV|MS_NOEXEC|MS_SYNCHRONOUS|MS_REMOUNT|MS_MANDLOCK|MS_DIRSYNC|MS_NOSYMFOLLOW|MS_NOATIME|MS_NODIRATIME|MS_BIND|MS_MOVE|MS_REC|MS_SILENT|MS_POSIXACL|MS_UNBINDABLE|MS_PRIVATE|MS_SLAVE|MS_SHARED|MS_RELATIME|MS_KERNMOUNT|MS_I_VERSION|MS_STRICTATIME|MS_LAZYTIME|fc000200"
/* test_mount_option_mangle */
```

</details>

<a id="command-238"></a>

<details>
<summary>test-mountpoint-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mountpoint-util
```

**Output:**

```text
/* test_path_get_mnt_id_at_null */
/* test_fstype_can_fmask_dmask */
/* test_fstype_can_norecovery */
/* test_fstype_can_discard */
/* test_mount_option_supported */
tmpfs supports size=64M: yes (1)
ext4 supports discard: yes (1)
tmpfs supports idontexist: no (0)
mnt ids of /proc/scsi is 333.
mnt ids of /proc/sysrq-trigger is 340.
mnt ids of /evidence is 325.
mnt ids of /run is 327.
mnt ids of / is 323.
mnt ids of /dev is 341.
/* test_mount_propagation_flag */
/* test_mount_propagation_flag_one(shared) */
/* test_mount_propagation_flag_one(slave) */
/* test_mount_propagation_flag_one(private) */
/* test_mount_propagation_flag_one((null)) */
/* test_mount_propagation_flag_one() */
/* test_mount_propagation_flag_one(xxxx) */
/* test_mount_propagation_flag_one( ) */
```

</details>

<a id="command-239"></a>

<details>
<summary>test-mstack — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-mstack
```

**Output:**

```text
/* test_mstack */
```

</details>

<a id="command-241"></a>

<details>
<summary>test-namespace-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-namespace-util
```

**Output:**

```text
/* test_namespace_enter_peercred */
Successfully forked off '(sd-mkuserns)' as PID 1354.
Successfully forked off 'test-ns-peercred' as PID 1355.
Skipping PR_SET_MM, as we don't have privileges.
Skipping setgroups(), /proc/self/setgroups is set to 'deny'
Successfully forked off 'test-ns-peercred-inner' as PID 1356.
'test-ns-peercred-inner' succeeded.
'test-ns-peercred' succeeded.
User namespace has no UID/GID mapping yet.
Successfully forked off 'test-ns-enter-2' as PID 1373.
Skipping setgroups(), /proc/self/gid_map is empty
Failed to become root group in user namespace: Invalid argument
'test-ns-enter-2' succeeded.
Successfully forked off 'test-ns-enter-3' as PID 1374.
'test-ns-enter-3' succeeded.
/* test_is_our_namespace */
Successfully forked off '(sd-mkuserns)' as PID 1375.
/* test_fd_is_namespace */
```

</details>

<a id="command-242"></a>

<details>
<summary>test-ndisc-option — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-option
```

**Output:**

```text
/* test_ndisc_dnr */
/* test_ndisc_prefix64 */
/* test_ndisc_captive_portal */
/* test_ndisc_dnssl */
/* test_ndisc_flags_extension */
/* test_ndisc_rdnss */
/* test_ndisc_route */
/* test_ndisc_home_agent */
/* test_ndisc_mtu */
/* test_ndisc_prefix */
/* test_ndisc_mac */
```

</details>

<a id="command-243"></a>

<details>
<summary>test-ndisc-ra — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-ra
```

**Output:**

```text
/* test_ra */
RADV: IPv6 prefix 2001:db8:b16:d00d::/58 conflicts with 2001:db8:b16:d00d::/64, ignoring.
RADV: IPv6 prefix 2001:db8:b16:d00d::/120 conflicts with 2001:db8:b16:d00d::/64, ignoring.
RADV: IPv6 prefix 2001:db8:b16:d00d::/12 conflicts with 2001:db8:b16:d00d::/64, ignoring.
RADV: IPv6 prefix 2001:db8:c001:dad::/60 conflicts with 2001:db8:c001::/48, ignoring.
 88: 0x03, 0x04, 0x40, 0xc0, 0x00, 0x00, 0x01, 0xf4
 96: 0x00, 0x00, 0x01, 0xb8, 0x00, 0x00, 0x00, 0x00
104: 0x20, 0x01, 0x0d, 0xb8, 0xde, 0xad, 0xbe, 0xef
112: 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
120: 0x19, 0x03, 0x00, 0x00, 0x00, 0x00, 0x00, 0x3c
128: 0x20, 0x01, 0x0d, 0xb8, 0xde, 0xad, 0xbe, 0xef
136: 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x01
144: 0x1f, 0x03, 0x00, 0x00, 0x00, 0x00, 0x00, 0x3c
152: 0x03, 0x6c, 0x61, 0x62, 0x05, 0x69, 0x6e, 0x74
160: 0x72, 0x61, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
Received Router Advertisement with lifetime 0 sec
  0: 0x86, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
  8: 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
 16: 0x01, 0x01, 0x78, 0x2b, 0xcb, 0xb3, 0x6d, 0x53
```

</details>

<a id="command-244"></a>

<details>
<summary>test-ndisc-rs — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-rs
```

**Output:**

```text
/* test_timeout */
NDISC: Started IPv6 Router Solicitation client
NDISC: Sent Router Solicitation, next solicitation in 3s
backoff timeout interval  1 3.600s <= 3.724s <= 4.400s
NDISC: Sent Router Solicitation, next solicitation in 7s
backoff timeout interval  2 7.076s <= 7.513s <= 7.821s
NDISC: Sent Router Solicitation, next solicitation in 14s
backoff timeout interval  3 14.275s <= 14.571s <= 15.778s
/* test_rs_after_zero_lifetime_ra */
NDISC: Received Router Advertisement from fe80::1234:56ff:fe78:9abc: flags=0x00(none), preference=medium, lifetime=0
NDISC: Invoking callback for 'router' event.
NDISC: Sent Router Solicitation, next solicitation in 4s
/* test_rs_ifindex_mismatch */
send_ra: Sent RA with flag 0x00
NDISC: Received an ICMPv6 packet on interface 43, expected 42, ignoring.
NDISC: Stopping IPv6 Router Solicitation client
/* test_parse_rejects_nonzero_code */
NDISC: Received Router Advertisement with non-zero code, ignoring.
NDISC: Received Neighbor Advertisement with non-zero code, ignoring datagram.
NDISC: Received Redirect message with non-zero code, ignoring datagram.
```

</details>

<a id="command-245"></a>

<details>
<summary>test-net-naming-scheme — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-net-naming-scheme
```

**Output:**

```text
/* test_naming_scheme_conversions */
latest → v261
/* test_default_net_naming_scheme */
default → v261
```

</details>

<a id="command-246"></a>

<details>
<summary>test-netlink — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-netlink
```

**Output:**

```text
/* test_sock_diag_unix */
/* test_rtnl_set_link_name */
/* test_genl */
/* test_message_strv */
sd-netlink: message parse - overwriting repeated attribute
0 left in pipe. got reply: Success
/* test_async_destroy_callback */
link_handler2: got link info about lo
test_async_object_destroy: n_ref=2
/* test_netlink_call_async */
link_handler: got link info about lo
/* test_netlink_event_loop */
/* test_message_route */
/* test_message_address */
/* test_message_getlink */
/* test_message_newlink_bridge */
```

</details>

<a id="command-247"></a>

<details>
<summary>test-network — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-network
```

**Output:**

```text
/* test_dhcp_hostname_shorten_overlong */
/* test_manager_enumerate */
lo: Link UP
lo: Gained carrier
eth0: Link UP
eth0: Gained carrier
eth0: Gained IPv6LL
/* test_request_netlink_handler_detached */
filename:1: Failed to parse Table=, ignoring assignment: no-such-table
/* test_route_tables */
filename:1: Specified route table name and number pair conflicts with others, ignoring assignment: ddd:22222
filename:1: Route table name main is predefined for 254. Ignoring assignment: main:123
filename:1: Route table name default is predefined for 253. Ignoring assignment: default:333
filename:1: Route table name local is predefined for 255. Ignoring assignment: local:999
filename:1: Route table name for 253 is predefined (default). Ignoring assignment: xxx:253
filename:1: Route table name for 254 is predefined (main). Ignoring assignment: yyy:254
filename:1: Route table name local is predefined for 255. Ignoring assignment: local:255
filename:1: Route table name cannot be numeric. Ignoring assignment: 1234:321
filename:1: Route table name cannot be empty. Ignoring assignment: :567
filename:1: Failed to parse route table number 'foo', ignoring assignment: hoge:foo
filename:1: Failed to parse route table number '-888', ignoring assignment: aaa:-888
/* test_deserialize_in_addr */
```

</details>

<a id="command-248"></a>

<details>
<summary>test-network-generator — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-network-generator
```

**Output:**

```text
/* test_network_one(ip=dhcp6) */
/* test_network_one(ip=eth0:dhcp) */
Failed to parse IP address in ip=eth0:dhcp: Invalid argument
/* test_network_one(ip=eth0:dhcp:1530) */
Failed to parse IP address in ip=eth0:dhcp:1530: Invalid argument
/* test_network_one(ip=eth0:dhcp:1530:00:11:22:33:44:55) */
Failed to parse IP address in ip=eth0:dhcp:1530:00:11:22:33:44:55: Invalid argument
/* test_network_one(ip=10.99.37.44::10.99.10.1:255.255.0.0::eth0:off) */
/* test_network_two(ip=192.168.0.10:192.168.0.2:192.168.0.1:255.255.255.0:hogehoge:eth0:on:10.10.10.10:10.10.10.11, rd.route=10.1.2.3/16:10.0.2.3) */
Invalid MTU '10.10.10.10' for 'eth0': Invalid argument
/* test_network_two(ip=192.168.0.10:192.168.0.2:192.168.0.1:255.255.255.0:hogehoge:eth0:on, nameserver=10.1.2.3) */
/* test_network_two(ip=192.168.0.10:192.168.0.2:192.168.0.1:255.255.255.0:hogehoge:eth0:on:10.10.10.10:10.10.10.11, nameserver=10.1.2.3) */
/* test_network_two(ip=192.168.0.10:192.168.0.2:192.168.0.1:255.255.255.0:hogehoge:eth0:on:10.10.10.10:10.10.10.11, rd.peerdns=1) */
/* test_network_two(ip=192.168.0.10:192.168.0.2:192.168.0.1:255.255.255.0:hogehoge:eth0:on:10.10.10.10:10.10.10.11, bridge=bridge99:eth0,eth1) */
/* test_network_two(ip=::::hogehoge:BOOTIF:dhcp, BOOTIF=01-00:11:22:33:44:55) */
/* test_network_two(ip=::::hogehoge:BOOTIF:dhcp, BOOTIF=00:11:22:33:44:55) */
/* test_network_two(ip=::::hogehoge:BOOTIF:dhcp, BOOTIF=01-00-11-22-33-44-55) */
/* test_network_three(ip=::::hogehoge:BOOTIF:dhcp, BOOTIF=01-00:11:22:33:44:55, rd.bootif=1) */
/* test_network_three(ip=::::hogehoge:BOOTIF:dhcp, BOOTIF=01-00:11:22:33:44:55, rd.bootif=0) */
```

</details>

<a id="command-249"></a>

<details>
<summary>test-network-generator-conversion.sh — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-network-generator-conversion.sh</code>
- Environment: **E1**
- Prerequisites: The immutable installed shell entry is invoked via a temporary symlink beside its RPM-owned testdata, as required by dirname($0) lookup.
**Command and arguments:**

```sh
bash /tmp/tester/test-network-generator-conversion.sh
```

**Output:**

```text
+ set -o pipefail
+ [[ -n '' ]]
+ [[ -x /usr/lib/systemd/systemd-network-generator ]]
+ GENERATOR_BIN=/usr/lib/systemd/systemd-network-generator
+ unset NOTIFY_SOCKET
++ mktemp --directory --tmpdir test-network-generator-conversion.XXXXXX
+ WORK_DIR=/tmp/test-network-generator-conversion.oCTxg2
+ trap 'rm -rf '\''/tmp/test-network-generator-conversion.oCTxg2'\''' EXIT
Failed to parse kernel command line: Invalid argument
+ for cmdline in "${INVALID_COMMAND_LINES[@]}"
+ SYSTEMD_LOG_LEVEL=debug
+ SYSTEMD_PROC_CMDLINE=ip=:::::dhcp99:dhcp6:10.0.0.128:10.0.0.129:
+ /usr/lib/systemd/systemd-network-generator --root /tmp/test-network-generator-conversion.oCTxg2
Unexpected trailing colon in 'ip=:::::dhcp99:dhcp6:10.0.0.128:10.0.0.129:'.
+ SYSTEMD_PROC_CMDLINE='ip=:::::dhcp99:dhcp6:10.0.0.128:[fdef:c400:bd01:1096::bbbb]:'
Unexpected trailing colon in 'ip=:::::dhcp99:dhcp6:10.0.0.128:[fdef:c400:bd01:1096::bbbb]:'.
+ rm -rf /tmp/test-network-generator-conversion.oCTxg2
```

</details>

<a id="command-250"></a>

<details>
<summary>test-network-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-network-tables
```

**Output:**

```text
bond_ad_select: -22 → (null) → -22
bond_ad_select: -21 → (null) → -22
bond_ad_select: -20 → (null) → -22
bond_ad_select: -19 → (null) → -22
bond_ad_select: -18 → (null) → -22
bond_ad_select: -17 → (null) → -22
bond_ad_select: -16 → (null) → -22
bond_ad_select: -15 → (null) → -22
address_family: -9 → (null) → -22
address_family: -8 → (null) → -22
address_family: -7 → (null) → -22
address_family: -6 → (null) → -22
address_family: -5 → (null) → -22
address_family: -4 → (null) → -22
address_family: -3 → (null) → -22
address_family: -2 → (null) → -22
address_family: -1 → (null) → -22
address_family: 0 → no → 0
address_family: 1 → ipv4 → 1
address_family: 2 → ipv6 → 2
address_family: 3 → yes → 3
address_family: 4 → (null) → -22
```

</details>

<a id="command-251"></a>

<details>
<summary>test-networkd-address — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-address
```

**Output:**

```text
/* test_FORMAT_LIFETIME */
1358715289051 → "for 0" (expected "for 0")
18446744073709551615 → "forever" (expected "forever")
1358717289050 → "for 1s" (expected "n/a")
3173116289050 → "for 3w" (expected "n/a")
```

</details>

<a id="command-252"></a>

<details>
<summary>test-networkd-conf — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-conf
```

**Output:**

```text
/* test_config_parse_stacked_netdev */
filename:1: Invalid netdev name in VLAN=, ignoring assignment: invalid:name
filename:1: Invalid netdev name in VXLAN=, ignoring assignment: 321
filename:1: Cannot add NetDev 'foo' to network, ignoring assignment: File exists
/* test_config_parse_multipath_route */
filename:1: Failed to store multipath route, ignoring assignment: File exists
filename:1: Not a valid MAC address, ignoring: hogehoge
filename:1: Not a valid MAC address, ignoring: aaaa
/* test_config_parse_duid_rawdata */
filename:1: Invalid length - DUID byte: 000, ignoring assignment: 000:11:22.
filename:1: Invalid length - DUID byte: 111, ignoring assignment: 00:111:22.
filename:1: Invalid length - DUID byte: abcdef, ignoring assignment: abcdef.
filename:1: Max DUID length exceeded, ignoring assignment: 00:01:02:03:04:05:06:07:08:09:0a:0b:0c:0d:0e:0f:10:11:12:13:14:15:16:17:18:19:1a:1b:1c:1d:1e:1f:20:21:22:23:24:25:26:27:28:29:2a:2b:2c:2d:2e:2f:30:31:32:33:34:35:36:37:38:39:3a:3b:3c:3d:3e:3f:40:41:42:43:44:45:46:47:48:49:4a:4b:4c:4d:4e:4f:50:51:52:53:54:55:56:57:58:59:5a:5b:5c:5d:5e:5f:60:61:62:63:64:65:66:67:68:69:6a:6b:6c:6d:6e:6f:70:71:72:73:74:75:76:77:78:79:7a:7b:7c:7d:7e:7f:80.
/* test_config_parse_duid_type */
filename:1: Failed to extract DUID type from '', ignoring.
filename:1: Invalid syntax, ignoring: vendor:2000-01-01 00:00:00 UTC
filename:1: Invalid syntax, ignoring: link-layer:2000-01-01 00:00:00 UTC
filename:1: Invalid syntax, ignoring: uuid:2000-01-01 00:00:00 UTC
filename:1: Failed to parse DUID type 'foo', ignoring.
```

</details>

<a id="command-253"></a>

<details>
<summary>test-networkd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-util
```

**Output:**

```text
/* test_network_config_state_to_string_alloc */
1 → requesting
2 → configuring
4 → configured
8 → marked
16 → removing
4294967295 → requesting,configuring,configured,marked,removing
```

</details>

<a id="command-254"></a>

<details>
<summary>test-notify-recv — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-notify-recv
```

**Output:**

```text
/* test_notify_socket_prepare */
Successfully forked off '(test-notify-recv-child)' as PID 1950.
Skipping PR_SET_MM, as we don't have privileges.
Notify message sent to '@16645695843369923282': "FIRST_MESSAGE=1"
Received message: FIRST_MESSAGE=1
Notify message sent to '@16645695843369923282': "SECOND_MESSAGE=1\nADDITIONAL_DATA=hoge"
Received message: SECOND_MESSAGE=1, ADDITIONAL_DATA=hoge
Closing set fd 8 (/dev/null)
Closing set fd 7 (/tmp)
```

</details>

<a id="command-255"></a>

<details>
<summary>test-nspawn-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-nspawn-tables
```

**Output:**

```text
resolv_conf_mode: -22 → (null) → -22
resolv_conf_mode: -21 → (null) → -22
resolv_conf_mode: -20 → (null) → -22
resolv_conf_mode: -19 → (null) → -22
resolv_conf_mode: -18 → (null) → -22
resolv_conf_mode: -17 → (null) → -22
resolv_conf_mode: -16 → (null) → -22
resolv_conf_mode: -15 → (null) → -22
timezone_mode: -7 → (null) → -22
timezone_mode: -6 → (null) → -22
timezone_mode: -5 → (null) → -22
timezone_mode: -4 → (null) → -22
timezone_mode: -3 → (null) → -22
timezone_mode: -2 → (null) → -22
timezone_mode: -1 → (null) → -22
timezone_mode: 0 → off → 0
timezone_mode: 1 → copy → 1
timezone_mode: 2 → bind → 2
timezone_mode: 3 → symlink → 3
timezone_mode: 4 → delete → 4
timezone_mode: 5 → auto → 5
timezone_mode: 6 → (null) → -22
```

</details>

<a id="command-257"></a>

<details>
<summary>test-nss-hosts — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-nss-hosts
```

**Output:**

```text
Loaded shared library 'libseccomp.so.2' via dlopen().
Successfully forked off '(with-seccomp)' as PID 1959.
Skipping PR_SET_MM, as we don't have privileges.
System call osf_sigprocmask is not known, ignoring.
Failed to add rule for system call oldolduname() / -10036, ignoring: Numerical argument out of domain
Failed to add rule for system call sigprocmask() / -10057, ignoring: Numerical argument out of domain
Failed to add rule for system call olduname() / -10038, ignoring: Numerical argument out of domain
======== myhostname ========
```

</details>

<a id="command-258"></a>

<details>
<summary>test-nss-users — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-nss-users
```

**Output:**

```text
======== systemd ========
_nss_systemd_getpwnam_r("root") → status=NSS_STATUS_SUCCESS
                   errno=999/999
        "root" / 0:0
        passwd="x"
        gecos="Super User"
        dir="/root"
        shell="/bin/bash"
```

</details>

<a id="command-259"></a>

<details>
<summary>test-nulstr-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-nulstr-util
```

**Output:**

```text
/* test_strv_make_nulstr_binary */
/* test_set_make_nulstr */
/* test_strv_make_nulstr */
/* test_strv_make_nulstr_one */
/* test_strv_parse_nulstr_full */
/* test_strv_split_nulstr */
```

</details>

<a id="command-260"></a>

<details>
<summary>test-oci-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-oci-util
```

**Output:**

```text
/* test_oci_ref_parse */
/* test_oci_registry_is_valid */
/* test_urlescape */
```

</details>

<a id="command-261"></a>

<details>
<summary>test-offline-passwd — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-offline-passwd
```

**Output:**

```text
/* test_resolve_one("root") */
Reading passwd entries from /etc/passwd...
name_to_uid_offline: root → 0: Success
Reading group entries from /etc/group...
name_to_gid_offline: root → 0: Success
```

</details>

<a id="command-263"></a>

<details>
<summary>test-open-file — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-open-file
```

**Output:**

```text
/* test_open_file_to_string */
/* test_open_file_parse */
```

</details>

<a id="command-264"></a>

<details>
<summary>test-options — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-options
```

**Output:**

```text
/* test_option_empty_long_name */
/* test_option_invalid_one(arg0, --=foo) */
test-options: unrecognized option '--'
/* test_option_invalid_one(arg0, --=) */
o optional1: ARG=(null)
h help: (null)=(null)
o optional1: ARG=optarg4
r required1: ARG=reqarg6
/* test_option_parse_one(arg0, -h, --help2, --version2, string1) */
h help2: (null)=(null)
  version2: (null)=(null)
/* test_option_parse_one(arg0, -h, --help3, --version3, string1) */
h help3: (null)=(null)
  version3: (null)=(null)
```

</details>

<a id="command-265"></a>

<details>
<summary>test-ordered-set — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ordered-set
```

**Output:**

```text
/* test_set_put_string_set */
/* test_set_put */
/* test_set_free_with_hash_ops */
/* test_set_steal_first */
BAR=1 22 333 11 33
FOO=1 22 333
SET=1 22 333
```

</details>

<a id="command-266"></a>

<details>
<summary>test-os-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-os-util
```

**Output:**

```text
/* test_os_release_support_ended */
Failed to convert SUPPORT_END= time from os-release file, ignoring: Numerical result out of range
Host is supported: yes
/* test_load_os_release_pairs */
/* test_parse_extension_release */
Checking for /usr/lib/extension-release.d/extension-release.test: Success
ID: the-id VERSION_ID: the-version-id
Checking for /etc/extension-release.d/extension-release.tester: Success
FOOBAR: (null)
/* test_parse_os_release */
ID: openruyi
ID: (null)
ID: the-id NAME: the-name
/* test_path_is_os_tree */
```

</details>

<a id="command-267"></a>

<details>
<summary>test-osc-context — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-osc-context
```

**Output:**

```text
/* test_osc */
boot
container
vm
chpriv → root
0000  1b 5d 33 30 30 38 3b 73  74 61 72 74 3d 30 65 37  .]3008;start=0e7
0010  31 64 63 32 35 39 61 66  38 34 32 62 61 61 32 62  1dc259af842baa2b
0020  31 65 64 63 30 36 61 65  33 65 35 63 30 3b 75 73  1edc06ae3e5c0;us
0080  64 3d 35 37 32 66 63 39  35 36 61 30 61 37 34 35  d=572fc956a0a745
0090  62 35 61 30 63 31 35 35  31 33 39 64 30 36 65 35  b5a0c155139d06e5
00a0  32 62 3b 70 69 64 3d 31  39 37 31 3b 70 69 64 66  2b;pid=1971;pidf
00b0  64 69 64 3d 32 30 33 30  37 34 31 3b 63 6f 6d 6d  did=2030741;comm
00c0  3d 74 65 73 74 2d 6f 73  63 2d 63 6f 6e 74 65 78  =test-osc-contex
00d0  74 3b 73 65 72 76 69 63  65 6e 61 6d 65 3d 67 65  t;servicename=ge
00e0  74 74 79 40 74 74 79 31  2e 73 65 72 76 69 63 65  tty@tty1.service
00f0  3b 69 6e 76 6f 63 61 74  69 6f 6e 69 64 3d 37 63  ;invocationid=7c
0100  33 35 38 31 62 30 31 62  65 39 34 65 36 30 61 65  3581b01be94e60ae
0110  63 33 64 62 35 66 33 36  35 32 35 36 63 30 3b 74  c3db5f365256c0;t
0120  79 70 65 3d 73 65 72 76  69 63 65 1b 5c           ype=service.\   
0000  1b 5d 33 30 30 38 3b 65  6e 64 3d 34 38 36 39 37  .]3008;end=48697
0010  31 36 34 37 34 34 32 34  64 32 33 39 65 66 37 38  16474424d239ef78
0020  64 39 34 66 31 61 65 35  34 35 62 1b 5c           d94f1ae545b.\
```

</details>

<a id="command-268"></a>

<details>
<summary>test-parse-argument — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-argument
```

**Output:**

```text
/* test_parse_background_argument */
Invalid --background= argument: 42;
Invalid --background= argument: ;42
Invalid --background= argument: 4;;2
Invalid --background= argument: 4a2
/* test_parse_signal_argument */
/* test_parse_path_argument */
/* test_parse_json_argument */
54     SIGRTMIN+20
55     SIGRTMIN+21
56     SIGRTMIN+22
57     SIGRTMIN+23
58     SIGRTMIN+24
59     SIGRTMIN+25
60     SIGRTMIN+26
61     SIGRTMIN+27
62     SIGRTMIN+28
63     SIGRTMIN+29
64     SIGRTMIN+30
pretty
short
off
```

</details>

<a id="command-269"></a>

<details>
<summary>test-parse-helpers — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-helpers
```

**Output:**

```text
/* test_path_simplify_and_warn */
Foobar== path has invalid length (0 bytes), ignoring.
Foobar== path has invalid length (0 bytes).
Foobar== path is not normalized, ignoring: /foo/../bar
Foobar== path is not normalized: /foo/../bar
Foobar== path is below API VFS, ignoring: /proc/self/fd
Foobar== path is below API VFS, refusing: /proc/self/fd
Foobar== path is not absolute, ignoring: aaaa
test_valid_item: "1-65535" ok
test_valid_item: "ipv4:tcp" ok
test_valid_item: "ipv4:udp" ok
test_valid_item: "ipv6:tcp" ok
test_valid_item: "ipv6:udp" ok
test_valid_item: "ipv4:6666" ok
test_valid_item: "ipv6:6666" ok
test_valid_item: "tcp:6666" ok
test_valid_item: "udp:6666" ok
test_valid_item: "ipv4:tcp:6666" ok
test_valid_item: "ipv6:tcp:6666" ok
test_valid_item: "ipv6:udp:6666-6667" ok
test_valid_item: "ipv6:tcp:any" ok
test_valid_item: "ipv6:tcp:0" ok
```

</details>

<a id="command-272"></a>

<details>
<summary>test-path-lookup — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-path-lookup
```

**Output:**

```text
/* test_generator_binary_paths */
Generators dirs (system):
        /run/systemd/system-generators
        /etc/systemd/system-generators
        /usr/local/lib/systemd/system-generators
        /usr/lib/systemd/system-generators
Environment generators dirs (system):
        /run/systemd/system-environment-generators
	/usr/local/lib/systemd/user
	/usr/lib/systemd/user
	/tmp/tester/run/systemd/generator.late
Looking for unit files in (higher priority first):
	/tmp/test-path-lookup.XCtOlhu/systemd-unit-path
	/etc/systemd/user
	/run/systemd/user
	/usr/local/share/systemd/user
	/usr/share/systemd/user
	/tmp/test-path-lookup.XotpUTg/systemd-unit-path
```

</details>

<a id="command-273"></a>

<details>
<summary>test-path-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-path-util
```

**Output:**

```text
/* test_path_implies_directory */
/* test_print_MAX */
PATH_MAX=4096
FILENAME_MAX=4096
NAME_MAX=255
/* test_path_glob_can_match */
test_path_glob_can_match_one(/foo/hoge/aaa, /foo/hoge/aaa/bbb, (null))
test_path_glob_can_match_one(/foo/hoge/aaa, /foo/hoge/aaa, /foo/hoge/aaa)
/* test_is_path */
/* test_path_is_normalized */
/* test_path */
/* test_print_paths */
default system PATH: /usr/local/bin:/usr/bin
default user PATH: /usr/local/bin:/usr/bin
/bin/sh
/usr/lib/systemd/tests/unit-tests/test-path-util
/usr/bin/sh
/tmp/test-BcTad0
```

</details>

<a id="command-275"></a>

<details>
<summary>test-percent-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-percent-util
```

**Output:**

```text
/* test_scale */
0% → 0 → 0%
1% → 42949673 → 1%
2% → 85899346 → 2%
3% → 128849019 → 3%
4% → 171798692 → 4%
5% → 214748365 → 5%
6% → 257698038 → 6%
9993‱ → 4291960818 → 9993‱
9994‱ → 4292390315 → 9994‱
9995‱ → 4292819811 → 9995‱
9996‱ → 4293249308 → 9996‱
9997‱ → 4293678805 → 9997‱
9998‱ → 4294108302 → 9998‱
9999‱ → 4294537798 → 9999‱
10000‱ → 4294967295 → 10000‱
/* test_parse_permyriad_unbounded */
/* test_parse_permyriad */
/* test_parse_permille_unbounded */
/* test_parse_permille */
/* test_parse_percent_unbounded */
/* test_parse_percent */
```

</details>

<a id="command-276"></a>

<details>
<summary>test-pidfd-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pidfd-util
```

**Output:**

```text
/* test_pidfd_info_mask_is_supported */
PIDFD_INFO_PID, PIDFD_INFO_CREDS, and PIDFD_INFO_CGROUPID are supported.
PIDFD_INFO_EXIT is supported.
PIDFD_INFO_COREDUMP is supported.
PIDFD_INFO_SUPPORTED_MASK is supported.
PIDFD_INFO_COREDUMP_SIGNAL is supported.
PIDFD_INFO_COREDUMP_CODE is supported.
/* test_pidfd_get_inode_id_self_cached_pidns */
/* test_pidfd_get_inode_id_self_cached */
pid=2012
pidfdid=2030755
```

</details>

<a id="command-277"></a>

<details>
<summary>test-pidref — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pidref
```

**Output:**

```text
/* test_pidref_wait_for_terminate_timeout */
Successfully forked off '(test-pidref-wait-timeout)' as PID 2017.
Successfully forked off '(test-pidref-wait-timeout-expired)' as PID 2018.
Skipping PR_SET_MM, as we don't have privileges.
/* test_pidref_is_remote */
/* test_pidref_is_automatic */
/* test_pidref_verify */
/* test_pidref_done_sigkill_wait */
Successfully forked off '(test-pidref-kill-and-sigcont)' as PID 2021.
/* test_pidref_kill */
Successfully forked off '(test-pidref-kill)' as PID 2022.
/* test_pidref_new_from_pid */
/* test_pidref_dup */
/* test_pidref_copy */
/* test_pidref_is_self */
/* test_pidref_set_pidfd */
/* test_pidref_set_pidstr */
/* test_pidref_set_self */
/* test_pidref_set_pid */
/* test_pidref_equal */
/* test_pidref_is_set */
```

</details>

<a id="command-278"></a>

<details>
<summary>test-pkcs7-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pkcs7-util
```

**Output:**

```text
/* test_pkcs7_extract_signers */
```

</details>

<a id="command-279"></a>

<details>
<summary>test-plymouth-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-plymouth-util
```

**Output:**

```text
/* test_build_password_packet */
```

</details>

<a id="command-281"></a>

<details>
<summary>test-pretty-print — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-pretty-print
```

**Output:**

```text
/* test_print_separator */
/* test_red_green_cross_check_mark */
/* test_cat_files */
Failed to chase '/no/such/file': No such file or directory
/* test_terminal_urlify */
/* test_draw_cylon */

yea: <✓>
nay: <✗>
✗ → ✓ → ✗ → ✓
# /tmp/test-cat-files-zbWlDo/masked.conf is a mask.
Hey, consider visiting the systemd homepage right now! It is very good!
Or click on this link to your /etc/fstab to have a look at it!
```

</details>

<a id="command-282"></a>

<details>
<summary>test-printf — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-printf
```

**Output:**

```text
/* test_parse_printf_format */
/* test_parse_printf_format_one(%d) */
types[0]=0, expected[0]=0
/* test_parse_printf_format_one(%i) */
/* test_parse_printf_format_one(%o) */
/* test_parse_printf_format_one(%u) */
types[0]=1, expected[0]=1
types[1]=3, expected[1]=3
types[2]=2, expected[2]=2
types[3]=4, expected[3]=4
types[4]=5, expected[4]=5
types[5]=2048, expected[5]=2048
/* test_parse_printf_format_one(%03d%-05d%+i%hhu%hu%hx%lx) */
types[1]=0, expected[1]=0
types[2]=0, expected[2]=0
types[3]=1, expected[3]=1
types[4]=1024, expected[4]=1024
types[5]=1024, expected[5]=1024
types[6]=512, expected[6]=512
```

</details>

<a id="command-283"></a>

<details>
<summary>test-prioq — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-prioq
```

**Output:**

```text
/* test_struct */
/* test_unsigned */
```

</details>

<a id="command-284"></a>

<details>
<summary>test-proc-cmdline — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-proc-cmdline
```

**Output:**

```text
/* test_proc_cmdline_filter_pid1_args */
/* test_proc_cmdline_key_startswith */
/* test_proc_cmdline_key_streq */
/* test_proc_cmdline_get_key_many */
/* test_proc_cmdline_get_bool */
/* test_proc_cmdline_get_key */
/* test_proc_cmdline_given */
/* test_proc_cmdline_given_one (flip: no) */
/* test_proc_cmdline_given_one (flip: yes) */
parse_item_given: option <foo_bar> = <quux>
parse_item_given: option <wuff-piep> = <tuet >
parse_item_given: option <zumm> = <n/a>
parse_item_given: option <space> = <x y z>
parse_item_given: option <miepf> = <uuu>
parse_item_given: option <rd.zumm> = <n/a>
/* test_proc_cmdline_override */
/* test_proc_cmdline_parse */
kernel cmdline option <hoge> = <n/a>
```

</details>

<a id="command-285"></a>

<details>
<summary>test-process-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-process-util
```

**Output:**

```text
/* test_execvp_safe */
/* test_invoked_as */
/* test_getenv_for_pid */
/* test_pidref_from_same_root_fs */
PID1 and us have the same rootfs: yes
/* test_pid_get_start_time */
our starttime: 1358720000000
child starttime: 1358720010000
      "/usr/lib/systemd/tests/unit-tests/test-process-util"
/* test_pid_get_comm */
/* test_pid_get_comm_one */
PID2039 comm: 'test-process-ut'
PID2039 cmdline: ''
PID2039 cmdline truncated to 8: '/usr/li…'
PID2039 cmdline truncated to 1: '…'
PID2039 PPID: 2
PID2039 exe: '/usr/lib/systemd/tests/unit-tests/test-process-util'
PID2039 UID: 0
PID2039 GID: 0
PID2039 strlen(environ): 534
PID2039 $PATH: '/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin'
```

</details>

<a id="command-287"></a>

<details>
<summary>test-progress-bar — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-progress-bar
```

**Output:**

```text
/* test_progress_bar */
Sleeping for 1s...Done.
```

</details>

<a id="command-288"></a>

<details>
<summary>test-psi-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-psi-util
```

**Output:**

```text
/* test_read_mem_pressure */
```

</details>

<a id="command-289"></a>

<details>
<summary>test-qmp-client — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-qmp-client
```

**Output:**

```text
/* test_qmp_schema_has_member */
/* test_qmp_invoke_slot_cancel */
json-stream: Sending message: {"execute":"qmp_capabilities","id":1}
mock: Scheduling fiber
mock: json-stream: Sending message: {"QMP":{"version":{"qemu":{"micro":0,"minor":2,"major":9}},"capabilities":["oob"]}}
mock: Fiber suspended execution
client: Scheduling fiber
client: json-stream: Sending message: {"execute":"query-status","id":2}
mock: json-stream: Sending message: {"event":"STOP","timestamp":{"seconds":1234,"microseconds":5678}}
json-stream: Received message: {"return":{},"id":3}
client: json-stream: Sending message: {"execute":"cont","id":4}
client: Fiber suspended execution
json-stream: Received message: {"event":"STOP","timestamp":{"seconds":1234,"microseconds":5678}}
mock: json-stream: Received message: {"execute":"cont","id":4}
mock: json-stream: Sending message: {"return":{},"id":4}
mock: Fiber finished executing
json-stream: Received message: {"return":{},"id":4}
client: Fiber finished executing
```

</details>

<a id="command-292"></a>

<details>
<summary>test-random-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-random-util
```

**Output:**

```text
/* test_random_u64_range */
/* test_random_u64_range_one(1) */
00: 100000 (z²=0.000)                             x
/* test_random_u64_range_one(2) */
00: 50190 (z²=1.444)                             x
01: 49810 (z²=1.444)                            x
/* test_random_u64_range_one(3) */
00: 33285 (z²=0.105)                            x
0000  c2 09                                             ..              
0000  fa 7d 3e                                          .}>             
0000  77 5e e6 ea                                       w^..            
0000  64 43 b0 11 48                                    dC..H           
0000  bd 0a 31 ff aa a5                                 ..1...          
0000  38 c4 8f a8 3f e6 8e                              8...?..         
0000  bf 41 f7 25 6b 40 d0 ab                           .A.%k@..        
0000  21 8a 96 76 18 03 0c 86  a6                       !..v.....       
0000  8b 65 4e eb 8c ea 45 eb  0a ec                    .eN...E...      
0000  a4 0b 7f 66 14 8a d5 fc  4a 26 5f                 ...f....J&_     
0000  7f 45 45 77 75 20 4d f8  73 ad ff fd              .EEwu M.s...    
0000  47 65 a5 2e 9e 40 48 5c  d4 00 1b 42 4c           Ge...@H\...BL   
0000  55 c3 dc e5 37 d8 df c0  7c d3 8c df f6 a9        U...7...|.....  
0000  94 52 34 a9 60 1f 66 ec  6f 58 86 27 b5 dd 72     .R4.`.f.oX.'..r
```

</details>

<a id="command-293"></a>

<details>
<summary>test-ratelimit — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-ratelimit
```

**Output:**

```text
/* test_ratelimit_num_dropped */
/* test_ratelimit_below */
```

</details>

<a id="command-294"></a>

<details>
<summary>test-raw-clone — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-raw-clone
```

**Output:**

```text
/* test_raw_clone */
before clone: getpid()→2072
raw_clone: 2073 getpid()→2072 getpid()→2072
raw_clone: 0 getpid()→2073 getpid()→2073
```

</details>

<a id="command-295"></a>

<details>
<summary>test-recovery-key — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-recovery-key
```

**Output:**

```text
/* test_normalize_recovery_key */
/* test_decode_modhex_char */
/* test_make_recovery_key */
```

</details>

<a id="command-297"></a>

<details>
<summary>test-replace-var — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-replace-var
```

**Output:**

```text
/* test_strreplace */
/* test_replace_var */
ABCFFFFABCFFFFABC
@@@foobar@xyz<<<HALLO>>>foobar@test@@testtest<<<TEST>>>...@@@
```

</details>

<a id="command-299"></a>

<details>
<summary>test-resolve — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolve
```

**Output:**

```text
74.86.3.208:0
canonical name: www.heise.de
52.200.142.250:80
34.235.198.240:80
canonical name: n/a
Host: web.heise.de — Serv: http
```

</details>

<a id="command-300"></a>

<details>
<summary>test-resolve-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolve-tables
```

**Output:**

```text
dns_protocol: -22 → (null) → -22
dns_protocol: -21 → (null) → -22
dns_protocol: -20 → (null) → -22
dns_protocol: -19 → (null) → -22
dns_protocol: -18 → (null) → -22
dns_protocol: -17 → (null) → -22
dns_protocol: -16 → (null) → -22
dns_protocol: -15 → (null) → -22
AVC         valid_query is_valid_rr may_redirect wildcard 
DOA         valid_query is_valid_rr may_redirect wildcard 
AMTRELAY    valid_query is_valid_rr may_redirect wildcard 
RESINFO     valid_query is_valid_rr may_redirect wildcard 
TA          valid_query is_valid_rr may_redirect wildcard 
DLV         valid_query is_valid_rr may_redirect wildcard 
/* DNS_CLASS */
IN          is_valid_rr 
ANY         is_pseudo 

          ...
dns_type: 32768 → TA → 32768
dns_type: 32769 → DLV → 32769
dns_type: 32770 → (null) → -22
```

</details>

<a id="command-301"></a>

<details>
<summary>test-resolved-etc-hosts — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-etc-hosts
```

**Output:**

```text
/* test_parse_file */
/* test_parse_etc_hosts */
/etc/hosts:4: hostname "bad-dash-" is not valid, ignoring.
/etc/hosts:4: hostname "-bad-dash" is not valid, ignoring.
/etc/hosts:4: hostname "-bad-dash.bad-" is not valid, ignoring.
/etc/hosts:4: line is missing any valid hostnames
/etc/hosts:5: line is missing any valid hostnames
/etc/hosts:10: address '1.2.3' is invalid, ignoring: Invalid argument
/etc/hosts:11: address '1.2.3.4.5' is invalid, ignoring: Invalid argument
/etc/hosts:12: address '1::2::3' is invalid, ignoring: Invalid argument
/* test_parse_etc_hosts_system */
```

</details>

<a id="command-302"></a>

<details>
<summary>test-resolved-link — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-link
```

**Output:**

```text
/* test_link_allocate_scopes_mdns_ipv6 */
New scope on link (null), protocol dns, family *, origin link, delegate n/a
New scope on link (null), protocol mdns, family AF_INET6, origin link, delegate n/a
/* test_link_allocate_scopes_mdns_ipv4 */
New scope on link (null), protocol mdns, family AF_INET, origin link, delegate n/a
/* test_link_allocate_scopes_llmnr_ipv6 */
New scope on link (null), protocol llmnr, family AF_INET6, origin link, delegate n/a
/* test_link_allocate_scopes_llmnr_ipv4 */
New scope on link (null), protocol llmnr, family AF_INET, origin link, delegate n/a
/* test_link_allocate_scopes_unicast */
/* test_link_allocate_scopes_resets_manager_dns_server */
/* test_link_find_address */
/* test_link_relevant */
/* test_link_process_rtnl */
/* test_link_new */
```

</details>

<a id="command-303"></a>

<details>
<summary>test-resolved-manager — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-manager
```

**Output:**

```text
/* test_manager_recv_nothing_to_read */
```

</details>

<a id="command-304"></a>

<details>
<summary>test-resolved-packet — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-packet
```

**Output:**

```text
/* test_naptr */
/* test_dns_packet_new */
dns_packet_new: 0 → 3920
dns_packet_new: 1 → 3920
dns_packet_new: 2 → 3920
dns_packet_new: 3 → 3920
dns_packet_new: 4 → 3920
dns_packet_new: 5 → 3920
dns_packet_new: 65532 → 65535
dns_packet_new: 65533 → 65535
dns_packet_new: 65534 → 65535
dns_packet_new: 65535 → 65535
Requested packet data size too big: 65536
20 10 "S" "SIP+D2T" "" _sip._tcp.pstn.ie1-tnx.twilio.com.
10 10 "S" "SIP+D2U" "" _sip._udp.pstn.us2-tnx.twilio.com.
20 10 "S" "SIPS+D2T" "" _sips._tcp.pstn.us1-tnx.twilio.com.
10 10 "S" "SIP+D2U" "" _sip._udp.pstn.ie1-tnx.twilio.com.
20 10 "S" "SIP+D2T" "" _sip._tcp.pstn.us2-tnx.twilio.com.
20 10 "S" "SIPS+D2T" "" _sips._tcp.pstn.us2-tnx.twilio.com.
20 10 "S" "SIPS+D2T" "" _sips._tcp.pstn.ie1-tnx.twilio.com.
10 10 "S" "SIP+D2U" "" _sip._udp.pstn.us1-tnx.twilio.com.
20 10 "S" "SIP+D2T" "" _sip._tcp.pstn.us1-tnx.twilio.com.
```

</details>

<a id="command-305"></a>

<details>
<summary>test-resolved-stream — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-stream
```

**Output:**

```text
Successfully forked off '(usernstest)' as PID 2088.
Skipping PR_SET_MM, as we don't have privileges.
'(usernstest)' succeeded.
test-resolved-stream: Started TCP test
test-resolved-stream: A record
test-resolved-stream: AAAA record
test-resolved-stream: A + AAAA record
test-resolved-stream: Finished TCP test
test-resolved-stream: Started TLS test
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Successfully forked off '(test-resolved-stream-tls-openssl)' as PID 2093.
PR_SET_MM_ARG_START failed: Operation not permitted
Loaded shared library 'libcrypto.so.4' via dlopen().
Loaded shared library 'libssl.so.4' via dlopen().
test-resolved-stream: Finished TLS test
```

</details>

<a id="command-306"></a>

<details>
<summary>test-rlimit-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-rlimit-util
```

**Output:**

```text
/* test_pid_getrlimit */
/* test_setrlimit */
/* test_rlimit_to_string_all */
0 = CPU
1 = FSIZE
2 = DATA
3 = STACK
4 = CORE
5 = RSS
6 = NPROC
7 = NOFILE
8 = MEMLOCK
9 = AS
10 = LOCKS
11 = SIGPENDING
12 = MSGQUEUE
13 = NICE
14 = RTPRIO
15 = RTTIME
/* test_rlimit_from_string_harder */
/* test_rlimit_from_string */
/* test_rlimit_parse_format */
```

</details>

<a id="command-307"></a>

<details>
<summary>test-rm-rf — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-rm-rf
```

**Output:**

```text
/* test_rm_rf_dangling_symlink */
/* test_rm_rf_chmod */
Successfully forked off '(setresuid)' as PID 2112.
Skipping PR_SET_MM, as we don't have privileges.
'(setresuid)' succeeded.
```

</details>

<a id="command-308"></a>

<details>
<summary>test-sbat — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sbat
```

**Output:**

```text
/* test_STUB_SBAT */
---SBAT-----------&<-----------------------------------------
sbat,1,SBAT Version,sbat,1,https://github.com/rhboot/shim/blob/main/SBAT.md
systemd-stub,1,The systemd Developers,systemd,262,https://systemd.io/
systemd-stub.openruyi,1,openRuyi,systemd,262.2,https://openruyi.cn
------------------>&-----------------------------------------
/* test_BOOT_SBAT */
systemd-boot,1,The systemd Developers,systemd,262,https://systemd.io/
systemd-boot.openruyi,1,openRuyi,systemd,262.2,https://openruyi.cn
```

</details>

<a id="command-309"></a>

<details>
<summary>test-sched-prio — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sched-prio
```

**Output:**

```text
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_bad.service:7: CPU scheduling priority is out of range, ignoring: -1
/usr/lib/systemd/tests/testdata/test-sched-prio/sched_rr_bad.service:8: CPU scheduling priority is out of range, ignoring: 100
```

</details>

<a id="command-310"></a>

<details>
<summary>test-sd-device — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device
```

**Output:**

```text
/* test_device_add_property */
/* test_devname_from_devnum */
/* test_sd_device_new_from_path */
/* test_sd_device_new_from_nulstr_invalid_typed_property */
/* test_sd_device_new_from_nulstr_invalid_required_property */
/* test_sd_device_new_from_nulstr_invalid_property_key */
/* test_sd_device_new_from_nulstr_invalid_property */
/* test_sd_device_new_from_nulstr */
test_sd_device_one(/sys/devices/virtual/vc/vcsu4)
test_sd_device_one(/sys/devices/virtual/vc/vcsu5)
test_sd_device_one(/sys/devices/virtual/vc/vcsu6)
test_sd_device_one(/sys/devices/virtual/vtconsole/vtcon0)
test_sd_device_one(/sys/devices/virtual/workqueue/blkcg_punt_bio)
test_sd_device_one(/sys/devices/virtual/workqueue/nvme-auth-wq)
test_sd_device_one(/sys/devices/virtual/workqueue/nvme-delete-wq)
test_sd_device_one(/sys/devices/virtual/workqueue/nvme-reset-wq)
test_sd_device_one(/sys/devices/virtual/workqueue/nvme-wq)
test_sd_device_one(/sys/devices/virtual/workqueue/scsi_tmf_0)
test_sd_device_one(/sys/devices/virtual/workqueue/ttyS-serial_8250)
test_sd_device_one(/sys/devices/virtual/workqueue/ttySIF-sifive-serial)
test_sd_device_one(/sys/devices/virtual/workqueue/writeback)
/* test_mdio_bus */
```

</details>

<a id="command-312"></a>

<details>
<summary>test-sd-device-thread — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device-thread
```

**Output:**

```text
DEVPATH=/devices/virtual/net/lo
INTERFACE=lo
IFINDEX=1
SUBSYSTEM=net
```

</details>

<a id="command-313"></a>

<details>
<summary>test-sd-hwdb — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-hwdb
```

**Output:**

```text
Trying to open "/etc/systemd/hwdb/hwdb.bin"...
Trying to open "/etc/udev/hwdb.bin"...
=== trie on-disk ===
tool version:          262
file size:        13884709 bytes
header size             80 bytes
strings            2901901 bytes
nodes             10982728 bytes
B: "KEYBOARD_KEY_d8" → "screenlock"
B: "KEYBOARD_KEY_d9" → "touchpad_toggle"
B: "KEYBOARD_KEY_ed" → "media"
/* test_failed_enumerate */
Assertion 'ret_value' failed at src/libsystemd/sd-hwdb/sd-hwdb.c:530, function sd_hwdb_enumerate(), ignoring.
Assertion 'ret_key' failed at src/libsystemd/sd-hwdb/sd-hwdb.c:529, function sd_hwdb_enumerate(), ignoring.
```

</details>

<a id="command-314"></a>

<details>
<summary>test-sd-login — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-login
```

**Output:**

```text
sd_pid_get_session(0) → No data available
sd_pid_get_unit(0) → No data available
sd_pid_get_user_unit(0) → No data available
sd_pid_get_machine_name(0) → No data available
sd_pid_get_slice(0) → -.slice
sd_pid_get_user_slice(0) → No data available
sd_pid_get_owner_uid(0) → No data available
sd_pid_get_cgroup(0) → /
```

</details>

<a id="command-315"></a>

<details>
<summary>test-sd-path — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-path
```

**Output:**

```text
/* test_sd_path_lookup_strv */
00:
  /tmp
  /tmp/suffix
01:
  /var/tmp
71: "/etc/credstore.encrypted"
71: "/etc/credstore.encrypted/suffix"
72: "/etc/credstore.encrypted:/run/credstore.encrypted:/usr/local/lib/credstore.encrypted:/usr/lib/credstore.encrypted"
72: "/etc/credstore.encrypted/suffix:/run/credstore.encrypted/suffix:/usr/local/lib/credstore.encrypted/suffix:/usr/lib/credstore.encrypted/suffix"
73: "/tmp/tester/.config/credstore"
73: "/tmp/tester/.config/credstore/suffix"
74: "/tmp/tester/.config/credstore:/tmp/tester/run/credstore:/tmp/tester/.local/lib/credstore"
74: "/tmp/tester/.config/credstore/suffix:/tmp/tester/run/credstore/suffix:/tmp/tester/.local/lib/credstore/suffix"
75: "/tmp/tester/.config/credstore.encrypted"
75: "/tmp/tester/.config/credstore.encrypted/suffix"
76: "/tmp/tester/.config/credstore.encrypted:/tmp/tester/run/credstore.encrypted:/tmp/tester/.local/lib/credstore.encrypted"
76: "/tmp/tester/.config/credstore.encrypted/suffix:/tmp/tester/run/credstore.encrypted/suffix:/tmp/tester/.local/lib/credstore.encrypted/suffix"
77: "/tmp/tester"
77: "/tmp/tester/suffix"
```

</details>

<a id="command-317"></a>

<details>
<summary>test-secure-bits — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-secure-bits
```

**Output:**

```text
/* test_secure_bits_mix */
/* test_secure_bits_basic */
keep-caps keep-caps keep-caps = 0x10 = keep-caps
keep-caps noroot keep-caps = 0x11 = keep-caps noroot
noroot foo bar baz noroot = 0x1 = noroot
noroot "foo" "bar keep-caps = 0x1 = noroot
"noroot foo" bar keep-caps = 0x10 = keep-caps
keep-caps = 0x10 = keep-caps
keep-caps-locked = 0x20 = keep-caps-locked
no-setuid-fixup = 0x4 = no-setuid-fixup
no-setuid-fixup-locked = 0x8 = no-setuid-fixup-locked
noroot = 0x1 = noroot
noroot-locked = 0x2 = noroot-locked
no-cap-ambient-raise = 0x40 = no-cap-ambient-raise
no-cap-ambient-raise-locked = 0x80 = no-cap-ambient-raise-locked
exec-restrict-file = 0x100 = exec-restrict-file
exec-restrict-file-locked = 0x200 = exec-restrict-file-locked
exec-deny-interactive = 0x400 = exec-deny-interactive
exec-deny-interactive-locked = 0x800 = exec-deny-interactive-locked
keep-caps keep-caps-locked no-setuid-fixup no-setuid-fixup-locked noroot noroot-locked no-cap-ambient-raise no-cap-ambient-raise-locked exec-restrict-file exec-restrict-file-locked exec-deny-interactive exec-deny-interactive-locked = 0xfff = keep-caps keep-caps-locked no-setuid-fixup no-setuid-fixup-locked noroot noroot-locked no-cap-ambient-raise no-cap-ambient-raise-locked exec-restrict-file exec-restrict-file-locked exec-deny-interactive exec-deny-interactive-locked
```

</details>

<a id="command-318"></a>

<details>
<summary>test-selinux — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-selinux
```

**Output:**

```text
============ test_testing ==========
mac_selinux_use → no
============ test_loading ==========
mac_selinux_init → 0 0.00s (Success)
============ test_misc ==========
mac_selinux_get_our_label → -95, "(null)" (Operation not supported)
mac_selinux_create_label_from_exe → -95, "(null)" (Operation not supported)
mac_selinux_get_child_mls_label → -95, "(null)" (Operation not supported)
mac_selinux_get_peer_label → -95, "(null)" (Operation not supported)
============ test_create_file_prepare ==========
mac_selinux_create_file_prepare → 0 (Success)
============ test_cleanup ==========
mac_selinux_finish → 0.00s
```

</details>

<a id="command-319"></a>

<details>
<summary>test-serialize — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-serialize
```

**Output:**

```text
/* test_serialize_string_set */
/* test_serialize_string_set (/tmp/test-serialize.9YBRYN) */
/* test_serialize_item_base64mem */
/* test_serialize_item_base64mem (/tmp/test-serialize.Yeizib) */
/* test_serialize_item_hexmem */
/* test_serialize_item_hexmem (/tmp/test-serialize.x3jkno) */
/* test_serialize_environment */
/* test_serialize_environment (/tmp/test-env-util.XSbvPSx) */
/* test_serialize_strv (/tmp/test-serialize.B1fqdQ) */
Attempted to serialize overly long item 'strv4', refusing.
/* test_serialize_usec */
/* test_serialize_usec (/tmp/test-serialize.T2dBZn) */
/* test_serialize_item_escaped */
/* test_serialize_item_escaped (/tmp/test-serialize.VTUITN) */
Attempted to serialize overly long item 'a', refusing.
Attempted to serialize overly long item 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
/* test_serialize_item */
/* test_serialize_item (/tmp/test-serialize.mCd6Up) */
```

</details>

<a id="command-320"></a>

<details>
<summary>test-set — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-set
```

**Output:**

```text
/* test_set_to_strv */
/* test_set_fnmatch */
/* test_set_equal */
/* test_set_strjoin */
/* test_set_ensure_consume */
/* test_set_ensure_put */
Assertion '(*h)->hash_ops == (hash_ops ?: &trivial_hash_ops)' failed at src/basic/hashmap.c:846, function hashmap_base_ensure_allocated(). Aborting.
/* test_set_copy */
/* test_set_ensure_allocated */
/* test_set_put_strdupv */
/* test_set_put_strdup */
/* test_set_put_strndup */
/* test_set_put */
/* test_set_ensure_consume_value_destructor */
/* test_set_free_with_hash_ops */
/* test_set_steal_first */
```

</details>

<a id="command-321"></a>

<details>
<summary>test-set-disable-mempool — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-set-disable-mempool
```

**Output:**

```text
/* test_disable_mempool */
Testing with SYSTEMD_MEMPOOL=0
Testing with SYSTEMD_MEMPOOL=1
```

</details>

<a id="command-322"></a>

<details>
<summary>test-sha1 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sha1
```

**Output:**

```text
/* test_sha1 */
```

</details>

<a id="command-323"></a>

<details>
<summary>test-sha256 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sha256
```

**Output:**

```text
/* test_sha256 */
```

</details>

<a id="command-324"></a>

<details>
<summary>test-sigbus — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sigbus
```

**Output:**

```text

```

</details>

<a id="command-325"></a>

<details>
<summary>test-signal-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-signal-util
```

**Output:**

```text
/* test_pop_pending_signal */
/* test_ignore_signals */
/* test_block_signals */
/* test_signal_code_to_string */
/* test_signal_from_string */
/* test_rt_signals */
SIGRTMIN = (__libc_current_sigrtmin ()) = 34
SIGRTMAX = (__libc_current_sigrtmax ()) = 64
```

</details>

<a id="command-326"></a>

<details>
<summary>test-siphash24 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-siphash24
```

**Output:**

```text
/* test_short_hashes */
/* test_alignment */
```

</details>

<a id="command-327"></a>

<details>
<summary>test-sizeof — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sizeof
```

**Output:**

```text
dev_t → 64 bits, 8 byte alignment
ino_t → 64 bits, 8 byte alignment
rlim_t → 64 bits, 8 byte alignment
time_t → 64 bits, signed, 8 byte alignment
typeof(((struct timex *) 0)->freq) → 64 bits, signed, 8 byte alignment
typeof(function_pointer) → 64 bits, 8 byte alignment
void* → 64 bits, 8 byte alignment
char* → 64 bits, unsigned, 8 byte alignment
uid_t → 32 bits, unsigned, 4 byte alignment
gid_t → 32 bits, unsigned, 4 byte alignment
socklen_t → 32 bits, unsigned, 4 byte alignment
__cpu_mask → 64 bits, unsigned, 8 byte alignment
enum Enum → 32 bits, unsigned, 4 byte alignment
enum BigEnum → 32 bits, unsigned, 4 byte alignment
enum BigEnum2 → 64 bits, unsigned, 8 byte alignment
big_enum2_pos → 8
big_enum2_neg → 8
timeval: 16
timespec: 16
local variable: 0x3fd7cc3350
glibc function: 0x3f8d68d750
heap allocation: 0x2add0c6020
```

</details>

<a id="command-328"></a>

<details>
<summary>test-sleep-config — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sleep-config
```

**Output:**

```text
/* test_sleep_supported */
Found container virtualization podman.
/= individual sleep modes =/
/sys/power/state is not writable: Read-only file system
Standby configured: no
Suspend configured: no
CLOCK_BOOTTIME_ALARM is not supported, can't perform suspend-then-hibernate.
Suspend-then-Hibernate configured and possible: no
/* test_parse_sleep_config */
  allow_suspend: yes
  allow_hibernate: yes
  allow_s2h: yes
  allow_hybrid_sleep: yes
  suspend modes: 
         states: mem, standby, freeze
  hibernate modes: platform, shutdown
           states: disk
  hybrid modes: suspend
        states: disk
Secure boot: disabled
```

</details>

<a id="command-329"></a>

<details>
<summary>test-socket-netlink — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-socket-netlink
```

**Output:**

```text
/* test_af_unix_get_qlen */
/* test_netns_get_nsid */
Our network namespace has no NSID assigned.
/* test_in_addr_port_ifindex_name_from_string_auto */
test_in_addr_port_ifindex_name_from_string_auto_one: 192.168.0.1
test_in_addr_port_ifindex_name_from_string_auto_one: 192.168.0.1#test.com
test_in_addr_port_ifindex_name_from_string_auto_one: 192.168.0.1:53
test_in_addr_port_ifindex_name_from_string_auto_one: 192.168.0.1:53#example.com
"vsock:2:1234" → ✓ 0 → "vsock:2:1234" (expect 0 / "vsock:2:1234")
"vsock::1234" → ✓ 0 → "vsock::1234" (expect 0 / "vsock::1234")
"vsock:2:1234x" → ✗ -22 → "-" (expect -22 / "-")
"vsock:2x:1234" → ✗ -22 → "-" (expect -22 / "-")
"vsock:2" → ✗ -22 → "-" (expect -22 / "-")
test_in_addr_ifindex_to_string_one: 192.168.0.1 == 192.168.0.1
test_in_addr_ifindex_to_string_one: 10.11.12.13 == 10.11.12.13
test_in_addr_ifindex_to_string_one: ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff == ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff
test_in_addr_ifindex_to_string_one: ::1 == ::1
test_in_addr_ifindex_to_string_one: fe80::%1 == fe80::%1
test_in_addr_ifindex_to_string_one: fe80:: == fe80::
test_in_addr_ifindex_to_string_one: fe80::14 == fe80::14
test_in_addr_ifindex_to_string_one: fe80::15 == fe80::15
test_in_addr_ifindex_to_string_one: fe80::16%1 == fe80::16%1
```

</details>

<a id="command-330"></a>

<details>
<summary>test-socket-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-socket-util
```

**Output:**

```text
/* test_socket_xattr_supported */
Extended attributes on socket inodes supported: yes
/* test_tos_to_priority */
/* test_getpeerpidref */
/* test_sockaddr_un_set_path */
/* test_ipv6_enabled */
IPv6 supported: yes
IPv6 enabled: yes
/* test_in_addr_is_multicast */
/* test_sockaddr_un_len */
/* test_sockaddr_equal */
/* test_socket_print_unix */
"" → "@\000\000\000" (expect "@\000\000\000")
"@abs" → "@abs" (expect "@abs")
"
" → "\n" (expect "\n")
"" → "<unnamed>" (expect "<unnamed>")
"" → "@_________________________there\'s 108 characters in this string_____________________________________________" (expect "@_________________________there\'s 108 characters in this string_____________________________________________")
"////////////////////////////////////////////////////////////////////////////////////////////////////////////" → "////////////////////////////////////////////////////////////////////////////////////////////////////////////" (expect "////////////////////////////////////////////////////////////////////////////////////////////////////////////")
"" → "@\a\b\n\255\000" (expect "@\a\b\n\255\000")
/* test_ifname_valid */
```

</details>

<a id="command-331"></a>

<details>
<summary>test-specifier — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-specifier
```

**Output:**

```text
/* test_specifiers_missing_data_ok */
/* test_specifiers_assorted */
%a → ffffffff-ffff-ffff-ffff-ffffffffffff
%b → 18446744073709551615
/* test_specifiers */
%a → riscv64
%A → 
%b → 572fc956a0a745b5a0c155139d06e52b
%G → 0
%u → root
%U → 0
%h → /tmp/tester
%T → /tmp
%V → /var/tmp
/* test_specifier_real_path_missing_file */
/* test_specifier_real_path */
/* test_specifier_printf */
/* test_specifier_escape_strv */
/* test_specifier_escape */
xxx a=AAAA b=BBBB e= yyy
boot=572fc956a0a745b5a0c155139d06e52b, host=43a683952104, pretty=43a683952104, version=7.3.4-2.0_561.1.or, arch=riscv64, empty=
os=openruyi, os-version=Creek, build=, variant=, empty=
```

</details>

<a id="command-332"></a>

<details>
<summary>test-stat-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-stat-util
```

**Output:**

```text
/* test_fd_verify_linked */
/* test_anonymous_inode */
/* test_inode_type_from_string */
/* test_dir_is_empty */
/* test_path_is_read_only_fs */
path_is_read_only_fs("/"): 0, no
path_is_read_only_fs("/run"): 0, no
path_is_read_only_fs("/sys"): 1, yes
path_is_temporary_fs("/run"): 1, yes
path_is_temporary_fs("/sys"): 0, no
path_is_temporary_fs("/sys/"): 0, no
path_is_temporary_fs("/proc"): 0, no
path_is_temporary_fs("/i-dont-exist"): -2, ENOENT
path_is_temporary_fs("/var"): 0, no
path_is_temporary_fs("/var/lib"): 0, no
/* test_path_is_fs_type */
/* test_is_symlink */
/* test_inode_same */
/* test_null_or_empty_path_with_root_symlinks */
/* test_null_or_empty_path_with_root */
/* test_null_or_empty_path */
/* test_statx_definitions */
```

</details>

<a id="command-333"></a>

<details>
<summary>test-static-destruct — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-static-destruct
```

**Output:**

```text
/* test_static_destruct */
```

</details>

<a id="command-334"></a>

<details>
<summary>test-stdio — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-stdio
```

**Output:**

```text
/* test_read_only */
```

</details>

<a id="command-335"></a>

<details>
<summary>test-strbuf — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-strbuf
```

**Output:**

```text
/* test_strbuf */
```

</details>

<a id="command-336"></a>

<details>
<summary>test-string-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-string-util
```

**Output:**

```text
/* test_strverscmp_improved_rpm */
'1.0' == '1.0'
'1.0' < '2.0'
'2.0' > '1.0'
'2.0.1' == '2.0.1'
'2.0' < '2.0.1'
'2.0.1' > '2.0'
'2.0.1a' == '2.0.1a'
<a>
<b>
<c>
<d>
<e>
<>
<hhh>
<a b c>
<<<test "xxx>>>
<test>
<<<test\>>>
```

</details>

<a id="command-337"></a>

<details>
<summary>test-strip-tab-ansi — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi
```

**Output:**

```text
/* test_strip_tab_ansi */
<        Foobar        bar        waldo        >
<Hello world!>
<something i am a fabulous link something-else>
```

</details>

<a id="command-338"></a>

<details>
<summary>test-strv — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-strv
```

**Output:**

```text
/* test_strv_find_closest */
/* test_strv_rebreak_lines */
/* test_strv_extend_many */
/* test_endswith_strv */
/* test_strv_find_first_field */
/* test_strv_copy_n */
/* test_strv_extend_join */
/* test_strv_fnmatch */
/* test_strv_equal_ignore_order */
foo=bar | waldo | zzz

x
x"
x'
a | --b=c "d e"
x\
```

</details>

<a id="command-339"></a>

<details>
<summary>test-strxcpyx — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-strxcpyx
```

**Output:**

```text
/* test_sd_event_code_migration */
/* test_strscpyl */
/* test_strscpy */
/* test_strpcpyl */
/* test_strpcpyf */
/* test_strpcpy */
```

</details>

<a id="command-340"></a>

<details>
<summary>test-sysctl-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sysctl-util
```

**Output:**

```text
/* test_sysctl_read_int */
/* test_sysctl_read */
/* test_sysctl_normalize */
"a.b.c" → "a/b/c", expected "a/b/c"
"a/b/c" → "a/b/c", expected "a/b/c"
"a/b.c/d" → "a/b.c/d", expected "a/b.c/d"
"a.b/c.d" → "a/b.c/d", expected "a/b.c/d"
"net.ipv4.conf.enp3s0/200.forwarding" → "net/ipv4/conf/enp3s0.200/forwarding", expected "net/ipv4/conf/enp3s0.200/forwarding"
"net/ipv4/conf/enp3s0.200/forwarding" → "net/ipv4/conf/enp3s0.200/forwarding", expected "net/ipv4/conf/enp3s0.200/forwarding"
"a...b...c" → "a/b/c", expected "a/b/c"
"a///b///c" → "a/b/c", expected "a/b/c"
".a...b...c" → "a/b/c", expected "a/b/c"
"/a///b///c" → "a/b/c", expected "a/b/c"
```

</details>

<a id="command-341"></a>

<details>
<summary>test-sysupdate-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-sysupdate-util
```

**Output:**

```text
/* test_component_name_valid */
```

</details>

<a id="command-342"></a>

<details>
<summary>test-sysusers.sh — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-sysusers.sh</code>
- Environment: **E1**
**Command and arguments:**

```sh
sh /usr/lib/systemd/tests/unit-tests/test-sysusers.sh
```

**Output:**

```text
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-00-basic.input
Creating group 'root' with GID 0.
Creating group 'nobody' with GID 65534.
Creating group 'adm' with GID 999.
Creating group 'wheel' with GID 998.
Creating group 'utmp' with GID 997.
Creating group 'audio' with GID 996.
Creating group 'cdrom' with GID 995.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-15.input (with login.defs symlinked)
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-16.input (with login.defs symlinked)
Creating group 'foo' with GID 999.
Creating user 'foo' (n/a) with UID 999 and GID 999.
Creating user 'bar' (n/a) with UID 300 and GID 999.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-17.input (with login.defs symlinked)
Creating group 'testgroup' with GID 333.
*** Running /usr/lib/systemd/tests/testdata/test-sysusers/test-18.input (with login.defs symlinked)
Creating group 'testuser' with GID 444.
Creating user 'testuser' (Test User) with UID 444 and GID 444.
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-1.input
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-2.input
*** Running test /usr/lib/systemd/tests/testdata/test-sysusers/unhappy-3.input
```

</details>

<a id="command-343"></a>

<details>
<summary>test-tables — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-tables
```

**Output:**

```text
architecture: -22 → (null) → -22
architecture: -21 → (null) → -22
architecture: -20 → (null) → -22
architecture: -19 → (null) → -22
architecture: -18 → (null) → -22
architecture: -17 → (null) → -22
architecture: -16 → (null) → -22
architecture: -15 → (null) → -22
compression: -7 → (null) → -22
compression: -6 → (null) → -22
compression: -5 → (null) → -22
compression: -4 → (null) → -22
compression: -3 → (null) → -22
compression: -2 → (null) → -22
compression: -1 → (null) → -22
compression: 0 → uncompressed → 0
compression: 1 → xz → 1
compression: 2 → lz4 → 2
compression: 3 → zstd → 3
compression: 4 → gzip → 4
compression: 5 → bzip2 → 5
compression: 6 → (null) → -22
```

</details>

<a id="command-344"></a>

<details>
<summary>test-taint — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-taint
```

**Output:**

```text
/* test_taint_string */
taint string: ''
```

</details>

<a id="command-345"></a>

<details>
<summary>test-terminal-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-terminal-util
```

**Output:**

```text
/* test_show_menu */
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=200) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=80) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=10) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=yes, COLUMNS=1) ===
=== show_menu(n_columns=3, column_width=18446744073709551615, grey_prefix=(null), with_numbers=no, COLUMNS=80) ===
   1) alpha        4) delta        7) golf      
<highlight-yellow (replacement)>
<highlight-blue>
<highlight-magenta>
<highlight-cyan>
<highlight-white>
<highlight-grey>
<underline>
<highlight-underline>
<highlight-red-underline>
<highlight-green-underline>
<highlight-yellow-underline>
<highlight-blue-underline>
<highlight-magenta-underline>
<highlight-grey-underline>
```

</details>

<a id="command-346"></a>

<details>
<summary>test-tests — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-tests
```

**Output:**

```text
/* test_ASSERT_SIGNAL_basic */
src/test/test-tests.c:217: Assertion failed: "raise(15)" died with signal TERM, but ABRT was expected
src/test/test-tests.c:218: Assertion failed: "raise(9)" died with signal KILL, but TERM was expected
/* test_ASSERT_SIGNAL_exit_vs_child_process */
src/test/test-tests.c:205: Assertion failed: "_exit(0)" died with signal 0, but ABRT was expected
/* test_ASSERT_SIGNAL_exit_code_vs_signal */
src/test/test-tests.c:166: Assertion failed: "_exit(6)" died with signal 0, but ABRT was expected
src/test/test-tests.c:167: Assertion failed: "_exit(9)" died with signal 0, but KILL was expected
src/test/test-tests.c:81: Assertion failed: Expected "1 > 0" to be false
src/test/test-tests.c:84: Assertion failed: Expected "signal_to_string(SIGINT)" to be NULL, got "0x3f8d748f28" != NULL
src/test/test-tests.c:87: Assertion failed: Expected "NULL" to be not NULL
src/test/test-tests.c:91: Assertion failed: Expected "null == "bar"", got "(null) != bar"
src/test/test-tests.c:92: Assertion failed: Expected ""foo" == "bar"", got "foo != bar"
src/test/test-tests.c:96: Assertion failed: Expected ""foo" != "foo"", got "foo == foo"
src/test/test-tests.c:97: Assertion failed: Expected "NULL != NULL", got "(null) == (null)"
src/test/test-tests.c:101: Assertion failed: Expected "255 == -1", but 255 != -1
src/test/test-tests.c:105: Assertion failed: Expected "-1 >= 1", but -1 < 1
src/test/test-tests.c:109: Assertion failed: Expected "1 <= -1", but 1 > -1
src/test/test-tests.c:113: Assertion failed: Expected "0 != 0", but 0 == 0
src/test/test-tests.c:114: Assertion failed: Expected "-1 != -1", but -1 == -1
src/test/test-tests.c:118: Assertion failed: Expected "0 > 0", but 0 <= 0
src/test/test-tests.c:119: Assertion failed: Expected "-1 > 1", but -1 <= 1
src/test/test-tests.c:123: Assertion failed: Expected "0 < 0", but 0 >= 0
src/test/test-tests.c:124: Assertion failed: Expected "1 < -1", but 1 >= -1
src/test/test-tests.c:130: Assertion failed: "SD_ID128_MAKE(51,df,0b,4b,c3,b0,4c,97,80,e2,99,b9,8c,a3,73,b8) == SD_ID128_MAKE(f0,3d,aa,eb,1c,33,4b,43,a7,32,17,29,44,bf,77,2e)", but 51df0b4bc3b04c9780e299b98ca373b8 != f03daaeb1c334b43a732172944bf772e
src/test/test-tests.c:133: Assertion failed: "SD_ID128_NULL != SD_ID128_NULL", but 00000000000000000000000000000000 == 00000000000000000000000000000000
Hello world
```

</details>

<a id="command-348"></a>

<details>
<summary>test-timesync — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-timesync
```

**Output:**

```text
/* test_manager_parse_string */
Failed to allocate memory pressure event source, ignoring: Operation not supported
Added new fallback server 0.pool.ntp.org.
Added new fallback server 1.pool.ntp.org.
Added new fallback server 2.pool.ntp.org.
Added new fallback server 3.pool.ntp.org.
Added new system server time1.foobar.com.
Added new system server time2.foobar.com.
Added new fallback server time1.foobar.com.
Added new fallback server time2.foobar.com.
Invalid NTP server name or address, ignoring: axrfav.,avf..ra
Invalid NTP server name or address, ignoring: 12345..123
Removed server time1.foobar.com.
Removed server time2.foobar.com.
Removed server 0.pool.ntp.org.
Removed server 1.pool.ntp.org.
Removed server 2.pool.ntp.org.
Removed server 3.pool.ntp.org.
```

</details>

<a id="command-349"></a>

<details>
<summary>test-tlv-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-tlv-util
```

**Output:**

```text
/* test_tlv */
/* test_tlv_constant */
```

</details>

<a id="command-350"></a>

<details>
<summary>test-tmpfile-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-tmpfile-util
```

**Output:**

```text
/* test_link_tmpfile */
lrwx------ 1 root root 64 Dec 11 04:41 /proc/3314/fd/3 -> /tmp/#35299 (deleted)
link1: /tmp/#35299 (deleted)
lrwx------ 1 root root 64 Dec 11 04:41 /proc/3314/fd/4 -> /tmp/systemd-test-knXg7k (deleted)
link2: /tmp/systemd-test-knXg7k (deleted)
/* test_tempfn_random_child */
+n/a → .#9ee35a22ee8a1e21 vs. .# (0/Success vs. 0/Success)
.+n/a → .#fe4bddb7b5c7a3b9 vs. .# (0/Success vs. 0/Success)
foo/+n/a → .#foo076d184efa661fff vs. .#foo (0/Success vs. 0/Success)
foo/+bar → .#barfoo0503b0953f8b304b vs. .#barfoo (0/Success vs. 0/Success)
/tmp/foo/+n/a → /tmp/.#fooa76237af100c0e0f vs. /tmp/.#foo (0/Success vs. 0/Success)
/tmp/foo/+bar → /tmp/.#barfoo8581d1a451c3ac8b vs. /tmp/.#barfoo (0/Success vs. 0/Success)
./foo/+n/a → .#fooccfd5b603fda21ef vs. .#foo (0/Success vs. 0/Success)
./foo/+bar → .#barfoob1ddad58e685a2c9 vs. .#barfoo (0/Success vs. 0/Success)
../foo/+n/a → ../.#foo242100cbcd41f6f3 vs. ../.#foo (0/Success vs. 0/Success)
../foo/+bar → ../.#barfoo27f60c9cd09f4598 vs. ../.#barfoo (0/Success vs. 0/Success)
/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+n/a → .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx7522af7e99ffaebf vs. .#xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx+hoge → .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx3a628fec8b521686 vs. .#hogexxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (0/Success vs. 0/Success)
/* test_tempfn */
/* test_writing_tmpfile */
```

</details>

<a id="command-351"></a>

<details>
<summary>test-tpm2 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-tpm2
```

**Output:**

```text
/* test_tpm2_util_pbkdf2_hmac_sha256 */
/* test_tpm2_pcr_bank_from_efi_active_legacy */
/* test_tpm2_pcr_bank_from_efi_active */
/* test_tpm2_pcr_index_from_string */
```

</details>

<a id="command-352"></a>

<details>
<summary>test-udev-builtin — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-builtin
```

**Output:**

```text
/* test_udev_builtin_cmd_to_ptr */
```

</details>

<a id="command-353"></a>

<details>
<summary>test-udev-device-thread — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-device-thread
```

**Output:**

```text
DEVPATH=/devices/virtual/net/lo
IFINDEX=1
INTERFACE=lo
SUBSYSTEM=net
```

</details>

<a id="command-354"></a>

<details>
<summary>test-udev-format — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-format
```

**Output:**

```text
/* test_udev_event_apply_format_links */
/* test_udev_resolve_subsys_kernel */
"hoge" → expect: "(null)", -22, actual: "", -22
"[hoge" → expect: "(null)", -22, actual: "", -22
"[hoge/foo" → expect: "(null)", -22, actual: "", -22
"[hoge/]" → expect: "(null)", -22, actual: "", -22
path '[net/lo]' is '/sys/devices/virtual/net/lo'
"[net/lo]" → expect: "/sys/devices/virtual/net/lo", 0, actual: "/sys/devices/virtual/net/lo", 0
path '[net/lo]hoge' is '/sys/devices/virtual/net/lo/hoge'
"[net/lo]hoge" → expect: "/sys/devices/virtual/net/lo/hoge", 0, actual: "/sys/devices/virtual/net/lo/hoge", 0
"[net/lo]/hoge" → expect: "/sys/devices/virtual/net/lo/hoge", 0, actual: "/sys/devices/virtual/net/lo/hoge", 0
"[net/lo]" → expect: "(null)", -22, actual: "", -22
"[net/lo]/" → expect: "(null)", -22, actual: "", -22
value '[net/lo]hoge' is ''
"[net/lo]hoge" → expect: "", 0, actual: "", 0
"[net/lo]/hoge" → expect: "", 0, actual: "", 0
value '[net/lo]address' is '00:00:00:00:00:00'
"[net/lo]address" → expect: "00:00:00:00:00:00", 0, actual: "00:00:00:00:00:00", 0
"[net/lo]/address" → expect: "00:00:00:00:00:00", 0, actual: "00:00:00:00:00:00", 0
```

</details>

<a id="command-355"></a>

<details>
<summary>test-udev-manager — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-manager
```

**Output:**

```text
/* test_manager_load_merges_children_max */
Found container virtualization podman.
Unloaded hardware database.
Unloaded link configuration context.
/* test_worker_free_detaches_event */
/* test_devpath_conflict */
```

</details>

<a id="command-356"></a>

<details>
<summary>test-udev-node — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-node
```

**Output:**

```text
/* test_udev_node_escape_path */
```

</details>

<a id="command-357"></a>

<details>
<summary>test-udev-rules — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-rules
```

**Output:**

```text
/* test_udev_rule_parse_value */
/* test_udev_rule_parse_value_one ("valid operand", valid operand, 0) */
/* test_udev_rule_parse_value_one ("va'l\'id\"op\"erand", va'l\'id"op"erand, 0) */
/* test_udev_rule_parse_value_one (no quotes, (null), -22) */
/* test_udev_rule_parse_value_one ("\\a\b\x\y", \\a\b\x\y, 0) */
/* test_udev_rule_parse_value_one ("reject, (null), -22) */
/* test_udev_rule_parse_value_one (e"", , 0) */
/* test_udev_rule_parse_value_one (e"1234", 1234, 0) */
, 0) */
/* test_udev_rule_parse_value_one (e"single\rcharacter\t\aescape\bsequence", single
character	escapesequence, 0) */
/* test_udev_rule_parse_value_one (e"reject\invalid escape sequence, (null), -22) */
/* test_udev_rule_parse_value_one (e"\, (null), -22) */
/* test_udev_rule_parse_value_one (e"s\u1d1c\u1d04\u029c \u1d1c\u0274\u026a\u1d04\u1d0f\u1d05\u1d07 \U0001d568\U0001d560\U0001d568", sᴜᴄʜ ᴜɴɪᴄᴏᴅᴇ 𝕨𝕠𝕨, 0) */
/* test_udev_rule_parse_value_one (i"ABCD1234", ABCD1234, 0) */
/* test_udev_rule_parse_value_one (e"ABCD1234", ABCD1234, 0) */
/* test_udev_rule_parse_value_one (ei"\\ABCD1234", \ABCD1234, 0) */
/* test_udev_rule_parse_value_one (ie"\\ABCD1234", \ABCD1234, 0) */
/* test_udev_rule_parse_value_one (i, (null), -22) */
/* test_udev_rule_parse_value_one (ee"", (null), -22) */
/* test_udev_rule_parse_value_one (iei"", (null), -22) */
/* test_udev_rule_parse_value_one (a"", (null), -22) */
```

</details>

<a id="command-358"></a>

<details>
<summary>test-udev-spawn — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-spawn
```

**Output:**

```text
/* test_event_spawn_cat(yes) */
lo: Found callout binary: "/usr/sbin/cat".
lo: Starting '/usr/sbin/cat /sys/class/net/lo/uevent'
Successfully forked off '(spawn)' as PID 3326.
Skipping PR_SET_MM, as we don't have privileges.
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'INTERFACE=lo'
lo: '/usr/sbin/cat /sys/class/net/lo/uevent'(out) 'IFINDEX=1'
lo: Process '/usr/sbin/cat /sys/class/net/lo/uevent' succeeded.
INTERFACE=lo
IFINDEX=1
INTE
aaa
bbb
```

</details>

<a id="command-359"></a>

<details>
<summary>test-udev-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-util
```

**Output:**

```text
/* test_udev_replace_whitespace_not_nul_terminated */
/* test_udev_replace_whitespace */
```

</details>

<a id="command-361"></a>

<details>
<summary>test-uid-classification — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-uid-classification
```

**Output:**

```text
/* test_gid_is_system */
gid_is_system(0) = yes
gid_is_system(999) = yes
/* test_uid_is_system */
uid_is_system(0) = yes
uid_is_system(999) = yes
system_alloc_uid_min=1
system_uid_max=999
system_alloc_gid_min=1
system_gid_max=999
/* test_read_login_defs_one("/etc/login.defs") */
/* test_read_login_defs_one("<custom>") */
```

</details>

<a id="command-362"></a>

<details>
<summary>test-uid-range — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-uid-range
```

**Output:**

```text
/* test_uid_range_translate */
/* test_uid_range_remove */
/* test_uid_range_copy */
/* test_uid_range_partition */
/* test_uid_range_clip */
/* test_uid_range_coalesce */
/* test_load_userns */
/* test_uid_range */
```

</details>

<a id="command-363"></a>

<details>
<summary>test-umask-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-umask-util
```

**Output:**

```text

```

</details>

<a id="command-364"></a>

<details>
<summary>test-umount — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-umount
```

**Output:**

```text
/* test_swap_list */
/* test_swap_list_one("/proc/swaps") */
Loaded shared library 'libmount.so.1' via dlopen().
/* test_swap_list_one("/test-umount/example.swaps") */
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
path=/some/swapfile
path=/dev/dm-2
/* test_mount_points_list */
path=/home/builduser/rpmbuild/PHP-PGO/logs o= f=0x0 try-ro=no
path=/boot o= f=0x0 try-ro=no
path=/usr/local/sftp-homes/flow/cms o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/cms/cms/logs o= f=0x0 try-ro=no
path=/tmp o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/autotest o= f=0x0 try-ro=no
path=/Volumes/dune/www-servers/cms/cms/temp o= f=0x0 try-ro=no
path=/var/tmp o= f=0x0 try-ro=no
path=/Volumes/dune/mysql_data/autotest o= f=0x0 try-ro=no
path=/home/builduser o= f=0x0 try-ro=no
path=/Volumes/dune o= f=0x0 try-ro=no
path=/usr/share/mysql-test/var o= f=0x0 try-ro=no
path=/var/www/sessiondata o= f=0x0 try-ro=no
path=/ o= f=0x0 try-ro=no
```

</details>

<a id="command-365"></a>

<details>
<summary>test-unaligned — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-unaligned
```

**Output:**

```text
/* test_ne */
/* test_le */
/* test_be */
```

</details>

<a id="command-366"></a>

<details>
<summary>test-unit-file — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-file
```

**Output:**

```text
/* test_runlevel_to_target */
/* test_unit_file_remove_from_name_map */
/* test_unit_file_remove_from_name_map_trail(trial=0) */
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-makecache.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-automatic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/rpmconfigcheck.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-offline-transaction.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/system/dnf5-makecache.timer
aliases: systemd-imds-metrics.socket ← systemd-imds-metrics.socket
Last modification time: --- XXXX-XX-XX XX:XX:XX
Cache rebuild skipped based on mtime.
/* test_unit_validate_alias_symlink_and_warn */
/path/a.service: symlink target "b.socket" has incompatible suffix, rejecting.
/path/a.service points to "b.foobar" which is not a valid unit name: Invalid cross-device link
/path/a@.service: symlink target "b@.socket" has incompatible suffix, rejecting.
/path/a@XXX.service: unit symlink target "b@YYY.service" instance name doesn't match, rejecting.
/path/a@XXX.service: unit symlink target "b@YYY.socket" instance name doesn't match, rejecting.
/path/a@.service: symlink target name type "b@YYY.service" does not match source, rejecting.
/path/a@.service: symlink target name type "b.service" does not match source, rejecting.
/path/a.service: symlink target name type "b@.service" does not match source, rejecting.
/path/a@.slice: symlinks are not allowed for units of this type, rejecting.
/path/a.slice: symlinks are not allowed for units of this type, rejecting.
```

</details>

<a id="command-368"></a>

<details>
<summary>test-unit-serialize — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-serialize
```

**Output:**

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.20 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
[ExecStart 0 /bin/sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
test.service: Current command vanished from the unit file, execution of the command list won't be resumed.
[ExecStart 0 sh "sh" "-e" "-x" "-c" "systemctl --state=failed --no-legend --no-pager >/failed ; systemctl daemon-reload ; echo OK >/testok"] → 0 (expected: 0)
[ExecStart 0 /bin/sh "sh"] → 0 (expected: 0)
[ExecStart 0 /no/command ] → -22 (expected: -22)
[ExecStart 0 /bad/quote "] → -22 (expected: -22)
[ExecStart s /bad/id x y z] → -22 (expected: -22)
[ExecStart 11] → -22 (expected: -22)
[ExecWhat 11 /a/b c d e] → -22 (expected: -22)
```

</details>

<a id="command-369"></a>

<details>
<summary>test-user-record — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-user-record
```

**Output:**

```text
/* test_self_changes */
/* test_shell_validation */
```

</details>

<a id="command-370"></a>

<details>
<summary>test-user-record-nss — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-user-record-nss
```

**Output:**

```text
/* test_nss_user_alias_fuzzy_match */
/* test_nss_user_null_alias_noop */
/* test_nss_user_alias_same_as_canonical_noop */
/* test_nss_user_alias_realm */
/* test_nss_user_invalid_alias */
/* test_nss_user_alias */
```

</details>

<a id="command-371"></a>

<details>
<summary>test-user-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-user-util
```

**Output:**

```text
/* test_lookup_groups_in_files */
/* test_lookup_grent_in_files */
/* test_lookup_pwent_in_files */
/* test_mangle_gecos */
/* test_parse_uid_range */
/* test_gid_lists_ops */
/* test_in_gid */
/* test_get_group_creds */
/* test_valid_user_group_name */
/* test_valid_user_group_name_relaxed */
/* test_uid_ptr */
/* test_parse_uid */
/* test_gid_to_name */
/* test_gid_to_name_one(0, "root") */
/* test_gid_to_name_one(65534, "nobody") */
/* test_gid_to_name_one(65535, "65535") */
/* test_gid_to_name_one(4294967295, "4294967295") */
/* test_uid_to_name */
/* test_uid_to_name_one(0, "root") */
/* test_uid_to_name_one(65534, "nobody") */
/* test_uid_to_name_one(65535, "65535") */
/* test_uid_to_name_one(4294967295, "4294967295") */
```

</details>

<a id="command-372"></a>

<details>
<summary>test-utf8 — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-utf8
```

**Output:**

```text
/* test_utf8_last_length */
/* test_utf8_to_utf16 */
/* test_utf8_console_width */
/* test_utf8_char_console_width */
/* test_utf8_n_codepoints */
/* test_utf16_to_utf8 */
/* test_utf8_escape_non_printable_full_ellipsis */
/* test_utf8_escape_non_printable_full */
/* test_utf8_escape_non_printable */
/* test_utf8_escape_invalid */
/* test_utf8_encoded_valid_unichar */
/* test_utf8_to_ascii */
/* test_ascii_is_valid_n */
/* test_ascii_is_valid */
/* test_utf8_is_valid */
/* test_utf8_n_is_valid */
/* test_utf8_is_printable */
```

</details>

<a id="command-373"></a>

<details>
<summary>test-utmp — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-utmp
```

**Output:**

```text
/* test_dump_run_utmp */
```

</details>

<a id="command-374"></a>

<details>
<summary>test-varlink — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink
```

**Output:**

```text
/* test_upgrade_pipelining */
upgrade-pipelining-client: Scheduling fiber
upgrade-pipelining-client: Fiber suspended execution
upgrade-pipelining-server: New incoming connection.
upgrade-pipelining-server-7-7: Setting state idle-server
upgrade-pipelining-server-7-7: Received message: {"method":"io.test.Upgrade","upgrade":true}
upgrade-pipelining-server-7-7: Changing state idle-server → processing-method-upgrade
upgrade-pipelining-server-7-7: No interface description defined for method 'io.test.Upgrade', not validating.
respond-upgrade-server-8-8: Sending message: {"parameters":{"greeting":"aloha"}}
respond-upgrade-server-8-8: Changing state processing-method-upgrade → processed-method-upgrade
respond-upgrade-server-8-8: Changing state processed-method-upgrade → upgrading
respond-upgrade-server-8-8: Changing state upgrading → disconnected
respond-upgrade-client: Scheduling fiber
respond-upgrade-client: respond-upgrade-client: Received message: {"parameters":{"greeting":"aloha"}}
respond-upgrade-client: respond-upgrade-client: Changing state calling → called
respond-upgrade-client: respond-upgrade-client: Changing state called → disconnected
respond-upgrade-client: Fiber suspended execution
respond-upgrade-io: Scheduling fiber
respond-upgrade-io: Fiber finished executing
respond-upgrade-client: respond-upgrade-client: Not connected.
respond-upgrade-client: Fiber finished executing
```

</details>

<a id="command-375"></a>

<details>
<summary>test-varlink-idl — PASS (exit 0)</summary>

- Environment: **E1**

5 × active inhibitors and force the operation[0m
5 × active[0m
1 × setuid handling[0m
1 × environment variable expansion[0m
1 × setuid[0m
1 × [0m

**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl
```

**Output:**

```text
/* test_reply_continues_without_more_flag */
/* test_reply_continues_with_more_flag */
/* test_null_map_element */
Varlink-IDL: Field 'm' element is null, refusing.
/* test_null_array_element */
Varlink-IDL: Field 'arr' element is null, refusing.
/* test_any */
Varlink-IDL: Mandatory field 'foo3' is null or missing on object, refusing.
	[0;38:5:245m# skipped, and[0m
	[0;38:5:245m# Skip active inhibitors and force the operation[0m
	[0;38:5:245m# Skip active[0m
	[0;38:5:245m# Skip setuid handling[0m
	[0;38:5:245m# Skip environment variable expansion[0m
	[0;38:5:245m# Skip setuid[0m
	[0;38:5:245m# Skip[0m
	[0mx[0m: [0;1;34mbool[0m,
	[0my[0m: [0mEnumTest[0m,
	[0mz[0m: [0mStructTest[0m
)[0;1;35m -> [0m(
)

[0;1;32merror [0mErrorTest[0m(
```

**Upstream skip messages:**

```text
5 × active inhibitors and force the operation[0m
5 × active[0m
1 × setuid handling[0m
1 × environment variable expansion[0m
1 × setuid[0m
1 × [0m
```

</details>

<a id="command-376"></a>

<details>
<summary>test-varlink-idl-job — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-job
```

**Output:**

```text
/* test_job_enums_idl */
'start' found in 'JobType': yes
'verify_active' found in 'JobType': yes
'stop' found in 'JobType': yes
'reload' found in 'JobType': yes
'restart' found in 'JobType': yes
'nop' found in 'JobType': yes
'try_restart' found in 'JobType': yes
'concurrency' found in 'JobResult': yes
'done' of 'JobResult' translates: yes
'canceled' of 'JobResult' translates: yes
'timeout' of 'JobResult' translates: yes
'failed' of 'JobResult' translates: yes
'dependency' of 'JobResult' translates: yes
'skipped' of 'JobResult' translates: yes
'invalid' of 'JobResult' translates: yes
'assert' of 'JobResult' translates: yes
'unsupported' of 'JobResult' translates: yes
'collected' of 'JobResult' translates: yes
'once' of 'JobResult' translates: yes
'frozen' of 'JobResult' translates: yes
'concurrency' of 'JobResult' translates: yes
```

</details>

<a id="command-377"></a>

<details>
<summary>test-varlink-idl-login — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-login
```

**Output:**

```text
/* test_login_enums_idl */
'unspecified' found in 'SessionType': yes
'tty' found in 'SessionType': yes
'x11' found in 'SessionType': yes
'wayland' found in 'SessionType': yes
'mir' found in 'SessionType': yes
'web' found in 'SessionType': yes
'unspecified' of 'SessionType' translates: yes
'user_light' of 'SessionClass' translates: yes
'user_early_light' of 'SessionClass' translates: yes
'greeter' of 'SessionClass' translates: yes
'lock_screen' of 'SessionClass' translates: yes
'background' of 'SessionClass' translates: yes
'background_light' of 'SessionClass' translates: yes
'manager' of 'SessionClass' translates: yes
'manager_early' of 'SessionClass' translates: yes
'block' found in 'InhibitMode': yes
'block_weak' found in 'InhibitMode': yes
'delay' found in 'InhibitMode': yes
'block' of 'InhibitMode' translates: yes
'block_weak' of 'InhibitMode' translates: yes
'delay' of 'InhibitMode' translates: yes
```

</details>

<a id="command-378"></a>

<details>
<summary>test-varlink-idl-machine — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-machine
```

**Output:**

```text
/* test_machine_enums_idl */
'container' found in 'MachineClass': yes
'vm' found in 'MachineClass': yes
'host' found in 'MachineClass': yes
'container' of 'MachineClass' translates: yes
'vm' of 'MachineClass' translates: yes
'host' of 'MachineClass' translates: yes
'leader' found in 'KillWhom': yes
'supervisor' found in 'KillWhom': yes
'all' found in 'KillWhom': yes
'leader' of 'KillWhom' translates: yes
'supervisor' of 'KillWhom' translates: yes
'all' of 'KillWhom' translates: yes
```

</details>

<a id="command-379"></a>

<details>
<summary>test-varlink-idl-manager — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-manager
```

**Output:**

```text
/* test_manager_enums_idl */
'console' found in 'LogTarget': yes
'kmsg' found in 'LogTarget': yes
'journal' found in 'LogTarget': yes
'syslog' found in 'LogTarget': yes
'console_prefixed' found in 'LogTarget': yes
'journal_or_kmsg' found in 'LogTarget': yes
'syslog_or_kmsg' found in 'LogTarget': yes
'exit_force' of 'EmergencyAction' translates: yes
'reboot' of 'EmergencyAction' translates: yes
'reboot_force' of 'EmergencyAction' translates: yes
'reboot_immediate' of 'EmergencyAction' translates: yes
'poweroff' of 'EmergencyAction' translates: yes
'poweroff_force' of 'EmergencyAction' translates: yes
'poweroff_immediate' of 'EmergencyAction' translates: yes
'soft_reboot' of 'EmergencyAction' translates: yes
'soft_reboot_force' of 'EmergencyAction' translates: yes
'kexec' of 'EmergencyAction' translates: yes
'kexec_force' of 'EmergencyAction' translates: yes
'halt' of 'EmergencyAction' translates: yes
'halt_force' of 'EmergencyAction' translates: yes
'halt_immediate' of 'EmergencyAction' translates: yes
```

</details>

<a id="command-380"></a>

<details>
<summary>test-varlink-idl-unit — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-varlink-idl-unit
```

**Output:**

```text
/* test_unit_enums_idl */
'null' found in 'ExecInputType': yes
'tty' found in 'ExecInputType': yes
'tty_force' found in 'ExecInputType': yes
'tty_fail' found in 'ExecInputType': yes
'socket' found in 'ExecInputType': yes
'fd' found in 'ExecInputType': yes
'data' found in 'ExecInputType': yes
'ignore_dependencies' found in 'JobMode': yes
'ignore_requirements' found in 'JobMode': yes
'triggering' found in 'JobMode': yes
'restart_dependencies' found in 'JobMode': yes
'fail' of 'JobMode' translates: yes
'lenient' of 'JobMode' translates: yes
'replace' of 'JobMode' translates: yes
'replace_irreversibly' of 'JobMode' translates: yes
'isolate' of 'JobMode' translates: yes
'flush' of 'JobMode' translates: yes
'ignore_dependencies' of 'JobMode' translates: yes
'ignore_requirements' of 'JobMode' translates: yes
'triggering' of 'JobMode' translates: yes
'restart_dependencies' of 'JobMode' translates: yes
```

</details>

<a id="command-381"></a>

<details>
<summary>test-verbs — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-verbs
```

**Output:**

```text
/* test_command_print_verb_help */
/* test_introspect_cli_verb_options */
/* test_verbs_no_default_many */
Command verb required (one of help, list-images, list, status, show, terminate, login, copy-to).
Unknown command verb 'hel', did you mean 'help'?
Unknown command verb 'helpp', did you mean 'help'?
Unknown command verb 'hgrejgoraoiosafso'.
Unknown command verb 'Specials'.
See the systemd(1) man page for details.
> test-verbs [OPTION…] beta

Beta verb.
> test-verbs [OPTION…] gamma OPTION…
Gamma verb.
Gamma footer
{"mediaType":"application/vnd.io.systemd.cli-introspection-0","commands":[{"names":["test-verbs"],"project":"systemd","version":"262.2","features":["+PAM","+AUDIT","-SELINUX","-APPARMOR","+IMA","+IPE","-SMACK","+SECCOMP","+GNUTLS","+OPENSSL","+ACL","+BLKID","+CURL","+ELFUTILS","-FIDO2","+IDN2","+KMOD","+LIBCRYPTSETUP","+LIBCRYPTSETUP_PLUGINS","+LIBFDISK","+PCRE2","+PWQUALITY","+P11KIT","-QRENCODE","-TPM2","+BZIP2","+LZ4","+XZ","+ZLIB","+ZSTD","-BPF_FRAMEWORK","-BTF","-XKBCOMMON","+UTMP","+LIBARCHIVE"],"abstract":["Test the verb machinery."],"verbs":[{"names":["alpha"],"abstract":["Alpha verb"],"options":[{"names":["-x","--example"],"argument":"required_argument","metavar":"ARG","help":"An example option"}]},{"names":["beta"],"abstract":["Beta verb"]},{"names":["gamma"],"abstract":["Gamma verb"],"postscript":["Gamma footer"],"isDeprecated":true}]}]}
```

</details>

<a id="command-382"></a>

<details>
<summary>test-verify — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-verify
```

**Output:**

```text
/* test_verify_set_unit_path */
/* test_verify_nonexistent */
Command /non/existent is not executable: No such file or directory
```

</details>

<a id="command-383"></a>

<details>
<summary>test-vmspawn-mount — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-mount
```

**Output:**

```text
/* test_runtime_mount_parse */
```

</details>

<a id="command-384"></a>

<details>
<summary>test-vmspawn-qemu-config — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-qemu-config
```

**Output:**

```text
/* test_qemu_config_section_id_rejects_structure */
QEMU config section id 'i"d' is not a valid identifier.
QEMU config section id 'i
d' is not a valid identifier.
QEMU config section id 'i]d' is not a valid identifier.
QEMU config section id 'i\d' is not a valid identifier.
QEMU config section id '' is not a valid identifier.
/* test_qemu_config_section_type_rejects_structure */
QEMU config key 'fo=o' is not a valid identifier.
QEMU config key 'fo
o' is not a valid identifier.
QEMU config key 'fo"o' is not a valid identifier.
QEMU config key 'fo o' is not a valid identifier.
QEMU config key 'foo]' is not a valid identifier.
QEMU config key '/foo' is not a valid identifier.
QEMU config key '' is not a valid identifier.
/* test_qemu_config_value_rejects_quote_and_newline */
QEMU config value 'ab"cd' contains unsafe characters.
QEMU config value 'ab
cd' contains unsafe characters.
/* test_qemu_config_value_permits_path_bytes */
/* test_qemu_config_key_valid */
```

</details>

<a id="command-385"></a>

<details>
<summary>test-vmspawn-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-vmspawn-util
```

**Output:**

```text
/* test_find_ovmf_config */
/* test_escape_qemu_value */
```

</details>

<a id="command-386"></a>

<details>
<summary>test-vpick — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-vpick
```

**Output:**

```text
/* test_pick_result_compare */
/* test_path_pick_resolve */
Inode '//tmp/2WCzVx/resolve.v/resolve_2.raw' has wrong type, found 'reg'.
Found entry '/tmp/2WCzVx/resolve.v/resolve_1' but previously found entry '/tmp/2WCzVx/resolve.v/resolve_2.raw' matches better, hence skipping entry.
Inode '//tmp/2WCzVx/target_file.raw' has wrong type, found 'reg'.
Found entry '/tmp/2WCzVx/target_dir' but previously found entry '/tmp/2WCzVx/target_file.raw' matches better, hence skipping entry.
Found entry with architecture 'any' which is not what we are looking for, ignoring entry.
Found entry with architecture 'sparc' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86' which is not what we are looking for, ignoring entry.
Found entry with architecture 'x86-64' which is not what we are looking for, ignoring entry.
Found entry with architecture 'ia64' which is not what we are looking for, ignoring entry.
Inode '//tmp/Opcj9o/foo.v/foo_5.raw' has wrong type, found 'reg'.
Found entry '/tmp/Opcj9o/foo.v/quux_1_s390.raw' but previously found entry '/tmp/Opcj9o/foo.v/quux_2_s390+4-6.raw' matches better, hence skipping entry.
```

</details>

<a id="command-388"></a>

<details>
<summary>test-web-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-web-util
```

**Output:**

```text
/* test_is_valid_documentation_url */
```

</details>

<a id="command-389"></a>

<details>
<summary>test-xattr-util — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-xattr-util
```

**Output:**

```text
/* test_xsetxattr */
/* test_getcrtime */
btime: Fri 2026-12-11 04:41:30 UTC
/* test_getxattr_at_malloc */
```

</details>

<a id="command-390"></a>

<details>
<summary>test-xdg-autostart — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-xdg-autostart
```

**Output:**

```text
/* test_xdg_desktop_parse */
== test_xdg_desktop_parse_one[0] ==
== test_xdg_desktop_parse_one[1] ==
/tmp/test-xdg-autostart-parser.tBVbot:3: Key Exec was defined multiple times, ignoring.
== test_xdg_desktop_parse_one[2] ==
== test_xdg_desktop_parse_one[3] ==
/* test_xdg_format_exec_start */
In: '/bin/sleep 100', out: '/bin/sleep 100', expected: '/bin/sleep 100'
In: '/bin/sleep %f "%F" %u %U %d %D	%n %N %i %c %k %v %m', out: '/bin/sleep', expected: '/bin/sleep'
In: '/bin/sleep %X "%Y"', out: '/bin/sleep %%X %%Y', expected: '/bin/sleep %%X %%Y'
In: '/bin/sleep ";\""', out: '/bin/sleep ";\""', expected: '/bin/sleep ";\""'
In: '/bin/ls ~', out: '/bin/ls /tmp/tester', expected: '/bin/ls /tmp/tester'
In: '/bin/ls "~/foo"', out: '/bin/ls /tmp/tester/foo', expected: '/bin/ls /tmp/tester/foo'
In: '/bin/ls ~foo', out: '/bin/ls ~foo', expected: '/bin/ls ~foo'
In: '/bin/ls foo~', out: '/bin/ls foo~', expected: '/bin/ls foo~'
/* test_translate_name */
```

</details>

<a id="command-391"></a>

<details>
<summary>test-xml — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/test-xml
```

**Output:**

```text

```

</details>

<a id="command-393"></a>

<details>
<summary>test-ipcrm — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm
```

**Output:**

```text

```

</details>

<a id="command-394"></a>

<details>
<summary>test-watchdog — PASS (exit 0)</summary>

- Environment: **E1**
**Command and arguments:**

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog
```

**Output:**

```text
Initializing watchdog with timeout of 2s
Failed to open any watchdog device.
Failed to open watchdog: No such file or directory
Sleeping 1s…
Pinging...
Failed to ping watchdog: No such file or directory
```

</details>

[Saved scripts and complete original logs](appendix.md).
