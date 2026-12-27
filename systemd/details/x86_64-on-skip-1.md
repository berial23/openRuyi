# systemd · x86_64 · SKIP · 1–21

Only program outcomes were recorded.

<a id="on-438"></a>

## 438. test-barrier · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-barrier
```

<details>
<summary>Command output · exit 77</summary>

```text
test-barrier: slow tests are disabled, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-barrier: slow tests are disabled, skipping tests.

<a id="on-445"></a>

## 445. test-boot-timestamps · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-boot-timestamps
```

<details>
<summary>Command output · exit 77</summary>

```text
Failed to read ACPI FPDT: No such file or directory
Found container virtualization podman.
Failed to read EFI loader data: Operation not supported
Failed to read variables: Operation not supported
test-boot-timestamps: access to firmware variables not possible, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-boot-timestamps: access to firmware variables not possible, skipping tests.

<a id="on-448"></a>

## 448. test-bpf-devices · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-devices
```

<details>
<summary>Command output · exit 77</summary>

```text
Can't load kernel CGROUP SKB BPF program, assuming BPF is not supported: Operation not permitted
test-bpf-devices: BPF device filter not supported, skipping tests: Operation not permitted
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-bpf-devices: BPF device filter not supported, skipping tests: Operation not permitted

<a id="on-449"></a>

## 449. test-bpf-firewall · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-firewall
```

<details>
<summary>Command output · exit 77</summary>

```text
Found container virtualization podman.
test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-bpf-firewall: test-bpf-firewall fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

<a id="on-450"></a>

## 450. test-bpf-foreign-programs · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-foreign-programs
```

<details>
<summary>Command output · exit 77</summary>

```text
Found container virtualization podman.
test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-bpf-foreign-programs: test-bpf fails inside LXC and Docker containers: https://github.com/systemd/systemd/issues/9666, skipping tests.

<a id="on-451"></a>

## 451. test-bpf-restrict-fs · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-bpf-restrict-fs
```

<details>
<summary>Command output · exit 77</summary>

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
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Found container virtualization podman.
Can't load kernel CGROUP SKB BPF program, assuming BPF is not supported: Operation not permitted
Controller 'cpu' supported: yes
Controller 'cpuacct' supported: no
Controller 'cpuset' supported: no
Controller 'io' supported: yes
Controller 'blkio' supported: no
Controller 'memory' supported: yes
Controller 'devices' supported: no
Controller 'pids' supported: yes
Controller 'bpf-firewall' supported: no
Controller 'bpf-devices' supported: no
Controller 'bpf-foreign' supported: no
Controller 'bpf-socket-bind' supported: no
Controller 'bpf-restrict-network-interfaces' supported: no
Controller 'bpf-bind-network-interface' supported: no
Failed to stat /etc/localtime, ignoring: No such file or directory
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
bpf-restrict-fs: BPF framework is not supported.
Using systemd-executor binary /usr/lib/systemd/systemd-executor.
Looking for unit files in (higher priority first):
	/usr/lib/systemd/tests/testdata/units
Failed to determine whether '/tmp/systemd-temporary-EUTSnU/transient' is the root file system: No such file or directory
Loaded shared library 'libmount.so.1' via dlopen().
Unit type .swap is not supported on this system.
Unit type .device is not supported on this system.
Unit type .automount is not supported on this system.
Unit type .swap is not supported on this system.
Unit type .device is not supported on this system.
Unit type .automount is not supported on this system.
Modification times have changed, need to update cache.
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-01-BASIC.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-02-UNITTESTS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-03-JOBS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-04-JOURNAL.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-05-RLIMITS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-06-SELINUX.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-08-INITRD.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-09-REBOOT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-10-MOUNT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-13-NSPAWN.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-15-DROPIN.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-16-EXTEND-TIMEOUT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-17-UDEV.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-18-FAILUREACTION.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-19-CGROUP.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-21-DFUZZER.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-22-TMPFILES.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-23-UNIT-FILE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-24-CRYPTSETUP.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-25-IMPORT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-26-SYSTEMCTL.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-29-PORTABLE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-30-ONCLOCKCHANGE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-31-DEVICE-ENUMERATION.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-32-OOMPOLICY.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-34-DYNAMICUSERMIGRATE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-36-NUMAPOLICY.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-38-FREEZER.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-43-PRIVATEUSER-UNPRIV.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-44-LOG-NAMESPACE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-45-TIMEDATE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-46-HOMED.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-52-HONORFIRSTSHUTDOWN.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-53-TIMER.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-54-CREDS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-55-OOMD.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-58-REPART.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-59-RELOADING-RESTART.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-60-MOUNT-RATELIMIT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-62-RESTRICT-IFACES.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-63-PATH.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-btrfs_basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-iscsi_lvm.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-long_sysfs_path.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-lvm_basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-mdadm_lvm.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-multipath_basic_failover.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-nvme_subsystem.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-simultaneous_events.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_basic.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-64-UDEV-STORAGE-virtio_scsi_identically_named_partitions.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-65-ANALYZE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-66-DEVICE-ISOLATION.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-67-INTEGRITY.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-68-PROPAGATE-EXIT-STATUS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-69-SHUTDOWN.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-70-TPM2.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-71-HOSTNAME.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-72-SYSUPDATE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-73-LOCALE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-74-AUX-UTILS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-75-RESOLVED.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-78-SIGQUEUE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-79-PRESSURE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-80-NOTIFYACCESS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-82-SOFTREBOOT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-84-STORAGETM.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkctlTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBondTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdBridgeTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPClientTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPPDTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerRelayAgentTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdDHCPServerTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdIPv6PrefixTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdL2TPTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdLLDPTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMTUTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdMatchTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetDevTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdNetworkTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdRATests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSRIOVTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdStateFileTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdSysctlTest.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdTCTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-NetworkdWWANTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-85-NETWORK-WaitOnlineTests.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-87-AUX-UTILS-VM.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-89-RESOLVED-MDNS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-dm-verity-keyring.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS-enforce.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-91-LIVEUPDATE.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-92-TPM2-SWTPM.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-93-CLONESETUP.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-94-COCO.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/TEST-95-DBUS-RECONNECT.service
unit_file_build_name_map: normal unit file: /usr/lib/systemd/tests/testdata/units/autorelabel.service
proc.mount: Failed to load configuration: No such file or directory
systemd-journald.socket: Failed to load configuration: No such file or directory
sys.mount: Failed to load configuration: No such file or directory
dev.mount: Failed to load configuration: No such file or directory
etc.mount: Failed to load configuration: No such file or directory
swap.target: Failed to load configuration: No such file or directory
umount.target: Loading built-in fragment for umount.target.
local-fs-pre.target: Failed to load configuration: No such file or directory
local-fs.target: Failed to load configuration: No such file or directory
run.mount: Failed to load configuration: No such file or directory
No /dev/liveupdate device found, skipping LUO fd store restoration.
Invoking unit coldplug() handlers…
-.slice: Changed dead -> active
-.mount: Changed dead -> mounted
system.slice: Changed dead -> active
init.scope: Changed dead -> running
Invoking unit catchup() handlers…
Failed to determine whether '/run/credentials/proc-sysrq\x2dtrigger.mount' is the root file system: No such file or directory
proc-sysrq\x2dtrigger.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-mqueue.mount' is the root file system: No such file or directory
dev-mqueue.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-full.mount' is the root file system: No such file or directory
dev-full.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/etc-resolv.conf.mount' is the root file system: No such file or directory
etc-resolv.conf.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/bundle.mount' is the root file system: No such file or directory
bundle.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-bus.mount' is the root file system: No such file or directory
proc-bus.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/run-.containerenv.mount' is the root file system: No such file or directory
run-.containerenv.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-null.mount' is the root file system: No such file or directory
dev-null.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-asound.mount' is the root file system: No such file or directory
proc-asound.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-random.mount' is the root file system: No such file or directory
dev-random.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/sys-firmware.mount' is the root file system: No such file or directory
sys-firmware.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/run-podman\x2dinit.mount' is the root file system: No such file or directory
run-podman\x2dinit.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-scsi.mount' is the root file system: No such file or directory
proc-scsi.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/evidence.mount' is the root file system: No such file or directory
evidence.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/run-secrets.mount' is the root file system: No such file or directory
run-secrets.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/etc-hostname.mount' is the root file system: No such file or directory
etc-hostname.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-fs.mount' is the root file system: No such file or directory
proc-fs.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/etc-hosts.mount' is the root file system: No such file or directory
etc-hosts.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-interrupts.mount' is the root file system: No such file or directory
proc-interrupts.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-kcore.mount' is the root file system: No such file or directory
proc-kcore.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-urandom.mount' is the root file system: No such file or directory
dev-urandom.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-timer_list.mount' is the root file system: No such file or directory
proc-timer_list.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-keys.mount' is the root file system: No such file or directory
proc-keys.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-zero.mount' is the root file system: No such file or directory
dev-zero.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-latency_stats.mount' is the root file system: No such file or directory
proc-latency_stats.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-irq.mount' is the root file system: No such file or directory
proc-irq.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/dev-tty.mount' is the root file system: No such file or directory
dev-tty.mount: Changed dead -> mounted
Failed to determine whether '/run/credentials/proc-acpi.mount' is the root file system: No such file or directory
proc-acpi.mount: Changed dead -> mounted
test-bpf-restrict-fs: LSM BPF hooks are not supported, skipping tests.
Failed to determine whether '/tmp/systemd-temporary-EUTSnU/generator' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-EUTSnU/generator.early' is the root file system: No such file or directory
Failed to determine whether '/tmp/systemd-temporary-EUTSnU/generator.late' is the root file system: No such file or directory
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

<a id="on-452"></a>

## 452. test-btrfs · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-btrfs
```

<details>
<summary>Command output · exit 77</summary>

```text
test-btrfs: /var/tmp is not on btrfs, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-btrfs: /var/tmp is not on btrfs, skipping tests.

<a id="on-480"></a>

## 480. test-cgroup-mask · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-mask
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_cgroup_device_permissions */
/* test_cg_mask_to_string */
/* systemd not booted, skipping test_cgroup_mask */
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

/* systemd not booted, skipping test_cgroup_mask */

<a id="on-496"></a>

## 496. test-copy · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-copy
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_copy_times_clamp */
/* test_copy_with_verity */
test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device
/* test_copy_verify_linked */
/* test_copy_lock */
/* test_copy_holes_with_gaps */
/* test_copy_holes */
/* test_copy_proc */
/* test_copy_atomic */
/* test_copy_bytes_regular_file */
test_copy_bytes_regular_file_one max_bytes=18446744073709551615
test_copy_bytes_regular_file_one max_bytes=1000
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

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-copy: /var/tmp: fs-verity is not supported here, skipping tests: Inappropriate ioctl for device

<a id="on-552"></a>

## 552. test-execute · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-execute
```

<details>
<summary>Command output · exit 77</summary>

```text
test-execute: not privileged, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-execute: not privileged, skipping tests.

<a id="on-564"></a>

## 564. test-firewall-util · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-firewall-util
```

<details>
<summary>Command output · exit 77</summary>

```text
test-firewall-util: Failed to clear nftables test table, skipping tests: Operation not permitted
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-firewall-util: Failed to clear nftables test table, skipping tests: Operation not permitted

<a id="on-656"></a>

## 656. test-namespace · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-namespace
```

<details>
<summary>Command output · exit 77</summary>

```text
test-namespace: Don't have namespace support or lacking privileges, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-namespace: Don't have namespace support or lacking privileges, skipping tests.

<a id="on-687"></a>

## 687. test-path · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-path
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_path_makedirectory_directorymode */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
/* test_path_directorynotempty */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 339: path-directorynotempty.path: state = running; result = success (left: 29980461)
line 339: path-directorynotempty.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-directorynotempty.service: Failed to spawn 'start' task: Read-only file system
path-directorynotempty.service: Failed with result 'resources'.
line 339: path-directorynotempty.path: state = running; result = success (left: 29979862)
line 339: path-directorynotempty.service: state = failed; result = resources
test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.
/* test_path_unit */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 303: path-unit.path: state = running; result = success (left: 29985563)
line 303: path-mycustomunit.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-mycustomunit.service: Failed to spawn 'start' task: Read-only file system
path-mycustomunit.service: Failed with result 'resources'.
line 303: path-unit.path: state = running; result = success (left: 29984227)
line 303: path-mycustomunit.service: state = failed; result = resources
test-path: Failed to start service path-mycustomunit.service: failed/resources, skipping tests.
/* test_path_modified */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 265: path-modified.path: state = running; result = success (left: 29996271)
line 265: path-modified.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-modified.service: Failed to spawn 'start' task: Read-only file system
path-modified.service: Failed with result 'resources'.
line 265: path-modified.path: state = running; result = success (left: 29995300)
line 265: path-modified.service: state = failed; result = resources
test-path: Failed to start service path-modified.service: failed/resources, skipping tests.
/* test_path_changed */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 228: path-changed.path: state = running; result = success (left: 29997587)
line 228: path-changed.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-changed.service: Failed to spawn 'start' task: Read-only file system
path-changed.service: Failed with result 'resources'.
line 228: path-changed.path: state = running; result = success (left: 29995612)
line 228: path-changed.service: state = failed; result = resources
test-path: Failed to start service path-changed.service: failed/resources, skipping tests.
/* test_path_existsglob */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 195: path-existsglob.path: state = running; result = success (left: 29995498)
line 195: path-existsglob.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-existsglob.service: Failed to spawn 'start' task: Read-only file system
path-existsglob.service: Failed with result 'resources'.
line 195: path-existsglob.path: state = running; result = success (left: 29993709)
line 195: path-existsglob.service: state = failed; result = resources
test-path: Failed to start service path-existsglob.service: failed/resources, skipping tests.
/* test_path_exists */
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
Failed to establish memory pressure event source, ignoring: Read-only file system
Failed to establish cpu pressure event source, ignoring: Read-only file system
Failed to establish io pressure event source, ignoring: Read-only file system
line 162: path-exists.path: state = running; result = success (left: 29991731)
line 162: path-exists.service: state = dead; result = success
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
-.slice: Failed to enable/disable controllers on cgroup /, ignoring: Read-only file system
app.slice: Failed to create cgroup /app.slice: Read-only file system
path-exists.service: Failed to spawn 'start' task: Read-only file system
path-exists.service: Failed with result 'resources'.
line 162: path-exists.path: state = running; result = success (left: 29990580)
line 162: path-exists.service: state = failed; result = resources
test-path: Failed to start service path-exists.service: failed/resources, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-path: Failed to start service path-directorynotempty.service: failed/resources, skipping tests.

<a id="on-690"></a>

## 690. test-pe-binary · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-pe-binary
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_uki_hash_empty_pe_does_not_reject */
Loaded shared library 'libcrypto.so.4' via dlopen().
/* test_uki_hash_one_bad_among_many_rejected */
Hashing 16 @ 408 → 424
Section .linux with SHA256 is 374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb.
Hashing 0 @ 0 → 0
Section VirtualSize exceeds SizeOfRawData by 67108865 bytes (cap 67108864); refusing to hash.
/* test_uki_hash_canonical_42344_reproducer_pattern */
Hashing 0 @ 0 → 0
Section VirtualSize exceeds SizeOfRawData by 4278190080 bytes (cap 67108864); refusing to hash.
/* test_uki_hash_max_virtual_size_rejected */
Hashing 0 @ 0 → 0
Section VirtualSize exceeds SizeOfRawData by 4294967295 bytes (cap 67108864); refusing to hash.
/* test_uki_hash_one_over_cap_rejected */
Hashing 0 @ 0 → 0
Section VirtualSize exceeds SizeOfRawData by 67108865 bytes (cap 67108864); refusing to hash.
/* test_uki_hash_at_cap_boundary */
test-pe-binary: slow tests disabled, skipping tests.
/* test_uki_hash_one_byte_padding */
Hashing 16 @ 368 → 384
Section .initrd with SHA256 is 0a88111852095cae045340ea1f0b279944b2a756a213d9b50107d7489771e159.
/* test_uki_hash_no_padding */
Hashing 16 @ 368 → 384
Section .initrd with SHA256 is 374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb.
/* test_pe_read_section_data_reads_raw_data_only */
/* test_pe_load_sections_multi_one_past_eof */
PE section raw data exceeds file size.
/* test_pe_load_sections_multi_all_valid */
/* test_pe_load_sections_zero_sections */
/* test_pe_load_sections_uint32_overflow_sum */
PE section raw data exceeds file size.
/* test_pe_load_sections_size_zero_pointer_zero */
/* test_pe_load_sections_size_zero_with_huge_pointer */
/* test_pe_load_sections_pointer_way_past_eof */
PE section raw data exceeds file size.
/* test_pe_load_sections_section_past_eof_by_one */
PE section raw data exceeds file size.
/* test_pe_load_sections_section_exactly_fills_file */
/* test_pe_load_sections_valid_in_bounds */
/* test_pe_load_headers_optional_header_too_small */
Optional header too small.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-pe-binary: slow tests disabled, skipping tests.

<a id="on-702"></a>

## 702. test-procfs-util · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-procfs-util
```

<details>
<summary>Command output · exit 77</summary>

```text
Current system CPU time: 1d 17h 43min 58.330000s
Current CPU ticks: user=7598491 nice=151257 system=2797684 idle=796291817 iowait=543392 irq=3622985 softirq=853416 steal=0
Current memory usage: 2.1G
Current number of tasks: 873
kernel.pid_max: 4194304
kernel.threads-max: 62587
Limit of tasks: 62587
Reducing limit by one to 62586…
test-procfs-util: can't set tasks limit, skipping tests: Permission denied
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-procfs-util: can't set tasks limit, skipping tests: Permission denied

<a id="on-712"></a>

## 712. test-recurse-dir · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-recurse-dir
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_must_be_flags */
test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-recurse-dir: nftw mountpoint detection produces false-positives on overlayfs, skipping tests.

<a id="on-727"></a>

## 727. test-sd-device-monitor · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device-monitor
```

<details>
<summary>Command output · exit 77</summary>

```text
test-sd-device-monitor: Running in container, skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-sd-device-monitor: Running in container, skipping tests.

<a id="on-776"></a>

## 776. test-udev.py · SKIP

```sh
python3 /usr/lib/systemd/tests/unit-tests/test-udev.py
```

<details>
<summary>Command output · exit 77</summary>

```text
Running in a container, skipping the test
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

Running in a container, skipping the test

<a id="on-783"></a>

## 783. test-unit-name · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-unit-name
```

<details>
<summary>Command output · exit 77</summary>

```text
Failed to start transient scope unit: The permission of the setuid helper is not correct
Couldn't allocate a scope unit for this test, proceeding without.
/* test_unit_name_prefix_equal */
/* test_unit_name_from_dbus_path */
/* test_unit_name_to_prefix */
/* test_unit_name_path_unescape */
/* test_unit_name_template */
/* test_unit_name_escape */
/* test_unit_name_to_instance */
/* test_build_parent_slice */
/* test_build_subslice */
/* test_slice_name_is_valid */
/* test_unit_name_build */
/* test_unit_name_change_suffix */
/* test_unit_prefix_is_valid */
/* test_unit_instance_is_valid */
/* systemd not booted, skipping test_unit_printf */
/* test_unit_name_mangle_with_suffix_strict */
Unit name "foo.mount" has unit type "mount", but "service" is expected.
Unit name "foo.service" has unit type "service", but "scope" is expected.
Path "/home" resolves to unit type "mount", but "service" is expected.
Path "/dev/sda" resolves to unit type "device", but "service" is expected.
Unit name "foo.automount" has unit type "automount", but "mount" is expected.
Unit name "foo.mount" has unit type "mount", but "automount" is expected.
Unit name "foo@bar.timer" has unit type "timer", but "service" is expected.
/* test_unit_name_mangle_with_suffix */
/* test_unit_name_mangle */
Invalid unit name "üxknürz.service" escaped as "\xc3\xbcxkn\xc3\xbcrz.service" (maybe you should use systemd-escape?).
Invalid unit name "_____####----.....service" escaped as "_____\x23\x23\x23\x23----.....service" (maybe you should use systemd-escape?).
Invalid unit name "_____##@;;;,,,##----.....service" escaped as "_____\x23\x23@\x3b\x3b\x3b\x2c\x2c\x2c\x23\x23----.....service" (maybe you should use systemd-escape?).
Invalid unit name "xxx@@@@/////\\\\\yyy.service" escaped as "xxx@@@@-----\\\\\yyy.service" (maybe you should use systemd-escape?).
Invalid unit name "ü*" escaped as "\xc3\xbc*" (maybe you should use systemd-escape?).
/* test_unit_name_to_path */
/* test_unit_name_from_path_instance */
/* test_unit_name_from_path */
/* test_unit_name_is_hashed */
/* test_unit_name_replace_instance */
/* test_unit_name_is_valid */
foo.service ( plain instance template ): yes
foo.service ( plain ): yes
foo.service (  instance ): no
foo.service (  template ): no
foo.service (  instance template ): no
foo@bar.service ( plain instance template ): yes
foo@bar.service ( plain ): no
foo@bar.service (  instance ): yes
foo@bar.service (  template ): no
foo@bar.service (  instance template ): yes
foo@bar@bar.service ( plain instance template ): yes
foo@bar@bar.service ( plain ): no
foo@bar@bar.service (  instance ): yes
foo@bar@bar.service (  template ): no
foo@bar@bar.service (  instance template ): yes
foo@.service ( plain instance template ): yes
foo@.service ( plain ): no
foo@.service (  instance ): no
foo@.service (  template ): yes
foo@.service (  instance template ): yes
.test.service ( plain ): yes
.test@.service (  template ): yes
_strange::::.service ( plain instance template ): yes
.service ( plain instance template ): no
 ( plain instance template ): no
foo.waldo ( plain instance template ): no
@.service ( plain instance template ): no
@piep.service ( plain instance template ): no
user@1000.slice ( plain instance template ): yes
user@1000.slice (  instance ): yes
user@1000.slice (  template ): no
foo@%i.service ( plain instance template ): no
foo@%i.service (  instance ): no
foo@%%i.service (  instance ): no
foo@%%i%f.service (  instance ): no
foo@%F.service (  instance ): no
foo.target.wants/plain.service ( plain instance template ): no
foo.target.conf/foo.conf ( plain instance template ): no
foo.target.requires/plain.socket ( plain instance template ): no
graphical.target ( plain ): yes
got: foo@.service, expected: foo@.service
got: n/a, expected: n/a
foo.service
home.mount
dev-sda.device
\xc3\xbcxkn\xc3\xbcrz.service
foobar-meh...waldi.service
_____\x23\x23\x23\x23----.....service
_____\x23\x23@\x3b\x3b\x3b\x2c\x2c\x2c\x23\x23----.....service
xxx@@@@-----\\\\\yyy.service
n/a
foo.service
foo.service
foo*
\xc3\xbc*
waldo@waldo.mount
waldo@waldo-quuix.mount
waldo@-.mount
waldo@-.mount
waldo@-.mount
n/a
n/a
wa--ldo@\x2d\x2d.mount
waldo.mount
/waldo
waldo-quuix.mount
/waldo/quuix
waldo-quuix.mount
/waldo/quuix
-.mount
/
-.mount
/
-.mount
/
n/a
foo-bar.mount
/foo/bar
waldoaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa_7736d9ed33c2ec55.mount
foo@waldo.service
foo@waldo.service
n/a
n/a
n/a
n/a
n/a
n/a
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

/* systemd not booted, skipping test_unit_printf */

<a id="on-803"></a>

## 803. test-watch-pid · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/test-watch-pid
```

<details>
<summary>Command output · exit 77</summary>

```text
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=AddMatch cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.19 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd1 path=/org/freedesktop/systemd1 interface=org.freedesktop.systemd1.Manager member=StartTransientUnit cookie=3 reply_cookie=0 signature=ssa(sv)a(sa(sv)) error-name=n/a error-message=n/a
Got message type=error sender=org.freedesktop.DBus destination=:1.19 path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=3 signature=s error-name=org.freedesktop.DBus.Error.Spawn.PermissionsInvalid error-message=The permission of the setuid helper is not correct
Failed to start transient scope unit: The permission of the setuid helper is not correct
Bus n/a: changing state RUNNING → CLOSED
Couldn't allocate a scope unit for this test, proceeding without.
test-watch-pid: cgroupfs not available, skipping tests: Read-only file system
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-watch-pid: cgroupfs not available, skipping tests: Read-only file system

<a id="on-808"></a>

## 808. test-console-stdio · SKIP

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-console-stdio
```

<details>
<summary>Command output · exit 77</summary>

```text
/* test_make_console_stdio */
test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
```

</details>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "SYSTEMD_HOSTNAME_WORDLIST_PATH": "/evidence/hostname-wordlist",
    "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/private-session-bus",
    "DBUS_SYSTEM_BUS_ADDRESS": "unix:path=/tmp/tester/private-system-bus",
    "SYSTEMD_TEST_DATA": "/usr/lib/systemd/tests/testdata"
  }
}
```

</details>

test-console-stdio: Set SYSTEMD_TEST_CONSOLE=1 on a dedicated inactive VT., skipping tests.
