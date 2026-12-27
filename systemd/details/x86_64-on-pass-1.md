# systemd · x86_64 · PASS · 1–97

Only program outcomes were recorded.

<a id="on-401"></a>

## 401. test-bus-benchmark · PASS

```sh
python3 -c 'import subprocess,sys
p=sys.argv[1]
for args in [[p,'"'"'chart'"'"','"'"'direct'"'"','"'"'1ms'"'"'],['"'"'dbus-run-session'"'"','"'"'--'"'"',p,'"'"'chart'"'"','"'"'legacy'"'"','"'"'1ms'"'"']]:
 print('"'"'SCENARIO'"'"',args,flush=True);subprocess.run(args,check=True)
' /usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-401.log.gz)

```text
SCENARIO ['/usr/lib/systemd/tests/unit-tests/manual/test-bus-benchmark', 'chart', 'direct', '1ms']
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus on fds 3/3 (socket:[7241727], socket:[7241727])...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus on fds 4/4 (socket:[7241728], socket:[7241728])...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → RUNNING
Bus n/a: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Ping cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Ping  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work cookie=2 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work  cookie=2 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=2 reply_cookie=2 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=2 reply_cookie=2 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work cookie=3 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work  cookie=3 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=3 reply_cookie=3 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=3 reply_cookie=3 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work cookie=4 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/ interface=benchmark.server member=Work  cookie=4 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=4 reply_cookie=4 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=4 reply_cookie=4 signature=n/a error-name=n/a error-message=n/a

[... output omitted ...]

Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=29 reply_cookie=29 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=30 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=30 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=30 reply_cookie=30 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=30 reply_cookie=30 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=31 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=31 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=31 reply_cookie=31 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=31 reply_cookie=31 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=32 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=32 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=32 reply_cookie=32 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=32 reply_cookie=32 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Work cookie=33 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Work  cookie=33 reply_cookie=0 signature=ay error-name=n/a error-message=n/a
Sent message type=method_return sender=n/a destination=:1.1 path=n/a interface=n/a member=n/a cookie=33 reply_cookie=33 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=:1.0 destination=:1.1 path=n/a interface=n/a member=n/a  cookie=33 reply_cookie=33 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=:1.0 path=/ interface=benchmark.server member=Exit cookie=34 reply_cookie=0 signature=t error-name=n/a error-message=n/a
Got message type=method_call sender=:1.1 destination=:1.0 path=/ interface=benchmark.server member=Exit  cookie=34 reply_cookie=0 signature=t error-name=n/a error-message=n/a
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

<a id="on-402"></a>

## 402. test-chase-manual · PASS

```sh
python3 -c 'import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/chase-acceptance'"'"');root.mkdir();target=root/'"'"'input'"'"';target.write_text('"'"'fixture'"'"');link=root/'"'"'link'"'"';link.symlink_to('"'"'input'"'"')
for args in [[p,'"'"'--open'"'"',str(link)],[p,'"'"'--nofollow'"'"',str(link)],[p,str(root/'"'"'..'"'"'/'"'"'chase-acceptance'"'"'/'"'"'input'"'"')]]:
 r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);print(r.stdout,flush=True);assert r.returncode==0 and '"'"'failed:'"'"' not in r.stdout.lower() and str(root) in r.stdout
' /usr/lib/systemd/tests/unit-tests/manual/test-chase-manual
```

<details>
<summary>Command output · exit 0</summary>

```text
/tmp/chase-acceptance/link → /tmp/chase-acceptance/input

/tmp/chase-acceptance/link → /tmp/chase-acceptance/link

/tmp/chase-acceptance/../chase-acceptance/input → /tmp/chase-acceptance/input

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

<a id="on-403"></a>

## 403. test-coredump-vacuum · PASS

```sh
python3 -c 'import subprocess,sys,pathlib,time
root=pathlib.Path('"'"'/var/lib/systemd/coredump'"'"');root.mkdir(parents=True,exist_ok=True)
for i in range(10):(root/('"'"'core.acceptance.0.0123456789abcdef0123456789abcdef.1.%d'"'"'%i)).write_bytes(b'"'"'x'"'"'*16384)
subprocess.run([sys.argv[1]],check=True);remaining=sum(p.stat().st_blocks*512 for p in root.iterdir() if p.is_file());print('"'"'remaining allocated bytes'"'"',remaining,flush=True);assert remaining<=70*1024
' /usr/lib/systemd/tests/unit-tests/manual/test-coredump-vacuum
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-409"></a>

## 409. test-hostname-pick-word · PASS

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-hostname-pick-word
```

<details>
<summary>Command output · exit 0</summary>

```text
birch
iris
fern
grove
birch
cedar
elm
fern
birch
amber
hazel
fern
elm
juniper
amber
elm
amber
fern
grove
grove
iris
fern
delta
hazel
birch
amber
fern
juniper
hazel
cedar
juniper
hazel
delta
hazel
birch
grove
fern
elm
birch
delta
delta
amber
hazel
amber
hazel
fern
cedar
elm
amber
delta
amber
cedar
juniper
iris
delta
cedar
amber
birch
fern
amber
elm
fern
juniper
cedar
delta
juniper
hazel
elm
fern
grove
juniper
hazel
amber
hazel
juniper
hazel
birch
grove
birch
hazel
fern
iris
iris
hazel
grove
iris
iris
birch
cedar
grove
cedar
iris
hazel
grove
fern
amber
delta
amber
juniper
hazel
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

<a id="on-411"></a>

## 411. test-install · PASS

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-install
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-411.log.gz)

```text
Found unit autovt@.service at /usr/lib/systemd/system/getty@.service (regular file)
Found unit ctrl-alt-del.target at /usr/lib/systemd/system/reboot.target (regular file)
Found unit dbus-org.freedesktop.resolve1.service at /usr/lib/systemd/system/systemd-resolved.service (regular file)
Found unit dbus-org.freedesktop.network1.service at /usr/lib/systemd/system/systemd-networkd.service (regular file)
Found unit rpmconfigcheck.service at /usr/lib/systemd/system/rpmconfigcheck.service (regular file)
Found unit dnf-automatic.service at /usr/lib/systemd/system/dnf5-automatic.service (regular file)
Found unit dnf-automatic.timer at /usr/lib/systemd/system/dnf5-automatic.timer (regular file)
Found unit dnf5-automatic.service at /usr/lib/systemd/system/dnf5-automatic.service (regular file)
Found unit dnf5-automatic.timer at /usr/lib/systemd/system/dnf5-automatic.timer (regular file)
Found unit dnf5-makecache.service at /usr/lib/systemd/system/dnf5-makecache.service (regular file)
Found unit dnf5-makecache.timer at /usr/lib/systemd/system/dnf5-makecache.timer (regular file)
Found unit dnf5-offline-transaction-cleanup.service at /usr/lib/systemd/system/dnf5-offline-transaction-cleanup.service (regular file)
Found unit dnf5-offline-transaction.service at /usr/lib/systemd/system/dnf5-offline-transaction.service (regular file)
Found unit systemd-sysusers.service at /usr/lib/systemd/system/systemd-sysusers.service (regular file)
Found unit audit-rules.service at /usr/lib/systemd/system/audit-rules.service (regular file)
Found unit auditd.service at /usr/lib/systemd/system/auditd.service (regular file)
Found unit dbus-broker.service at /usr/lib/systemd/system/dbus-broker.service (regular file)
Found unit pam_namespace.service at /usr/lib/systemd/system/pam_namespace.service (regular file)
Found unit lastlog2-import.service at /usr/lib/systemd/system/lastlog2-import.service (regular file)
Found unit basic.target at /usr/lib/systemd/system/basic.target (regular file)
Found unit blockdev@.target at /usr/lib/systemd/system/blockdev@.target (regular file)
Found unit bluetooth.target at /usr/lib/systemd/system/bluetooth.target (regular file)
Found unit boot-complete.target at /usr/lib/systemd/system/boot-complete.target (regular file)
Found unit breakpoint-pre-basic.service at /usr/lib/systemd/system/breakpoint-pre-basic.service (regular file)
Found unit breakpoint-pre-mount.service at /usr/lib/systemd/system/breakpoint-pre-mount.service (regular file)
Found unit breakpoint-pre-switch-root.service at /usr/lib/systemd/system/breakpoint-pre-switch-root.service (regular file)
Found unit breakpoint-pre-udev.service at /usr/lib/systemd/system/breakpoint-pre-udev.service (regular file)
Found unit capsule.slice at /usr/lib/systemd/system/capsule.slice (regular file)
Found unit capsule@.service at /usr/lib/systemd/system/capsule@.service (regular file)
Found unit clonesetup.target at /usr/lib/systemd/system/clonesetup.target (regular file)
Found unit console-getty.service at /usr/lib/systemd/system/console-getty.service (regular file)
Found unit container-getty@.service at /usr/lib/systemd/system/container-getty@.service (regular file)
Found unit cryptsetup-pre.target at /usr/lib/systemd/system/cryptsetup-pre.target (regular file)
Found unit cryptsetup.target at /usr/lib/systemd/system/cryptsetup.target (regular file)

[... output omitted ...]

Unit file avahi-daemon.service is masked, ignoring.
/*** disable2 ***/
Linked unit file: /etc/systemd/system/avahi-daemon.service → /dev/null
Unit file avahi-daemon.service is masked, ignoring.
Linked unit file: /etc/systemd/system/avahi-daemon.service → /dev/null
Found unit avahi-daemon.service at /etc/systemd/system/avahi-daemon.service (mask)
/*** umask ***/
Linked unit file: /etc/systemd/system/avahi-daemon.service → /dev/null
Found unit avahi-daemon.service at /usr/lib/systemd/system/avahi-daemon.service (regular file)
/*** enable files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Found unit test.service at /home/lennart/test.service (regular file)
/*** disable files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Cannot find unit test.service.
Failed to discover unit test.service: No such file or directory
/*** link files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Found unit test.service at /home/lennart/test.service (regular file)
/*** disable files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Cannot find unit test.service.
Failed to discover unit test.service: No such file or directory
/*** link files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Found unit test.service at /home/lennart/test.service (regular file)
/*** reenable files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Found unit test.service at /home/lennart/test.service (regular file)
/*** disable files2 ***/
Linked unit file: /etc/systemd/system/test.service → /home/lennart/test.service
Cannot find unit test.service.
Failed to discover unit test.service: No such file or directory
/*** preset files ***/
Preset files say enable avahi-daemon.service.
Found unit avahi-daemon.service at /usr/lib/systemd/system/avahi-daemon.service (regular file)
ln -s '/usr/lib/systemd/system/avahi-daemon.service' '/etc/systemd/system/multi-user.target.wants/avahi-daemon.service'
rm '/etc/systemd/system/multi-user.target.wants/avahi-daemon.service'
ln -s '/dev/null' '/etc/systemd/system/avahi-daemon.service'
rm '/etc/systemd/system/avahi-daemon.service'
ln -s '/dev/null' '/etc/systemd/system/avahi-daemon.service'
rm '/etc/systemd/system/avahi-daemon.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/test.service'
rm '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/test.service'
rm '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/test.service'
ln -s '/home/lennart/test.service' '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/multi-user.target.wants/test.service'
rm '/etc/systemd/system/test.service'
ln -s '/usr/lib/systemd/system/avahi-daemon.service' '/etc/systemd/system/multi-user.target.wants/avahi-daemon.service'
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

<a id="on-414"></a>

## 414. test-journal-dump · PASS

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-journal-dump /var/tmp/journal-12n5dJ/test-compress.journal
```

<details>
<summary>Command output · exit 0</summary>

```text
File path: /var/tmp/journal-12n5dJ/test-compress.journal
File ID: 075d6a34152648a58ebfecf3deec7820
Machine ID: 0123456789abcdef0123456789abcdef
Boot ID: 00000000000000000000000000000000
Sequential number ID: 075d6a34152648a58ebfecf3deec7820
State: OFFLINE
Compatible flags: TAIL_ENTRY_BOOT_ID
Incompatible flags: COMPRESSED-ZSTD KEYED-HASH
Header size: 272
Arena size: 8388336
Data hash table size: 2047
Field hash table size: 1023
Rotate suggested: no
Head sequential number: 0 (0)
Tail sequential number: 0 (0)
Head realtime timestamp:  ---  (0)
Tail realtime timestamp:  ---  (0)
Tail monotonic timestamp: 0 (0)
Objects: 2
Entry objects: 0
Data objects: 0
Data hash table fill: 0.0%
Field objects: 0
Field hash table fill: 0.0%
Tag objects: 0
Entry array objects: 0
Deepest field hash chain: 0
Deepest data hash chain: 0
Disk usage: 8M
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

<a id="on-424"></a>

## 424. test-sleep · PASS

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-sleep 1ms
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-425"></a>

## 425. test-tar · PASS

```sh
python3 -c 'import subprocess,sys,pathlib
p=sys.argv[1];root=pathlib.Path('"'"'/tmp/tar-acceptance'"'"');root.mkdir();src=root/'"'"'source'"'"';src.mkdir();(src/'"'"'payload'"'"').write_bytes(b'"'"'installed tar roundtrip\n'"'"'*128);archive=root/'"'"'data.tar'"'"';dst=root/'"'"'restored'"'"'
for args in [[p,'"'"'-c'"'"',str(archive),str(src)],[p,'"'"'-x'"'"',str(archive),str(dst)]]:subprocess.run(args,check=True)
assert (dst/'"'"'payload'"'"').read_bytes()==(src/'"'"'payload'"'"').read_bytes();print('"'"'create/extract payload bytes matched'"'"',flush=True)
' /usr/lib/systemd/tests/unit-tests/manual/test-tar
```

<details>
<summary>Command output · exit 0</summary>

```text
Loaded shared library 'libarchive.so.13' via dlopen().
Archiving '.'...
Loaded shared library 'libacl.so.1' via dlopen().
Archiving './payload'...
inner sparse block 0…3072 (3072)
Loaded shared library 'libarchive.so.13' via dlopen().
create/extract payload bytes matched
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

<a id="on-426"></a>

## 426. test-thp · PASS

```sh
python3 -c 'import subprocess,sys,ctypes,errno
libc=ctypes.CDLL(None,use_errno=True)
for mode,flag,advised in [('"'"'no-disable'"'"',0,0),('"'"'disable'"'"',1,0),('"'"'madvise'"'"',1,2)]:
 child=subprocess.run(['"'"'python3'"'"','"'"'-c'"'"','"'"'import ctypes,os,sys;libc=ctypes.CDLL(None,use_errno=True);r=libc.prctl(41,int(sys.argv[2]),int(sys.argv[4]),0,0);print("prctl",r,"errno",ctypes.get_errno(),flush=True);sys.exit(77) if r<0 else os.execv(sys.argv[1],[sys.argv[1],sys.argv[3]])'"'"',sys.argv[1],str(flag),mode,str(advised)])
 if child.returncode==77:print('"'"'test skipped: kernel does not support THP mode '"'"'+mode,flush=True)
 else:assert child.returncode==0,(mode,child.returncode)
' /usr/lib/systemd/tests/unit-tests/manual/test-thp
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl 0 errno 0
prctl 0 errno 0
prctl 0 errno 0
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

<a id="on-428"></a>

## 428. test-acl-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-acl-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fd_acl_make_read_only */
# file: /tmp/test-empty.f8npgz
# owner: root
# group: root
user::rw-
user:bin:rwx
group::---
mask::rwx
other::---

  File: /tmp/test-empty.f8npgz
  Size: 0         	Blocks: 0          IO Block: 4096   regular empty file
Device: 0,86	Inode: 3558573     Links: 1
Access: (0670/-rw-rwx---)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2026-12-26 07:18:18.003067695 +0000
Modify: 2026-12-26 07:18:18.003067695 +0000
Change: 2026-12-26 07:18:18.004232034 +0000
 Birth: 2026-12-26 07:18:18.003067695 +0000
read-only
# file: /tmp/test-empty.f8npgz
# owner: root
# group: root
user::r--
user:bin:rwx	#effective:r-x
group::---
mask::r-x
other::---

  File: /tmp/test-empty.f8npgz
  Size: 0         	Blocks: 0          IO Block: 4096   regular empty file
Device: 0,86	Inode: 3558573     Links: 1
Access: (0450/-r--r-x---)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2026-12-26 07:18:18.003067695 +0000
Modify: 2026-12-26 07:18:18.003067695 +0000
Change: 2026-12-26 07:18:18.025885182 +0000
 Birth: 2026-12-26 07:18:18.003067695 +0000
writable
# file: /tmp/test-empty.f8npgz
# owner: root
# group: root
user::rw-
user:bin:rwx	#effective:r-x
group::---
mask::r-x
other::---

  File: /tmp/test-empty.f8npgz
  Size: 0         	Blocks: 0          IO Block: 4096   regular empty file
Device: 0,86	Inode: 3558573     Links: 1
Access: (0650/-rw-r-x---)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2026-12-26 07:18:18.003067695 +0000
Modify: 2026-12-26 07:18:18.003067695 +0000
Change: 2026-12-26 07:18:18.034813764 +0000
 Birth: 2026-12-26 07:18:18.003067695 +0000
read-only
# file: /tmp/test-empty.f8npgz
# owner: root
# group: root
user::r--
user:bin:rwx	#effective:r-x
group::---
mask::r-x
other::---

  File: /tmp/test-empty.f8npgz
  Size: 0         	Blocks: 0          IO Block: 4096   regular empty file
Device: 0,86	Inode: 3558573     Links: 1
Access: (0450/-r--r-x---)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2026-12-26 07:18:18.003067695 +0000
Modify: 2026-12-26 07:18:18.003067695 +0000
Change: 2026-12-26 07:18:18.045726475 +0000
 Birth: 2026-12-26 07:18:18.003067695 +0000
/* test_add_acls_for_user */
-rw-r----- 1 root root 0 Dec 26 07:18 /tmp/test-empty.wyriE1
# file: /tmp/test-empty.wyriE1
# owner: root
# group: root
user::rw-
group::r--
other::---

fd_add_uid_acl_permission(3, 65534, ACL_READ): Success
-rw-r-----+ 1 root root 0 Dec 26 07:18 /tmp/test-empty.wyriE1
# file: /tmp/test-empty.wyriE1
# owner: root
# group: root
user::rw-
user:nobody:r--
group::r--
mask::r--
other::---

-rw-r-----+ 1 root root 0 Dec 26 07:18 /tmp/test-empty.wyriE1
# file: /tmp/test-empty.wyriE1
# owner: root
# group: root
user::rw-
user:nobody:r--
group::r--
mask::r--
other::---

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

<a id="on-429"></a>

## 429. test-af-list · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-af-list
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_af_list */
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

<a id="on-430"></a>

## 430. test-alloc-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-alloc-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_malloc_size_safe */
requested=18844 vs. malloc_size=18856 vs. gcc_size=18844
requested=17456 vs. malloc_size=17464 vs. gcc_size=18446744073709551615
requested=12008 vs. malloc_size=12008 vs. gcc_size=18446744073709551615
requested=43352 vs. malloc_size=43352 vs. gcc_size=18446744073709551615
requested=49568 vs. malloc_size=49576 vs. gcc_size=18446744073709551615
requested=68832 vs. malloc_size=68840 vs. gcc_size=18446744073709551615
requested=41424 vs. malloc_size=41432 vs. gcc_size=18446744073709551615
requested=45328 vs. malloc_size=45336 vs. gcc_size=18446744073709551615
requested=103608 vs. malloc_size=103608 vs. gcc_size=18446744073709551615
requested=25848 vs. malloc_size=25848 vs. gcc_size=18446744073709551615
requested=65128 vs. malloc_size=65128 vs. gcc_size=18446744073709551615
requested=78736 vs. malloc_size=78744 vs. gcc_size=18446744073709551615
requested=15712 vs. malloc_size=15720 vs. gcc_size=18446744073709551615
requested=46008 vs. malloc_size=46008 vs. gcc_size=18446744073709551615
requested=106416 vs. malloc_size=106424 vs. gcc_size=18446744073709551615
requested=118408 vs. malloc_size=118408 vs. gcc_size=18446744073709551615
requested=85928 vs. malloc_size=85928 vs. gcc_size=18446744073709551615
requested=116920 vs. malloc_size=116920 vs. gcc_size=18446744073709551615
requested=19464 vs. malloc_size=19464 vs. gcc_size=18446744073709551615
requested=92816 vs. malloc_size=92824 vs. gcc_size=18446744073709551615
requested=1680 vs. malloc_size=1688 vs. gcc_size=18446744073709551615
requested=106792 vs. malloc_size=106792 vs. gcc_size=18446744073709551615
requested=25960 vs. malloc_size=25960 vs. gcc_size=18446744073709551615
requested=113008 vs. malloc_size=113016 vs. gcc_size=18446744073709551615
requested=130920 vs. malloc_size=130920 vs. gcc_size=18446744073709551615
requested=60320 vs. malloc_size=60328 vs. gcc_size=18446744073709551615
requested=92560 vs. malloc_size=92568 vs. gcc_size=18446744073709551615
requested=44560 vs. malloc_size=44568 vs. gcc_size=18446744073709551615
requested=29096 vs. malloc_size=29096 vs. gcc_size=18446744073709551615
requested=108376 vs. malloc_size=108376 vs. gcc_size=18446744073709551615
requested=5400 vs. malloc_size=5400 vs. gcc_size=18446744073709551615
requested=25296 vs. malloc_size=25304 vs. gcc_size=18446744073709551615
requested=98288 vs. malloc_size=98296 vs. gcc_size=18446744073709551615
requested=122552 vs. malloc_size=122552 vs. gcc_size=18446744073709551615
requested=31936 vs. malloc_size=31944 vs. gcc_size=18446744073709551615
requested=40000 vs. malloc_size=40008 vs. gcc_size=18446744073709551615
requested=53440 vs. malloc_size=53448 vs. gcc_size=18446744073709551615
requested=67488 vs. malloc_size=67496 vs. gcc_size=18446744073709551615
requested=130208 vs. malloc_size=130216 vs. gcc_size=18446744073709551615
requested=102368 vs. malloc_size=102376 vs. gcc_size=18446744073709551615
requested=89016 vs. malloc_size=89016 vs. gcc_size=18446744073709551615
requested=29176 vs. malloc_size=29176 vs. gcc_size=18446744073709551615
requested=26600 vs. malloc_size=26600 vs. gcc_size=18446744073709551615
requested=94440 vs. malloc_size=94440 vs. gcc_size=18446744073709551615
requested=59312 vs. malloc_size=59320 vs. gcc_size=18446744073709551615
requested=86032 vs. malloc_size=86040 vs. gcc_size=18446744073709551615
requested=92576 vs. malloc_size=92584 vs. gcc_size=18446744073709551615
requested=77264 vs. malloc_size=77272 vs. gcc_size=18446744073709551615
requested=130192 vs. malloc_size=130200 vs. gcc_size=18446744073709551615
requested=4256 vs. malloc_size=4264 vs. gcc_size=18446744073709551615
requested=16648 vs. malloc_size=16648 vs. gcc_size=18446744073709551615
/* test_auto_erase_memory */
p1: 0x7ffea8c9ef40 p2: 0x7ffea8c9ef38
/* test_cleanup_order */
x1: 0x7ffea8c9ef44
x2: 0x7ffea8c9ef40
y: 0x7ffea8c9ef38
z: 0x7ffea8c9ef3c
cleanup2(0x7ffea8c9ef38)
cleanup3(0x7ffea8c9ef3c)
cleanup1(0x7ffea8c9ef40)
cleanup1(0x7ffea8c9ef44)
/* test_bool_assign */
/* test_memdup_multiply_and_greedy_realloc */
/* test_GREEDY_REALLOC */
/* test_alloca */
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

<a id="on-431"></a>

## 431. test-architecture · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-architecture
```

<details>
<summary>Command output · exit 0</summary>

```text
virtualization=container id=podman
uname architecture=x86-64
native architecture=x86-64
primary library architecture=x86_64-linux-gnu
Good for inclusion in .v/ filenames: alpha
Good for inclusion in .v/ filenames: arc
Good for inclusion in .v/ filenames: arc-be
Good for inclusion in .v/ filenames: arm
Good for inclusion in .v/ filenames: arm64
Good for inclusion in .v/ filenames: arm64-be
Good for inclusion in .v/ filenames: arm-be
Good for inclusion in .v/ filenames: cris
Good for inclusion in .v/ filenames: ia64
Good for inclusion in .v/ filenames: loongarch64
Good for inclusion in .v/ filenames: m68k
Good for inclusion in .v/ filenames: mips
Good for inclusion in .v/ filenames: mips64
Good for inclusion in .v/ filenames: mips64-le
Good for inclusion in .v/ filenames: mips-le
Good for inclusion in .v/ filenames: nios2
Good for inclusion in .v/ filenames: parisc
Good for inclusion in .v/ filenames: parisc64
Good for inclusion in .v/ filenames: ppc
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

<a id="on-432"></a>

## 432. test-argv-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-argv-util
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-433"></a>

## 433. test-arphrd-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-arphrd-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_arphrd */
0: NETROM
1: ETHER
2: EETHER
3: AX25
4: PRONET
5: CHAOS
6: IEEE802
7: ARCNET
8: APPLETLK
15: DLCI
19: ATM
23: METRICOM
24: IEEE1394
27: EUI64
32: INFINIBAND
256: SLIP
257: CSLIP
258: SLIP6
259: CSLIP6
260: RSRVD
264: ADAPT
270: ROSE
271: X25
272: HWX25
280: CAN
290: MCTP
512: PPP
513: CISCO
516: LAPB
517: DDCMP
518: RAWHDLC
519: RAWIP
768: TUNNEL
769: TUNNEL6
770: FRAD
771: SKIP
772: LOOPBACK
773: LOCALTLK
774: FDDI
775: BIF
776: SIT
777: IPDDP
778: IPGRE
779: PIMREG
780: HIPPI
781: ASH
782: ECONET
783: IRDA
784: FCPP
785: FCAL
786: FCPL
787: FCFABRIC
800: IEEE802_TR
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

<a id="on-434"></a>

## 434. test-ask-password-agent · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-ask-password-agent
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_prompt_fields_are_safe */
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

<a id="on-435"></a>

## 435. test-async · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-async
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_asynchronous_rm_rf */
Successfully forked off intermediary '(sd-rmrf)' as PID 193.
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(subreaper)' as PID 195.
Skipping PR_SET_MM, as we don't have privileges.
Successfully forked off '(sd-rmrf)' as PID 196.
'(subreaper)' succeeded.
/* test_asynchronous_close */
Successfully forked off '(subreaper)' as PID 199.
Skipping PR_SET_MM, as we don't have privileges.
'(subreaper)' succeeded.
/* test_asynchronous_sync */
Successfully forked off '(sd-sync)' as PID 201.
Skipping PR_SET_MM, as we don't have privileges.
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

<a id="on-436"></a>

## 436. test-audit-type · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-audit-type
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-436.log.gz)

```text
/* test_audit_type */
0 → (null) → AUDIT0000
1 → (null) → AUDIT0001
2 → (null) → AUDIT0002
3 → (null) → AUDIT0003
4 → (null) → AUDIT0004
5 → (null) → AUDIT0005
6 → (null) → AUDIT0006
7 → (null) → AUDIT0007
8 → (null) → AUDIT0008
9 → (null) → AUDIT0009
10 → (null) → AUDIT0010
11 → (null) → AUDIT0011
12 → (null) → AUDIT0012
13 → (null) → AUDIT0013
14 → (null) → AUDIT0014
15 → (null) → AUDIT0015
16 → (null) → AUDIT0016
17 → (null) → AUDIT0017
18 → (null) → AUDIT0018
19 → (null) → AUDIT0019
20 → (null) → AUDIT0020
21 → (null) → AUDIT0021
22 → (null) → AUDIT0022
23 → (null) → AUDIT0023
24 → (null) → AUDIT0024
25 → (null) → AUDIT0025
26 → (null) → AUDIT0026
27 → (null) → AUDIT0027
28 → (null) → AUDIT0028
29 → (null) → AUDIT0029
30 → (null) → AUDIT0030
31 → (null) → AUDIT0031
32 → (null) → AUDIT0032
33 → (null) → AUDIT0033
34 → (null) → AUDIT0034
35 → (null) → AUDIT0035
36 → (null) → AUDIT0036
37 → (null) → AUDIT0037
38 → (null) → AUDIT0038
39 → (null) → AUDIT0039
40 → (null) → AUDIT0040
41 → (null) → AUDIT0041
42 → (null) → AUDIT0042
43 → (null) → AUDIT0043
44 → (null) → AUDIT0044
45 → (null) → AUDIT0045
46 → (null) → AUDIT0046
47 → (null) → AUDIT0047
48 → (null) → AUDIT0048
49 → (null) → AUDIT0049
50 → (null) → AUDIT0050
51 → (null) → AUDIT0051
52 → (null) → AUDIT0052
53 → (null) → AUDIT0053
54 → (null) → AUDIT0054
55 → (null) → AUDIT0055
56 → (null) → AUDIT0056
57 → (null) → AUDIT0057
58 → (null) → AUDIT0058
59 → (null) → AUDIT0059
60 → (null) → AUDIT0060
61 → (null) → AUDIT0061
62 → (null) → AUDIT0062
63 → (null) → AUDIT0063
64 → (null) → AUDIT0064
65 → (null) → AUDIT0065
66 → (null) → AUDIT0066
67 → (null) → AUDIT0067
68 → (null) → AUDIT0068
69 → (null) → AUDIT0069
70 → (null) → AUDIT0070
71 → (null) → AUDIT0071
72 → (null) → AUDIT0072
73 → (null) → AUDIT0073
74 → (null) → AUDIT0074
75 → (null) → AUDIT0075
76 → (null) → AUDIT0076
77 → (null) → AUDIT0077
78 → (null) → AUDIT0078
79 → (null) → AUDIT0079
80 → (null) → AUDIT0080
81 → (null) → AUDIT0081
82 → (null) → AUDIT0082
83 → (null) → AUDIT0083
84 → (null) → AUDIT0084
85 → (null) → AUDIT0085
86 → (null) → AUDIT0086
87 → (null) → AUDIT0087
88 → (null) → AUDIT0088
89 → (null) → AUDIT0089
90 → (null) → AUDIT0090
91 → (null) → AUDIT0091
92 → (null) → AUDIT0092
93 → (null) → AUDIT0093
94 → (null) → AUDIT0094
95 → (null) → AUDIT0095
96 → (null) → AUDIT0096
97 → (null) → AUDIT0097
98 → (null) → AUDIT0098
99 → (null) → AUDIT0099
100 → (null) → AUDIT0100
101 → (null) → AUDIT0101
102 → (null) → AUDIT0102
103 → (null) → AUDIT0103
104 → (null) → AUDIT0104
105 → (null) → AUDIT0105
106 → (null) → AUDIT0106
107 → (null) → AUDIT0107
108 → (null) → AUDIT0108
109 → (null) → AUDIT0109
110 → (null) → AUDIT0110
111 → (null) → AUDIT0111
112 → (null) → AUDIT0112
113 → (null) → AUDIT0113
114 → (null) → AUDIT0114
115 → (null) → AUDIT0115
116 → (null) → AUDIT0116
117 → (null) → AUDIT0117
118 → (null) → AUDIT0118
119 → (null) → AUDIT0119

[... output omitted ...]

1888 → (null) → AUDIT1888
1889 → (null) → AUDIT1889
1890 → (null) → AUDIT1890
1891 → (null) → AUDIT1891
1892 → (null) → AUDIT1892
1893 → (null) → AUDIT1893
1894 → (null) → AUDIT1894
1895 → (null) → AUDIT1895
1896 → (null) → AUDIT1896
1897 → (null) → AUDIT1897
1898 → (null) → AUDIT1898
1899 → (null) → AUDIT1899
1900 → (null) → AUDIT1900
1901 → (null) → AUDIT1901
1902 → (null) → AUDIT1902
1903 → (null) → AUDIT1903
1904 → (null) → AUDIT1904
1905 → (null) → AUDIT1905
1906 → (null) → AUDIT1906
1907 → (null) → AUDIT1907
1908 → (null) → AUDIT1908
1909 → (null) → AUDIT1909
1910 → (null) → AUDIT1910
1911 → (null) → AUDIT1911
1912 → (null) → AUDIT1912
1913 → (null) → AUDIT1913
1914 → (null) → AUDIT1914
1915 → (null) → AUDIT1915
1916 → (null) → AUDIT1916
1917 → (null) → AUDIT1917
1918 → (null) → AUDIT1918
1919 → (null) → AUDIT1919
1920 → (null) → AUDIT1920
1921 → (null) → AUDIT1921
1922 → (null) → AUDIT1922
1923 → (null) → AUDIT1923
1924 → (null) → AUDIT1924
1925 → (null) → AUDIT1925
1926 → (null) → AUDIT1926
1927 → (null) → AUDIT1927
1928 → (null) → AUDIT1928
1929 → (null) → AUDIT1929
1930 → (null) → AUDIT1930
1931 → (null) → AUDIT1931
1932 → (null) → AUDIT1932
1933 → (null) → AUDIT1933
1934 → (null) → AUDIT1934
1935 → (null) → AUDIT1935
1936 → (null) → AUDIT1936
1937 → (null) → AUDIT1937
1938 → (null) → AUDIT1938
1939 → (null) → AUDIT1939
1940 → (null) → AUDIT1940
1941 → (null) → AUDIT1941
1942 → (null) → AUDIT1942
1943 → (null) → AUDIT1943
1944 → (null) → AUDIT1944
1945 → (null) → AUDIT1945
1946 → (null) → AUDIT1946
1947 → (null) → AUDIT1947
1948 → (null) → AUDIT1948
1949 → (null) → AUDIT1949
1950 → (null) → AUDIT1950
1951 → (null) → AUDIT1951
1952 → (null) → AUDIT1952
1953 → (null) → AUDIT1953
1954 → (null) → AUDIT1954
1955 → (null) → AUDIT1955
1956 → (null) → AUDIT1956
1957 → (null) → AUDIT1957
1958 → (null) → AUDIT1958
1959 → (null) → AUDIT1959
1960 → (null) → AUDIT1960
1961 → (null) → AUDIT1961
1962 → (null) → AUDIT1962
1963 → (null) → AUDIT1963
1964 → (null) → AUDIT1964
1965 → (null) → AUDIT1965
1966 → (null) → AUDIT1966
1967 → (null) → AUDIT1967
1968 → (null) → AUDIT1968
1969 → (null) → AUDIT1969
1970 → (null) → AUDIT1970
1971 → (null) → AUDIT1971
1972 → (null) → AUDIT1972
1973 → (null) → AUDIT1973
1974 → (null) → AUDIT1974
1975 → (null) → AUDIT1975
1976 → (null) → AUDIT1976
1977 → (null) → AUDIT1977
1978 → (null) → AUDIT1978
1979 → (null) → AUDIT1979
1980 → (null) → AUDIT1980
1981 → (null) → AUDIT1981
1982 → (null) → AUDIT1982
1983 → (null) → AUDIT1983
1984 → (null) → AUDIT1984
1985 → (null) → AUDIT1985
1986 → (null) → AUDIT1986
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

<a id="on-437"></a>

## 437. test-audit-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-audit-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_audit_loginuid_from_pid */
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

<a id="on-439"></a>

## 439. test-battery-capacity · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-battery-capacity
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fetch_batteries_capacity_by_name */
fetch_batteries_capacity_by_name: 0 entries
0: get_total_suspend_interval: No such file or directory
1: get_total_suspend_interval: No such file or directory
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

<a id="on-440"></a>

## 440. test-bcd · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bcd
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-441"></a>

## 441. test-binfmt-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-binfmt-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_binfmt_mounted_and_writable */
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

<a id="on-442"></a>

## 442. test-bitfield · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bitfield
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_bits */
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

<a id="on-443"></a>

## 443. test-bitmap · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bitmap
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-444"></a>

## 444. test-blockdev-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-blockdev-util
```

<details>
<summary>Command output · exit 0</summary>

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
Found block device '/dev/sr0' which we cannot open, skipping: No such file or directory
Found block device '/dev/nvme0n1' which we cannot open, skipping: No such file or directory
Found block device '/dev/nvme0n1p1' which we cannot open, skipping: No such file or directory
Found block device '/dev/nvme0n1p2' which we cannot open, skipping: No such file or directory
Found block device '/dev/nvme0n1p3' which we cannot open, skipping: No such file or directory
Found block device '/dev/zram0' which we cannot open, skipping: No such file or directory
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

<a id="on-446"></a>

## 446. test-bootspec · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bootspec
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_bootspec_boot_config_find_entry */
/* test_bootspec_extract_tries */
/* test_bootspec_sort */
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

<a id="on-447"></a>

## 447. test-bootspec-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bootspec-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_boot_entry_commit_filename */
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

<a id="on-453"></a>

## 453. test-build-path · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-build-path
```

<details>
<summary>Command output · exit 0</summary>

```text
Not run from build dir.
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

<a id="on-454"></a>

## 454. test-bus-address · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-address
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-455"></a>

## 455. test-bus-chat · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-chat
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_chat */
Peer ID is 2aef4ee5dcb7f7fd8c8277c16b2f66ac.
Unique ID: :1.0
Can send file handles: 1
Initialized...
server: Got message! member=NameAcquired pid=136 label=unconfined_u:unconfined_r:spc_t:s0
server: Got message! member=NameAcquired pid=136 label=unconfined_u:unconfined_r:spc_t:s0
server: Match triggered! destination=n/a interface=org.freedesktop.DBus member=NameOwnerChanged
server: Got message! member=NameOwnerChanged pid=136 label=unconfined_u:unconfined_r:spc_t:s0
server: Match triggered! destination=n/a interface=org.freedesktop.DBus member=NameOwnerChanged
server: Got message! member=NameOwnerChanged pid=136 label=unconfined_u:unconfined_r:spc_t:s0
server: Invoked Foobar() on /foo/bar/waldo/piep
server: Match triggered! destination=n/a interface=foo.bar member=Notify
server: Got message! member=Notify pid=223 label=unconfined_u:unconfined_r:spc_t:s0
server: Match triggered! destination=org.freedesktop.systemd.test interface=foo.bar member=NotifyTo
server: Got message! member=NotifyTo pid=223 label=unconfined_u:unconfined_r:spc_t:s0
server: Got message! member=LowerCase pid=223 label=unconfined_u:unconfined_r:spc_t:s0
client-1: Sending fd=14
client-2: Machine ID is 0123456789abcdef0123456789abcdef.
server: Got message! member=FileDescriptor pid=223 label=unconfined_u:unconfined_r:spc_t:s0
server: Received fd=13
server: Got message! member=Slow pid=223 label=unconfined_u:unconfined_r:spc_t:s0
client-2: Quit callback: Connection timed out
server: Got message! member=ExitClient1 pid=0 label=n/a
server: Match triggered! destination=n/a interface=org.freedesktop.DBus member=NameOwnerChanged
server: Got message! member=NameOwnerChanged pid=136 label=unconfined_u:unconfined_r:spc_t:s0
server: Got message! member=Slow pid=0 label=n/a
server: Got message! member=ExitClient2 pid=0 label=n/a
/* test_ctrunc */
test-bus-chat: Running with dbus-daemon, which doesn't support fd passing with truncation, skipping tests.
[root] root
  [type]
    [value] <4>
      [interface]
        [value] <org.freedesktop.DBus>
          [member]
            [value] <NameOwnerChanged>
              [leaf] 0x55f3b990e7b0/(nil)
        [value] <foo.bar>
          [member]
            [value] <Notify>
              [leaf] 0x55f3b990e7b0/(nil)
            [value] <NotifyTo>
              [leaf] 0x55f3b990e7b0/(nil)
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

<a id="on-456"></a>

## 456. test-bus-cleanup · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-cleanup
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-457"></a>

## 457. test-bus-creds · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-creds
```

<details>
<summary>Command output · exit 0</summary>

```text
Found container virtualization podman.
sd_bus_creds_new_from_pid: Success
Bus n/a: changing state UNSET → OPENING
sd-bus: starting bus by connecting to /tmp/tester/private-system-bus...
Bus n/a: changing state OPENING → AUTHENTICATING
Bus n/a: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.1 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus n/a: changing state HELLO → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=GetConnectionCredentials cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.1 path=n/a interface=n/a member=n/a  cookie=3 reply_cookie=2 signature=a{sv} error-name=n/a error-message=n/a
sd_bus_get_name_creds: Success
  PID=226  PIDFD=yes  PPID=2  TTY=n/a
  UID=0  EUID=0  SUID=0  FSUID=0  GID=0  EGID=0  SGID=0  FSGID=0  SupplementaryGIDs=
  Comm=test-bus-creds  Exe=/usr/lib/systemd/tests/unit-tests/test-bus-creds
  CommandLine=/usr/lib/systemd/tests/unit-tests/test-bus-creds  Label=unconfined_u:unconfined_r:spc_t:s0
  CGroup=/  Unit=n/a  Slice=-.slice  UserUnit=n/a  UserSlice=n/a  Session=n/a
  AuditLoginUID=n/a  AuditSessionID=n/a
  EffectiveCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap
  PermittedCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap
  InheritableCapabilities=
  BoundingCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap

  PID=1  PIDFD=yes  PPID=n/a  TTY=n/a
  UID=0  EUID=0  SUID=0  FSUID=0  GID=0  EGID=0  SGID=0  FSGID=0  SupplementaryGIDs=
  Comm=podman-init  Exe=/run/podman-init
  CommandLine=/run/podman-init -- python3 /bundle/harness.py  Label=unconfined_u:unconfined_r:container_runtime_t:s0
  CGroup=/  Unit=n/a  Slice=-.slice  UserUnit=n/a  UserSlice=n/a  Session=n/a
  AuditLoginUID=n/a  AuditSessionID=n/a
  EffectiveCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap
  PermittedCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap
  InheritableCapabilities=
  BoundingCapabilities=cap_chown cap_dac_override cap_fowner 
          cap_fsetid cap_kill cap_setgid cap_setuid 
          cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap

  PID=226  PIDFD=yes
  EUID=0  SupplementaryGIDs=0
  Label=unconfined_u:unconfined_r:spc_t:s0
  UniqueName=:1.1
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

<a id="on-458"></a>

## 458. test-bus-error · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-error
```

<details>
<summary>Command output · exit 0</summary>

```text
----- errno mappings ------
org.freedesktop.custom-dbus-error-3 -> 33/EDOM
org.freedesktop.custom-dbus-error-4 -> 44/ECHRNG
org.freedesktop.custom-dbus-error-33 -> 333/333
org.freedesktop.custom-dbus-error -> 5/EIO
org.freedesktop.custom-dbus-error-2 -> 52/EBADE
org.freedesktop.systemd1.NoSuchUnit -> 2/ENOENT
org.freedesktop.systemd1.NoSuchProcess -> 3/ESRCH
org.freedesktop.systemd1.NoUnitForPID -> 3/ESRCH
org.freedesktop.systemd1.NoUnitForInvocationID -> 2/ENOENT
org.freedesktop.systemd1.UnitExists -> 17/EEXIST
org.freedesktop.systemd1.LoadFailed -> 5/EIO
org.freedesktop.systemd1.BadUnitSetting -> 8/ENOEXEC
org.freedesktop.systemd1.JobFailed -> 121/EREMOTEIO
org.freedesktop.systemd1.NoSuchJob -> 2/ENOENT
org.freedesktop.systemd1.NotSubscribed -> 22/EINVAL
org.freedesktop.systemd1.AlreadySubscribed -> 22/EINVAL
org.freedesktop.systemd1.OnlyByDependency -> 22/EINVAL
org.freedesktop.systemd1.TransactionJobsConflicting -> 35/EDEADLK
org.freedesktop.systemd1.TransactionOrderIsCyclic -> 35/EDEADLK
org.freedesktop.systemd1.TransactionIsDestructive -> 35/EDEADLK
org.freedesktop.systemd1.UnitMasked -> 132/ERFKILL
org.freedesktop.systemd1.UnitGenerated -> 99/EADDRNOTAVAIL
org.freedesktop.systemd1.UnitLinked -> 40/ELOOP
org.freedesktop.systemd1.JobTypeNotApplicable -> 53/EBADR
org.freedesktop.systemd1.ConcurrencyLimitReached -> 109/ETOOMANYREFS
org.freedesktop.systemd1.NoIsolation -> 1/EPERM
org.freedesktop.systemd1.ShuttingDown -> 125/ECANCELED
org.freedesktop.systemd1.ScopeNotRunning -> 112/EHOSTDOWN
org.freedesktop.systemd1.NoSuchDynamicUser -> 3/ESRCH
org.freedesktop.systemd1.NotReferenced -> 49/EUNATCH
org.freedesktop.systemd1.UnitBusy -> 16/EBUSY
org.freedesktop.systemd1.UnitInactive -> 112/EHOSTDOWN
org.freedesktop.systemd1.FreezeCancelled -> 125/ECANCELED
org.freedesktop.systemd1.FileDescriptorStoreDisabled -> 112/EHOSTDOWN
org.freedesktop.systemd1.FrozenByParent -> 35/EDEADLK
org.freedesktop.machine1.NoSuchMachine -> 6/ENXIO
org.freedesktop.machine1.NoSuchImage -> 2/ENOENT
org.freedesktop.machine1.NoMachineForPID -> 6/ENXIO
org.freedesktop.machine1.MachineExists -> 17/EEXIST
org.freedesktop.machine1.NoPrivateNetworking -> 38/ENOSYS
org.freedesktop.machine1.NoSuchUserMapping -> 6/ENXIO
org.freedesktop.machine1.NoSuchGroupMapping -> 6/ENXIO
org.freedesktop.portable1.NoSuchImage -> 2/ENOENT
org.freedesktop.portable1.BadImageType -> 124/EMEDIUMTYPE
org.freedesktop.portable1.NoMatchingUnitFiles -> 2/ENOENT
org.freedesktop.login1.NoSuchSession -> 6/ENXIO
org.freedesktop.login1.NoSessionForPID -> 6/ENXIO
org.freedesktop.login1.NoSuchUser -> 6/ENXIO
org.freedesktop.login1.NoUserForPID -> 6/ENXIO
org.freedesktop.login1.NoSuchSeat -> 6/ENXIO
org.freedesktop.login1.SessionNotOnSeat -> 22/EINVAL
org.freedesktop.login1.NotInControl -> 22/EINVAL
org.freedesktop.login1.DeviceIsTaken -> 22/EINVAL
org.freedesktop.login1.DeviceNotTaken -> 22/EINVAL
org.freedesktop.login1.OperationInProgress -> 115/EINPROGRESS
org.freedesktop.login1.SleepVerbNotSupported -> 95/EOPNOTSUPP
org.freedesktop.login1.SessionBusy -> 16/EBUSY
org.freedesktop.login1.NotYourDevice -> 1/EPERM
org.freedesktop.login1.DesignatedMaintenanceTimeNotScheduled -> 57/EBADSLT
org.freedesktop.login1.BlockedByInhibitorLock -> 13/EACCES
org.freedesktop.timedate1.AutomaticTimeSyncEnabled -> 114/EALREADY
org.freedesktop.timedate1.NoNTPSupport -> 95/EOPNOTSUPP
org.freedesktop.resolve1.NoNameServers -> 3/ESRCH
org.freedesktop.resolve1.InvalidReply -> 22/EINVAL
org.freedesktop.resolve1.NoSuchRR -> 2/ENOENT
org.freedesktop.resolve1.CNameLoop -> 35/EDEADLK
org.freedesktop.resolve1.Aborted -> 125/ECANCELED
org.freedesktop.resolve1.NoSuchService -> 49/EUNATCH
org.freedesktop.resolve1.InconsistentServiceRecords -> 49/EUNATCH
org.freedesktop.resolve1.DnssecFailed -> 113/EHOSTUNREACH
org.freedesktop.resolve1.NoTrustAnchor -> 113/EHOSTUNREACH
org.freedesktop.resolve1.ResourceRecordTypeUnsupported -> 95/EOPNOTSUPP
org.freedesktop.resolve1.NoSuchLink -> 6/ENXIO
org.freedesktop.resolve1.LinkBusy -> 16/EBUSY
org.freedesktop.resolve1.NetworkDown -> 100/ENETDOWN
org.freedesktop.resolve1.NoSource -> 3/ESRCH
org.freedesktop.resolve1.StubLoop -> 40/ELOOP
org.freedesktop.resolve1.NoSuchDnssdService -> 2/ENOENT
org.freedesktop.resolve1.DnssdServiceExists -> 17/EEXIST
org.freedesktop.resolve1.NoSuchDelegate -> 6/ENXIO
org.freedesktop.resolve1.DnsError.FORMERR -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.SERVFAIL -> 112/EHOSTDOWN
org.freedesktop.resolve1.DnsError.NXDOMAIN -> 6/ENXIO
org.freedesktop.resolve1.DnsError.NOTIMP -> 38/ENOSYS
org.freedesktop.resolve1.DnsError.REFUSED -> 13/EACCES
org.freedesktop.resolve1.DnsError.YXDOMAIN -> 17/EEXIST
org.freedesktop.resolve1.DnsError.YRRSET -> 17/EEXIST
org.freedesktop.resolve1.DnsError.NXRRSET -> 2/ENOENT
org.freedesktop.resolve1.DnsError.NOTAUTH -> 13/EACCES
org.freedesktop.resolve1.DnsError.NOTZONE -> 66/EREMOTE
org.freedesktop.resolve1.DnsError.BADVERS -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADKEY -> 129/EKEYREJECTED
org.freedesktop.resolve1.DnsError.BADTIME -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADMODE -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADNAME -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADALG -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADTRUNC -> 74/EBADMSG
org.freedesktop.resolve1.DnsError.BADCOOKIE -> 53/EBADR
org.freedesktop.import1.NoSuchTransfer -> 6/ENXIO
org.freedesktop.import1.TransferInProgress -> 16/EBUSY
org.freedesktop.hostname1.NoProductUUID -> 95/EOPNOTSUPP
org.freedesktop.hostname1.NoHardwareSerial -> 95/EOPNOTSUPP
org.freedesktop.hostname1.FieldNotSet -> 61/ENODATA
org.freedesktop.hostname1.FileIsProtected -> 13/EACCES
org.freedesktop.hostname1.ReadOnlyFilesystem -> 30/EROFS
org.freedesktop.network1.SpeedMeterInactive -> 95/EOPNOTSUPP
org.freedesktop.network1.UnmanagedInterface -> 95/EOPNOTSUPP
org.freedesktop.network1.AlreadyReloading -> 16/EBUSY
org.freedesktop.home1.NoSuchHome -> 17/EEXIST
org.freedesktop.home1.UIDInUse -> 17/EEXIST
org.freedesktop.home1.UserNameExists -> 17/EEXIST
org.freedesktop.home1.HomeExists -> 17/EEXIST
org.freedesktop.home1.HomeAlreadyActive -> 114/EALREADY
org.freedesktop.home1.HomeAlreadyFixated -> 114/EALREADY
org.freedesktop.home1.HomeUnfixated -> 99/EADDRNOTAVAIL
org.freedesktop.home1.HomeNotActive -> 114/EALREADY
org.freedesktop.home1.HomeAbsent -> 66/EREMOTE
org.freedesktop.home1.HomeBusy -> 16/EBUSY
org.freedesktop.home1.BadPassword -> 126/ENOKEY
org.freedesktop.home1.LowPasswordQuality -> 117/EUCLEAN
org.freedesktop.home1.BadPasswordAndNoToken -> 57/EBADSLT
org.freedesktop.home1.TokenPinNeeded -> 55/ENOANO
org.freedesktop.home1.TokenProtectedAuthenticationPathNeeded -> 132/ERFKILL
org.freedesktop.home1.TokenUserPresenceNeeded -> 124/EMEDIUMTYPE
org.freedesktop.home1.TokenUserVerificationNeeded -> 50/ENOCSI
org.freedesktop.home1.TokenActionTimeout -> 60/ENOSTR
org.freedesktop.home1.TokenPinLocked -> 130/EOWNERDEAD
org.freedesktop.home1.BadPin -> 37/ENOLCK
org.freedesktop.home1.BadPinFewTriesLeft -> 109/ETOOMANYREFS
org.freedesktop.home1.BadPinOneTryLeft -> 117/EUCLEAN
org.freedesktop.home1.BadSignature -> 129/EKEYREJECTED
org.freedesktop.home1.RecordMismatch -> 117/EUCLEAN
org.freedesktop.home1.RecordDowngrade -> 116/ESTALE
org.freedesktop.home1.RecordSigned -> 30/EROFS
org.freedesktop.home1.BadHomeSize -> 34/ERANGE
org.freedesktop.home1.NoPrivateKey -> 65/ENOPKG
org.freedesktop.home1.HomeLocked -> 8/ENOEXEC
org.freedesktop.home1.HomeNotLocked -> 8/ENOEXEC
org.freedesktop.home1.TooManyOperations -> 105/ENOBUFS
org.freedesktop.home1.AuthenticationLimitHit -> 109/ETOOMANYREFS
org.freedesktop.home1.HomeCantAuthenticate -> 128/EKEYREVOKED
org.freedesktop.home1.HomeInUse -> 98/EADDRINUSE
org.freedesktop.home1.RebalanceNotNeeded -> 114/EALREADY
org.freedesktop.home1.HomeNotReferenced -> 53/EBADR
org.freedesktop.home1.NoSuchKey -> 126/ENOKEY
org.freedesktop.home1.UnrecognizedHomeFormat -> 124/EMEDIUMTYPE
org.freedesktop.sysupdate1.NoCandidate -> 114/EALREADY
org.freedesktop.DBus.Error.Failed -> 13/EACCES
org.freedesktop.DBus.Error.NoMemory -> 12/ENOMEM
org.freedesktop.DBus.Error.ServiceUnknown -> 113/EHOSTUNREACH
org.freedesktop.DBus.Error.NameHasNoOwner -> 6/ENXIO
org.freedesktop.DBu/* test_sd_bus_error_set_errnof */
/* test_errno_mapping_custom */
/* test_errno_mapping_standard */
/* test_error */
s.Error.NoReply -> 110/ETIMEDOUT
org.freedesktop.DBus.Error.IOError -> 5/EIO
org.freedesktop.DBus.Error.BadAddress -> 99/EADDRNOTAVAIL
org.freedesktop.DBus.Error.NotSupported -> 95/EOPNOTSUPP
org.freedesktop.DBus.Error.LimitsExceeded -> 105/ENOBUFS
org.freedesktop.DBus.Error.AccessDenied -> 13/EACCES
org.freedesktop.DBus.Error.AuthFailed -> 13/EACCES
org.freedesktop.DBus.Error.NoServer -> 112/EHOSTDOWN
org.freedesktop.DBus.Error.Timeout -> 110/ETIMEDOUT
org.freedesktop.DBus.Error.NoNetwork -> 64/ENONET
org.freedesktop.DBus.Error.AddressInUse -> 98/EADDRINUSE
org.freedesktop.DBus.Error.Disconnected -> 104/ECONNRESET
org.freedesktop.DBus.Error.InvalidArgs -> 22/EINVAL
org.freedesktop.DBus.Error.FileNotFound -> 2/ENOENT
org.freedesktop.DBus.Error.FileExists -> 17/EEXIST
org.freedesktop.DBus.Error.UnknownMethod -> 53/EBADR
org.freedesktop.DBus.Error.UnknownObject -> 53/EBADR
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

<a id="on-459"></a>

## 459. test-bus-fiber · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-fiber
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_fiber_method_errors */
errors: Scheduling fiber
errors: Bus server: changing state UNSET → OPENING
errors: sd-bus: starting bus server on fds 3/3 (socket:[7259536], socket:[7259536])...
errors: Bus server: changing state OPENING → AUTHENTICATING
errors: Bus client: changing state UNSET → OPENING
errors: sd-bus: starting bus client on fds 4/4 (socket:[7259537], socket:[7259537])...
errors: Bus client: changing state OPENING → AUTHENTICATING
errors: Fiber suspended execution
Bus server: changing state AUTHENTICATING → RUNNING
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailErrno cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailErrno  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
FailErrno: Scheduling fiber
FailErrno: Fiber suspended execution
FailErrno: Scheduling fiber
FailErrno: Sent message type=error sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=s error-name=org.freedesktop.DBus.Error.AccessDenied error-message=Permission denied
FailErrno: Failed to process message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailErrno cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a: Permission denied
FailErrno: Fiber finished executing
Got message type=error sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=org.freedesktop.DBus.Error.AccessDenied error-message=Permission denied
errors: Scheduling fiber
errors: Sent message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailError cookie=2 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
errors: Fiber suspended execution
Got message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailError  cookie=2 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
FailError: Scheduling fiber
FailError: Fiber suspended execution
FailError: Scheduling fiber
FailError: Sent message type=error sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=2 reply_cookie=2 signature=s error-name=org.freedesktop.DBus.Error.InvalidArgs error-message=bad arguments from fiber
FailError: Failed to process message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=FailError cookie=2 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a: bad arguments from fiber
FailError: Fiber finished executing
Got message type=error sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=2 reply_cookie=2 signature=s error-name=org.freedesktop.DBus.Error.InvalidArgs error-message=bad arguments from fiber
errors: Scheduling fiber
errors: Bus client: changing state RUNNING → CLOSED
errors: Bus server: changing state RUNNING → CLOSED
errors: Fiber finished executing
/* test_fiber_method_concurrency */
concurrency: Scheduling fiber
concurrency: Bus server: changing state UNSET → OPENING
concurrency: sd-bus: starting bus server on fds 3/3 (socket:[7259542], socket:[7259542])...
concurrency: Bus server: changing state OPENING → AUTHENTICATING
concurrency: Bus client: changing state UNSET → OPENING
concurrency: sd-bus: starting bus client on fds 4/4 (socket:[7259543], socket:[7259543])...
concurrency: Bus client: changing state OPENING → AUTHENTICATING
concurrency: Fiber suspended execution
call-a: Scheduling fiber
call-a: Fiber suspended execution
call-b: Scheduling fiber
call-b: Fiber suspended execution
Bus server: changing state AUTHENTICATING → RUNNING
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=Concurrent cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=Concurrent cookie=2 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Got message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=Concurrent  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Concurrent: Scheduling fiber
Concurrent: Fiber suspended execution
Got message type=method_call sender=n/a destination=n/a path=/test interface=test.Fiber member=Concurrent  cookie=2 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Concurrent: Scheduling fiber
Concurrent: Fiber yielded execution
Concurrent: Scheduling fiber
Concurrent: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
Concurrent: Fiber finished executing
Concurrent: Scheduling fiber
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
concurrency: Scheduling fiber
concurrency: Bus client: changing state RUNNING → CLOSED
concurrency: Bus server: changing state RUNNING → CLOSED
concurrency: Fiber finished executing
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

<a id="on-460"></a>

## 460. test-bus-introspect · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-introspect
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_manual_introspection */
/* test_manual_introspection_one */
/* test_manual_introspection_one */
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.foo">
  <method name="Hello">
   <arg type="s" direction="in"/>
   <arg type="s" direction="in"/>
   <arg type="as" direction="in"/>
   <arg type="a(uu)" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="DeprecatedHello">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="DeprecatedHelloNoReply">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.DBus.Method.NoReply" value="true"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="Wowza">
   <arg type="s"/>
   <arg type="s"/>
   <arg type="s"/>
  </signal>
  <signal name="DeprecatedWowza">
   <arg type="u"/>
   <arg type="t"/>
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
  </signal>
  <property name="AProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AReadOnlyDeprecatedProperty" type="(ut)" access="read">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="ChangingProperty" type="t" access="read">
  </property>
  <property name="Invalidating" type="t" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Constant" type="t" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
 </interface>
 <interface name="org.foo.bar">
  <method name="Hello">
   <arg type="s" direction="in"/>
   <arg type="s" direction="in"/>
   <arg type="as" direction="in"/>
   <arg type="a(uu)" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="DeprecatedHello">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="DeprecatedHelloNoReply">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.DBus.Method.NoReply" value="true"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="Wowza">
   <arg type="s"/>
   <arg type="s"/>
   <arg type="s"/>
  </signal>
  <signal name="DeprecatedWowza">
   <arg type="u"/>
   <arg type="t"/>
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
  </signal>
  <property name="AProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AReadOnlyDeprecatedProperty" type="(ut)" access="read">
   <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="ChangingProperty" type="t" access="read">
  </property>
  <property name="Invalidating" type="t" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Constant" type="t" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
 </interface>
</node>

<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.foo">
  <method name="AlterSomething">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
  </method>
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething2">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit2">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething3">
   <arg type="s" name="string" direction="in"/>
   <arg type="o" name="path" direction="in"/>
   <arg type="s" name="returnstring" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit3">
   <arg type="b" name="with_confirmation" direction="in"/>
   <arg type="x" name="after_msec" direction="in"/>
   <arg type="b" name="accepted" direction="out"/>
   <arg type="b" name="scheduled" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <property name="Value" type="s" access="read">
  </property>
  <property name="Value2" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Value3" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
  <property name="Value4" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="AnExplicitProperty" type="s" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Something" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticStringProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticIntegerProperty" type="u" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <method name="NoOperation">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
  </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  </signal>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
  </signal>
 </interface>
 <interface name="org.foo.bar">
  <method name="AlterSomething">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
  </method>
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething2">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit2">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething3">
   <arg type="s" name="string" direction="in"/>
   <arg type="o" name="path" direction="in"/>
   <arg type="s" name="returnstring" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit3">
   <arg type="b" name="with_confirmation" direction="in"/>
   <arg type="x" name="after_msec" direction="in"/>
   <arg type="b" name="accepted" direction="out"/>
   <a/* test_manual_introspection_one */
/* test_manual_introspection_one */
rg type="b" name="scheduled" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <property name="Value" type="s" access="read">
  </property>
  <property name="Value2" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Value3" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
  <property name="Value4" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="AnExplicitProperty" type="s" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Something" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticStringProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticIntegerProperty" type="u" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <method name="NoOperation">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
  </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  </signal>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
  </signal>
 </interface>
</node>

<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.foo">
  <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
 </interface>
 <interface name="org.foo.bar">
  <annotation name="org.freedesktop.DBus.Deprecated" value="true"/>
 </interface>
</node>

<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.foo">
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
 </interface>
 <interface name="org.foo.bar">
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
 </interface>
</node>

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

<a id="on-461"></a>

## 461. test-bus-marshal · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-marshal
```

<details>
<summary>Command output · exit 0</summary>

```text
message size = 534, contents =
l\001\000\001~\001\000\000g\022\000\000\203\000\000\000\001\001o\000\001\000\000\000/\000\000\000\000\000\000\000\003\001s\000\004\000\000\000Piep\000\000\000\000\002\001s\000\f\000\000\000foobar.waldo\000\000\000\000\006\001s\000\f\000\000\000foobar.waldo\000\000\000\000\b\001g\000-ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)\000\000\000\000\000\000\b\000\000\000a string\000\000\000\000\000\000\000\000\000\000\000\000\036\000\000\000\t\000\000\000string #1\000\000\000\t\000\000\000string #2\000\tsba(tt)ss\000\000\000\000\006\000\000\000foobar\000\0000\000\000\000\003\000\000\000foo\000\003\000\000\000bar\000\005\000\000\000waldo\000\000\000\004\000\000\000piep\000\000\000\000\003\000\000\000pap\000\005\000\000\000after\000\000\000\036\000\000\000\003\001s\000\003\000\000\000foo\000\000\000\000\000\005\001s\000\005\000\000\000waldo\000\b\000\t\003\000\000\000\000\000\000\a\t\000\000\000\000\000\000M\000\000\000\000\000\000\000a\036\000\000\000\000\000\000\n\000\000\000\001\000\000\000.\000\000\000\000\000\000\000\003\000\000\000aaa\000\001\000\000\0001\000\000\000\003\000\000\000bbb\000\001\000\000\0002\000\000\000\003\000\000\000ccc\000\001\000\000\0003\000\000\000\026\000\000\000\006\000\000\000foobar\000\000\005\000\000\000waldo\000\000\000\005\000\000\000hallo\000\000\000\024\000\000\000\377\377\377\377\376\377\377\377\000\000\000\000\001\000\000\000\002\000\000\000\000\000\000\000\036\000\000\000\003\000\000\000foo\000/\003\000\000\000\000\000\000\000\000\000\000\000\200G@\001\000\000\000/\000
‣ Type=method_call  Endian=l  Flags=0  Version=1 Cookie=4711  Timestamp="Sat 2026-12-26 07:18:24.180772 UTC"
  Destination=foobar.waldo  Path=/  Interface=foobar.waldo  Member=Piep
  MESSAGE "ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)" {
          STRING "a string";
          STRING "";
          ARRAY "s" {
                  STRING "string #1";
                  STRING "string #2";
          };
          SIGNATURE "sba(tt)ss";
          STRING "foobar";
          ARRAY "s" {
                  STRING "foo";
                  STRING "bar";
                  STRING "waldo";
                  STRING "piep";
                  STRING "pap";
          };
          STRING "after";
          ARRAY "{yv}" {
                  DICT_ENTRY "yv" {
                          BYTE 3;
                          VARIANT "s" {
                                  STRING "foo";
                          };
                  };
                  DICT_ENTRY "yv" {
                          BYTE 5;
                          VARIANT "s" {
                                  STRING "waldo";
                          };
                  };
          };
          BYTE 8;
          STRUCT "ty" {
                  UINT64 777;
                  BYTE 7;
          };
          BYTE 9;
          STRUCT "yt" {
                  BYTE 77;
                  UINT64 7777;
          };
          BYTE 10;
          BOOLEAN true;
          ARRAY "(ss)" {
                  STRUCT "ss" {
                          STRING "aaa";
                          STRING "1";
                  };
                  STRUCT "ss" {
                          STRING "bbb";
                          STRING "2";
                  };
                  STRUCT "ss" {
                          STRING "ccc";
                          STRING "3";
                  };
          };
          ARRAY "s" {
                  STRING "foobar";
                  STRING "waldo";
          };
          STRING "hallo";
          ARRAY "i" {
                  INT32 -1;
                  INT32 -2;
                  INT32 0;
                  INT32 1;
                  INT32 2;
          };
          ARRAY "u" {
          };
          ARRAY "(stdo)" {
                  STRUCT "stdo" {
                          STRING "foo";
                          UINT64 815;
                          DOUBLE 47;
                          OBJECT_PATH "/";
                  };
          };
  };

‣ Type=method_call  Endian=l  Flags=0  Version=1 Cookie=4711  Timestamp="Sat 2026-12-26 07:18:24.181706 UTC"
  Destination=foobar.waldo  Path=/  Interface=foobar.waldo  Member=Piep
  MESSAGE "ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)" {
          STRING "a string";
          STRING "";
          ARRAY "s" {
                  STRING "string #1";
                  STRING "string #2";
          };
          SIGNATURE "sba(tt)ss";
          STRING "foobar";
          ARRAY "s" {
                  STRING "foo";
                  STRING "bar";
                  STRING "waldo";
                  STRING "piep";
                  STRING "pap";
          };
          STRING "after";
          ARRAY "{yv}" {
                  DICT_ENTRY "yv" {
                          BYTE 3;
                          VARIANT "s" {
                                  STRING "foo";
                          };
                  };
                  DICT_ENTRY "yv" {
                          BYTE 5;
                          VARIANT "s" {
                                  STRING "waldo";
                          };
                  };
          };
          BYTE 8;
          STRUCT "ty" {
                  UINT64 777;
                  BYTE 7;
          };
          BYTE 9;
          STRUCT "yt" {
                  BYTE 77;
                  UINT64 7777;
          };
          BYTE 10;
          BOOLEAN true;
          ARRAY "(ss)" {
                  STRUCT "ss" {
                          STRING "aaa";
                          STRING "1";
                  };
                  STRUCT "ss" {
                          STRING "bbb";
                          STRING "2";
                  };
                  STRUCT "ss" {
                          STRING "ccc";
                          STRING "3";
                  };
          };
          ARRAY "s" {
                  STRING "foobar";
                  STRING "waldo";
          };
          STRING "hallo";
          ARRAY "i" {
                  INT32 -1;
                  INT32 -2;
                  INT32 0;
                  INT32 1;
                  INT32 2;
          };
          ARRAY "u" {
          };
          ARRAY "(stdo)" {
                  STRUCT "stdo" {
                          STRING "foo";
                          UINT64 815;
                          DOUBLE 47;
                          OBJECT_PATH "/";
                  };
          };
  };

<MESSAGE "ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)" {
        STRING "a string";
        STRING "";
        ARRAY "s" {
                STRING "string #1";
                STRING "string #2";
        };
        SIGNATURE "sba(tt)ss";
        STRING "foobar";
        ARRAY "s" {
                STRING "foo";
                STRING "bar";
                STRING "waldo";
                STRING "piep";
                STRING "pap";
        };
        STRING "after";
        ARRAY "{yv}" {
                DICT_ENTRY "yv" {
                        BYTE 3;
                        VARIANT "s" {
                                STRING "foo";
                        };
                };
                DICT_ENTRY "yv" {
                        BYTE 5;
                        VARIANT "s" {
                                STRING "waldo";
                        };
                };
        };
        BYTE 8;
        STRUCT "ty" {
                UINT64 777;
                BYTE 7;
        };
        BYTE 9;
        STRUCT "yt" {
                BYTE 77;
                UINT64 7777;
        };
        BYTE 10;
        BOOLEAN true;
        ARRAY "(ss)" {
                STRUCT "ss" {
                        STRING "aaa";
                        STRING "1";
                };
                STRUCT "ss" {
                        STRING "bbb";
                        STRING "2";
                };
                STRUCT "ss" {
                        STRING "ccc";
                        STRING "3";
                };
        };
        ARRAY "s" {
                STRING "foobar";
                STRING "waldo";
        };
        STRING "hallo";
        ARRAY "i" {
                INT32 -1;
                INT32 -2;
                INT32 0;
                INT32 1;
                INT32 2;
        };
        ARRAY "u" {
        };
        ARRAY "(stdo)" {
                STRUCT "stdo" {
                        STRING "foo";
                        UINT64 815;
                        DOUBLE 47;
                        OBJECT_PATH "/";
                };
        };
};

>
<MESSAGE "ssasgsassa{yv}y(ty)y(yt)yba(ss)assaiaua(stdo)" {
        STRING "a string";
        STRING "";
        ARRAY "s" {
                STRING "string #1";
                STRING "string #2";
        };
        SIGNATURE "sba(tt)ss";
        STRING "foobar";
        ARRAY "s" {
                STRING "foo";
                STRING "bar";
                STRING "waldo";
                STRING "piep";
                STRING "pap";
        };
        STRING "after";
        ARRAY "{yv}" {
                DICT_ENTRY "yv" {
                        BYTE 3;
                        VARIANT "s" {
                                STRING "foo";
                        };
                };
                DICT_ENTRY "yv" {
                        BYTE 5;
                        VARIANT "s" {
                                STRING "waldo";
                        };
                };
        };
        BYTE 8;
        STRUCT "ty" {
                UINT64 777;
                BYTE 7;
        };
        BYTE 9;
        STRUCT "yt" {
                BYTE 77;
                UINT64 7777;
        };
        BYTE 10;
        BOOLEAN true;
        ARRAY "(ss)" {
                STRUCT "ss" {
                      Test 1: Exact fd count match, got_ctrunc=false
Test 2: Fewer fds than declared, got_ctrunc=false
Test 3: Fewer fds than declared, got_ctrunc=true
Test 4: More fds than declared, got_ctrunc=true
Test 5: Zero fds when some declared, got_ctrunc=true
All fd truncation tests passed
  STRING "aaa";
                        STRING "1";
                };
                STRUCT "ss" {
                        STRING "bbb";
                        STRING "2";
                };
                STRUCT "ss" {
                        STRING "ccc";
                        STRING "3";
                };
        };
        ARRAY "s" {
                STRING "foobar";
                STRING "waldo";
        };
        STRING "hallo";
        ARRAY "i" {
                INT32 -1;
                INT32 -2;
                INT32 0;
                INT32 1;
                INT32 2;
        };
        ARRAY "u" {
        };
        ARRAY "(stdo)" {
                STRUCT "stdo" {
                        STRING "foo";
                        UINT64 815;
                        DOUBLE 47;
                        OBJECT_PATH "/";
                };
        };
};

>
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

<a id="on-462"></a>

## 462. test-bus-match · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-match
```

<details>
<summary>Command output · exit 0</summary>

```text
Ran 15
Ran 16
Ran 17
Ran 12
Ran 10
Ran 9
Ran 13
Ran 14
Ran 8
Ran 7
Ran 5
Ran 15
Ran 16
Ran 17
Ran 12
Ran 10
Ran 9
Ran 14
Ran 7
Ran 5
[root] root
  [arg4]
    [value] <pi>
      [leaf] 0x557775032fb0/0x12
  [arg4has]
    [value] <pa>
      [leaf] 0x557775032fb0/0x10
    [value] <po>
      [leaf] 0x557775032fb0/0x11
    [value] <pi>
      [leaf] 0x557775032fb0/0xf
  [arg1]
    [value] <two>
      [leaf] 0x557775032fb0/0xc
  [path_namespace]
    [value] </foo/quux>
      [leaf] 0x557775032fb0/0xb
    [value] </foo>
      [leaf] 0x557775032fb0/0xa
  [path]
    [value] </foo/bar>
      [leaf] 0x557775032fb0/0x9
  [member]
    [value] <waldo>
      [arg2path]
        [value] </prefix/>
          [leaf] 0x557775032fb0/0xd
      [path]
        [value] </foo/bar>
          [arg3namespace]
            [value] <prefix>
              [leaf] 0x557775032fb0/0xe
          [leaf] 0x557775032fb0/0x8
  [interface]
    [value] <quux.x>
      [leaf] 0x557775032fb0/0x6
    [value] <bar.x>
      [leaf] 0x557775032fb0/0x7
  [leaf] 0x557775032fb0/0x5
  [sender]
    [value] <foo>
      [type]
        [value] <4>
          [interface]
            [value] <bar.x>
              [arg3]
                [value] <test>
                  [leaf] 0x557775032fb0/0x3
              [arg2]
                [value] <wal'do>
                  [leaf] 0x557775032fb0/0x1
                [value] <wal'do2>
                  [leaf] 0x557775032fb0/0x2
        [value] <1>
          [interface]
            [value] <bar.x>
              [arg3]
                [value] <test>
                  [leaf] 0x557775032fb0/0x4
[root] root
  [arg4]
    [value] <pi>
      [leaf] 0x557775032fb0/0x12
  [arg4has]
    [value] <pa>
      [leaf] 0x557775032fb0/0x10
    [value] <po>
      [leaf] 0x557775032fb0/0x11
    [value] <pi>
      [leaf] 0x557775032fb0/0xf
  [arg1]
    [value] <two>
      [leaf] 0x557775032fb0/0xc
  [path_namespace]
    [value] </foo/quux>
      [leaf] 0x557775032fb0/0xb
    [value] </foo>
      [leaf] 0x557775032fb0/0xa
  [path]
    [value] </foo/bar>
      [leaf] 0x557775032fb0/0x9
  [member]
    [value] <waldo>
      [path]
        [value] </foo/bar>
          [arg3namespace]
            [value] <prefix>
              [leaf] 0x557775032fb0/0xe
  [interface]
    [value] <quux.x>
      [leaf] 0x557775032fb0/0x6
    [value] <bar.x>
      [leaf] 0x557775032fb0/0x7
  [leaf] 0x557775032fb0/0x5
  [sender]
    [value] <foo>
      [type]
        [value] <4>
          [interface]
            [value] <bar.x>
              [arg3]
                [value] <test>
                  [leaf] 0x557775032fb0/0x3
              [arg2]
                [value] <wal'do>
                  [leaf] 0x557775032fb0/0x1
                [value] <wal'do2>
                  [leaf] 0x557775032fb0/0x2
        [value] <1>
          [interface]
            [value] <bar.x>
              [arg3]
                [value] <test>
                  [leaf] 0x557775032fb0/0x4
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

<a id="on-463"></a>

## 463. test-bus-objects · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-objects
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-463.log.gz)

```text
Bus n/a: changing state UNSET → CLOSED
server: Scheduling fiber
server: Bus n/a: changing state UNSET → OPENING
server: sd-bus: starting bus on fds 3/3 (socket:[7259545], socket:[7259545])...
server: Bus n/a: changing state OPENING → AUTHENTICATING
server: Entering event loop on server
server: Loop!
server: Fiber suspended execution
client: Scheduling fiber
client: Bus n/a: changing state UNSET → OPENING
client: sd-bus: starting bus on fds 4/4 (socket:[7259546], socket:[7259546])...
client: Bus n/a: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Loop!
server: Loop!
server: Bus n/a: changing state AUTHENTICATING → RUNNING
server: Loop!
server: Fiber suspended execution
client: Scheduling fiber
client: Bus n/a: changing state AUTHENTICATING → RUNNING
client: Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=NoOperation cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
client: Fiber suspended execution
server: Scheduling fiber
server: Loop!
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=NoOperation  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Loop!
server: Fiber suspended execution
client: Scheduling fiber
client: Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=AlterSomething cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
client: Fiber suspended execution
server: Scheduling fiber
server: Loop!
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=AlterSomething  cookie=2 reply_cookie=0 signature=s error-name=n/a error-message=n/a
server: AlterSomething() called, got hallo, returning <<<hallo>>>
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=3 reply_cookie=2 signature=s error-name=n/a error-message=n/a
server: Loop!
server: Fiber suspended execution
client: Scheduling fiber
client: Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=3 reply_cookie=2 signature=s error-name=n/a error-message=n/a
client: Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=Doesntexist cookie=3 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
client: Fiber suspended execution
server: Scheduling fiber
server: Loop!
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/foo interface=org.freedesktop.systemd.test member=Doesntexist  cookie=3 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a

[... output omitted ...]

                                          };
                                  };
                                  DICT_ENTRY "sv" {
                                          STRING "Value4";
                                          VARIANT "s" {
                                                  STRING "object 0x1e, path /value/a/x";
                                          };
                                  };
                          };
                  };
          };
  };

‣ Type=signal  Endian=l  Flags=1  Version=1 Cookie=33  Timestamp="Sat 2026-12-26 07:18:24.318475 UTC"
  Path=/value/a  Interface=org.freedesktop.DBus.ObjectManager  Member=InterfacesAdded
  MESSAGE "oa{sa{sv}}" {
          OBJECT_PATH "/value/a";
          ARRAY "{sa{sv}}" {
                  DICT_ENTRY "sa{sv}" {
                          STRING "org.freedesktop.DBus.Peer";
                          ARRAY "{sv}" {
                          };
                  };
                  DICT_ENTRY "sa{sv}" {
                          STRING "org.freedesktop.DBus.Introspectable";
                          ARRAY "{sv}" {
                          };
                  };
                  DICT_ENTRY "sa{sv}" {
                          STRING "org.freedesktop.DBus.Properties";
                          ARRAY "{sv}" {
                          };
                  };
                  DICT_ENTRY "sa{sv}" {
                          STRING "org.freedesktop.DBus.ObjectManager";
                          ARRAY "{sv}" {
                          };
                  };
                  DICT_ENTRY "sa{sv}" {
                          STRING "org.freedesktop.systemd.ValueTest";
                          ARRAY "{sv}" {
                                  DICT_ENTRY "sv" {
                                          STRING "Value";
                                          VARIANT "s" {
                                                  STRING "object 0x1e, path /value/a";
                                          };
                                  };
                                  DICT_ENTRY "sv" {
                                          STRING "Value3";
                                          VARIANT "s" {
                                                  STRING "object 0x1e, path /value/a";
                                          };
                                  };
                                  DICT_ENTRY "sv" {
                                          STRING "Value4";
                                          VARIANT "s" {
                                                  STRING "object 0x1e, path /value/a";
                                          };
                                  };
                          };
                  };
          };
  };

‣ Type=signal  Endian=l  Flags=1  Version=1 Cookie=35  Timestamp="Sat 2026-12-26 07:18:24.318659 UTC"
  Path=/value/a  Interface=org.freedesktop.DBus.ObjectManager  Member=InterfacesRemoved
  MESSAGE "oas" {
          OBJECT_PATH "/value/a/x";
          ARRAY "s" {
                  STRING "org.freedesktop.DBus.Peer";
                  STRING "org.freedesktop.DBus.Introspectable";
                  STRING "org.freedesktop.DBus.Properties";
                  STRING "org.freedesktop.systemd.ValueTest";
          };
  };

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

<a id="on-464"></a>

## 464. test-bus-peersockaddr · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-peersockaddr
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_description */
PID=233
PIDFD=yes
EUID=0
EGID=0
SupplementaryGIDs=
Comm=test-bus-peerso
Description=wuffwuff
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

<a id="on-465"></a>

## 465. test-bus-queue-ref-cycle · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-queue-ref-cycle
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-466"></a>

## 466. test-bus-server · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-server
```

<details>
<summary>Command output · exit 0</summary>

```text
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259558], socket:[7259558])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259559], socket:[7259559])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259564], socket:[7259564])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259565], socket:[7259565])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259566], socket:[7259566])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259567], socket:[7259567])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259568], socket:[7259568])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259569], socket:[7259569])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259570], socket:[7259570])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259571], socket:[7259571])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259572], socket:[7259572])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259573], socket:[7259573])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=org.freedesktop.systemd.test path=/ interface=org.freedesktop.systemd.test member=Exit  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got message! member=Exit
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber finished executing
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client: Scheduling fiber
client: Bus client: changing state RUNNING → CLOSED
client: Fiber finished executing
server: Scheduling fiber
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 3/3 (socket:[7259574], socket:[7259574])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Fiber suspended execution
client: Scheduling fiber
client: Bus client: changing state UNSET → OPENING
client: sd-bus: starting bus client on fds 4/4 (socket:[7259575], socket:[7259575])...
client: Bus client: changing state OPENING → AUTHENTICATING
client: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Processing of bus failed, closing down: Operation not permitted
Bus client: changing state AUTHENTICATING → CLOSING
client: Scheduling fiber
client: Bus client: changing state CLOSING → CLOSED
client: Fiber failed with error: Permission denied
server: Scheduling fiber
server: Bus server: changing state AUTHENTICATING → CLOSING
server: Bus server: changing state CLOSING → CLOSED
server: Got message! member=Disconnected
server: Failed to process requests: Connection reset by peer
server: Fiber failed with error: Connection reset by peer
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

<a id="on-467"></a>

## 467. test-bus-signature · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-signature
```

<details>
<summary>Command output · exit 0</summary>

```text
</>
</xxx/yyy>
</xxx>
</>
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

<a id="on-468"></a>

## 468. test-bus-track · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-track
```

<details>
<summary>Command output · exit 0</summary>

```text
TRACK CB X
TRACK CB Y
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

<a id="on-469"></a>

## 469. test-bus-unit-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-unit-util
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-469.log.gz)

```text
/* test_bus_dump_transient_settings */
==================== service ====================
DevicePolicy
Slice
ManagedOOMSwap
ManagedOOMMemoryPressure
ManagedOOMPreference
OOMRules
MemoryPressureWatch
CPUPressureWatch
IOPressureWatch
DelegateSubgroup
ManagedOOMMemoryPressureLimit
MemoryAccounting
MemoryZSwapWriteback
IOAccounting
TasksAccounting
IPAccounting
CoredumpReceive
CPUWeight
StartupCPUWeight
IOWeight
StartupIOWeight
AllowedCPUs
StartupAllowedCPUs
AllowedMemoryNodes
StartupAllowedMemoryNodes
CPUSetPartition
DisableControllers
Delegate
MemoryMin
MemoryLow
MemoryHigh
MemoryMax
MemorySwapMax
MemoryZSwapMax
TasksMax
CPUQuota
CPUQuotaPeriodSec
DeviceAllow
IODeviceWeight
IODeviceLatencyTargetSec
IPAddressAllow
IPAddressDeny
IPIngressFilterPath
IPEgressFilterPath
BPFProgram
SocketBindAllow
SocketBindDeny
MemoryPressureThresholdSec
CPUPressureThresholdSec
IOPressureThresholdSec
NFTSet
BindNetworkInterface
ManagedOOMMemoryPressureDurationSec
IOReadBandwidthMax
IOWriteBandwidthMax
IOReadIOPSMax
IOWriteIOPSMax
User
Group
UtmpIdentifier
UtmpMode
PAMName
TTYPath
WorkingDirectory
RootDirectory
SyslogIdentifier
ProtectSystem
ProtectHome
SELinuxContext
RootImage
RootVerity
RootMStack
RuntimeDirectoryPreserve
Personality
KeyringMode
ProtectProc
ProcSubset
NetworkNamespacePath
UserNamespacePath
IPCNamespacePath
LogNamespace
RootImagePolicy
MountImagePolicy
ExtensionImagePolicy
PrivatePIDs
PrivateBPF
BPFDelegateCommands
BPFDelegateMaps
BPFDelegatePrograms
BPFDelegateAttachments
IgnoreSIGPIPE
TTYVHangup
TTYReset
TTYVTDisallocate
PrivateDevices
PrivateNetwork
PrivateMounts
PrivateIPC
NoNewPrivileges
SyslogLevelPrefix
MemoryDenyWriteExecute
RestrictRealtime
DynamicUser
RemoveIPC
ProtectKernelTunables
ProtectKernelModules
ProtectKernelLogs
ProtectClock
MountAPIVFS
BindLogSockets
CPUSchedulingResetOnFork
LockPersonality
MemoryKSM
MemoryTHP
RestrictSUIDSGID
RootEphemeral
SetLoginEnvironment
ReadWriteDirectories
ReadOnlyDirectories
InaccessibleDirectories
ReadWritePaths
ReadOnlyPaths
InaccessiblePaths
ExecPaths
NoExecPaths
ExecSearchPath
ExtensionDirectories
ConfigurationDirectory
SupplementaryGroups
SystemCallArchitectures
SyslogLevel
LogLevelMax
SyslogFacility
SecureBits
CPUSchedulingPolicy
CPUSchedulingPriority
OOMScoreAdjust
CoredumpFilter
Nice
SystemCallErrorNumber
IOSchedulingClass
IOSchedulingPriority
RuntimeDirectoryMode
StateDirectoryMode
CacheDirectoryMode
LogsDirectoryMode
ConfigurationDirectoryMode
UMask
TimerSlackNSec
LogRateLimitIntervalSec
LogRateLimitBurst
TTYRows
TTYColumns
MountFlags
Environment
UnsetEnvironment
PassEnvironment
EnvironmentFile
SetCredential
SetCredentialEncrypted
LoadCredential
LoadCredentialEncrypted
ImportCredential
LogExtraFields
LogFilterPatterns
StandardInput
StandardOutput
StandardError
StandardInputText
StandardInputData
AppArmorProfile
SmackProcessLabel
CapabilityBoundingSet
AmbientCapabilities
CPUAffinity
NUMAPolicy
NUMAMask
RestrictAddressFamilies
RestrictFileSystems
SystemCallFilter
SystemCallLog
RestrictNetworkInterfaces
RestrictNamespaces
DelegateNamespaces
BindPaths
BindReadOnlyPaths
TemporaryFileSystem
RootHash
RootHashSignature
RootImageOptions
MountImages
ExtensionImages
StateDirectory
RuntimeDirectory
CacheDirectory
LogsDirectory
ProtectHostname
PrivateTmp
ProtectControlGroups
PrivateUsers
StateDirectoryQuota
CacheDirectoryQuota
LogsDirectoryQuota
StateDirectoryAccounting
CacheDirectoryAccounting

[... output omitted ...]

BlockIOReadBandwidth=/dev/sda 1M → 1/yes
D-Bus property BlockIOWriteBandwidth is deprecated, ignoring assignment: BlockIOWriteBandwidth=/dev/sda 1M
BlockIOWriteBandwidth=/dev/sda 1M → 1/yes
D-Bus property CPUAccounting is deprecated, ignoring assignment: CPUAccounting=true
CPUAccounting=true → 1/yes
/* test_exec_directory_flags */
ight
AllowedCPUs
StartupAllowedCPUs
AllowedMemoryNodes
StartupAllowedMemoryNodes
CPUSetPartition
DisableControllers
Delegate
MemoryMin
MemoryLow
MemoryHigh
MemoryMax
MemorySwapMax
MemoryZSwapMax
TasksMax
CPUQuota
CPUQuotaPeriodSec
DeviceAllow
IODeviceWeight
IODeviceLatencyTargetSec
IPAddressAllow
IPAddressDeny
IPIngressFilterPath
IPEgressFilterPath
BPFProgram
SocketBindAllow
SocketBindDeny
MemoryPressureThresholdSec
CPUPressureThresholdSec
IOPressureThresholdSec
NFTSet
BindNetworkInterface
ManagedOOMMemoryPressureDurationSec
IOReadBandwidthMax
IOWriteBandwidthMax
IOReadIOPSMax
IOWriteIOPSMax
KillMode
SendSIGHUP
SendSIGKILL
KillSignal
RestartKillSignal
FinalKillSignal
WatchdogSignal
RuntimeMaxSec
RuntimeRandomizedExtraSec
TimeoutStopSec
OOMPolicy
User
Group
Description
SourcePath
OnFailureJobMode
JobTimeoutAction
JobTimeoutRebootArgument
StartLimitAction
FailureAction
SuccessAction
RebootArgument
CollectMode
StopWhenUnneeded
RefuseManualStart
RefuseManualStop
AllowIsolate
IgnoreOnIsolate
SurviveFinalKillSignal
DefaultDependencies
JobTimeoutSec
JobRunningTimeoutSec
StartLimitIntervalSec
StartLimitBurst
SuccessActionExitStatus
FailureActionExitStatus
Documentation
RequiresMountsFor
WantsMountsFor
Markers
Requires
Requisite
Wants
BindsTo
PartOf
Upholds
RequiredBy
RequisiteOf
WantedBy
BoundBy
ConsistsOf
UpheldBy
Conflicts
ConflictedBy
Before
After
OnSuccess
OnSuccessOf
OnFailure
OnFailureOf
Triggers
TriggeredBy
PropagatesReloadTo
ReloadPropagatedFrom
PropagatesStopTo
StopPropagatedFrom
JoinsNamespaceOf
References
ReferencedBy
InSlice
SliceOf
ConditionArchitecture
ConditionFirmware
ConditionVirtualization
ConditionHost
ConditionFraction
ConditionKernelCommandLine
ConditionVersion
ConditionCredential
ConditionSecurity
ConditionCapability
ConditionACPower
ConditionMemory
ConditionCPUs
ConditionEnvironment
ConditionCPUFeature
ConditionOSRelease
ConditionMachineTag
ConditionMemoryPressure
ConditionCPUPressure
ConditionIOPressure
ConditionNeedsUpdate
ConditionFirstBoot
ConditionPathExists
ConditionPathExistsGlob
ConditionPathIsDirectory
ConditionPathIsSymbolicLink
ConditionPathIsMountPoint
ConditionPathIsReadWrite
ConditionPathIsEncrypted
ConditionPathIsSocket
ConditionDirectoryNotEmpty
ConditionFileNotEmpty
ConditionFileIsExecutable
ConditionUser
ConditionGroup
ConditionControlGroupController
ConditionKernelModuleLoaded
AssertArchitecture
AssertFirmware
AssertVirtualization
AssertHost
AssertFraction
AssertKernelCommandLine
AssertVersion
AssertCredential
AssertSecurity
AssertCapability
AssertACPower
AssertMemory
AssertCPUs
AssertEnvironment
AssertCPUFeature
AssertOSRelease
AssertMachineTag
AssertMemoryPressure
AssertCPUPressure
AssertIOPressure
AssertNeedsUpdate
AssertFirstBoot
AssertPathExists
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

<a id="on-470"></a>

## 470. test-bus-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_map_all_properties_set_callback_type_confusion */
Unexpected type for property 'List': expected 'as', got 't', ignoring.
/* test_map_all_properties_correct_type */
/* test_map_all_properties_array_type_confusion */
Unexpected type for property 'List': expected 'as', got 'ao', ignoring.
/* test_map_all_properties_pointer_type_confusion */
Unexpected type for property 'List': expected 'as', got 't', ignoring.
/* test_map_all_properties_numeric_type_confusion */
Unexpected type for property 'Value': expected 'u', got 't', ignoring.
/* test_destroy_callback */
Bus test-bus: changing state UNSET → OPENING
sd-bus: starting bus test-bus by connecting to /tmp/tester/private-system-bus...
Bus test-bus: changing state OPENING → AUTHENTICATING
Bus test-bus: changing state AUTHENTICATING → HELLO
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=Hello cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
Sent message type=method_call sender=n/a destination=org.freedesktop.DBus path=/org/freedesktop/DBus interface=org.freedesktop.DBus member=RequestName cookie=2 reply_cookie=0 signature=su error-name=n/a error-message=n/a
Got message type=method_return sender=org.freedesktop.DBus destination=:1.2 path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=s error-name=n/a error-message=n/a
Bus test-bus: changing state HELLO → RUNNING
Bus test-bus: changing state RUNNING → CLOSED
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

<a id="on-471"></a>

## 471. test-bus-vtable · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-vtable
```

<details>
<summary>Command output · exit 0</summary>

```text
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.freedesktop.DBus.Peer">
  <method name="Ping"/>
  <method name="GetMachineId">
   <arg type="s" name="machine_uuid" direction="out"/>
  </method>
 </interface>
 <interface name="org.freedesktop.DBus.Introspectable">
  <method name="Introspect">
   <arg name="xml_data" type="s" direction="out"/>
  </method>
 </interface>
 <interface name="org.freedesktop.DBus.Properties">
  <method name="Get">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="property_name" direction="in" type="s"/>
   <arg name="value" direction="out" type="v"/>
  </method>
  <method name="GetAll">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="props" direction="out" type="a{sv}"/>
  </method>
  <method name="Set">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="property_name" direction="in" type="s"/>
   <arg name="value" direction="in" type="v"/>
  </method>
  <signal name="PropertiesChanged">
   <arg type="s" name="interface_name"/>
   <arg type="a{sv}" name="changed_properties"/>
   <arg type="as" name="invalidated_properties"/>
  </signal>
 </interface>
 <interface name="org.freedesktop.systemd.testVtable">
  <method name="AlterSomething">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
  </method>
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething2">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit2">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething3">
   <arg type="s" name="string" direction="in"/>
   <arg type="o" name="path" direction="in"/>
   <arg type="s" name="returnstring" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit3">
   <arg type="b" name="with_confirmation" direction="in"/>
   <arg type="x" name="after_msec" direction="in"/>
   <arg type="b" name="accepted" direction="out"/>
   <arg type="b" name="scheduled" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <property name="Value" type="s" access="read">
  </property>
  <property name="Value2" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Value3" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
  <property name="Value4" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="AnExplicitProperty" type="s" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Something" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticStringProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticIntegerProperty" type="u" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <method name="NoOperation">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
 happy_finder called
 </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  </signal>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
  </signal>
 </interface>
 <interface name="org.freedesktop.systemd.testVtable2">
  <method name="AlterSomething">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
  </method>
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething2">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit2">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething3">
   <arg type="s" name="string" direction="in"/>
   <arg type="o" name="path" direction="in"/>
   <arg type="s" name="returnstring" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit3">
   <arg type="b" name="with_confirmation" direction="in"/>
   <arg type="x" name="after_msec" direction="in"/>
   <arg type="b" name="accepted" direction="out"/>
   <arg type="b" name="scheduled" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <property name="Value" type="s" access="read">
  </property>
  <property name="Value2" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Value3" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
  <property name="Value4" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="AnExplicitProperty" type="s" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Something" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticStringProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticIntegerProperty" type="u" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <method name="NoOperation">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
  </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  </signal>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
  </signal>
 </interface>
 <interface name="org.freedesktop.systemd.testVtable221">
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
 </interface>
</node>
<!DOCTYPE node PUBLIC "-//freedesktop//DTD D-BUS Object Introspection 1.0//EN"
"https://www.freedesktop.org/standards/dbus/1.0/introspect.dtd">
<node>
 <interface name="org.freedesktop.DBus.Peer">
  <method name="Ping"/>
  <method name="GetMachineId">
   <arg type="s" name="machine_uuid" direction="out"/>
  </method>
 </interface>
 <interface name="org.freedesktop.DBus.Introspectable">
  <method name="Introspect">
   <arg name="xml_data" type="s" direction="out"/>
  </method>
 </interface>
 <interface name="org.freedesktop.DBus.Properties">
  <method name="Get">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="property_name" direction="in" type="s"/>
   <arg name="value" direction="out" type="v"/>
  </method>
  <method name="GetAll">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="props" direction="out" type="a{sv}"/>
  </method>
  <method name="Set">
   <arg name="interface_name" direction="in" type="s"/>
   <arg name="property_name" direction="in" type="s"/>
   <arg name="value" direction="in" type="v"/>
  </method>
  <signal name="PropertiesChanged">
   <arg type="s" name="interface_name"/>
   <arg type="a{sv}" name="changed_properties"/>
   <arg type="as" name="invalidated_properties"/>
  </signal>
 </interface>
 <interface name="org.freedesktop.systemd.testVtable2">
  <method name="AlterSomething">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
  </method>
  <method name="Exit">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething2">
   <arg type="s" direction="in"/>
   <arg type="s" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit2">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="AlterSomething3">
   <arg type="s" name="string" direction="in"/>
   <arg type="o" name="path" direction="in"/>
   <arg type="s" name="returnstring" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <method name="Exit3">
   <arg type="b" name="with_confirmation" direction="in"/>
   <arg type="x" name="after_msec" direction="in"/>
   <arg type="b" name="accepted" direction="out"/>
   <arg type="b" name="scheduled" direction="out"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <property name="Value" type="s" access="read">
  </property>
  <property name="Value2" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Value3" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="const"/>
  </property>
  <property name="Value4" type="s" access="read">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
  </property>
  <property name="AnExplicitProperty" type="s" access="read">
   <annotation name="org.freedesktop.systemd1.Explicit" value="true"/>
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="invalidates"/>
  </property>
  <property name="Something" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticStringProperty" type="s" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <property name="AutomaticIntegerProperty" type="u" access="readwrite">
   <annotation name="org.freedesktop.DBus.Property.EmitsChangedSignal" value="false"/>
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </property>
  <method name="NoOperation">
   <annotation name="org.freedesktop.systemd1.Privileged" value="true"/>
  </method>
  <signal name="DummySignal">
   <arg type="b"/>
  </signal>
  <signal name="DummySignal2">
   <arg type="s"/>
   <arg type="o"/>
  </signal>
  <signal name="DummySignal3">
   <arg type="s" name="string"/>
   <arg type="o" name="path"/>
  </signal>
 </interface>
</node>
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

<a id="on-472"></a>

## 472. test-bus-vtable-cc · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-vtable-cc
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-473"></a>

## 473. test-bus-watch-bind · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-bus-watch-bind
```

<details>
<summary>Command output · exit 0</summary>

```text
server: Scheduling fiber
server: Initializing server
server: Fiber suspended execution
client-1: Scheduling fiber
client-1: Initializing client1
client-1: Bus client1: changing state UNSET → OPENING
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Bus client1: changing state OPENING → WATCH_BIND
client-1: Fiber suspended execution
request-exit: Scheduling fiber
request-exit: Fiber suspended execution
client-2: Scheduling fiber
client-2: Initializing client2
client-2: Bus client2: changing state UNSET → OPENING
client-2: sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-2: Added inotify watch 2 for /dev on bus client2.
client-2: Added inotify watch 3 for /dev/shm on bus client2.
client-2: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
client-2: sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-2: Bus client2: changing state OPENING → WATCH_BIND
client-2: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 7 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 7 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client2.
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client1.
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client2.
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 9 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.5a45ae4d4558bcf8 on bus client2.
Added inotify watch 10 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client1.
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 9 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.5a45ae4d4558bcf8 on bus client1.
client-1: Added inotify watch 10 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client2.
Added inotify watch 2 for /dev on bus client2.
Added inotify watch 3 for /dev/shm on bus client2.
Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client2.
Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client2.
Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client2.
Added inotify watch 9 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.5a45ae4d4558bcf8 on bus client2.
Added inotify watch 10 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef on bus client2.
Added inotify watch 11 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef/socket on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 8 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a on bus client1.
client-1: Added inotify watch 2 for /dev on bus client1.
client-1: Added inotify watch 3 for /dev/shm on bus client1.
client-1: Added inotify watch 4 for /dev/shm/systemd-watch-bind-EHhayj on bus client1.
client-1: Added inotify watch 5 for /dev/shm/systemd-watch-bind-EHhayj/this on bus client1.
client-1: Added inotify watch 6 for /dev/shm/systemd-watch-bind-EHhayj/this/is on bus client1.
client-1: Added inotify watch 9 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.5a45ae4d4558bcf8 on bus client1.
client-1: Added inotify watch 10 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef on bus client1.
client-1: Added inotify watch 11 for /dev/shm/systemd-watch-bind-EHhayj/this/is/a.34a12d24ea7f83ef/socket on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
server: Scheduling fiber
server: Fiber suspended execution
Got inotify event on bus client2.
sd-bus: starting bus client2 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
Bus client2: changing state WATCH_BIND → AUTHENTICATING
client-1: Scheduling fiber
client-1: Got inotify event on bus client1.
client-1: sd-bus: starting bus client1 by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
client-1: Bus client1: changing state WATCH_BIND → AUTHENTICATING
client-1: Fiber suspended execution
server: Scheduling fiber
server: Initialized server
server: Accepted server connection
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 12/12 (socket:[7259624], socket:[7259624])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Bus client2: changing state AUTHENTICATING → RUNNING
Sent message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Foobar cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Foobar  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got Foobar() call.
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Accepted server connection
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 12/12 (socket:[7259628], socket:[7259628])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client-2: Scheduling fiber
client-2: Client2 done
client-2: Bus client2: changing state RUNNING → CLOSED
client-2: Fiber finished executing
client-1: Scheduling fiber
client-1: Bus client1: changing state AUTHENTICATING → RUNNING
client-1: Sent message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Foobar cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
client-1: Fiber suspended execution
server: Scheduling fiber
server: Got message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Foobar  cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
server: Got Foobar() call.
server: Sent message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
server: Bus server: changing state RUNNING → CLOSED
server: Fiber suspended execution
client-1: Scheduling fiber
client-1: Got message type=method_return sender=n/a destination=n/a path=n/a interface=n/a member=n/a  cookie=1 reply_cookie=1 signature=n/a error-name=n/a error-message=n/a
client-1: Client1 done
client-1: Bus client1: changing state RUNNING → CLOSED
client-1: Fiber finished executing
request-exit: Scheduling fiber
request-exit: Bus request-exit: changing state UNSET → OPENING
request-exit: sd-bus: starting bus request-exit by connecting to /dev/shm/systemd-watch-bind-EHhayj/this/is/a/socket...
request-exit: Bus request-exit: changing state OPENING → AUTHENTICATING
request-exit: Fiber suspended execution
server: Scheduling fiber
server: Accepted server connection
server: Bus server: changing state UNSET → OPENING
server: sd-bus: starting bus server on fds 11/11 (socket:[7259631], socket:[7259631])...
server: Bus server: changing state OPENING → AUTHENTICATING
server: Bus server: changing state AUTHENTICATING → RUNNING
server: Fiber suspended execution
request-exit: Scheduling fiber
request-exit: Bus request-exit: changing state AUTHENTICATING → RUNNING
request-exit: Sent message type=method_call sender=n/a destination=foo.bar path=/foo interface=foo.TestInterface member=Exit cookie=1 reply_cookie=0 signature=n/a error-name=n/a error-message=n/a
request-exit: Fiber suspended execution
server: Scheduling fiber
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

<a id="on-474"></a>

## 474. test-busctl-introspect · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-busctl-introspect
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_introspect_on_path */
/* parse_xml_introspect("/") */
/* parse_xml_introspect("/org") */
/* parse_xml_introspect("/org/freedesktop") */
/* parse_xml_introspect("/org/freedesktop/LogControl1") */
/* parse_xml_introspect("/org/freedesktop/network1") */
/* parse_xml_introspect("/org/freedesktop/network1/network") */
/* parse_xml_introspect("/org/freedesktop/network1/network/0") */
/* parse_xml_introspect("/org/freedesktop/network1/network/1") */
/* parse_xml_introspect("/org/freedesktop/network1/network/2") */
/* parse_xml_introspect("/org/freedesktop/network1/network/3") */
/* parse_xml_introspect("/org/freedesktop/network1/network/4") */
/* parse_xml_introspect("/org/freedesktop/network1/network/5") */
/* parse_xml_introspect("/org/freedesktop/network1/network/6") */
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

<a id="on-475"></a>

## 475. test-calendarspec · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-calendarspec
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_calendar_spec_weekday_conflict */
/* test_calendar_spec_from_string */
/* test_calendar_spec_next */
line 190: "2016-03-27 03:17:00" new_tz=
At: Sun 2016-03-27 03:17:00.000000 UTC
line 191: "2016-03-27 03:17:00" new_tz=:Europe/Berlin
At: Sun 2016-03-27 03:17:00.000000 CEST
line 192: "2016-03-27 03:17:00" new_tz=:Europe/Helsinki
At: No such file or directory
line 193: "2016-03-27 03:17:00 UTC" new_tz=(null)
At: Sun 2016-03-27 03:17:00.000000 UTC
line 194: "2016-03-27 03:17:00 UTC" new_tz=
At: Sun 2016-03-27 03:17:00.000000 UTC
line 195: "2016-03-27 03:17:00 UTC" new_tz=:Europe/Berlin
At: Sun 2016-03-27 05:17:00.000000 CEST
line 196: "2016-03-27 03:17:00 UTC" new_tz=:Europe/Helsinki
At: Sun 2016-03-27 06:17:00.000000 EEST
line 197: "2016-03-27 03:17:00.420000001 UTC" new_tz=:Europe/Helsinki
At: Sun 2016-03-27 06:17:00.420000 EEST
line 198: "2016-03-27 03:17:00.4200005 UTC" new_tz=:Europe/Helsinki
At: Sun 2016-03-27 06:17:00.420001 EEST
line 199: "2015-11-13 09:11:23.42" new_tz=:Europe/Helsinki
At: Fri 2015-11-13 09:11:23.420000 EET
line 200: "2015-11-13 09:11:23.42/1.77" new_tz=:Europe/Helsinki
At: Fri 2015-11-13 09:11:25.190000 EET
line 201: "2015-11-13 09:11:23.42/1.77" new_tz=:Europe/Helsinki
At: Fri 2015-11-13 09:11:23.420000 EET
line 202: "Sun 16:00:00" new_tz=:Europe/Berlin
At: Sun 2016-02-21 16:00:00.000000 CET
line 203: "*-04-31" new_tz=
At: No such file or directory
line 204: "2016-02~01 UTC" new_tz=
At: Mon 2016-02-29 00:00:00.000000 UTC
line 205: "Mon 2017-05~01..07 UTC" new_tz=
At: Mon 2017-05-29 00:00:00.000000 UTC
line 206: "Mon 2017-05~07/1 UTC" new_tz=
At: Mon 2017-05-29 00:00:00.000000 UTC
line 207: "*-*-01/5 04:00:00 UTC" new_tz=
At: Tue 2022-03-01 04:00:00.000000 UTC
line 208: "*-01/7-01 04:00:00 UTC" new_tz=
At: Sun 2023-01-01 04:00:00.000000 UTC
line 209: "2017-08-06 9,11,13,15,17:00 UTC" new_tz=
At: Sun 2017-08-06 15:00:00.000000 UTC
line 210: "2017-08-06 9..17/2:00 UTC" new_tz=
At: Sun 2017-08-06 15:00:00.000000 UTC
line 211: "2016-12-* 3..21/6:00 UTC" new_tz=
At: Sun 2016-12-25 03:00:00.000000 UTC
line 212: "2017-09-24 03:30:00 Pacific/Auckland" new_tz=
At: Sat 2017-09-23 14:30:00.000000 UTC
line 214: "2017-09-24 02:30:00 Pacific/Auckland" new_tz=
At: No such file or directory
line 215: "2017-04-02 02:30:00 Pacific/Auckland" new_tz=
At: Sat 2017-04-01 13:30:00.000000 UTC
line 217: "2017-04-02 02:30:00 Pacific/Auckland" new_tz=
At: No such file or directory
line 218: "2017-04-02 03:30:00 Pacific/Auckland" new_tz=
At: Sat 2017-04-01 15:30:00.000000 UTC
line 220: "2017-09-09 20:42:00 Pacific/Auckland" new_tz=
At: Sat 2017-09-09 08:42:00.000000 UTC
line 221: "2017-09-09 20:42:00 Pacific/Auckland" new_tz=:Europe/Helsinki
At: Sat 2017-09-09 11:42:00.000000 EEST
line 223: "Sun *-*-* 01:00:00 Europe/Dublin" new_tz=
At: Sun 2021-04-04 00:00:00.000000 UTC
line 224: "Sun *-*-* 01:00:00 Europe/Dublin" new_tz=:IST
At: Sun 2021-04-04 00:00:00.000000 IST
line 226: "hourly" new_tz=IST-1GMT-0,M10.5.0/1,M3.5.0/1
At: Sun 2025-03-30 02:00:00.000000 IST
line 228: "*-*-1/11 23:00:00 UTC" new_tz=
At: Mon 2025-12-01 23:00:00.000000 UTC
/* test_calendar_spec_one */
line 118: "Sat,Thu,Mon-Wed,Sat-Sun" → "Mon..Thu,Sat,Sun *-*-* 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 119: "Sat,Thu,Mon..Wed,Sat..Sun" → "Mon..Thu,Sat,Sun *-*-* 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 120: "Mon,Sun 12-*-* 2,1:23" → "Mon,Sun 2012-*-* 01,02:23:00"
Next: No such file or directory
line 121: "Wed *-1" → "Wed *-*-01 00:00:00"
Next: Wed 2027-09-01 00:00:00 UTC
line 122: "Wed-Wed,Wed *-1" → "Wed *-*-01 00:00:00"
Next: Wed 2027-09-01 00:00:00 UTC
line 123: "Wed..Wed,Wed *-1" → "Wed *-*-01 00:00:00"
Next: Wed 2027-09-01 00:00:00 UTC
line 124: "Wed, 17:48" → "Wed *-*-* 17:48:00"
Next: Wed 2026-12-30 17:48:00 UTC
line 125: "Wednesday," → "Wed *-*-* 00:00:00"
Next: Wed 2026-12-30 00:00:00 UTC
line 126: "Wed-Sat,Tue 12-10-15 1:2:3" → "Tue..Sat 2012-10-15 01:02:03"
Next: No such file or directory
line 127: "Wed..Sat,Tue 12-10-15 1:2:3" → "Tue..Sat 2012-10-15 01:02:03"
Next: No such file or directory
line 128: "*-*-7 0:0:0" → "*-*-07 00:00:00"
Next: Thu 2027-01-07 00:00:00 UTC
line 129: "10-15" → "*-10-15 00:00:00"
Next: Fri 2027-10-15 00:00:00 UTC
line 130: "monday *-12-* 17:00" → "Mon *-12-* 17:00:00"
Next: Mon 2026-12-28 17:00:00 UTC
line 131: "Mon,Fri *-*-3,1,2 *:30:45" → "Mon,Fri *-*-01,02,03 *:30:45"
Next: Fri 2027-01-01 00:30:45 UTC
line 132: "12,14,13,12:20,10,30" → "*-*-* 12,13,14:10,20,30:00"
Next: Sat 2026-12-26 12:10:00 UTC
line 133: "mon,fri *-1/2-1,3 *:30:45" → "Mon,Fri *-01/2-01,03 *:30:45"
Next: Fri 2027-01-01 00:30:45 UTC
line 134: "03-05 08:05:40" → "*-03-05 08:05:40"
Next: Fri 2027-03-05 08:05:40 UTC
line 135: "08:05:40" → "*-*-* 08:05:40"
Next: Sat 2026-12-26 08:05:40 UTC
line 136: "05:40" → "*-*-* 05:40:00"
Next: Sun 2026-12-27 05:40:00 UTC
line 137: "Sat,Sun 12-05 08:05:40" → "Sat,Sun *-12-05 08:05:40"
Next: Sun 2027-12-05 08:05:40 UTC
line 138: "Sat,Sun 08:05:40" → "Sat,Sun *-*-* 08:05:40"
Next: Sat 2026-12-26 08:05:40 UTC
line 139: "2003-03-05 05:40" → "2003-03-05 05:40:00"
Next: No such file or directory
line 140: "2003-03-05" → "2003-03-05 00:00:00"
Next: No such file or directory
line 141: "03-05" → "*-03-05 00:00:00"
Next: Fri 2027-03-05 00:00:00 UTC
line 142: "hourly" → "*-*-* *:00:00"
Next: Sat 2026-12-26 08:00:00 UTC
line 143: "daily" → "*-*-* 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 144: "monthly" → "*-*-01 00:00:00"
Next: Fri 2027-01-01 00:00:00 UTC
line 145: "weekly" → "Mon *-*-* 00:00:00"
Next: Mon 2026-12-28 00:00:00 UTC
line 146: "minutely" → "*-*-* *:*:00"
Next: Sat 2026-12-26 07:19:00 UTC
line 147: "quarterly" → "*-01,04,07,10-01 00:00:00"
Next: Fri 2027-01-01 00:00:00 UTC
line 148: "semi-annually" → "*-01,07-01 00:00:00"
Next: Fri 2027-01-01 00:00:00 UTC
line 149: "annually" → "*-01-01 00:00:00"
Next: Fri 2027-01-01 00:00:00 UTC
line 150: "*:2/3" → "*-*-* *:02/3:00"
Next: Sat 2026-12-26 07:20:00 UTC
line 151: "2015-10-25 01:00:00 uTc" → "2015-10-25 01:00:00 UTC"
Next: No such file or directory
line 152: "2015-10-25 01:00:00 Asia/Vladivostok" → "2015-10-25 01:00:00 Asia/Vladivostok"
Next: No such file or directory
line 153: "weekly Pacific/Auckland" → "Mon *-*-* 00:00:00 Pacific/Auckland"
Next: Sun 2026-12-27 11:00:00 UTC
line 154: "2016-03-27 03:17:00.4200005" → "2016-03-27 03:17:00.420001"
Next: No such file or directory
line 155: "2016-03-27 03:17:00/0.42" → "2016-03-27 03:17:00/0.420000"
Next: No such file or directory
line 156: "9..11,13:00,30" → "*-*-* 09..11,13:00,30:00"
Next: Sat 2026-12-26 09:00:00 UTC
line 157: "1..3-1..3 1..3:1..3" → "*-01..03-01..03 01..03:01..03:00"
Next: Fri 2027-01-01 01:01:00 UTC
line 158: "00:00:1.125..2.125" → "*-*-* 00:00:01.125000..02.125000"
Next: Sun 2026-12-27 00:00:01 UTC
line 159: "00:00:1.0..3.8" → "*-*-* 00:00:01..03"
Next: Sun 2026-12-27 00:00:01 UTC
line 160: "00:00:01..03" → "*-*-* 00:00:01..03"
Next: Sun 2026-12-27 00:00:01 UTC
line 161: "00:00:01/2,02..03" → "*-*-* 00:00:01/2,02..03"
Next: Sun 2026-12-27 00:00:01 UTC
line 162: "*:4,30:0..3" → "*-*-* *:04,30:00..03"
Next: Sat 2026-12-26 07:30:00 UTC
line 163: "*:4,30:0/1" → "*-*-* *:04,30:*"
Next: Sat 2026-12-26 07:30:00 UTC
line 164: "*:4,30:0/1,3,5" → "*-*-* *:04,30:*"
Next: Sat 2026-12-26 07:30:00 UTC
line 165: "*-*~1 Utc" → "*-*~01 00:00:00 UTC"
Next: Thu 2026-12-31 00:00:00 UTC
line 166: "*-*~05,3 " → "*-*~03,05 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 167: "*-*~* 00:00:00" → "*-*-* 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 168: "Monday" → "Mon *-*-* 00:00:00"
Next: Mon 2026-12-28 00:00:00 UTC
line 169: "Monday *-*-*" → "Mon *-*-* 00:00:00"
Next: Mon 2026-12-28 00:00:00 UTC
line 170: "*-*-*" → "*-*-* 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 171: "*:*:*" → "*-*-* *:*:*"
Next: Sat 2026-12-26 07:18:27 UTC
line 172: "*:*" → "*-*-* *:*:00"
Next: Sat 2026-12-26 07:19:00 UTC
line 173: "12:*" → "*-*-* 12:*:00"
Next: Sat 2026-12-26 12:00:00 UTC
line 174: "*:30" → "*-*-* *:30:00"
Next: Sat 2026-12-26 07:30:00 UTC
line 175: "93..00-*-*" → "1993..2000-*-* 00:00:00"
Next: No such file or directory
line 176: "00..07-*-*" → "2000..2007-*-* 00:00:00"
Next: No such file or directory
line 177: "*:20..39/5" → "*-*-* *:20..35/5:00"
Next: Sat 2026-12-26 07:20:00 UTC
line 178: "00:00:20..40/1" → "*-*-* 00:00:20..40"
Next: Sun 2026-12-27 00:00:20 UTC
line 179: "*~03/1,03..05" → "*-*~03/1,03..05 00:00:00"
Next: Sun 2026-12-27 00:00:00 UTC
line 181: "@1493187147" → "2017-04-26 06:12:27 UTC"
Next: No such file or directory
line 182: "@1493187147 UTC" → "2017-04-26 06:12:27 UTC"
Next: No such file or directory
line 183: "@0" → "1970-01-01 00:00:00 UTC"
Next: No such file or directory
line 184: "@0 UTC" → "1970-01-01 00:00:00 UTC"
Next: No such file or directory
line 185: "*:05..05" → "*-*-* *:05:00"
Next: Sat 2026-12-26 08:05:00 UTC
line 186: "*:05..10/6" → "*-*-* *:05:00"
Next: Sat 2026-12-26 08:05:00 UTC
/* test_hourly_bug_4031 */
Now: Sat 2026-12-26 07:18:26.015163 UTC (1798269506015163)
Next hourly: Sat 2026-12-26 08:00:00.000000 UTC (1798272000000000)
Next hourly: Sat 2026-12-26 09:00:00.000000 UTC (1798275600000000)
/* test_timestamp */
Sat 2026-12-26 07:18:26.015295 UTC
Sat 2026-12-26 07:18:26.015295 UTC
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

<a id="on-476"></a>

## 476. test-capability-list · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-capability-list
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-476.log.gz)

```text
/* test_capability_set_to_string_negative */
cap_setgid cap_linux_immutable cap_net_bind_service cap_net_admin cap_ipc_owner cap_sys_rawio cap_sys_pacct cap_mknod cap_lease cap_audit_control cap_wake_alarm cap_block_suspend cap_audit_read cap_perfmon cap_checkpoint_restore (228) → same
cap_dac_override cap_setgid cap_setuid cap_setpcap cap_net_bind_service cap_net_broadcast cap_net_admin cap_ipc_lock cap_sys_chroot cap_sys_pacct cap_sys_admin cap_sys_resource cap_sys_time cap_sys_tty_config cap_audit_control cap_setfcap cap_mac_admin cap_perfmon cap_checkpoint_restore (287) → same
cap_chown cap_dac_override cap_fowner cap_fsetid cap_setgid cap_setuid cap_setpcap cap_net_raw cap_sys_module cap_sys_rawio cap_sys_chroot cap_sys_ptrace cap_sys_boot cap_mac_override cap_mac_admin cap_syslog cap_wake_alarm cap_bpf cap_checkpoint_restore (254) → same
cap_chown cap_fowner cap_kill cap_net_admin cap_net_raw cap_ipc_owner cap_sys_module cap_sys_rawio cap_sys_chroot cap_sys_ptrace cap_sys_boot cap_sys_nice cap_sys_resource cap_lease cap_audit_write cap_audit_control cap_setfcap cap_mac_override cap_mac_admin cap_syslog cap_wake_alarm cap_audit_read cap_bpf cap_checkpoint_restore (330) → ~cap_dac_override cap_dac_read_search cap_fsetid cap_setgid cap_setuid cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_ipc_lock cap_sys_pacct cap_sys_admin cap_sys_time cap_sys_tty_config cap_mknod cap_block_suspend cap_perfmon (254)
cap_fowner cap_fsetid cap_kill cap_setpcap cap_linux_immutable cap_net_bind_service cap_net_broadcast cap_net_raw cap_ipc_lock cap_sys_module cap_sys_chroot cap_sys_ptrace cap_sys_pacct cap_sys_admin cap_sys_time cap_sys_tty_config cap_mknod cap_lease cap_audit_write cap_audit_control cap_mac_override cap_mac_admin cap_syslog cap_block_suspend cap_perfmon cap_bpf cap_checkpoint_restore (388) → ~cap_chown cap_dac_override cap_dac_read_search cap_setgid cap_setuid cap_net_admin cap_ipc_owner cap_sys_rawio cap_sys_boot cap_sys_nice cap_sys_resource cap_setfcap cap_wake_alarm cap_audit_read (196)
cap_dac_override cap_fowner cap_kill cap_setuid cap_setpcap cap_ipc_lock cap_sys_ptrace cap_sys_pacct cap_sys_admin cap_sys_boot cap_sys_resource cap_mknod cap_audit_read cap_checkpoint_restore (193) → same
cap_chown cap_dac_override cap_fowner cap_setpcap cap_net_bind_service cap_net_admin cap_sys_chroot cap_sys_ptrace cap_sys_pacct cap_sys_resource cap_mknod cap_lease cap_mac_override cap_block_suspend (200) → same
cap_chown cap_dac_override cap_dac_read_search cap_setgid cap_setuid cap_setpcap cap_linux_immutable cap_net_admin cap_net_raw cap_ipc_owner cap_sys_rawio cap_sys_chroot cap_sys_pacct cap_sys_nice cap_sys_resource cap_setfcap cap_syslog cap_block_suspend cap_audit_read cap_perfmon cap_checkpoint_restore (304) → ~cap_fowner cap_fsetid cap_kill cap_net_bind_service cap_net_broadcast cap_ipc_lock cap_sys_module cap_sys_ptrace cap_sys_admin cap_sys_boot cap_sys_time cap_sys_tty_config cap_mknod cap_lease cap_audit_write cap_audit_control cap_mac_override cap_mac_admin cap_wake_alarm cap_bpf (280)
cap_kill cap_setuid cap_net_bind_service cap_net_broadcast cap_net_raw cap_sys_module cap_sys_ptrace cap_sys_admin cap_sys_resource cap_mknod cap_lease cap_audit_write cap_setfcap cap_mac_override cap_wake_alarm cap_block_suspend cap_audit_read cap_perfmon cap_bpf (264) → same

[... output omitted ...]

cap_dac_read_search cap_fowner cap_fsetid cap_kill cap_net_bind_service cap_net_broadcast cap_ipc_lock cap_ipc_owner cap_sys_module cap_sys_rawio cap_sys_ptrace cap_sys_pacct cap_sy/* test_capability_set_to_string */
/* test_capability_set_to_strv */
/* test_capability_set_from_string */
/* test_cap_list */
s_admin cap_sys_boot cap_mknod cap_syslog cap_wake_alarm cap_block_suspend cap_bpf (263) → same
cap_chown cap_fowner cap_net_bind_service cap_net_admin cap_net_raw cap_ipc_lock cap_sys_chroot cap_sys_admin cap_sys_boot cap_sys_time cap_mknod cap_lease cap_audit_write cap_audit_control cap_mac_override cap_syslog cap_block_suspend cap_audit_read cap_perfmon (262) → same
cap_dac_override cap_fowner cap_setgid cap_linux_immutable cap_net_bind_service cap_net_admin cap_ipc_owner cap_sys_module cap_sys_chroot cap_sys_ptrace cap_sys_admin cap_sys_nice cap_sys_tty_config cap_audit_control cap_setfcap cap_syslog cap_audit_read cap_perfmon cap_bpf (274) → same
cap_dac_override cap_dac_read_search cap_kill cap_setgid cap_linux_immutable cap_net_bind_service cap_net_admin cap_net_raw cap_ipc_owner cap_sys_module cap_sys_chroot cap_sys_ptrace cap_sys_nice cap_sys_resource cap_sys_time cap_mknod cap_lease cap_audit_write cap_audit_control cap_setfcap cap_syslog cap_perfmon cap_bpf cap_checkpoint_restore (345) → ~cap_chown cap_fowner cap_fsetid cap_setuid cap_setpcap cap_net_broadcast cap_ipc_lock cap_sys_rawio cap_sys_pacct cap_sys_admin cap_sys_boot cap_sys_tty_config cap_mac_override cap_mac_admin cap_wake_alarm cap_block_suspend cap_audit_read (239)
cap_dac_override cap_dac_read_search cap_fowner cap_fsetid cap_setuid cap_linux_immutable cap_net_admin cap_net_raw cap_ipc_lock cap_ipc_owner cap_sys_rawio cap_sys_resource cap_mknod cap_lease cap_audit_write cap_mac_override cap_block_suspend cap_bpf cap_checkpoint_restore (275) → same
cap_fowner cap_fsetid cap_setpcap cap_net_bind_service cap_net_broadcast cap_net_admin cap_net_raw cap_ipc_lock cap_ipc_owner cap_sys_module cap_sys_rawio cap_sys_ptrace cap_sys_boot cap_sys_nice cap_sys_resource cap_sys_time cap_lease cap_audit_write cap_audit_control cap_setfcap cap_block_suspend cap_audit_read cap_perfmon cap_checkpoint_restore (349) → ~cap_chown cap_dac_override cap_dac_read_search cap_kill cap_setgid cap_setuid cap_linux_immutable cap_sys_chroot cap_sys_pacct cap_sys_admin cap_sys_tty_config cap_mknod cap_mac_override cap_mac_admin cap_syslog cap_wake_alarm cap_bpf (235)
cap_chown = 0
cap_dac_override = 1
cap_dac_read_search = 2
cap_fowner = 3
cap_fsetid = 4
cap_kill = 5
cap_setgid = 6
cap_setuid = 7
cap_setpcap = 8
cap_linux_immutable = 9
cap_net_bind_service = 10
cap_net_broadcast = 11
cap_net_admin = 12
cap_net_raw = 13
cap_ipc_lock = 14
cap_ipc_owner = 15
cap_sys_module = 16
cap_sys_rawio = 17
cap_sys_chroot = 18
cap_sys_ptrace = 19
cap_sys_pacct = 20
cap_sys_admin = 21
cap_sys_boot = 22
cap_sys_nice = 23
cap_sys_resource = 24
cap_sys_time = 25
cap_sys_tty_config = 26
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

<a id="on-477"></a>

## 477. test-capability-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-capability-util
```

<details>
<summary>Command output · exit 0</summary>

```text
Capabilities:e=cap_chown cap_dac_override cap_fowner cap_fsetid cap_kill cap_setgid cap_setuid cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap p=cap_chown cap_dac_override cap_fowner cap_fsetid cap_kill cap_setgid cap_setuid cap_setpcap cap_net_bind_service cap_sys_chroot cap_setfcap, i=
/* test_pidref_get_capability */
/* test_capability_get_ambient */
test-capability-util: Lacking CAP_MKNOD, skipping getambient test., skipping tests.
/* test_ensure_cap_64_bit */
/* test_apply_ambient_caps */
Successfully forked off 'test-cap' as PID 250.
Skipping PR_SET_MM, as we don't have privileges.
'test-cap' succeeded.
/* test_have_effective_cap */
Successfully forked off 'test-cap' as PID 251.
Skipping PR_SET_MM, as we don't have privileges.
'test-cap' succeeded.
/* test_drop_privileges */
Successfully forked off 'test-cap' as PID 252.
Skipping PR_SET_MM, as we don't have privileges.
Failed to drop auxiliary groups list: Operation not permitted
Failed to change group ID: Operation not permitted
'test-cap' succeeded.
/* test_last_cap_probe */
/* test_last_cap_file */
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

<a id="on-478"></a>

## 478. test-catalog · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-catalog
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-478.log.gz)

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
Using catalog directory '/usr/lib/systemd/catalog'
Skipping catalog item 42424242424242424242424242424242 with out-of-bounds string offset.
Skipping catalog item 42424242424242424242424242424242 with out-of-bounds string offset.
Skipping catalog item 42424242424242424242424242424242 with out-of-bounds string offset.
Skipping catalog item 42424242424242424242424242424242 with out-of-bounds string offset.
[/tmp/test-catalog.zqmXRa:1] Got payload before ID.
[/tmp/test-catalog.vbyLcz:1] language too long.
Reading file: '/usr/lib/systemd/catalog/dbus-broker-launch.catalog' -> '/usr/lib/systemd/catalog/dbus-broker-launch.catalog'
Reading file: '/usr/lib/systemd/catalog/dbus-broker.catalog' -> '/usr/lib/systemd/catalog/dbus-broker.catalog'
Reading file: '/usr/lib/systemd/catalog/systemd.be.catalog' -> '/usr/lib/systemd/catalog/systemd.be.catalog'
File /usr/lib/systemd/catalog/systemd.be.catalog has language be.
Reading file: '/usr/lib/systemd/catalog/systemd.be@latin.catalog' -> '/usr/lib/systemd/catalog/systemd.be@latin.catalog'
File /usr/lib/systemd/catalog/systemd.be@latin.catalog has language be@latin.
Reading file: '/usr/lib/systemd/catalog/systemd.bg.catalog' -> '/usr/lib/systemd/catalog/systemd.bg.catalog'
File /usr/lib/systemd/catalog/systemd.bg.catalog has language bg.
Reading file: '/usr/lib/systemd/catalog/systemd.catalog' -> '/usr/lib/systemd/catalog/systemd.catalog'
Reading file: '/usr/lib/systemd/catalog/systemd.da.catalog' -> '/usr/lib/systemd/catalog/systemd.da.catalog'
File /usr/lib/systemd/catalog/systemd.da.catalog has language da.
Reading file: '/usr/lib/systemd/catalog/systemd.de.catalog' -> '/usr/lib/systemd/catalog/systemd.de.catalog'
File /usr/lib/systemd/catalog/systemd.de.catalog has language de.
Reading file: '/usr/lib/systemd/catalog/systemd.fr.catalog' -> '/usr/lib/systemd/catalog/systemd.fr.catalog'
File /usr/lib/systemd/catalog/systemd.fr.catalog has language fr.
Reading file: '/usr/lib/systemd/catalog/systemd.hr.catalog' -> '/usr/lib/systemd/catalog/systemd.hr.catalog'
File /usr/lib/systemd/catalog/systemd.hr.catalog has language hr.
Reading file: '/usr/lib/systemd/catalog/systemd.hu.catalog' -> '/usr/lib/systemd/catalog/systemd.hu.catalog'
File /usr/lib/systemd/catalog/systemd.hu.catalog has language hu.
Reading file: '/usr/lib/systemd/catalog/systemd.it.catalog' -> '/usr/lib/systemd/catalog/systemd.it.catalog'
File /usr/lib/systemd/catalog/systemd.it.catalog has language it.
Reading file: '/usr/lib/systemd/catalog/systemd.ko.catalog' -> '/usr/lib/systemd/catalog/systemd.ko.catalog'
File /usr/lib/systemd/catalog/systemd.ko.catalog has language ko.
Reading file: '/usr/lib/systemd/catalog/systemd.pl.catalog' -> '/usr/lib/systemd/catalog/systemd.pl.catalog'
File /usr/lib/systemd/catalog/systemd.pl.catalog has language pl.
Reading file: '/usr/lib/systemd/catalog/systemd.pt_BR.catalog' -> '/usr/lib/systemd/catalog/systemd.pt_BR.catalog'
File /usr/lib/systemd/catalog/systemd.pt_BR.catalog has language pt_BR.
Reading file: '/usr/lib/systemd/catalog/systemd.ru.catalog' -> '/usr/lib/systemd/catalog/systemd.ru.catalog'
File /usr/lib/systemd/catalog/systemd.ru.catalog has language ru.
Reading file: '/usr/lib/systemd/catalog/systemd.sr.catalog' -> '/usr/lib/systemd/catalog/systemd.sr.catalog'

[... output omitted ...]

Wants= or Requires=) is ordered before some other unit (via After=/Before=),
but that latter unit is also ordered before the former by some dependency
(either directly or indirectly).

Ordering cycles consist of at least two units, but might involve many
more. They generally indicate a bug in the unit definitions, as a unit
conceptually cannot be run both before and after some other unit, it must be
strictly ordered either before or after.

The ordering cycle is shown in the log message. An attempt will be made to
remove unit jobs from the transaction in order to make the transaction succeed
at least partially. Note that such cycle breaking is not going to correct the
issue, it is just an attempt to make the outcome less problematic.

The correct fix is to analyze the cycle in question and then break the cycle at
the right place by removing the right After= or Before= lines from one or more
of the involved unit files.

-- f77379a8490b408bbe5f6940505a777b
Subject: The journal has been started
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel

The system journal process has started up, opened the journal
files for writing and is now ready to process requests.

-- f9b0be465ad540d0850ad32172d57c21
Subject: Memory Trimmed
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel

Memory of process @_PID@ (@_COMM@) has been trimmed.

Either on user request or as result of a memory pressure event, memory of the
process has been trimmed, returning unneeded allocation caches and other
resources back to the OS kernel, making them available for other components of
the OS.

@TRIMMED_BYTES@ of memory were returned to the OS, which took @TRIMMED_USEC@
micro-seconds (μs).

-- fc2e22bc6ee647b6b90729ab34a250b1
Subject: Process @COREDUMP_PID@ (@COREDUMP_COMM@) dumped core
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel
Documentation: man:core(5)

Process @COREDUMP_PID@ (@COREDUMP_COMM@) crashed and dumped core.

This usually indicates a programming error in the crashing program and
should be reported to its vendor as a bug.

-- fcbefc5da23d428093f97c82a9290f7b
Subject: A new seat @SEAT_ID@ is now available
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel
Documentation: sd-login(3)

A new seat @SEAT_ID@ has been configured and is now available.

-- fe6faa94e7774663a0da52717891d8ef
Subject: A process of @UNIT@ unit has been killed by the OOM killer.
Defined-By: systemd
Support: https://lists.freedesktop.org/mailman/listinfo/systemd-devel

A process of unit @UNIT has been killed by the Linux kernel out-of-memory (OOM)
killer logic. This usually indicates that the system is low on memory and that
memory needed to be freed. A process associated with @UNIT@ has been determined
as the best process to terminate and has been forcibly terminated by the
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

<a id="on-479"></a>

## 479. test-cgroup-cpu · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-cpu
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_group_cpu_adjust_period */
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

<a id="on-481"></a>

## 481. test-cgroup-setup · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-setup
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_cg_create */
Paths for test:
/test-a
/test-b
Failed to trim cgroup '/test-a': Read-only file system
Failed to trim cgroup '/test-b': Read-only file system
test-cgroup-setup: test_cg_create: Failed to create cgroup /test-a, skipping tests: Read-only file system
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

<a id="on-482"></a>

## 482. test-cgroup-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-cgroup-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_cgroupid */
Skipping open-by-cgroup-id test because lacking privs.
/* test_bfq_weight_conversion */
/* test_cg_get_keyed_attribute */
test-cgroup-util: /init.scope/cpu.stat not accessible, skipping tests: No such file or directory
/* systemd not booted, skipping test_mask_supported */
/* test_shift_path */
/* test_slice_to_path */
unit: foobar.slice
actual: foobar.slice / 0
expect: foobar.slice / 0
unit: foobar-waldo.slice
actual: foobar.slice/foobar-waldo.slice / 0
expect: foobar.slice/foobar-waldo.slice / 0
unit: foobar-waldo.service
actual: (null) / -22
expect: (null) / -22
unit: -.slice
actual:  / 0
expect:  / 0
unit: --.slice
actual: (null) / -22
expect: (null) / -22
unit: -
actual: (null) / -22
expect: (null) / -22
unit: -foo-.slice
actual: (null) / -22
expect: (null) / -22
unit: -foo.slice
actual: (null) / -22
expect: (null) / -22
unit: foo-.slice
actual: (null) / -22
expect: (null) / -22
unit: foo--bar.slice
actual: (null) / -22
expect: (null) / -22
unit: foo.slice/foo--bar.slice
actual: (null) / -22
expect: (null) / -22
unit: a-b.slice
actual: a.slice/a-b.slice / 0
expect: a.slice/a-b.slice / 0
unit: a-b-c-d-e.slice
actual: a.slice/a-b.slice/a-b-c.slice/a-b-c-d.slice/a-b-c-d-e.slice / 0
expect: a.slice/a-b.slice/a-b-c.slice/a-b-c-d.slice/a-b-c-d-e.slice / 0
unit: foobar@.slice
actual: (null) / -22
expect: (null) / -22
unit: foobar@waldo.slice
actual: (null) / -22
expect: (null) / -22
unit: foobar@waldo.service
actual: (null) / -22
expect: (null) / -22
unit: -foo@-.slice
actual: (null) / -22
expect: (null) / -22
unit: -foo@.slice
actual: (null) / -22
expect: (null) / -22
unit: foo@-.slice
actual: (null) / -22
expect: (null) / -22
unit: foo@@bar.slice
actual: (null) / -22
expect: (null) / -22
unit: foo.slice/foo@@bar.slice
actual: (null) / -22
expect: (null) / -22
/* test_cg_split_spec */
/* systemd not booted, skipping test_escape */
/* systemd not booted, skipping test_proc */
/* systemd not booted, skipping test_get_paths */
/* test_path_get_user_slice */
/* test_path_get_slice */
/* test_path_get_owner_uid */
/* test_path_get_session */
/* test_path_get_user_unit */
/* test_path_get_unit_path */
/* test_path_get_unit_full */
check_p_g_u_u: /user.slice/user-1000.slice/session-2.scope/foobar.service → foobar.service 0 expected foobar.service 0
check_p_g_u_u: /user.slice/user-1000.slice/session-2.scope/waldo.slice/foobar.service → foobar.service 0 expected foobar.service 0
check_p_g_u_u: /user.slice/user-1002.slice/session-2.scope/foobar.service/waldo → foobar.service 0 expected foobar.service 0
check_p_g_u_u: /user.slice/user-1000.slice/session-2.scope/foobar.service/waldo/uuuux → foobar.service 0 expected foobar.service 0
check_p_g_u_u: /user.slice/user-1000.slice/session-2.scope/waldo/waldo/uuuux → (null) -6 expected (null) -6
check_p_g_u_u: /user.slice/user-1000.slice/session-2.scope/foobar@pie.service/pa/po → foobar@pie.service 0 expected foobar@pie.service 0
check_p_g_u_u: /session-2.scope/foobar@pie.service/pa/po → foobar@pie.service 0 expected foobar@pie.service 0
check_p_g_u_u: /xyz.slice/xyz-waldo.slice/session-77.scope/foobar@pie.service/pa/po → foobar@pie.service 0 expected foobar@pie.service 0
check_p_g_u_u: /meh.service → (null) -6 expected (null) -6
check_p_g_u_u: /session-3.scope/_cpu.service → cpu.service 0 expected cpu.service 0
check_p_g_u_u: /user.slice/user-1000.slice/user@1000.service/server.service → server.service 0 expected server.service 0
check_p_g_u_u: /user.slice/user-1000.slice/user@1000.service/foobar.slice/foobar@pie.service → foobar@pie.service 0 expected foobar@pie.service 0
check_p_g_u_u: /user.slice/user-1000.slice/user@.service/server.service → (null) -6 expected (null) -6
check_p_g_u_u: /capsule.slice/capsule@test.service/app.slice/run-p9-i1.service → run-p9-i1.service 0 expected run-p9-i1.service 0
check_p_g_u_u: /capsule.slice/capsule@usr-joe.service/foo.slice/foo-bar.slice/run-p9-i1.service → run-p9-i1.service 0 expected run-p9-i1.service 0
check_p_g_u_u: /capsule.slice/capsule@#.service/foo.slice/foo-bar.slice/run-p9-i1.service → (null) -6 expected (null) -6
check_p_g_u_p: /system.slice/foobar.service/sdfdsaf → /system.slice/foobar.service 0 expected /system.slice/foobar.service 0
check_p_g_u_p: /system.slice/getty@tty5.service → /system.slice/getty@tty5.service 0 expected /system.slice/getty@tty5.service 0
check_p_g_u_p: /system.slice/getty@tty5.service/aaa/bbb → /system.slice/getty@tty5.service 0 expected /system.slice/getty@tty5.service 0
check_p_g_u_p: /system.slice/getty@tty5.service/ → /system.slice/getty@tty5.service 0 expected /system.slice/getty@tty5.service 0
check_p_g_u_p: /system.slice/getty@tty6.service/tty5 → /system.slice/getty@tty6.service 0 expected /system.slice/getty@tty6.service 0
check_p_g_u_p: sadfdsafsda → (null) -6 expected (null) -6
check_p_g_u_p: /system.slice/getty####@tty6.service/xxx → (null) -6 expected (null) -6
check_p_g_u_p: /system.slice/system-waldo.slice/foobar.service/sdfdsaf → /system.slice/system-waldo.slice/foobar.service 0 expected /system.slice/system-waldo.slice/foobar.service 0
check_p_g_u_p: /system.slice/system-waldo.slice/_cpu.service/sdfdsaf → /system.slice/system-waldo.slice/_cpu.service 0 expected /system.slice/system-waldo.slice/_cpu.service 0
check_p_g_u_p: /system.slice/system-waldo.slice/_cpu.service → /system.slice/system-waldo.slice/_cpu.service 0 expected /system.slice/system-waldo.slice/_cpu.service 0
check_p_g_u_p: /user.slice/user-1000.slice/user@1000.service/server.service → /user.slice/user-1000.slice/user@1000.service 0 expected /user.slice/user-1000.slice/user@1000.service 0
check_p_g_u_p: /user.slice/user-1000.slice/user@.service/server.service → (null) -6 expected (null) -6
check_p_g_u_p: /user.slice/_user-1000.slice/user@1000.service/foobar.slice/foobar@pie.service → /user.slice/_user-1000.slice/user@1000.service 0 expected /user.slice/_user-1000.slice/user@1000.service 0
check_p_g_u_p: /_session-2.scope/_foobar@pie.service/pa/po → /_session-2.scope 0 expected /_session-2.scope 0
check_p_g_u_f: /system.slice/foobar.service/sdfdsaf → foobar.service sdfdsaf 0 expected foobar.service sdfdsaf 0
check_p_g_u_f: /system.slice/foobar.service//sdfdsaf → foobar.service sdfdsaf 0 expec/* test_path_get_unit */
/* test_path_decode_unit */
ted foobar.service sdfdsaf 0
check_p_g_u_f: /system.slice/foobar.service/sdfdsaf/ → foobar.service sdfdsaf 0 expected foobar.service sdfdsaf 0
check_p_g_u_f: /system.slice/foobar.service//sdfdsaf/ → foobar.service sdfdsaf 0 expected foobar.service sdfdsaf 0
check_p_g_u_f: /system.slice/foobar.service//sdfdsaf// → foobar.service sdfdsaf 0 expected foobar.service sdfdsaf 0
check_p_g_u_f: /system.slice/foobar.service/sdfdsaf/urks → foobar.service sdfdsaf/urks 0 expected foobar.service sdfdsaf/urks 0
check_p_g_u_f: /system.slice/foobar.service//sdfdsaf//urks → foobar.service sdfdsaf/urks 0 expected foobar.service sdfdsaf/urks 0
check_p_g_u_f: /system.slice/foobar.service/sdfdsaf/urks/ → foobar.service sdfdsaf/urks 0 expected foobar.service sdfdsaf/urks 0
check_p_g_u_f: /system.slice/foobar.service//sdfdsaf//urks// → foobar.service sdfdsaf/urks 0 expected foobar.service sdfdsaf/urks 0
check_p_g_u_f: /system.slice/foobar.service → foobar.service (null) 0 expected foobar.service (null) 0
check_p_g_u_f: /system.slice/foobar.service/ → foobar.service (null) 0 expected foobar.service (null) 0
check_p_g_u_f: /system.slice/foobar.service// → foobar.service (null) 0 expected foobar.service (null) 0
check_p_g_u_f: /system.slice/ → (null) (null) -6 expected (null) (null) -6
check_p_g_u_f: /system.slice/piff → (null) (null) -6 expected (null) (null) -6
check_p_g_u_f: /system.service/piff → system.service piff 0 expected system.service piff 0
check_p_g_u_f: //system.service//piff → system.service piff 0 expected system.service piff 0
check_p_g_u: /system.slice/foobar.service/sdfdsaf → foobar.service 0 expected foobar.service 0
check_p_g_u: /system.slice/getty@tty5.service → getty@tty5.service 0 expected getty@tty5.service 0
check_p_g_u: /system.slice/getty@tty5.service/aaa/bbb → getty@tty5.service 0 expected getty@tty5.service 0
check_p_g_u: /system.slice/getty@tty5.service/ → getty@tty5.service 0 expected getty@tty5.service 0
check_p_g_u: /system.slice/getty@tty6.service/tty5 → getty@tty6.service 0 expected getty@tty6.service 0
check_p_g_u: sadfdsafsda → (null) -6 expected (null) -6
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

<a id="on-483"></a>

## 483. test-chase · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-chase
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-484"></a>

## 484. test-chid · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-chid
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_chid */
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

<a id="on-485"></a>

## 485. test-chid-match · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-chid-match
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_chid_match */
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

<a id="on-486"></a>

## 486. test-chown-rec · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-chown-rec
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_chown_recursive */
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

<a id="on-487"></a>

## 487. test-clock · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-clock
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_clock_is_localtime_system */
/* test_clock_is_localtime */
adjtime test file: /tmp/test-adjtime.WrUJBj
scenario #0:, expected result 0
0.0 0 0
0
UTC
scenario #1:, expected result 1
0.0 0 0
0
LOCAL
scenario #2:, expected result 0
0.0 0 0
0
UTC
scenario #3:, expected result 1
0.0 0 0
0
LOCAL
scenario #4:, expected result 0
0.0 0 0
0
scenario #5:, expected result 0
0.0 0 0
0
FOO
scenario #6:, expected result 0
0.0 0 0
scenario #7:, expected result 0
0.0 0 0
scenario #8:, expected result 0
0.0 0 0
0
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

<a id="on-488"></a>

## 488. test-color-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-color-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_rgb_to_hsv */
/* test_hsv_to_rgb */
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

<a id="on-489"></a>

## 489. test-compare-operator · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-compare-operator
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_version_or_fnmatch_compare */
/* test_test_order */
/* test_parse_compare_operator */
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

<a id="on-490"></a>

## 490. test-compare-versions.sh · PASS

```sh
sh /usr/lib/systemd/tests/unit-tests/test-compare-versions.sh
```

<details>
<summary>Command output · exit 0</summary>

```text
1 < 2
2 == 2
2 > 1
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

<a id="on-491"></a>

## 491. test-compress · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-compress
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-491.log.gz)

```text
/* test_decompressor_push_output_buffer_boundary */
/* testing xz decompressor push at output buffer boundary */
Loaded shared library 'liblzma.so.5' via dlopen().
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz
Detected compression type: xz

[... output omitted ...]

/* decompress_startswith_short with zstd */
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
ZSTD stream ended unexpectedly, probably corrupted.
/* decompress_startswith_short with gzip */
/* decompress_startswith_short with bzip2 */
/* test_decompress_startswith_large */
/* decompress_startswith_large with xz */
/* decompress_startswith_large with lz4 */
/* decompress_startswith_large with zstd */
/* decompress_startswith_large with gzip */
/* decompress_startswith_large with bzip2 */
/* test_decompress_startswith */
/* testing decompress_startswith with xz on text */
/* testing decompress_startswith with xz on random */
compression failed: No buffer space available
/* testing decompress_startswith with xz on HUGE=xxxxxxxxxxxxxxx */
compression failed: No buffer space available
/* testing decompress_startswith with lz4 on text */
/* testing decompress_startswith with lz4 on random */
compression failed: No buffer space available
/* testing decompress_startswith with lz4 on HUGE=xxxxxxxxxxxxxxx */
compression failed: No buffer space available
/* testing decompress_startswith with zstd on text */
/* testing decompress_startswith with zstd on random */
compression failed: No buffer space available
/* testing decompress_startswith with zstd on HUGE=xxxxxxxxxxxxxxx */
/* testing decompress_startswith with gzip on text */
/* testing decompress_startswith with gzip on random */
compression failed: No buffer space available
/* testing decompress_startswith with gzip on HUGE=xxxxxxxxxxxxxxx */
compression failed: No buffer space available
/* testing decompress_startswith with bzip2 on text */
/* testing decompress_startswith with bzip2 on random */
compression failed: No buffer space available
/* testing decompress_startswith with bzip2 on HUGE=xxxxxxxxxxxxxxx */
/* test_decompress_blob_zstd_unknown_size */
zstd compression finished (1048576 -> 134 bytes, 0.0%)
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

<a id="on-492"></a>

## 492. test-compress-benchmark · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-compress-benchmark
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_benchmark */
xz/zeros: compressed & decompressed 2101206 bytes in 0.02s (81.57MiB/s), mean compression 99.97%, skipped 0 bytes
lz4/zeros: compressed & decompressed 42603995 bytes in 0.02s (2023.73MiB/s), mean compression 99.60%, skipped 0 bytes
zstd/zeros: compressed & decompressed 32428459 bytes in 0.02s (1545.38MiB/s), mean compression 99.99%, skipped 0 bytes
gzip/zeros: compressed & decompressed 6569421 bytes in 0.02s (312.05MiB/s), mean compression 99.90%, skipped 0 bytes
bzip2/zeros: compressed & decompressed 2101206 bytes in 0.03s (67.20MiB/s), mean compression 99.99%, skipped 0 bytes
xz/simple: compressed & decompressed 2101206 bytes in 0.03s (71.38MiB/s), mean compression 99.96%, skipped 0 bytes
lz4/simple: compressed & decompressed 23710292 bytes in 0.02s (1101.78MiB/s), mean compression 99.60%, skipped 0 bytes
zstd/simple: compressed & decompressed 15864075 bytes in 0.02s (688.50MiB/s), mean compression 99.98%, skipped 0 bytes
gzip/simple: compressed & decompressed 8599935 bytes in 0.02s (400.21MiB/s), mean compression 99.75%, skipped 0 bytes
bzip2/simple: compressed & decompressed 625088 bytes in 0.24s (2.50MiB/s), mean compression 99.98%, skipped 0 bytes
xz/random: compressed & decompressed 625088 bytes in 0.11s (5.43MiB/s), mean compression 49.27%, skipped 0 bytes
lz4/random: compressed & decompressed 43200775 bytes in 0.02s (2047.48MiB/s), mean compression 45.41%, skipped 403681 bytes
zstd/random: compressed & decompressed 13981100 bytes in 0.02s (643.63MiB/s), mean compression 46.19%, skipped 201666 bytes
gzip/random: compressed & decompressed 2101206 bytes in 0.03s (65.17MiB/s), mean compression 48.97%, skipped 0 bytes
bzip2/random: compressed & decompressed 625088 bytes in 0.10s (6.06MiB/s), mean compression 49.36%, skipped 0 bytes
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

<a id="on-493"></a>

## 493. test-condition · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-condition
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_condition_test_virtualization */
Found container virtualization podman.
ConditionVirtualization=garbage → 0
ConditionVirtualization=container → 1
ConditionVirtualization=vm → 0
Virtualization VMware20,1 found in DMI (/sys/class/dmi/id/product_name)
UML virtualization not found in /proc/cpuinfo.
Virtualization XEN not found, /proc/xen does not exist
Virtualization found, CPUID=VMwareVMware
Found VM virtualization vmware
ConditionVirtualization=private-users → 1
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
/* test_print_securities */
------ enabled security technologies ------
SELinux: no
AppArmor: no
Tomoyo: no
IMA: no
SMACK: no
Loaded shared library 'libaudit.so.1' via dlopen().
Unexpected error while creating audit socket, proceeding with its use: Invalid argument
Audit: yes
UEFI secure boot: no
CPUID func 1 0
CPUID result 706e5 4010800 fffa3203 f8bfbff
CPUID is hypervisor: yes
CPUID func 0 0
CPUID result 1b 756e6547 6c65746e 49656e69
CPUID sig 'GenuineIntel'
CPUID func 21 0
CPUID result 0 0 0 0
CPUID sig ''
No tdx in CPUID, trying hyperv CPUID
CPUID func 40000000 0
CPUID result 40000010 61774d56 4d566572 65726177
CPUID sig 'VMwareVMware'
Confidential VM: no
-------------------------------------------
/* test_condition_test_security */
/* test_condition_test_cpufeature */
/* test_condition_test_credential */
/* test_condition_test_version */
Unexpected end of expression: 9000
Unexpected end of expression: (null)
/* test_condition_test_kernel_version */
Unexpected end of expression: 9.0.0
Unexpected end of expression: (null)
/* test_condition_test_kernel_command_line */
/* test_condition_test_firmware_smbios */
Malformed ConditionFirmware=smbios-field(): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed.
Malformed ConditionFirmware=smbios-field(malformed=): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed=): Invalid argument
Malformed ConditionFirmware=smbios-field(not_existing=nothing garbage): Invalid argument
Failed to read /sys/class/dmi/id/not_existing: No such file or directory
/* test_condition_test_firmware_device_tree */
/* test_condition_test_firmware */
Unsupported Firmware condition ""
/* test_condition_test_architecture */
/* test_condition_test_fraction */
ConditionFraction= value is empty.
Failed to parse percentage in ConditionFraction=abc: Invalid argument
Failed to parse percentage in ConditionFraction=30: Invalid argument
Failed to parse percentage in ConditionFraction=30 %: Invalid argument
Failed to parse percentage in ConditionFraction=150%: Numerical result out of range
ConditionFraction=tag 30% extra has trailing garbage.
ConditionFraction=a b 30% has trailing garbage.
/* test_condition_test_host */
/* test_condition_test_ac_power */
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
ACAD: The power supply is currently online.
Found at least one online non-battery power supply, system is running on AC.
/* test_condition_test_control_group_controller */
Failed to parse cgroup string: thisisnotarealcontroller
Failed to parse cgroup string: thisisnotarealcontroller
chosen controller is 'cpu'
this controller is available
chosen controller is 'cpuacct'
this controller is unavailable
chosen controller is 'cpuset'
this controller is unavailable
chosen controller is 'io'
this controller is available
chosen controller is 'blkio'
this controller is unavailable
chosen controller is 'memory'
this controller is available
chosen controller is 'devices'
this controller is unavailable
chosen controller is 'pids'
this controller is available
chosen controller is 'bpf-firewall'
this controller is unavailable
chosen controller is 'bpf-devices'
this controller is unavailable
chosen controller is 'bpf-foreign'
this controller is unavailable
chosen controller is 'bpf-socket-bind'
this controller is unavailable
chosen controller is 'bpf-restrict-network-interfaces'
this controller is unavailable
chosen controller is 'bpf-bind-network-interface'
this controller is unavailable
/* test_condition_test_control_group_hierarchy */
/* test_condition_test_path */
/* test_condition_test_list */
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
Malformed ConditionFirmware=smbios-field(malformed): Invalid argument
/* test_condition_test_kernel_module_loaded */
Kernel module name '' is not valid, hence reporting it to not be loaded.
Kernel module name '..' is not valid, hence reporting it to not be loaded.
'/sys/module/random/' exists but '/sys/module/random/initstate' does not, kernel module 'random' is built-in, hence loaded.
kmod random is loaded: yes
Kernel module 'vfat' detected as loaded.
kmod vfat is loaded: yes
Kernel module 'fat' detected as loaded.
kmod fat is loaded: yes
'/sys/module/cec/' does not exist, kernel module 'cec' not loaded.
kmod cec is loaded: no
Kernel module 'binfmt_misc' detected as loaded.
kmod binfmt_misc is loaded: yes
Kernel module 'binfmt_misc' detected as loaded.
kmod binfmt-misc is loaded: yes
'/sys/module/idefinitelydontexist/' does not exist, kernel module 'idefinitelydontexist' not loaded.
/* test_condition_test_psi */
Failed to parse condition parameter : Invalid argument
Failed to parse permyriad: sbarabau
Failed to parse permyriad: 10%sbarabau
Failed to parse permyriad: 10% sbarabau
Failed to parse permyriad: -10
Failed to parse condition parameter 10%/10min.
Failed to parse condition parameter 10min/10%.
Failed to parse permyriad: 10% 5min
Failed to parse permyriad: /5min
Failed to parse condition parameter 10s /   .
Cannot determine slice "" cgroup path: Invalid argument
"/sys/fs/cgroup/hopefullythisisnotarealone.slice/cpu.pressure" not found, skipping PSI check.
/* test_condition_test_machine_tag */
/* test_condition_test_os_release */
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
Failed to parse parameter, key/value format expected.
/* test_condition_test_environment */
ConditionEnvironment=MISSINGENVVAR
ConditionEnvironment=MISSINGENVVAR=foo
ConditionEnvironment=MISSINGENVVAR=
ConditionEnvironment=EXISTINGENVVAR
ConditionEnvironment=EXISTINGENVVAR=foo
ConditionEnvironment=EXISTINGENVVAR=bar
ConditionEnvironment=EXISTINGENVVAR=
/* test_condition_test_memory */
ConditionMemory=> 0
ConditionMemory=>= 0
ConditionMemory=!= 0
ConditionMemory=<= 0
ConditionMemory=< 0
ConditionMemory== 0
ConditionMemory=> 18446744073709547520
ConditionMemory== 18446744073709547520
ConditionMemory=>= 18446744073709547520
ConditionMemory=< 18446744073709547520
ConditionMemory=!= 18446744073709547520
ConditionMemory=<= 18446744073709547520
ConditionMemory=> 100T
ConditionMemory== 100T
ConditionMemory=>= 100T
ConditionMemory=< 100T
ConditionMemory=!= 100T
ConditionMemory=<= 100T
ConditionMemory=> 100 T
ConditionMemory== 100 T
ConditionMemory=>= 100 T
ConditionMemory=< 100 T
ConditionMemory=!= 100 T
ConditionMemory=<= 100 T
ConditionMemory=> 100 T 1 G
ConditionMemory== 100 T 1 G
ConditionMemory=>= 100 T 1 G
ConditionMemory=< 100 T 1 G
ConditionMemory=!= 100 T 1 G
ConditionMemory=<= 100 T 1 G
ConditionMemory== 4294967296
ConditionMemory=<= 4294967296
ConditionMemory=>= 4294967296
ConditionMemory=!= 4294967296
ConditionMemory=< 4294967296
ConditionMemory=> 4294967296
/* test_condition_test_cpus */
ConditionCPUs=> 0
ConditionCPUs=>= 0
ConditionCPUs=!= 0
ConditionCPUs=<= 0
ConditionCPUs=< 0
ConditionCPUs== 0
ConditionCPUs=> 100000
ConditionCPUs== 100000
ConditionCPUs=>= 100000
ConditionCPUs=< 100000
ConditionCPUs=!= 100000
ConditionCPUs=<= 100000
ConditionCPUs== 4
ConditionCPUs=<= 4
ConditionCPUs=>= 4
ConditionCPUs=!= 4
ConditionCPUs=< 4
ConditionCPUs=> 4
/* test_condition_test_group */
ConditionGroup=65535 → 0
ConditionGroup=0 → 1
ConditionGroup=1 → 0
ConditionGroup=nobody → 0
/* test_condition_test_user */
ConditionUser=garbage → 0
ConditionUser=65535 → 0
ConditionUser=0 → 1
ConditionUser=1 → 0
ConditionUser=tester → 1
ConditionUser=nobody → 0
ConditionUser=@system → 1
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

<a id="on-494"></a>

## 494. test-conf-files · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-conf-files
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_conf_files_list */
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
File '/tmp/testertmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/testertmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
File '/tmptest-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmptest-conf-files-54k5jo/dir1/mm.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping file '/tmptmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmptmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Skipping file '/tmptmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmptmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmptmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmptmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
File '/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir3/absolute-empty-for-root.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jodir3/relative-empty-for-root.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir3/absolute-empty-for-root.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jodir3/relative-empty-for-root.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
File '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty.conf' is a mask (an empty file).
File '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty.conf' is a mask (an empty file).
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
File '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty.conf' is a mask (an empty file).
File '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty.conf' is a mask (an empty file).
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
dir1/a.conf
dir1/b.conf
dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/c.foo
test-conf-files-54k5jo/dir1/a.conf
test-conf-files-54k5jo/dir1/b.conf
test-conf-files-54k5jo/dir1/c.foo
dir1/a.conf
dir1/b.conf
dir1/c.foo
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
dir1/a.conf
dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
dir1/a.conf
dir2/aa.conf
dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-emptFailed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir3/absolute-empty-for-root.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jodir3/relative-empty-for-root.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
File '/tmp/test-conf-files-54k5jodir3/absolute-empty-for-root.conf' is a mask (an empty file).
File '/tmp/test-conf-files-54k5jodir3/relative-empty-for-root.conf' is a mask (an empty file).
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Skipping file '/tmptmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmptmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmptmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmptmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmptmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Inserted replacement: 'a.conf' -> '/tmp/test-conf-files-54k5jo/dir1/a.conf'
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir1/a.conf'.
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Inserted replacement: 'aa.conf' -> '/tmp/test-conf-files-54k5jo/dir1/aa.conf'
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/aa.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
An entry with higher priority 'a.conf' -> '/tmp/test-conf-files-54k5jo/dir1/a.conf' already exists, ignoring the replacement: /tmp/test-conf-files-54k5jo/dir2/a.conf
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
An entry with higher priority 'a.conf' -> '/tmp/test-conf-files-54k5jo/dir1/a.conf' already exists, ignoring the replacement: /tmp/test-conf-files-54k5jo/dir4/a.conf
Skipping file '/tmp/test-conf-files-54k5jo/dir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jo/dir1/m.conf' is a mask (symlink to /dev/null).
Failed to chase '/tmp/test-conf-files-54k5jo/dir1/mm.conf': No such file or directory
Skipping overridden file '/tmp/test-conf-files-54k5jo/dir2/a.conf'.
File '/tmp/test-conf-files-54k5jo/dir2/m.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf': No such file or directory
Inserted replacement: 'x.conf' -> '/tmp/test-conf-files-54k5jo/dir4/x.conf'
Inserted replacement: 'a.conf' -> 'dir1/a.conf'
Skipping overridden file '/tmp/test-conf-files-54k5jodir1/a.conf'.
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Inserted replacement: 'aa.conf' -> 'dir1/aa.conf'
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/aa.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
An entry with higher priority 'a.conf' -> 'dir1/a.conf' already exists, ignoring the replacement: /dir2/a.conf
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
An entry with higher priority 'a.conf' -> 'dir1/a.conf' already exists, ignoring the replacement: /dir4/a.conf
Skipping file '/tmp/test-conf-files-54k5jodir1/c.foo', suffix is not '.conf'.
File '/tmp/test-conf-files-54k5jodir1/m.conf' is a mask (symlink to /dev/null).
File '/tmp/test-conf-files-54k5jodir1/mm.conf' is a mask (symlink to /dev/null).
Skipping overridden file '/tmp/test-conf-files-54k5jodir2/a.conf'.
File '/tmp/test-conf-files-54k5jodir2/m.conf' is masked by previous entry.
File '/tmp/test-conf-files-54k5jodir2/mm.conf' is masked by previous entry.
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/absolute-non-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-empty.conf': No such file or directory
Failed to chase '/tmp/test-conf-files-54k5jodir3/relative-non-empty.conf': No such file or directory
Inserted replacement: 'x.conf' -> 'dir4/x.conf'
y.conf
dir3/absolute-non-empty-for-root.conf
dir3/relative-non-empty-for-root.conf
dir3/absolute-non-empty-for-root.conf
dir3/relative-non-empty-for-root.conf
dir3/absolute-empty-for-root.conf
dir3/absolute-non-empty-for-root.conf
dir3/relative-empty-for-root.conf
dir3/relative-non-empty-for-root.conf
dir3/absolute-empty-for-root.conf
dir3/absolute-non-empty-for-root.conf
dir3/relative-empty-for-root.conf
dir3/relative-non-empty-for-root.conf
a.conf
aa.conf
b.conf
mm.conf
a.conf
aa.conf
b.conf
a.conf
aa.conf
b.conf
mm.conf
a.conf
aa.conf
b.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir2/mm.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty.conf
/tmp/test-conf-files-54k5jo/dir4/x.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir1/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/a.conf
/tmp/test-conf-files-54k5jo/dir2/aa.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/absolute-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir1/b.conf
/tmp/test-conf-files-54k5jo/dir3/relative-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir3/relative-non-empty-for-root.conf
/tmp/test-conf-files-54k5jo/dir4/x.conf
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

<a id="on-495"></a>

## 495. test-conf-parser · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-conf-parser
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-495.log.gz)

```text
/* test_config_parse_standard_file_with_dropins_full */
/* test_config_parse */
== test_config_parse_one[0] ==
== test_config_parse_one[1] ==
== test_config_parse_one[2] ==
== test_config_parse_one[3] ==
== test_config_parse_one[4] ==
== test_config_parse_one[5] ==
== test_config_parse_one[6] ==
== test_config_parse_one[7] ==
== test_config_parse_one[8] ==
== test_config_parse_one[9] ==
== test_config_parse_one[10] ==
== test_config_parse_one[11] ==
== test_config_parse_one[12] ==
== test_config_parse_one[13] ==
== test_config_parse_one[14] ==
== test_config_parse_one[15] ==
/tmp/test-conf-parser.HTByCl:1: Line too long
== test_config_parse_one[16] ==
/tmp/test-conf-parser.8zLQly:999: Continuation line too long
== test_config_parse_one[17] ==
/tmp/test-conf-parser.jy8xKL:5: Unknown section 'WarnSection'. Ignoring.
/* test_config_parse_iec_uint64 */
/* test_config_parse_nsec */
filename:1: Failed to parse lvalue=-1, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=10foo, ignoring: Invalid argument
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_sec */
filename:1: Failed to parse lvalue=-1, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=10foo, ignoring: Invalid argument
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_mode */
filename:1: Failed to parse lvalue=-777, ignoring: Invalid argument
filename:1: Failed to parse lvalue=999, ignoring: Invalid argument
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
filename:1: Failed to parse lvalue=777garbage, ignoring: Invalid argument
filename:1: Failed to parse lvalue=777 garbage, ignoring: Invalid argument
/* test_config_parse_strv */
/* test_config_parse_unsigned */
filename:1: Failed to parse lvalue=99999999999999999999999999999999999999999999999999999999, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=1G, ignoring: Invalid argument
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
filename:1: Failed to parse lvalue=1000garbage, ignoring: Invalid argument
/* test_config_parse_int */
filename:1: Failed to parse lvalue=99999999999999999999999999999999999999999999999999999999, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=-99999999999999999999999999999999999999999999999999999999, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=1G, ignoring: Invalid argument
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_si_uint64 */
filename:1: Failed to parse lvalue=-982, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=49874444198739873000000G, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_iec_size_long */
filename:1: Failed to parse lvalue=-982, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=49874444198739873000000G, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_iec_size */
filename:1: Failed to parse lvalue=-982, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=49874444198739873000000G, ignoring: Numerical result out of range
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_log_facility */
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_log_level */
filename:1: Failed to parse lvalue=garbage, ignoring: Invalid argument
/* test_config_parse_path */
filename:1: lvalue= path is not absolute, ignoring: not_absolute/path
filename:1: String is not UTF-8 clean, ignoring assignment: /path/�\x7f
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

<a id="on-497"></a>

## 497. test-core-unit · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-core-unit
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_unit_concat_strv */
test_unit_concat_strv_one: [a_b_c] → [\"a\" \"b\" \"c\"]
test_unit_concat_strv_one: [a_b_c] → [\"a\" \"b\" \"c\"]
test_unit_concat_strv_one: [a_b_c] → [\"a\" \"b\" \"c\"]
test_unit_concat_strv_one: [a_b_c] → [\"a\" \"b\" \"c\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$\" \"$$\" \"\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$$\" \"$$$$\" \"\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$\" \"$$\" \"\"]
test_unit_concat_strv_one: [a_ _$_$$_] → [\"a\" \" \" \"$\" \"$$\" \"\"]
test_unit_concat_strv_one: [\n_ _\t] → [\"\n\" \" \" \"\t\"]
test_unit_concat_strv_one: [\n_ _\t] → [\"\\n\" \" \" \"\\t\"]
test_unit_concat_strv_one: [\n_ _\t] → [\"\\n\" \" \" \"\\t\"]
test_unit_concat_strv_one: [\n_ _\t] → [\"\\n\" \" \" \"\\t\"]
/* test_unit_escape_setting */
test_unit_escape_setting_one: [/sbin/sbash] → [/sbin/sbash]
test_unit_escape_setting_one: [/sbin/sbash] → [/sbin/sbash]
test_unit_escape_setting_one: [/sbin/sbash] → [/sbin/sbash]
test_unit_escape_setting_one: [/sbin/sbash] → [/sbin/sbash]
test_unit_escape_setting_one: [$] → [$]
test_unit_escape_setting_one: [$] → [$$]
test_unit_escape_setting_one: [$] → [$]
test_unit_escape_setting_one: [$] → [$]
test_unit_escape_setting_one: [$$] → [$$]
test_unit_escape_setting_one: [$$] → [$$$$]
test_unit_escape_setting_one: [$$] → [$$]
test_unit_escape_setting_one: [$$] → [$$]
test_unit_escape_setting_one: [\'] → [\']
test_unit_escape_setting_one: [\'] → [\']
test_unit_escape_setting_one: [\'] → [\']
test_unit_escape_setting_one: [\'] → [\\\']
test_unit_escape_setting_one: [\"] → [\"]
test_unit_escape_setting_one: [\"] → [\\\"]
test_unit_escape_setting_one: [\"] → [\\\"]
test_unit_escape_setting_one: [\"] → [\\\"]
test_unit_escape_setting_one: [\t] → [\t]
test_unit_escape_setting_one: [\t] → [\\t]
test_unit_escape_setting_one: [\t] → [\\t]
test_unit_escape_setting_one: [\t] → [\\t]
test_unit_escape_setting_one: [ ] → [ ]
test_unit_escape_setting_one: [ ] → [ ]
test_unit_escape_setting_one: [ ] → [ ]
test_unit_escape_setting_one: [ ] → [ ]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\'\"\t\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$$;\'\\\"\\t\\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\'\\\"\\t\\n]
test_unit_escape_setting_one: [$;\'\"\t\n] → [$;\\\'\\\"\\t\\n]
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

<a id="on-498"></a>

## 498. test-coredump-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-coredump-util
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-499"></a>

## 499. test-cpu-set-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-cpu-set-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_cpus_online */
Failed to read cpuset.cpus.effective cgroup attribute: No such file or directory
Number of CPUs currently online: 4
/* test_cpu_set_add_range */
test-cpu-set-util: ../src/shared/cpu-set-util.c:190: cpu_set_add_range: Assertion `start <= end' failed.
/* test_cpu_set_add */
/* test_print_cpu_alloc_size */
CPU_ALLOC_SIZE(1) = 8
CPU_ALLOC_SIZE(9) = 8
CPU_ALLOC_SIZE(64) = 8
CPU_ALLOC_SIZE(65) = 16
CPU_ALLOC_SIZE(1024) = 128
CPU_ALLOC_SIZE(1025) = 136
CPU_ALLOC_SIZE(8191) = 1024
/* test_cpus_in_affinity_mask */
cpus_in_affinity_mask: 4
/* test_cpu_set_to_from_dbus */
cpu_set_to_string: 1 3 8 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 169 170 171 172 173 174 175 176 177 178 179 180 181 182 183 184 185 186 187 188 189 190 191 192 193 194 195 196 197 198 199 200
cpu_set_to_range_string: 1 3 8 100-200
cpu_set_to_mask_string: 1ff,ffffffff,ffffffff,fffffff0,00000000,00000000,0000010a
/* test_config_parse_cpu_set */
cpu_set_to_string: 1 3
cpu_set_to_range_string: 1 3
cpu_set_to_mask_string: a
cpu_set_to_string: 1 3 4
cpu_set_to_range_string: 1 3-4
cpu_set_to_mask_string: 1a
/* test_parse_cpu_set */
cpu_set_to_string: 
cpu_set_to_range_string: 
cpu_set_to_mask_string: 0
cpu_set_to_string: 0
cpu_set_to_range_string: 0
cpu_set_to_mask_string: 1
cpu_set_to_string: 1 2 4
cpu_set_to_range_string: 1-2 4
cpu_set_to_mask_string: 16
cpu_set_to_string: 0 1 2 3 8 9 10 11
cpu_set_to_range_string: 0-3 8-11
cpu_set_to_mask_string: f0f
cpu_set_to_string: 8 9 10 11
cpu_set_to_range_string: 8-11
cpu_set_to_mask_string: f00
cpu_set_to_string: 0 1 2 3 8 9 10 11
cpu_set_to_range_string: 0-3 8-11
cpu_set_to_mask_string: f0f
cpu_set_to_string: 0 1 2 3 4 5 6 7 63
cpu_set_to_range_string: 0-7 63
cpu_set_to_mask_string: 80000000,000000ff
cpu_set_to_string: 0 1 2 3 8 9 10 11
cpu_set_to_range_string: 0-3 8-11
cpu_set_to_mask_string: f0f
cpu_set_to_string: 36 37 38 39 44 45 46 47
cpu_set_to_range_string: 36-39 44-47
cpu_set_to_mask_string: f0f0,00000000
cpu_set_to_string: 64 65 66 67 68 69 70 71
cpu_set_to_range_string: 64-71
cpu_set_to_mask_string: ff,00000000,00000000
cpu_set_to_string: 0 1 2 3 8 9 10 11
cpu_set_to_range_string: 0-3 8-11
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
cpu_set_to_mask_string: ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,ffffffff,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,00000000,0000000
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

<a id="on-500"></a>

## 500. test-creds · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-creds
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_credentials_varlink_error */
/* test_mime_type_matches */
/* test_credential_boot_policy */
/* test_credential_encrypt_decrypt */
Running encryption/decryption test with mode 058469daf6f54324800549da0f8ea2fb.
Including credential name 'foo' in encrypted credential.
Loaded shared library 'libcrypto.so.4' via dlopen().
Input of 29 bytes grew to output of 156 bytes (+437%).
Embedded credential name 'foo' does not match filename 'bar', refusing.
Running encryption/decryption test with mode 5a1c6a86df9d4096b1d5a65e0862f19a.
Including credential name 'foo' in encrypted credential.
Unable to set file attribute 0x1 on n/a, ignoring: Operation not supported
Failed to set file attributes for secrets file, ignoring: Operation not supported
Credential secret file '/tmp/gfo3pT/secret' is not located on encrypted media, using anyway.
Input of 29 bytes grew to output of 156 bytes (+437%).
Embedded credential name 'foo' does not match filename 'bar', refusing.
Running encryption/decryption test with mode 55b9ed1d38594d43a8319d2ebb332ac6 for UID 0.
Including credential name 'foo' in encrypted credential.
Credential secret file '/tmp/gfo3pT/secret' is not located on encrypted media, using anyway.
Input of 29 bytes grew to output of 167 bytes (+475%).
Embedded credential name 'foo' does not match filename 'bar', refusing.
/* test_credential_glob_valid */
/* test_credential_name_valid */
/* test_read_credential_with_decryption_encrypted */
Including credential name 'foo' in encrypted credential.
Unable to set file attribute 0x1 on n/a, ignoring: Operation not supported
Failed to set file attributes for secrets file, ignoring: Operation not supported
Credential secret file '/tmp/m3jvY5/secret' is not located on encrypted media, using anyway.
Input of 4 bytes grew to output of 123 bytes (+2975%).
Including credential name 'foo' in encrypted credential.
Credential secret file '/tmp/m3jvY5/secret' is not located on encrypted media, using anyway.
Including credential name 'foo' in encrypted credential.
Credential secret file '/tmp/m3jvY5/secret' is not located on encrypted media, using anyway.
Input of 8 bytes grew to output of 128 bytes (+1500%).
Decrypted credential 'foo' contains embedded NUL bytes, refusing.
Decrypted credential 'foo' contains embedded NUL bytes, refusing.
Including credential name 'foo' in encrypted credential.
Credential secret file '/tmp/m3jvY5/secret' is not located on encrypted media, using anyway.
Input of 1048576 bytes grew to output of 1398219 bytes (+33%).
Decrypted credential 'foo' contains embedded NUL bytes, refusing.
Decrypted credential 'foo' contains embedded NUL bytes, refusing.
Unknown encryption format, or corrupted data.
Unknown encryption format, or corrupted data.
/* test_read_credential_with_decryption */
Failed to read or Base64-decode encrypted credential 'foo': Invalid argument
Encrypted credential 'foo' exceeds the size limit.
Encrypted credential 'foo' exceeds the size limit.
Failed to read unencrypted credential 'foo': Bad message
/* test_read_credential_strings */
<match type="string" value="Whxqht+dQJax1aZeCGLxm" offset="0"/>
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

<a id="on-501"></a>

## 501. test-crypto-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-crypto-util
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-502"></a>

## 502. test-curl-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-curl-util
```

<details>
<summary>Command output · exit 0</summary>

```text
Loaded shared library 'libcurl.so.4' via dlopen().
/* test_curl_glue_start_latency */
* shutting down connection #0
* shutting down connection #0
* shutting down connection #0
* shutting down connection #0
4 transfers took 12ms
/* test_curl_concurrent */
* shutting down connection #0
* shutting down connection #1
* shutting down connection #2
/* test_curl_perform_cancel */
* shutting down connection #0
/* test_curl_perform_slot */
* shutting down connection #0
/* test_curl_perform_floating */
* shutting down connection #0
/* test_curl_glue_make */
/* test_curl_glue_lifecycle */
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

<a id="on-503"></a>

## 503. test-daemon · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-daemon
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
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

<a id="on-504"></a>

## 504. test-data-fd-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-data-fd-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_copy_data_fd */
Successfully forked off '(sd-pipe)' as PID 330.
Skipping PR_SET_MM, as we don't have privileges.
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

<a id="on-505"></a>

## 505. test-date · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-date
```

<details>
<summary>Command output · exit 0</summary>

```text
Test: 17:41
"17:41" → "Sat 2026-12-26 17:41:00.000000 UTC"
10h left
Test: 17:41 UTC
"17:41 UTC" → "Sat 2026-12-26 17:41:00.000000 UTC"
10h left
Test: 18:42:44
"18:42:44" → "Sat 2026-12-26 18:42:44.000000 UTC"
11h left
Test: 18:42:44 UTC
"18:42:44 UTC" → "Sat 2026-12-26 18:42:44.000000 UTC"
11h left
Test: 18:42:44.0
"18:42:44.0" → "Sat 2026-12-26 18:42:44.000000 UTC"
11h left
Test: 18:42:44.0 UTC
"18:42:44.0 UTC" → "Sat 2026-12-26 18:42:44.000000 UTC"
11h left
Test: 18:42:44.999999999999
"18:42:44.999999999999" → "Sat 2026-12-26 18:42:45.000000 UTC"
11h left
Test: 18:42:44.999999999999 UTC
"18:42:44.999999999999 UTC" → "Sat 2026-12-26 18:42:45.000000 UTC"
11h left
Test: 12-10-02 12:13:14
"12-10-02 12:13:14" → "Tue 2012-10-02 12:13:14.000000 UTC"
14 years 2 months ago
Test: 12-10-02 12:13:14 UTC
"12-10-02 12:13:14 UTC" → "Tue 2012-10-02 12:13:14.000000 UTC"
14 years 2 months ago
Test: 12-10-2 12:13:14
"12-10-2 12:13:14" → "Tue 2012-10-02 12:13:14.000000 UTC"
14 years 2 months ago
Test: 12-10-2 12:13:14 UTC
"12-10-2 12:13:14 UTC" → "Tue 2012-10-02 12:13:14.000000 UTC"
14 years 2 months ago
Test: 12-10-03 12:13
"12-10-03 12:13" → "Wed 2012-10-03 12:13:00.000000 UTC"
14 years 2 months ago
Test: 12-10-03 12:13 UTC
"12-10-03 12:13 UTC" → "Wed 2012-10-03 12:13:00.000000 UTC"
14 years 2 months ago
Test: 2012-12-30 18:42
"2012-12-30 18:42" → "Sun 2012-12-30 18:42:00.000000 UTC"
13 years 11 months ago
Test: 2012-12-30 18:42 UTC
"2012-12-30 18:42 UTC" → "Sun 2012-12-30 18:42:00.000000 UTC"
13 years 11 months ago
Test: 2012-10-02
"2012-10-02" → "Tue 2012-10-02 00:00:00.000000 UTC"
14 years 2 months ago
Test: 2012-10-02 UTC
"2012-10-02 UTC" → "Tue 2012-10-02 00:00:00.000000 UTC"
14 years 2 months ago
Test: Mar 12 12:01:01
"Mar 12 12:01:01" → "Thu 2026-03-12 12:01:01.000000 UTC"
9 months 14 days ago
Test: Mar 12 12:01:01 UTC
"Mar 12 12:01:01 UTC" → "Thu 2026-03-12 12:01:01.000000 UTC"
9 months 14 days ago
Test: Mar 12 12:01:01.687197
"Mar 12 12:01:01.687197" → "Thu 2026-03-12 12:01:01.687197 UTC"
9 months 14 days ago
Test: Mar 12 12:01:01.687197 UTC
"Mar 12 12:01:01.687197 UTC" → "Thu 2026-03-12 12:01:01.687197 UTC"
9 months 14 days ago
Test: Tue 2012-10-02
Failed to open timezone file '/usr/share/zoneinfo/2012-10-02': No such file or directory
"Tue 2012-10-02" → "Tue 2012-10-02 00:00:00.000000 UTC"
14 years 2 months ago
Test: Tue 2012-10-02 UTC
"Tue 2012-10-02 UTC" → "Tue 2012-10-02 00:00:00.000000 UTC"
14 years 2 months ago
Test: yesterday
"yesterday" → "Fri 2026-12-25 00:00:00.000000 UTC"
1 day 7h ago
Test: yesterday UTC
"yesterday UTC" → "Fri 2026-12-25 00:00:00.000000 UTC"
1 day 7h ago
Test: today
"today" → "Sat 2026-12-26 00:00:00.000000 UTC"
7h ago
Test: today UTC
"today UTC" → "Sat 2026-12-26 00:00:00.000000 UTC"
7h ago
Test: tomorrow
"tomorrow" → "Sun 2026-12-27 00:00:00.000000 UTC"
16h left
Test: tomorrow UTC
"tomorrow UTC" → "Sun 2026-12-27 00:00:00.000000 UTC"
16h left
Test: 16:20 UTC
"16:20 UTC" → "Sat 2026-12-26 16:20:00.000000 UTC"
9h left
Test: 16:20 UTC UTC
parse_timestamp() returns -22 (expected)
Test: 16:20 Asia/Seoul
"16:20 Asia/Seoul" → "Sat 2026-12-26 07:20:00.000000 UTC"
1min 21s left
Test: 16:20 Asia/Seoul UTC
parse_timestamp() returns -22 (expected)
Test: tomorrow Asia/Seoul
"tomorrow Asia/Seoul" → "Sat 2026-12-26 15:00:00.000000 UTC"
7h left
Test: tomorrow Asia/Seoul UTC
parse_timestamp() returns -22 (expected)
Test: 2012-12-30 18:42 Asia/Seoul
"2012-12-30 18:42 Asia/Seoul" → "Sun 2012-12-30 09:42:00.000000 UTC"
13 years 11 months ago
Test: 2012-12-30 18:42 Asia/Seoul UTC
parse_timestamp() returns -22 (expected)
Test: now
"now" → "Sat 2026-12-26 07:18:38.561865 UTC"
6us ago
Test: now UTC
parse_timestamp() returns -22 (expected)
Test: +2d
"+2d" → "Mon 2026-12-28 07:18:38.561888 UTC"
1 day 23h left
Test: +2d UTC
parse_timestamp() returns -22 (expected)
Test: +2y 4d
Failed to open timezone file '/usr/share/zoneinfo/4d': No such file or directory
"+2y 4d" → "Fri 2028-12-29 19:18:38.561939 UTC"
2 years 0 months left
Test: +2y 4d UTC
parse_timestamp() returns -22 (expected)
Test: 5months ago
Failed to open timezone file '/usr/share/zoneinfo/ago': No such file or directory
"5months ago" → "Mon 2026-07-27 02:48:38.561997 UTC"
5 months 0 days ago
Test: 5months ago UTC
parse_timestamp() returns -22 (expected)
Test: @1395716396
"@1395716396" → "Tue 2014-03-25 02:59:56.000000 UTC"
12 years 9 months ago
Test: @1395716396 UTC
parse_timestamp() returns -22 (expected)
Test: 1970-1-1 UTC
"1970-1-1 UTC" → "@0"
Test: 1970-1-1 00:00:01 UTC
"1970-1-1 00:00:01 UTC" → "Thu 1970-01-01 00:00:01.000000 UTC"
56 years 11 months ago
Test: 1969-12-31 UTC
parse_timestamp() returns -34 (expected)
Test: -1000y
parse_timestamp() returns -22 (expected)
Test: today UTC UTC
parse_timestamp() returns -22 (expected)
Test: now Asia/Seoul
parse_timestamp() returns -22 (expected)
Test: +2d Asia/Seoul
parse_timestamp() returns -22 (expected)
Test: @1395716396 Asia/Seoul
parse_timestamp() returns -22 (expected)
Test: 9999-12-30 23:59:59 UTC
"9999-12-30 23:59:59 UTC" → "Thu 9999-12-30 23:59:59.000000 UTC"
7972 years 10 months left
Test: 9999-12-31 00:00:00 UTC
parse_timestamp() returns -22 (expected)
Test: 10000-01-01 00:00:00 UTC
parse_timestamp() returns -22 (expected)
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

<a id="on-506"></a>

## 506. test-dev-setup · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dev-setup
```

<details>
<summary>Command output · exit 0</summary>

```text
Failed to create '/tmp/test-dev-setupY21wX7/run/systemd/chr', ignoring: Operation not permitted
Failed to create '/tmp/test-dev-setupY21wX7/run/systemd/blk', ignoring: Operation not permitted
Failed to create '/tmp/test-dev-setupY21wX7/run/systemd/chr', ignoring: Operation not permitted
Failed to create '/tmp/test-dev-setupY21wX7/run/systemd/blk', ignoring: Operation not permitted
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

<a id="on-507"></a>

## 507. test-device-nodes · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-device-nodes
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-508"></a>

## 508. test-device-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-device-util
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-509"></a>

## 509. test-devnum-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-devnum-util
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-510"></a>

## 510. test-dhcp-client · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-client
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_discover_attempt */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=1
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=2
DHCPv4 client: DISCOVER
discover_attempt_no_reply_client_handler: count=1, event=6
discover_attempt_io_handler: count=3
DHCPv4 client: DISCOVER
discover_attempt_no_reply_client_handler: count=2, event=6
discover_attempt_io_handler: count=4
DHCPv4 client: DISCOVER
discover_attempt_no_reply_client_handler: count=3, event=6
discover_attempt_io_handler: count=5
DHCPv4 client: STOPPED: Connection timed out
discover_attempt_no_reply_client_handler: count=4, event=-110
DHCPv4 client: State changed: selecting -> stopped
DHCPv4 client: FREE
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=6
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=7
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=1, event=6
discover_attempt_io_handler: count=8
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=2, event=6
discover_attempt_io_handler: count=9
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=3, event=6
discover_attempt_io_handler: count=10
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
discover_attempt_reset_on_bound_client_handler: count=4, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: REQUEST (requesting)
discover_attempt_io_handler: count=11
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 12h
discover_attempt_reset_on_bound_client_handler: count=5, event=1
DHCPv4 client: EXPIRED
discover_attempt_reset_on_bound_client_handler: count=6, event=3
DHCPv4 client: State changed: bound -> initialization
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=12
DHCPv4 client: DISCOVER
discover_attempt_io_handler: count=13
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=7, event=6
discover_attempt_io_handler: count=14
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=8, event=6
discover_attempt_io_handler: count=15
DHCPv4 client: DISCOVER
discover_attempt_reset_on_bound_client_handler: count=9, event=6
discover_attempt_io_handler: count=16
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
discover_attempt_reset_on_bound_client_handler: count=10, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: REQUEST (requesting)
discover_attempt_io_handler: count=17
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 12h
discover_attempt_reset_on_bound_client_handler: count=11, event=1
DHCPv4 client: STOPPED
discover_attempt_reset_on_bound_client_handler: count=12, event=0
DHCPv4 client: State changed: bound -> stopped
DHCPv4 client: FREE
/* test_ipv6_only */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
ipv6_only_before_discover_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: Received an OFFER with IPv6-only preferred option, and the host already acquired IPv6 connectivity, stopping DHCPv4 client.
DHCPv4 client: STOPPED
ipv6_only_before_discover_client_handler: count=2, event=0
DHCPv4 client: State changed: requesting -> stopped
DHCPv4 client: FREE
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=2
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
ipv6_only_after_offer_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: Received an OFFER with IPv6-only preferred option, and the host already acquired IPv6 connectivity, stopping DHCPv4 client.
DHCPv4 client: STOPPED
ipv6_only_after_offer_client_handler: count=2, event=0
DHCPv4 client: State changed: requesting -> stopped
DHCPv4 client: FREE
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=3
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
ipv6_only_before_request_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: Received an OFFER with IPv6-only preferred option, delaying to send REQUEST with 10s.
DHCPv4 client: Acquired IPv6 connectivity before sending REQUEST, stopping DHCPv4 client.
DHCPv4 client: STOPPED
ipv6_only_before_request_client_handler: count=2, event=0
DHCPv4 client: State changed: requesting -> stopped
DHCPv4 client: FREE
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=4
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
ipv6_only_before_ack_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: Received an OFFER with IPv6-only preferred option, delaying to send REQUEST with 10s.
DHCPv4 client: REQUEST (requesting)
ipv6_only_io_handler: count=5
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 11h 59min 59s
ipv6_only_before_ack_client_handler: count=2, event=1
DHCPv4 client: STOPPED
ipv6_only_before_ack_client_handler: count=3, event=0
DHCPv4 client: State changed: bound -> stopped
DHCPv4 client: FREE
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=6
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
ipv6_only_after_ack_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: Received an OFFER with IPv6-only preferred option, delaying to send REQUEST with 10s.
DHCPv4 client: REQUEST (requesting)
ipv6_only_io_handler: count=7
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 12h
ipv6_only_after_ack_client_handler: count=2, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
DHCPv4 client: State changed: stopped -> init-reboot
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: init-reboot -> rebooting
DHCPv4 client: REQUEST (rebooting)
ipv6_only_io_handler: count=8
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: rebooting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 12h
ipv6_only_init_reboot_client_handler: count=1, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
ipv6_only_io_handler: count=9
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: selecting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 12h
ipv6_only_rapid_commit_client_handler: count=1, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
/* test_bootp */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: BOOTREQUEST
bootp_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received BOOTREPLY from 198.51.100.1
DHCPv4 client: State changed: selecting -> bound
bootp_client_handler: count=1, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
/* test_init_reboot */
DHCPv4 client: State changed: stopped -> init-reboot
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: init-reboot -> rebooting
DHCPv4 client: REQUEST (rebooting)
init_reboot_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: rebooting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 12h
init_reboot_client_handler: count=1, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
/* test_rapid_commit */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
rapid_commit_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: selecting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 11h 59min 59s
rapid_commit_client_handler: count=1, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
/* test_anonymize */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
anonymize_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
anonymize_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: REQUEST (requesting)
anonymize_io_handler: count=2
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 12h
anonymize_client_handler: count=2, event=1
DHCPv4 client: FREE
DHCPv4 client: State changed: bound -> stopped
/* test_basic */
DHCPv4 client: State changed: stopped -> initialization
DHCPv4 client: STARTED on ifindex 42
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
basic_io_handler: count=1
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
basic_client_handler: count=1, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: REQUEST (requesting)
basic_io_handler: count=2
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 11h 59min 59s
basic_client_handler: count=2, event=1
DHCPv4 client: DECLINE
basic_client_handler: count=3, event=3
DHCPv4 client: REBOOT in 1s
DHCPv4 client: State changed: bound -> initialization
basic_io_handler: count=3
DHCPv4 client: State changed: initialization -> selecting
DHCPv4 client: DISCOVER
basic_io_handler: count=4
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPOFFER from 198.51.100.1
basic_client_handler: count=4, event=5
DHCPv4 client: State changed: selecting -> requesting
DHCPv4 client: REQUEST (requesting)
basic_io_handler: count=5
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: requesting -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 11h 59min 59s
basic_client_handler: count=5, event=1
DHCPv4 client: State changed: bound -> renewing
DHCPv4 client: REQUEST (renewing)
basic_io_handler: count=6
DHCPv4 client: Received message from UDP socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: renewing -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 11h 59min 59s
basic_client_handler: count=6, event=4
DHCPv4 client: State changed: bound -> renewing
DHCPv4 client: REQUEST (renewing)
basic_io_handler: count=7
DHCPv4 client: Received message from UDP socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: renewing -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 21h
DHCPv4 client: T1 expires in 11h 59min 59s
basic_client_handler: count=7, event=4
DHCPv4 client: State changed: bound -> rebinding
DHCPv4 client: REQUEST (rebinding)
basic_io_handler: count=8
DHCPv4 client: Received message from RAW socket, processing.
DHCPv4 client: Received DHCPACK from 198.51.100.1
DHCPv4 client: State changed: rebinding -> bound
DHCPv4 client: lease expires in 1d
DHCPv4 client: T2 expires in 20h 59min 59s
DHCPv4 client: T1 expires in 12h
basic_client_handler: count=8, event=4
DHCPv4 client: RELEASE
DHCPv4 client: STOPPED
basic_client_handler: count=9, event=0
DHCPv4 client: State changed: bound -> stopped
basic_io_handler: count=9
DHCPv4 client: FREE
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

<a id="on-511"></a>

## 511. test-dhcp-client-id · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-client-id
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_client_id_hash */
/* test_client_id_hash */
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

<a id="on-512"></a>

## 512. test-dhcp-duid · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-duid
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dhcp_identifier_set_iaid */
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

<a id="on-513"></a>

## 513. test-dhcp-message · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-message
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dump_vendor */
/* test_dnr */
/* test_domains */
/* test_6rd_zero_prefixlen */
/* test_dhcp_message */
Options:
CODE NAME                                           DATA
  43 vendor-specific information                    See below.
  60 vendor class identifier                        networkd
  77 user class                                     laptop
                                                    corp
 124 vendor-identifying vendor class                See below.
 125 vendor-identifying vendor-specific information See below.

Vendor-Specific Information:
CODE DATA
   1 6d:6f:64:65:6d:31
   2 73:74:61:74:75:73
   3 01:02:03:04:05:06

Vendor-Identifying Vendor Class:
ENTERPRISE-NUMBER DATA
                9 cisco
                  foobar
             4491 docsis3.0
                  eRouter1.0

Vendor-Identifying Vendor-Specific Information:
ENTERPRISE-NUMBER CODE DATA
                9    1 43:69:73:63
                9    2 49:4f:53:58
             4491    1 6d:6f:64:65:6d:31
             4491    2 73:74:61:74:75:73
Options:
CODE NAME                 DATA
 162 encrypted DNS server 192.0.2.1:42#resolver.example.com
                          192.0.2.2:42#resolver.example.com
                          192.0.2.3:33#hogehoge.example.com
Options:
CODE NAME          DATA
 119 domain search example.com
                   hoge.foo
 120 SIP server    example.com
                   hoge.foo
Options:
CODE NAME          DATA
 119 domain search hoge.example.com
                   foo.example.com
                   bar.foo.example.com
                   baz.hoge.example.com
 120 SIP server    hoge.example.com
                   foo.example.com
                   bar.foo.example.com
                   baz.hoge.example.com
Header:
              KEY VALUE
   Hardware Type: ETHER
Hardware Address: 41:42:43:31:32:33
  Client Address: 0.0.0.0

Options:
CODE NAME                             DATA
  17 root path                        /path/to/root/hogehoge/foofoo
  33 static route                     10.0.0.0/8 via 192.0.2.33
                                      172.16.0.0/16 via 192.0.2.34
                                      192.168.0.0/24 via 192.0.2.35
  42 NTP server                       192.0.2.1
                                      192.0.2.2
                                      192.0.2.3
                                      192.0.2.4
  43 vendor-specific information      See below.
  50 requested IP address             192.0.2.42
  51 lease time                       1d
  53 message type                     1
  55 parameter request list           e0:e1:e2:e3:e4:e5:e6:e7:e8:e9:ea:eb:ec:ed:ee:ef:f0:f1:f2:f3:f4:f5:f6:f7:f8:f9:fa:fb:fc:fd:fe:e0:e1:e2:e3:e4:e5:e6:e7:e8:e9:ea:eb:ec:ed:ee:ef:f0:f1:f2:f3:f4:f5:f6:f7:f8:f9:fa:fb:fc:fd:fe
  57 max message size                 512
  58 renewal time                     infinity
  60 vendor class identifier          hogehoge
  61 client identifier                01:03:03:03:03:03:03
  77 user class                       hoge
                                      foo
                                      bar
                                      aaa
                                      bbb
                                      ccc
  80 rapid commit                     yes
  81 FQDN                             flags: 0x4, fqdn: test-node.example.com
 120 SIP server                       192.0.2.17
                                      192.0.2.18
                                      192.0.2.19
                                      192.0.2.20
 121 classless static route           10.0.0.0/8 via 192.0.2.33
                                      172.16.0.0/16 via 192.0.2.34
                                      192.168.0.0/24 via 192.0.2.35
 212 6rd                              ipv4masklen: 24, prefix: 2001:db8::/64, br_addresses: 192.0.2.49, 192.0.2.50, 192.0.2.51
 249 (private) classless static route 10.0.0.0/8 via 192.0.2.33
                                      172.16.0.0/16 via 192.0.2.34
                                      192.168.0.0/24 via 192.0.2.35

Vendor-Specific Information:
CODE DATA
   1 2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a:2a
   2 2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b:2b
   3 2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c:2c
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

<a id="on-514"></a>

## 514. test-dhcp-relay · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-relay
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_forwarding */
test-downstream: DHCPv4 relay: Received BOOTREQUEST (0x3039)
test-upstream: DHCPv4 relay: Forwarded BOOTREQUEST (0x3039) to 198.51.100.1 (UDP).
fake_server_handler: count=1
test-upstream: DHCPv4 relay: Received BOOTREPLY (0x3039)
test-downstream: DHCPv4 relay: Forwarded BOOTREPLY (0x3039) to 120.86.52.18 (L2 unicast).
test-downstream: DHCPv4 relay: Received BOOTREQUEST (0x3039)
test-upstream: DHCPv4 relay: Forwarded BOOTREQUEST (0x3039) to 198.51.100.1 (UDP).
fake_server_handler: count=2
test-upstream: DHCPv4 relay: Received BOOTREPLY (0x3039)
test-downstream: DHCPv4 relay: Forwarded BOOTREPLY (0x3039) to 120.86.52.18 (UDP).
fake_client_handler: count=1
test-downstream: DHCPv4 relay: Could not process message, ignoring: Bad message
test-upstream: DHCPv4 relay: Could not process message, ignoring: Bad message
fake_client_handler: count=2
test-downstream: DHCPv4 relay: Could not process message, ignoring: Bad message
test-upstream: DHCPv4 relay: Received BOOTREPLY (0x3039)
test-upstream: DHCPv4 relay: Could not process message, ignoring: No such device
test-downstream: DHCPv4 relay: Could not process message, ignoring: Bad message
test-upstream: DHCPv4 relay: Received BOOTREPLY (0x3039)
test-downstream: DHCPv4 relay: Forwarded BOOTREPLY (0x3039) to 255.255.255.255 (UDP).
test-downstream: DHCPv4 relay: Received BOOTREQUEST (0x3039)
test-upstream: DHCPv4 relay: Forwarded BOOTREQUEST (0x3039) to 198.51.100.1 (UDP).
fake_server_handler: count=3
fake_client_handler: count=3
/* test_sd_dhcp_relay_ref_unref */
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

<a id="on-515"></a>

## 515. test-dhcp-server · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp-server
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_sd_dhcp_server_set_domain_name */
/* test_sd_dhcp_server_set_static_lease */
/* test_dhcp_server_static_lease_special_addresses */
/* test_dhcp_server_static_lease_client_id_change */
DHCPv4 server: STARTED
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: STOPPED
/* test_dhcp_server_rapid_commit_ipv6_only_preferred */
DHCPv4 server: STARTED
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: STOPPED
/* test_dhcp_server_process_message */
DHCPv4 server: STARTED
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: REQUEST (init-reboot) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: STOPPED
DHCPv4 server: STARTED
DHCPv4 server: DISCOVER (0x12345678)
DHCPv4 server: OFFER (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: RELEASE (0x12345678)
DHCPv4 server: STOPPED
DHCPv4 server: STARTED
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: NAK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: REQUEST (selecting) (0x12345678)
DHCPv4 server: ACK (0x12345678)
DHCPv4 server: STOPPED
/* test_sd_dhcp_server_configure_pool */
Assertion 'size <= size_max' failed at src/libsystemd-network/sd-dhcp-server.c:83, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'size <= size_max' failed at src/libsystemd-network/sd-dhcp-server.c:83, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'offset < broadcast_off' failed at src/libsystemd-network/sd-dhcp-server.c:78, function sd_dhcp_server_configure_pool(), ignoring.
/* test_basic */
Assertion '!server->event' failed at src/libsystemd-network/sd-dhcp-server.c:196, function sd_dhcp_server_attach_event(), ignoring.
Assertion '!server->event' failed at src/libsystemd-network/sd-dhcp-server.c:196, function sd_dhcp_server_attach_event(), ignoring.
Assertion 'server->address != ((unsigned long int) 0x00000000)' failed at src/libsystemd-network/sd-dhcp-server.c:333, function sd_dhcp_server_start(), ignoring.
Assertion 'address->s_addr != ((unsigned long int) 0x00000000)' failed at src/libsystemd-network/sd-dhcp-server.c:57, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'prefixlen <= 32' failed at src/libsystemd-network/sd-dhcp-server.c:58, function sd_dhcp_server_configure_pool(), ignoring.
Assertion 'address->s_addr != ((unsigned long int) 0x00000000)' failed at src/libsystemd-network/sd-dhcp-server.c:57, function sd_dhcp_server_configure_pool(), ignoring.
DHCPv4 server: STARTED
DHCPv4 server: STOPPED
DHCPv4 server: STARTED
DHCPv4 server: STOPPED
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

<a id="on-516"></a>

## 516. test-dhcp6-client · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dhcp6-client
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dhcp6_client */
DHCPv6 client: Starting in Information request mode
DHCPv6 client: State changed: stopped -> information-request
/* dhcp6_network_send_udp_socket(count=0) */
/* test_client_verify_information_request */
DHCPv6 client: Sent Information Request
DHCPv6 client: Next retransmission in 991ms
DHCPv6 client: Received rapid commit option with an invalid length (1), ignoring.
DHCPv6 client: Ignoring IA NA option in information requesting mode.
DHCPv6 client: Ignoring IA PD option in information requesting mode.
DHCPv6 client: New information request will be refused in 1d.
DHCPv6 client: Processed Reply message
DHCPv6 client: State changed: information-request -> stopped
/* test_client_callback (event=information-request) */
DHCPv6 client: Starting in Solicit mode
DHCPv6 client: State changed: stopped -> solicitation
/* dhcp6_network_send_udp_socket(count=1) */
/* test_client_verify_solicit */
DHCPv6 client: Sent Solicit
DHCPv6 client: Next retransmission in 1s
DHCPv6 client: Processed Advertise message
DHCPv6 client: State changed: solicitation -> request
/* dhcp6_network_send_udp_socket(count=2) */
/* test_client_callback (event=test-advertised) */
/* test_client_verify_request */
DHCPv6 client: Sent Request
DHCPv6 client: Next retransmission in 942ms
DHCPv6 client: Received rapid commit option with an invalid length (1), ignoring.
DHCPv6 client: Processed Reply message
DHCPv6 client: T1 expires in 1min 18s
DHCPv6 client: T2 expires in 1min 58s
DHCPv6 client: Valid lifetime expires in 3min
DHCPv6 client: State changed: request -> bound
/* test_client_callback (event=ip-acquire) */
DHCPv6 client: State changed: bound -> stopping
/* dhcp6_network_send_udp_socket(count=3) */
/* test_client_verify_release */
DHCPv6 client: Sent Release
/* test_client_callback (event=stop) */
DHCPv6 client: State changed: stopping -> stopped
DHCPv6 client: Starting in Solicit mode
DHCPv6 client: State changed: stopped -> solicitation
/* dhcp6_network_send_udp_socket(count=4) */
/* test_client_verify_solicit */
DHCPv6 client: Sent Solicit
DHCPv6 client: Next retransmission in 1s
DHCPv6 client: Received rapid commit option with an invalid length (1), ignoring.
DHCPv6 client: Processed Reply message
DHCPv6 client: T1 expires in 1min 13s
DHCPv6 client: T2 expires in 1min 48s
DHCPv6 client: Valid lifetime expires in 3min
DHCPv6 client: State changed: solicitation -> bound
/* test_client_callback (event=ip-acquire) */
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
DHCPv6 client: Received an IA option without valid IA addresses or PD prefixes, ignoring.
/* test_option */
/* test_parse_domain */
/* test_client_basic */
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

<a id="on-517"></a>

## 517. test-dirent-util · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dirent-util
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_test_dirent_is_file_with_suffix */
/* test_test_dirent_is_file */
/* test_test_dirent_ensure_type */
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

<a id="on-518"></a>

## 518. test-dlopen-so · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dlopen-so
```

<details>
<summary>Command output · exit 0</summary>

```text
Loaded shared library 'libbz2.so.1' via dlopen().
libbpf support is not compiled in, cgroup BPF features disabled.
Loaded shared library 'libcryptsetup.so.12' via dlopen().
Loaded shared library 'libcurl.so.4' via dlopen().
Loaded shared library 'libdw.so.1' via dlopen().
Loaded shared library 'libelf.so.1' via dlopen().
Loaded shared library 'libfdisk.so.1' via dlopen().
Loaded shared library 'libgnutls.so.30' via dlopen().
Loaded shared library 'libidn2.so.0' via dlopen().
Loaded shared library 'libacl.so.1' via dlopen().
libapparmor support is not compiled in.
Loaded shared library 'libarchive.so.13' via dlopen().
Loaded shared library 'libaudit.so.1' via dlopen().
Loaded shared library 'libblkid.so.1' via dlopen().
Shared library 'libcrypt.so.2' is not available: libcrypt.so.2: cannot open shared object file: No such file or directory
Loaded shared library 'libcrypt.so.1' via dlopen().
libfido2 support is not compiled in.
Loaded shared library 'libkmod.so.2' via dlopen().
Loaded shared library 'libmount.so.1' via dlopen().
Loaded shared library 'libpam.so.0' via dlopen().
Loaded shared library 'libseccomp.so.2' via dlopen().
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

<a id="on-519"></a>

## 519. test-dns-answer · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-answer
```

<details>
<summary>Command output · exit 0</summary>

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

<a id="on-520"></a>

## 520. test-dns-browse-services · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-browse-services
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_mdns_answer_contains_service_ifindex */
/* test_dns_service_match_and_update_error */
/* test_dns_service_match_and_update_ifindex_list */
/* test_dns_service_match_and_update_ifindex */
/* test_dns_service_match_and_update_goodbye_and_expiry */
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

<a id="on-521"></a>

## 521. test-dns-cache · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-cache
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_dns_cache_stale_retention_ignored_for_mdns */
Added positive unauthenticated confidential shared cache entry for ns1.example.local IN A 2s on lo/INET/1.2.3.4
/* test_dns_cache_stale_retention_honored_for_unicast */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 3601s on lo/INET/1.2.3.4
/* test_dns_cache_prune */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 1s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for ns2.example.com IN A 3s on lo/INET/1.2.3.4
Removing cache entry for ns1.example.com IN A (expired 1s ago)
Removing cache entry for ns2.example.com IN A (expired 1s ago)
/* test_dns_cache_lookup_mdns_multiple_unshared_responses_are_not_cached */
Added positive unauthenticated confidential cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for example.com IN A
/* test_dns_cache_lookup_mdns_multiple_shared_responses_are_cached */
Added positive unauthenticated confidential shared cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential shared cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for example.com IN A
/* test_dns_cache_lookup_any_always_misses */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Ignoring cache for ANY lookup: www.example.com IN ANY
/* test_dns_cache_lookup_nxdomain */
Added NXDOMAIN cache entry for www.example.com IN ANY 3600s
NXDOMAIN cache hit for www.example.com IN A
/* test_dns_cache_lookup_retains_multiple_answers_from_one_response */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_returns_most_recent_response */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for www.example.com IN A 2400s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_mdns_reports_real_expiry_without_flags */
Added positive unauthenticated confidential shared cache entry for ns1.example.local IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for ns1.example.local IN A
/* test_dns_cache_lookup_applies_stale_clamp_to_expired_entry */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3601s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
Requested with no stale and TTL expired for www.example.com IN A
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_does_not_apply_stale_clamp_to_fresh_entry */
Added positive unauthenticated confidential cache entry for www.example.com IN A 7200s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_clamp_ttl */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_success */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Positive cache hit for www.example.com IN A
/* test_dns_cache_lookup_miss */
Cache miss for www.example.com IN A
/* test_dns_cache_size_zero_evicts_all */
/* test_dns_cache_size_honored */
Added positive unauthenticated confidential cache entry for one.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for two.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for three.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for four.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for five.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_a_to_cname_success_escaped_name_returns_error */
/* test_dns_a_to_cname_success_is_cached */
Added positive unauthenticated confidential cache entry for www.example.com IN CNAME 3600s on lo/INET/1.2.3.4
/* test_dns_a_success_not_cacheable_is_not_cached */
/* test_dns_a_success_zero_ttl_removes_existing_entry */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
Not caching zero TTL cache entry: www.example.com IN A
/* test_dns_a_success_zero_ttl_is_not_cached */
Not caching zero TTL cache entry: www.example.com IN A
/* test_dns_a_refused_is_not_cached */
/* test_dns_a_servfail_is_cached */
Added SERVFAIL cache entry for www.example.com IN A 10s
/* test_dns_a_nxdomain_opt_not_cached */
/* test_dns_a_nxdomain_any_type_not_cached */
/* test_dns_a_nxdomain_any_class_is_not_cached */
/* test_dns_a_nxdomain_no_soa_not_cached */
Not caching negative entry without a SOA record: www.example.com IN A
/* test_dns_a_nxdomain_is_cached */
Added NXDOMAIN cache entry for www.example.com IN ANY 3600s
/* test_dns_a_success_opt_not_cached */
/* test_dns_a_success_any_type_not_cached */
/* test_dns_a_success_any_class_is_not_cached */
/* test_dns_a_success_empty_answer_is_not_cached */
Not caching negative entry without a SOA record: www.example.com IN A
/* test_dns_a_success_escaped_key_returns_error */
/* test_dns_a_success_mdns_same_key_different_payloads */
Added positive unauthenticated confidential shared cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential shared cache entry for example.com IN A 2400s on lo/INET/1.2.3.4
/* test_dns_a_success_mdns_zero_ttl_removes_existing */
Added positive unauthenticated confidential shared cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
Removed zero TTL entry from cache: example.com IN A
/* test_dns_a_success_mdns_update_existing */
Added positive unauthenticated confidential shared cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_a_success_mdns_no_key_is_cached */
Added positive unauthenticated confidential cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_a_success_non_matching_name_is_cached */
Added positive unauthenticated confidential cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_a_success_non_matching_type_is_cached */
Added positive unauthenticated confidential cache entry for www.example.com IN AAAA 3600s on lo/INET/1.2.3.4
/* test_dns_a_success_is_cached */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_dump_json_basic */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_dump_a_with_cname */
Added positive unauthenticated confidential cache entry for www.example.com IN CNAME 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_dump_single_a */
Added positive unauthenticated confidential cache entry for www.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_export_shared_to_packet_multi */
Added positive unauthenticated confidential shared cache entry for shared1.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for unshared.example.com IN A 2400s on lo/INET/1.2.3.4
Added positive unauthenticated confidential shared cache entry for shared2.example.com IN A 1800s on lo/INET/1.2.3.4
/* test_dns_cache_export_shared_to_packet */
Added positive unauthenticated confidential shared cache entry for shared.example.com IN A 3600s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for unshared.example.com IN A 2400s on lo/INET/1.2.3.4
Added positive unauthenticated confidential cache entry for dns.example.com IN A 2400s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_different_key */
Added positive unauthenticated confidential cache entry for ns2.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_same_key_different_owner */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_check_conflicts_same_key_and_owner */
Added positive unauthenticated confidential cache entry for ns1.example.com IN A 3600s on lo/INET/1.2.3.4
/* test_dns_cache_stale_retention_ignored_for_llmnr */
Added positive unauthenticated confidential cache entry for ns1.local IN A 2s on lo/INET/1.2.3.4
/* test_dns_cache_stale_retention_ignored_for_mdns_goodbye */
Added positive unauthenticated confidential shared cache entry for ns1.example.local IN A 3600s on lo/INET/1.2.3.4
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

<a id="on-522"></a>

## 522. test-dns-domain · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-domain
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](../output/x86_64-on-522.log.gz)

```text
/* test_dns_name_parent */
/* test_dns_name_dot_suffixed */
/* test_dns_name_is_valid_or_address */
/* test_dns_name_apply_idna */
Loaded shared library 'libidn2.so.0' via dlopen().
idn2_lookup_u8:  → 
dns_name_apply_idna: "" → 1/"" (expected 1/"")
idn2_lookup_u8: foo → foo
dns_name_apply_idna: "foo" → 1/"foo" (expected 1/"foo")
idn2_lookup_u8: foo. → foo.
dns_name_apply_idna: "foo." → 1/"foo." (expected 1/"foo")
idn2_lookup_u8: foo.bar → foo.bar
dns_name_apply_idna: "foo.bar" → 1/"foo.bar" (expected 1/"foo.bar")
idn2_lookup_u8: foo.bar. → foo.bar.
dns_name_apply_idna: "foo.bar." → 1/"foo.bar." (expected 1/"foo.bar")
idn2_lookup_u8: föö → xn--f-1gaa
dns_name_apply_idna: "föö" → 1/"xn--f-1gaa" (expected 1/"xn--f-1gaa")
idn2_lookup_u8: föö. → xn--f-1gaa.
dns_name_apply_idna: "föö." → 1/"xn--f-1gaa." (expected 1/"xn--f-1gaa")
idn2_lookup_u8: föö.bär → xn--f-1gaa.xn--br-via
dns_name_apply_idna: "föö.bär" → 1/"xn--f-1gaa.xn--br-via" (expected 1/"xn--f-1gaa.xn--br-via")
idn2_lookup_u8: föö.bär. → xn--f-1gaa.xn--br-via.
dns_name_apply_idna: "föö.bär." → 1/"xn--f-1gaa.xn--br-via." (expected 1/"xn--f-1gaa.xn--br-via")
idn2_lookup_u8: xn--f-1gaa.xn--br-via → xn--f-1gaa.xn--br-via
dns_name_apply_idna: "xn--f-1gaa.xn--br-via" → 1/"xn--f-1gaa.xn--br-via" (expected 1/"xn--f-1gaa.xn--br-via")
idn2_lookup_u8: _443._tcp.fedoraproject.org → _443._tcp.fedoraproject.org
dns_name_apply_idna: "_443._tcp.fedoraproject.org" → 1/"_443._tcp.fedoraproject.org" (expected 0/"_443._tcp.fedoraproject.org")
idn2_lookup_u8: _443 → _443
dns_name_apply_idna: "_443" → 1/"_443" (expected 0/"_443")
idn2_lookup_u8: gateway → gateway
dns_name_apply_idna: "gateway" → 1/"gateway" (expected 0/"gateway")
idn2_lookup_u8: _gateway → _gateway
dns_name_apply_idna: "_gateway" → 1/"_gateway" (expected 0/"_gateway")
idn2_lookup_u8: r3---sn-ab5l6ne7.googlevideo.com → (null)
idn2_lookup_u8("r3---sn-ab5l6ne7.googlevideo.com") failed: -301/string contains forbidden two hyphens pattern
dns_name_apply_idna: "r3---sn-ab5l6ne7.googlevideo.com" → 0/"(null)" (expected 0/"")
/* test_dns_name_common_suffix */
, , →
foo, , →
, foo, →
foo, bar, →
bar, foo, →
foo, foo, →foo
quux.foo, foo, →foo
foo, quux.foo, →foo
this.is.a.short.sentence, this.is.another.short.sentence, →short.sentence
FOO.BAR, tEST.bAR, →BAR
/* test_dns_name_compare_func */
/* test_dns_name_equal_skip */
foo, 0, bar, →0
foo, 0, foo, →1
foo, 1, foo, →0
foo, 2, foo, →0
foo.bar, 0, foo.bar, →1
foo.bar, 1, foo.bar, →0
foo.bar, 2, foo.bar, →0
foo.bar, 3, foo.bar, →0
foo.bar, 0, bar, →0
foo.bar, 1, bar, →1
foo.bar, 2, bar, →0
foo.bar, 3, bar, →0
foo.bar, 0, , →0
foo.bar, 1, , →0
foo.bar, 2, , →1
foo.bar, 3, , →0
, 0, , →1
, 1, , →0
, 1, foo, →0
, 2, foo, →0
/* test_dns_name_count_labels */
foo.bar.quux., →3
foo.bar.quux, →3
foo.bar., →2
foo.bar, →2
foo., →1
foo, →1
, →0
., →0
.., →-22
/* test_dns_name_suffix */
foo.bar, 2, → foo.bar, 0
foo.bar, 1, → bar, 1
foo.bar, 0, → , 2
foo.bar, 3, → (null), -22
foo.bar, 4, → (null), -22
bar, 1, → bar, 0
bar, 0, → , 1
bar, 2, → (null), -22
bar, 3, → (null), -22
, 0, → , 0
, 1, → (null), -22
, 2, → (null), -22
/* test_dns_name_change_suffix */
foo.bar, bar, waldo, →foo.waldo
foo.bar.waldi.quux, foo.bar.waldi.quux, piff.paff, →piff.paff
foo.bar.waldi.quux, bar.waldi.quux, piff.paff, →foo.piff.paff
foo.bar.waldi.quux, waldi.quux, piff.paff, →foo.bar.piff.paff
foo.bar.waldi.quux, quux, piff.paff, →foo.bar.waldi.piff.paff
foo.bar.waldi.quux, , piff.paff, →foo.bar.waldi.quux.piff.paff
, , piff.paff, →piff.paff
, , , →.
a, b, c, →(null)
wau.wau, wau, (null), →wau
wau.wau, (null), wau, →wau.wau.wau
wau.wau, (null), (null), →wau.wau
/* test_dns_service_split */
, (null), (null), ., →0
foo, (null), (null), foo, →0
foo.bar, (null), (null), foo.bar, →0
_foo.bar, (null), (null), _foo.bar, →0
_foo._bar, (null), _foo._bar, ., →0
_meh._foo._bar, _meh, _foo._bar, ., →0
Wuff\032Wuff._foo._bar.waldo.com, Wuff Wuff, _foo._bar, waldo.com, →0
_Q._Q-------------------------------------------------------------, (null), _Q._Q-------------------------------------------------------------, ., →0
/* test_dns_service_join */
, , , →-22, (null)
, _http._tcp, , →-22, (null)
, _http._tcp, foo, →-22, (null)
foo, , foo, →-22, (null)
foo, foo, foo, →-22, (null)
foo, _http._tcp, , →0, foo._http._tcp
(null), _http._tcp, , →0, _http._tcp
foo, _http._tcp, foo, →0, foo._http._tcp.foo
(null), _http._tcp, foo, →0, _http._tcp.foo
Lennart's PC, _pc._tcp, foo.bar.com, →0, Lennart\039s\032PC._pc._tcp.foo.bar.com
(null), _pc._tcp, foo.bar.com, →0, _pc._tcp.foo.bar.com
/* test_dnssd_srv_type_is_valid */
/* test_dns_srv_type_is_valid */
/* test_dns_service_name_is_valid */
/* test_dns_name_is_valid */
[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[._qotd._tcp.local, →1
[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]._qotd._tcp.local, →0
foo, →1
foo., →1
foo.., →0
Foo, →1
foo.bar, →1
foo.bar.baz, →1
, →1
foo..bar, →0
.foo.bar, →0
foo.bar., →1
foo.bar.., →0
\zbar, →0
ä, →1
, →0
dash-, →1
-dash, →1
dash-dash, →1
foo.dash-, →1
foo.-dash, →1
foo.dash-dash, →1
foo.dash-.bar, →1
foo.-dash.bar, →1
foo.dash-dash.bar, →1
dash-.bar, →1
-dash.bar, →1
dash-dash.bar, →1
-.bar, →1
foo.-, →1
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345, →0
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a1234, →0
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a123, →0
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12, →1
a123456789a123456789a123456789a123456789a123456789a123456789a123, →0
a123456789a123456789a123456789a123456789a123456789a123456789a12, →1
/* test_dns_name_concat */
/* test_dns_name_reverse */
/* test_dns_name_is_single_label */
/* test_dns_name_is_root */
/* test_dns_name_startswith */
/* test_dns_name_endswith */
/* test_dns_name_between */
/* test_dns_name_equal */
/* test_dns_name_normalize */
/* test_dns_label_escape */
, 0, (null), →-22
hallo, 5, hallo, →5
hallo, 6, hallo\000, →9
hallo hallo.foobar,waldi, 24, hallo\032hallo\.foobar\044waldi, →31
/* test_dns_label_unescape_suffix */
hallo, hallo, , 6, 5, 0
hallo, hallo, , 4, -105, -105
, , , 10, 0, 0
hallo\.foobar, hallo.foobar, , 20, 12, 0
hallo.foobar, foobar, hallo, 10, 6, 5
hallo.foobar
, foobar, foobar, 20, -22, -22
hallo\, hallo, hallo, 20, -22, -22
hallo\032 , hallo  , , 20, 7, 0
., , , 20, 0, 0
.., , , 20, 0, -22
.foobar, foobar, , 20, 6, -22
foobar., foobar, , 20, 6, 0
foo\\bar, foo\bar, , 20, 7, 0
foo.bar, bar, foo, 20, 3, 3
foo..bar, bar, , 20, 3, -22
foo...bar, bar, , 20, 3, -22
foo\.bar, foo.bar, , 20, 7, 0
foo\\.bar, bar, foo\, 20, 3, 4
foo\\\.bar, foo\.bar, , 20, 8, 0
/* test_dns_name_from_wire_format */
, , 1, →0
\x03foo, foo, 5, →3
\x03foo, foo, 4, →3
\x05hallo\x03foo\x03bar, hallo.foo.bar, 15, →13
\x05hallo\x03foo, hallo.foo, 15, →9
\x04 foo\x03bar, \032foo.bar, 10, →11
	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678\x03a12, (null), 265, →-90
	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678\x03a12, a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12, 255, →253
/* test_dns_name_to_wire_format */
, , 1, →1
foo, \x03foo, 5, →5
foo, \x03foo, 6, →5
foo, \x03foo, 4, →-105
hallo.foo.bar, \x05hallo\x03foo\x03bar, 15, →15
hallo.foo..bar, (null), 32, →-22
\032foo.bar, \x04 foo\x03bar, 10, →10
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a123, (null), 500, →-22
a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12345678.a12, 	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678	a12345678\x03a12, 255, →255
/* test_dns_label_unescape */
hallo, hallo, 6, →5/5
hallo, hallo, 4, →-105/-105
, , 10, →0/0
hallo\.foobar, hallo.foobar, 20, →12/-22
hallo.foobar, hallo, 10, →5/5
hallo
.foobar, hallo, 20, →-22/-22
hallo\, hallo, 20, →-22/-22
hallo\032 , hallo  , 20, →7/-22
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

<a id="on-523"></a>

## 523. test-dns-packet · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet
```

<details>
<summary>Command output · exit 0</summary>

```text
Reading /usr/lib/systemd/tests/unit-tests/systemd-runtest.env failed, ignoring: No such file or directory
============== /usr/lib/systemd/tests/testdata/test-resolve/_443._tcp.fedoraproject.org.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/_443._tcp.fedoraproject.org.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/_openpgpkey.fedoraproject.org.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/_openpgpkey.fedoraproject.org.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/com~20200417.pkts ==============
_443._tcp.fedoraproject.org IN NSEC aarch64pkgs.fedoraproject.org ( RRSIG NSEC TLSA )
_443._tcp.fedoraproject.org IN TLSA 0 0 1 19400be5b7a31fb733917700789d2f0a2471c0c9d506c0e504c06c16d7cb17c0
        -- Cert. usage: CA constraint
        -- Selector: Full Certificate
        -- Matching type: SHA-256

_443._tcp.fedoraproject.org IN NSEC aarch64pkgs.fedoraproject.org ( RRSIG NSEC TLSA )
_443._tcp.fedoraproject.org IN TLSA 0 0 1 19400be5b7a31fb733917700789d2f0a2471c0c9d506c0e504c06c16d7cb17c0
        -- Cert. usage: CA constraint
        -- Selector: Full Certificate
        -- Matching type: SHA-256

_openpgpkey.fedoraproject.org IN DNSKEY 256 3 RSASHA256
        AwEAAb8dZXiSuAbPIeORXxww5EpZskSZ51Oa/PVXITRe0TEa2TPrTHvCYqSPueyu5wRkvb4h
        3SmGEnxuTSHt6QWXuzClVZu2RlFXox6TeA5i2ROZ/x23ZbhzltVsJT/az9dfRQfqEm6i/R5K
        ynmqiNSkHjNx4ZHxIHVQMxQyNnX1Rtaj
        -- Flags: ZONE_KEY
        -- Key tag: 57393
_openpgpkey.fedoraproject.org IN DNSKEY 257 3 RSASHA256
        AwEAAbefc+A9YYatutJfTumh6xQ6pYTv1Jq8K7NXyaoOZx5wlm4iuLNyGO+w1zNrIpvnXKIv
        tR9EllfH/yJHiOa8j5UgQH68Hb8ah8oMQyS09DHlA6IRkhbwBRnbJ8yPrlsNtSANt0HALoDK
        YUKdfxMsNo7oOHgYvxmdk1V/yFGWLSWhn49918wNKR9hDvDoMcR/frK9wL42a1aIgctEe636
        jssyKoUKVD+smQjQV+6ROKfIhxX0/GloiBy5qtoHuAoKEbHOymJu9k1gLC/QJVLgzlIp0w09
        6X+7PRQbyuIMtA1HQxS0qFbNn68PuGfPbynLZ3knvs+9TJDdaXGG6sw4VMM=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 60652
_openpgpkey.fedoraproject.org IN NSEC 003f3864469387b3508aa84b5997efc1d494d2529c63d67dbd6208f3._openpgpkey.fedoraproject.org ( NS SOA RRSIG NSEC DNSKEY )
_openpgpkey.fedoraproject.org IN SOA ns04.fedoraproject.org hostmaster.fedoraproject.org 2015082100 3600 600 1000000 10800
_openpgpkey.fedoraproject.org IN NS ns02.fedoraproject.org
_openpgpkey.fedoraproject.org IN NS ns05.fedoraproject.org
_openpgpkey.fedoraproject.org IN NS ns04.fedoraproject.org

_openpgpkey.fedoraproject.org IN DNSKEY 256 3 RSASHA256
        AwEAAb8dZXiSuAbPIeORXxww5EpZskSZ51Oa/PVXITRe0TEa2TPrTHvCYqSPueyu5wRkvb4h
        3SmGEnxuTSHt6QWXuzClVZu2RlFXox6TeA5i2ROZ/x23ZbhzltVsJT/az9dfRQfqEm6i/R5K
        ynmqiNSkHjNx4ZHxIHVQMxQyNnX1Rtaj
        -- Flags: ZONE_KEY
        -- Key tag: 57393
_openpgpkey.fedoraproject.org IN DNSKEY 257 3 RSASHA256
        AwEAAbefc+A9YYatutJfTumh6xQ6pYTv1Jq8K7NXyaoOZx5wlm4iuLNyGO+w1zNrIpvnXKIv
        tR9EllfH/yJHiOa8j5UgQH68Hb8ah8oMQyS09DHlA6IRkhbwBRnbJ8yPrlsNtSANt0HALoDK
        YUKdfxMsNo7oOHgYvxmdk1V/yFGWLSWhn49918wNKR9hDvDoMcR/frK9wL42a1aIgctEe636
        jssyKoUKVD+smQjQV+6ROKfIhxX0/GloiBy5qtoHuAoKEbHOymJu9k1gLC/QJVLgzlIp0w09
        6X+7PRQbyuIMtA1HQxS0qFbNn68PuGfPbynLZ3knvs+9TJDdaXGG6sw4VMM=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 60652
_openpgpkey.fedoraproject.org IN NSEC 003f3864469387b3508aa84b5997efc1d494d2529c63d67dbd6208f3._openpgpkey.fedoraproject.org ( NS SOA RRSIG NSEC DNSKEY )
_openpgpkey.fedoraproject.org IN SOA ns04.fedoraproject.org hostmaster.fedoraproject.org 2015082100 3600 600 1000000 10800
_openpgpkey.fedoraproject.org IN NS ns02.fedoraproject.org
_openpgpkey.fedoraproject.org IN NS ns05.fedoraproject.org
_openpgpkey.fedoraproject.org IN NS ns04.fedoraproject.org

com IN DNSKEY 256 3 RSASHA256 AwEAAcpiOic4s641IPlBcMlBWA0FFomUWuKDWN5CzId/la4aA6
                              9RFpakRxPSZM8fegOQ+nYDrUY6UZkQRsowPr18b+MqyvHBUaT6
                              CJUBkdRwlVcD/ikpcjvfGEiH5ttpDdZdS/YKZLBedh/uMCDLNS
                              0baJ+nfkmMZGkYGgnK9K8peU9unWbwAOrJlrK60flM84EUolII
                              YD6s9g/FfyVB0tE86fE=
        -- Flags: ZONE_KEY
        -- Key tag: 56311
com IN DNSKEY 256 3 RSASHA256 AwEAAbbFc1fjkBCSycht7ah9eeRaltnLDK2sVyoxkjC6zBzm/5
                              SGgfDG/H6XEupT7ctgCvnqexainTIfa8nnBYCOtAec7Gd1vb6E
                              /3SXkgiDaMUJXmdt8E7obtVZqjFlN2QNnTljfMiECn16rZXlvX
                              Ii255T1wFkWtp5+LUCiufsLTeKc9xbQw7y0ucsR+GKz4yEStbY
                              i98fnB5nOzzWhRUclf0=
        -- Flags: ZONE_KEY
        -- Key tag: 39844
com IN DNSKEY 257 3 RSASHA256 AQPDzldNmMvZFX4NcNJ0uEnKDg7tmv/F3MyQR0lpBmVcNcsIsz
     ============== /usr/lib/systemd/tests/testdata/test-resolve/com~20200417.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/fake-caa.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/fake-caa.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/fedoraproject.org.pkts ==============
                         xNFxsBfKNW9JYCYqpik8366LE7VbIcNRzfp2h9OO8HRl+H+E08
                              zauK8k7evWEmu/6od+2boggPoiEfGNyvNPaSI7FOIroDsnw/ta
                              ggzHRX1Z7SOiOiPWPNIwSUyWOZ79VmcQ1GLkC6NlYvG3HwYmyn
                              Qv6oFwGv/KELSw7ZSdrbTQ0HXvZbqMUI7BaMskmvgm1G7oKZ1Y
                              iF7O9ioVNc0+7ASbqmZN7Z98EGU/Qh2K/BgUe8Hs0XVcdPKrty
                              YnoQHd2ynKPcMMlTEih2/2HDHjRPJ2aywIpKNnv4oPo/
        -- Flags: SEP ZONE_KEY
        -- Key tag: 30909
com IN DS 30909 8 2 e2d3c916f6deeac73294e8268fb5885044a833fc5459588f4a9184cfc41a5766

com IN DNSKEY 256 3 RSASHA256 AwEAAcpiOic4s641IPlBcMlBWA0FFomUWuKDWN5CzId/la4aA6
                              9RFpakRxPSZM8fegOQ+nYDrUY6UZkQRsowPr18b+MqyvHBUaT6
                              CJUBkdRwlVcD/ikpcjvfGEiH5ttpDdZdS/YKZLBedh/uMCDLNS
                              0baJ+nfkmMZGkYGgnK9K8peU9unWbwAOrJlrK60flM84EUolII
                              YD6s9g/FfyVB0tE86fE=
        -- Flags: ZONE_KEY
        -- Key tag: 56311
com IN DNSKEY 256 3 RSASHA256 AwEAAbbFc1fjkBCSycht7ah9eeRaltnLDK2sVyoxkjC6zBzm/5
                              SGgfDG/H6XEupT7ctgCvnqexainTIfa8nnBYCOtAec7Gd1vb6E
                              /3SXkgiDaMUJXmdt8E7obtVZqjFlN2QNnTljfMiECn16rZXlvX
                              Ii255T1wFkWtp5+LUCiufsLTeKc9xbQw7y0ucsR+GKz4yEStbY
                              i98fnB5nOzzWhRUclf0=
        -- Flags: ZONE_KEY
        -- Key tag: 39844
com IN DNSKEY 257 3 RSASHA256 AQPDzldNmMvZFX4NcNJ0uEnKDg7tmv/F3MyQR0lpBmVcNcsIsz
                              xNFxsBfKNW9JYCYqpik8366LE7VbIcNRzfp2h9OO8HRl+H+E08
                              zauK8k7evWEmu/6od+2boggPoiEfGNyvNPaSI7FOIroDsnw/ta
                              ggzHRX1Z7SOiOiPWPNIwSUyWOZ79VmcQ1GLkC6NlYvG3HwYmyn
                              Qv6oFwGv/KELSw7ZSdrbTQ0HXvZbqMUI7BaMskmvgm1G7oKZ1Y
                              iF7O9ioVNc0+7ASbqmZN7Z98EGU/Qh2K/BgUe8Hs0XVcdPKrty
                              YnoQHd2ynKPcMMlTEih2/2HDHjRPJ2aywIpKNnv4oPo/
        -- Flags: SEP ZONE_KEY
        -- Key tag: 30909
com IN DS 30909 8 2 e2d3c916f6deeac73294e8268fb5885044a833fc5459588f4a9184cfc41a5766

google.com IN CAA 0 issue "symantec.com"
google.com IN CAA 128 issue "symantec.com"
        -- Flags: critical
google.com IN CAA 129 issue "symantec.com"
        -- Flags: critical 1
google.com IN CAA 22 issue "symantec.com"
        -- Flags: 22

google.com IN CAA 0 issue "symantec.com"
google.com IN CAA 128 issue "symantec.com"
        -- Flags: critical
google.com IN CAA 129 issue "symantec.com"
        -- Flags: critical 1
google.com IN CAA 22 issue "symantec.com"
        -- Flags: 22

fedoraproject.org IN DNSKEY 256 3 RSASHA1
        AwEAAcCWNQWl5pCI3iOOP2r8nStL60Zjb/2JQLQytamVap0L44z0YWftu7pu0hx3cnIM1ejQ
        OsEwbg2/10IyC+38cYqJDXbSdFg1zGztOS5xNz7r9hzSRK5N2jkycdJ/BoByJ4Y+XGpDqfG4
        I97++8sIzSrw60TmGAKTvM9viL3ByeCN
        -- Flags: ZONE_KEY
        -- Key tag: 7725
fedoraproject.org IN DNSKEY 257 3 RSASHA1
        AwEAAdTXJc0joiKGfTvLXi+LXxGpKvPvOoJEst9PR8TCCvXGVp7h3BY3uXLkjckuT0aopCp2
        KF8zHgNgpMK03p1fd94pn9JZSuxfqvKsiYH2KvNOa/655oPj06jRhqAP5grX01Iz4BH411Zh
        GxIQ1BzZtOr1wAazojMJzLUgChRJs8GVt3LU0e6T8z1RQF33Dt9UMHIR5EAsFAqfZ/tsbfJD
        YktGoZi3nFlW7A745+ObM1LNXOWq3FcYPVzhH08Q7/7WpxmzM6/ET8VeqWIsvh8EnZNDNMfJ
        yPbY9B1BOIrFCpE03ALgFMejaBZwmeQaX+D4Duup5xGOmdtCO4GSpM1YH6c=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 16207
fedoraproject.org IN NSEC _openpgpkey.fedoraproject.org ( A NS SOA MX AAAA RRSIG NSEC DNSKEY )
fedoraproject.org IN SOA ns04.fedoraproject.org hostmaster.fedoraproject.org 2454090400 3600 600 2419200 86400
fedoraproject.org IN NS ns04.fedoraproject.org
fedoraproject.org IN NS ns05.fedoraproject.org
fedoraproject.org IN NS ns02.fedoraproject.org
fedoraproject.org IN A 152.19.134.198
fedoraproject.org IN A 209.132.181.15
fedoraproject.org IN A 152.19.134.142
fedoraproject.org IN A 66.35.62.162
fedoraproject.org IN A 67.219.144.68
fedoraproject.org IN A 209.132.181.16
fedoraproject.org IN A 140.211.169.206
fedoraproject.org IN A 6============== /usr/lib/systemd/tests/testdata/test-resolve/fedoraproject.org.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/gandi.net.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/gandi.net.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/google.com~20160131.pkts ==============
7.203.2.67
fedoraproject.org IN A 140.211.169.196
fedoraproject.org IN MX 10 mx1.redhat.com
fedoraproject.org IN MX 20 mx2.redhat.com
fedoraproject.org IN AAAA 2607:f188::dead:beef:cafe:fed1
fedoraproject.org IN AAAA 2610:28:3090:3001:dead:beef:cafe:fed3
fedoraproject.org IN AAAA 2604:1580:fe00:0:dead:beef:cafe:fed1

fedoraproject.org IN DNSKEY 256 3 RSASHA1
        AwEAAcCWNQWl5pCI3iOOP2r8nStL60Zjb/2JQLQytamVap0L44z0YWftu7pu0hx3cnIM1ejQ
        OsEwbg2/10IyC+38cYqJDXbSdFg1zGztOS5xNz7r9hzSRK5N2jkycdJ/BoByJ4Y+XGpDqfG4
        I97++8sIzSrw60TmGAKTvM9viL3ByeCN
        -- Flags: ZONE_KEY
        -- Key tag: 7725
fedoraproject.org IN DNSKEY 257 3 RSASHA1
        AwEAAdTXJc0joiKGfTvLXi+LXxGpKvPvOoJEst9PR8TCCvXGVp7h3BY3uXLkjckuT0aopCp2
        KF8zHgNgpMK03p1fd94pn9JZSuxfqvKsiYH2KvNOa/655oPj06jRhqAP5grX01Iz4BH411Zh
        GxIQ1BzZtOr1wAazojMJzLUgChRJs8GVt3LU0e6T8z1RQF33Dt9UMHIR5EAsFAqfZ/tsbfJD
        YktGoZi3nFlW7A745+ObM1LNXOWq3FcYPVzhH08Q7/7WpxmzM6/ET8VeqWIsvh8EnZNDNMfJ
        yPbY9B1BOIrFCpE03ALgFMejaBZwmeQaX+D4Duup5xGOmdtCO4GSpM1YH6c=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 16207
fedoraproject.org IN NSEC _openpgpkey.fedoraproject.org ( A NS SOA MX AAAA RRSIG NSEC DNSKEY )
fedoraproject.org IN SOA ns04.fedoraproject.org hostmaster.fedoraproject.org 2454090400 3600 600 2419200 86400
fedoraproject.org IN NS ns04.fedoraproject.org
fedoraproject.org IN NS ns05.fedoraproject.org
fedoraproject.org IN NS ns02.fedoraproject.org
fedoraproject.org IN A 152.19.134.198
fedoraproject.org IN A 209.132.181.15
fedoraproject.org IN A 152.19.134.142
fedoraproject.org IN A 66.35.62.162
fedoraproject.org IN A 67.219.144.68
fedoraproject.org IN A 209.132.181.16
fedoraproject.org IN A 140.211.169.206
fedoraproject.org IN A 67.203.2.67
fedoraproject.org IN A 140.211.169.196
fedoraproject.org IN MX 10 mx1.redhat.com
fedoraproject.org IN MX 20 mx2.redhat.com
fedoraproject.org IN AAAA 2607:f188::dead:beef:cafe:fed1
fedoraproject.org IN AAAA 2610:28:3090:3001:dead:beef:cafe:fed3
fedoraproject.org IN AAAA 2604:1580:fe00:0:dead:beef:cafe:fed1

gandi.net IN SOA dns0.gandi.net hostmaster.gandi.net 2016012901 900 900 1209600 1200
gandi.net IN SPF "v=spf1 ip4:217.70.176.0/21 ip4:217.70.186.186/32 ip4:217.70.186.187/32 ip6:2001:4b98:c::/48 ip6:2001:4b98:dc2:43:216:3eff:fe69:f13/128 ip4:217.70.186.186/32 ip6:2001:4b98:dc2:90:217:70:186:186/128 ptr ?all"
gandi.net IN TXT "google-site-verification: OyQ-vUKOBlZ2onEvCpyG7UGmQC1_tahPOUSNqCWYruo"
gandi.net IN TXT "v=spf1 ip4:217.70.176.0/21 ip4:217.70.186.186/32 ip4:217.70.186.187/32 ip6:2001:4b98:c::/48 ip6:2001:4b98:dc2:43:216:3eff:fe69:f13/128 ip4:217.70.186.186/32 ip6:2001:4b98:dc2:90:217:70:186:186/128 ptr ?all"
gandi.net IN MX 10 mail4.gandi.net
gandi.net IN MX 30 mail8.gandi.net
gandi.net IN A 217.70.184.1
gandi.net IN NS dns1.gandi.net
gandi.net IN NS dns4.gandi.net
gandi.net IN NS dns0.gandi.net
gandi.net IN NS dns2.gandi.net
gandi.net IN NS dns3.gandi.net

gandi.net IN SOA dns0.gandi.net hostmaster.gandi.net 2016012901 900 900 1209600 1200
gandi.net IN SPF "v=spf1 ip4:217.70.176.0/21 ip4:217.70.186.186/32 ip4:217.70.186.187/32 ip6:2001:4b98:c::/48 ip6:2001:4b98:dc2:43:216:3eff:fe69:f13/128 ip4:217.70.186.186/32 ip6:2001:4b98:dc2:90:217:70:186:186/128 ptr ?all"
gandi.net IN TXT "google-site-verification: OyQ-vUKOBlZ2onEvCpyG7UGmQC1_tahPOUSNqCWYruo"
gandi.net IN TXT "v=spf1 ip4:217.70.176.0/21 ip4:217.70.186.186/32 ip4:217.70.186.187/32 ip6:2001:4b98:c::/48 ip6:2001:4b98:dc2:43:216:3eff:fe69:f13/128 ip4:217.70.186.186/32 ip6:2001:4b98:dc2:90:217:70:186:186/128 ptr ?all"
gandi.net IN MX 10 mail4.gandi.net
gandi.net IN MX 30 mail8.gandi.net
gandi.net IN A 217.70.184.1
gandi.net IN NS dns1.gandi.net
gandi.net IN NS dns4.gandi.net
gandi.net IN NS dns0.gandi.net
gandi.net IN NS dns2.gandi.net
gandi.net IN NS dns3.gandi.net

google.com IN A 216.58.217.142
google.com IN AAAA 2607:f8b0:4004:80d::200e
google.com IN SOA ns1.google.com dns-admin.google.com 113456877 900 900 1800 60
google.com IN MX 40 alt3.aspmx.l.google.com
google.com IN MX 20 alt1.aspmx.l.google.com
google.com IN MX 50 alt4.aspmx.l.go============== /usr/lib/systemd/tests/testdata/test-resolve/google.com~20160131.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/google.com~20200417.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/google.com~20200417.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts ==============
ogle.com
google.com IN MX 30 alt2.aspmx.l.google.com
google.com IN MX 10 aspmx.l.google.com
google.com IN TXT "v=spf1 include:_spf.google.com ~all"
google.com IN NS ns1.google.com
google.com IN NS ns2.google.com
google.com IN NS ns4.google.com
google.com IN NS ns3.google.com
google.com IN CAA 0 issue "symantec.com"

google.com IN A 216.58.217.142
google.com IN AAAA 2607:f8b0:4004:80d::200e
google.com IN SOA ns1.google.com dns-admin.google.com 113456877 900 900 1800 60
google.com IN MX 40 alt3.aspmx.l.google.com
google.com IN MX 20 alt1.aspmx.l.google.com
google.com IN MX 50 alt4.aspmx.l.google.com
google.com IN MX 30 alt2.aspmx.l.google.com
google.com IN MX 10 aspmx.l.google.com
google.com IN TXT "v=spf1 include:_spf.google.com ~all"
google.com IN NS ns1.google.com
google.com IN NS ns2.google.com
google.com IN NS ns4.google.com
google.com IN NS ns3.google.com
google.com IN CAA 0 issue "symantec.com"

google.com IN AAAA 2a00:1450:4001:808::200e
google.com IN NS ns4.google.com
google.com IN NS ns1.google.com
google.com IN NS ns2.google.com
google.com IN NS ns3.google.com
google.com IN SOA ns1.google.com dns-admin.google.com 307012551 900 900 1800 60
google.com IN A 172.217.16.142

google.com IN AAAA 2a00:1450:4001:808::200e
google.com IN NS ns4.google.com
google.com IN NS ns1.google.com
google.com IN NS ns2.google.com
google.com IN NS ns3.google.com
google.com IN SOA ns1.google.com dns-admin.google.com 307012551 900 900 1800 60
google.com IN A 172.217.16.142

kyhwana.org IN DNSKEY 256 3 RSASHA512 AwEAAd94QUYhtdH3FyT0FlxaV1Og2Fb3ZiWaHQeNfS
                                      snYG2/LYElI0jtIife093V36VsXJZ/8itbnDu8Zww6
                                      jHLMfSvnTQhVjBvcPgAM/Feh/Oyo0/KsYyahEL1Faz
                                      joeNlniHoq6DvUoavMaDa8wlyZaLhlBZysJLASSL4n
                                      aP8zXW4DeWL5ikFxtK3A2efzlBWfcYPkzrE8OC+zNj
                                      MFnTIXMtZLaldAbRwRfwHyA6Ssh2ZnBHxxZfJ6149s
                                      aYpvV4qYKUhN+kBkrzapFURAkMlenmwnppY4cZFXVi
                                      ryPSgdjVWSFqP1fLF5JqRe4ME5trMalmLJ139C2ruB
                                      yQFiR8fdHUs=
        -- Flags: ZONE_KEY
        -- Key tag: 19757
kyhwana.org IN DNSKEY 257 3 RSASHA512 AwEAAb8hxYhZEa27FK2lBMpqJd7MmdQufFQEVlVwKY
                                      xvMcjSqJuX3jc6WqvyRbfeYh50LE+AmEvRN+j52EDX
                                      bYqNsiWKxy2q8xl+ks+CnM9HoZR+qzHdXxpJ8WffMR
                                      g//3bQ/kyEZy456HVM5oW071hJ85N8b0dTKDOsJDgi
                                      oxKhbhdLgp9cplw7yr/JEh0BRKS2qKOq0yDEtVMKah
                                      kj+Zbvk9lL6ZEgI/aRbismzkADjsmA9q7ott0g+Tuk
                                      ctdMbZnQX0UzbgNGomwaHJMPoXUO6Ga3TnnuYgKQcq
                                      V1POs4CVOxJ977OO221seYd1CbRW5ynLdOr9/FatHs
                                      0mo/wBBQ3X0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 15141
kyhwana.org IN NSEC 2013.leopard._domainkey.kyhwana.org ( A NS SOA MX TXT AAAA SSHFP RRSIG NSEC DNSKEY SPF )
kyhwana.org IN SOA ns1.kyhwana.org kyhwana.kyhwana.org 2022012206 172800 180 2419200 60
kyhwana.org IN NS ns1.linode.com
kyhwana.org IN NS ns2.kyhwana.nz
kyhwana.org IN NS ns2.linode.com
kyhwana.org IN NS ns3.linode.com
kyhwana.org IN NS ns1.kyhwana.org
kyhwana.org IN NS ns4.linode.com
kyhwana.org IN NS ns5.linode.com
kyhwana.org IN A 173.255.206.137
kyhwana.org IN MX 1 kyhwana.org
kyhwana.org IN TXT "v=spf1 mx a:ttr.kyhwana.org -all"
kyhwana.org IN TXT "keybase-site-verification=JxTlr_mCOdD6pInpVJ5FMN9VYwloExaEoUUTNUuPxhk"
kyhwana.org IN AAAA 2600:3c00::f03c:91ff:fe96:2426
kyhwana.org IN SSHFP RSA     SHA-256 909e1584a4c817bffb78fd1a574fc2080bfc4ccff28848ce798e544cd7a59aad
kyhwana.org IN SSHFP DSA     SHA-1   4e83725f236f919529a97ef3669306fdb667ee7a
kyhwana.org IN SSHFP DSA     SHA-256 ff9c6fea1b73525fbbe91a2311dd7ca43dc7ace8903bc63e7429de98be5bc242
kyhwana.org IN SSHFP ECDSA   SHA-1   957cae0cf455661662a674cdafb0dcb3c4ddfaeb
kyhwana.org IN SSHFP ECDSA   SHA-256 f250075c0e29c3871e7============== /usr/lib/systemd/tests/testdata/test-resolve/kyhwana.org.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/michigan.gov~20200417.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/michigan.gov~20200417.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/org~20200417.pkts ==============
b3adaddf03c98beb68329e35c8724a45ec2319eff49fe
kyhwana.org IN SSHFP RSA     SHA-1   7694cea4b089859d68ed84abe3517e37833f0545
kyhwana.org IN SPF "v=spf1 mx a:ttr.kyhwana.org -all"

kyhwana.org IN DNSKEY 256 3 RSASHA512 AwEAAd94QUYhtdH3FyT0FlxaV1Og2Fb3ZiWaHQeNfS
                                      snYG2/LYElI0jtIife093V36VsXJZ/8itbnDu8Zww6
                                      jHLMfSvnTQhVjBvcPgAM/Feh/Oyo0/KsYyahEL1Faz
                                      joeNlniHoq6DvUoavMaDa8wlyZaLhlBZysJLASSL4n
                                      aP8zXW4DeWL5ikFxtK3A2efzlBWfcYPkzrE8OC+zNj
                                      MFnTIXMtZLaldAbRwRfwHyA6Ssh2ZnBHxxZfJ6149s
                                      aYpvV4qYKUhN+kBkrzapFURAkMlenmwnppY4cZFXVi
                                      ryPSgdjVWSFqP1fLF5JqRe4ME5trMalmLJ139C2ruB
                                      yQFiR8fdHUs=
        -- Flags: ZONE_KEY
        -- Key tag: 19757
kyhwana.org IN DNSKEY 257 3 RSASHA512 AwEAAb8hxYhZEa27FK2lBMpqJd7MmdQufFQEVlVwKY
                                      xvMcjSqJuX3jc6WqvyRbfeYh50LE+AmEvRN+j52EDX
                                      bYqNsiWKxy2q8xl+ks+CnM9HoZR+qzHdXxpJ8WffMR
                                      g//3bQ/kyEZy456HVM5oW071hJ85N8b0dTKDOsJDgi
                                      oxKhbhdLgp9cplw7yr/JEh0BRKS2qKOq0yDEtVMKah
                                      kj+Zbvk9lL6ZEgI/aRbismzkADjsmA9q7ott0g+Tuk
                                      ctdMbZnQX0UzbgNGomwaHJMPoXUO6Ga3TnnuYgKQcq
                                      V1POs4CVOxJ977OO221seYd1CbRW5ynLdOr9/FatHs
                                      0mo/wBBQ3X0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 15141
kyhwana.org IN NSEC 2013.leopard._domainkey.kyhwana.org ( A NS SOA MX TXT AAAA SSHFP RRSIG NSEC DNSKEY SPF )
kyhwana.org IN SOA ns1.kyhwana.org kyhwana.kyhwana.org 2022012206 172800 180 2419200 60
kyhwana.org IN NS ns1.linode.com
kyhwana.org IN NS ns2.kyhwana.nz
kyhwana.org IN NS ns2.linode.com
kyhwana.org IN NS ns3.linode.com
kyhwana.org IN NS ns1.kyhwana.org
kyhwana.org IN NS ns4.linode.com
kyhwana.org IN NS ns5.linode.com
kyhwana.org IN A 173.255.206.137
kyhwana.org IN MX 1 kyhwana.org
kyhwana.org IN TXT "v=spf1 mx a:ttr.kyhwana.org -all"
kyhwana.org IN TXT "keybase-site-verification=JxTlr_mCOdD6pInpVJ5FMN9VYwloExaEoUUTNUuPxhk"
kyhwana.org IN AAAA 2600:3c00::f03c:91ff:fe96:2426
kyhwana.org IN SSHFP RSA     SHA-256 909e1584a4c817bffb78fd1a574fc2080bfc4ccff28848ce798e544cd7a59aad
kyhwana.org IN SSHFP DSA     SHA-1   4e83725f236f919529a97ef3669306fdb667ee7a
kyhwana.org IN SSHFP DSA     SHA-256 ff9c6fea1b73525fbbe91a2311dd7ca43dc7ace8903bc63e7429de98be5bc242
kyhwana.org IN SSHFP ECDSA   SHA-1   957cae0cf455661662a674cdafb0dcb3c4ddfaeb
kyhwana.org IN SSHFP ECDSA   SHA-256 f250075c0e29c3871e7b3adaddf03c98beb68329e35c8724a45ec2319eff49fe
kyhwana.org IN SSHFP RSA     SHA-1   7694cea4b089859d68ed84abe3517e37833f0545
kyhwana.org IN SPF "v=spf1 mx a:ttr.kyhwana.org -all"

michigan.gov IN SOA a1-35.akam.net administrator.state.mi.us 1562011586 14400 3600 32400 3600
michigan.gov IN A 92.123.252.218

michigan.gov IN SOA a1-35.akam.net administrator.state.mi.us 1562011586 14400 3600 32400 3600
michigan.gov IN A 92.123.252.218

org IN DNSKEY 256 3 RSASHA1-NSEC3-SHA1 AwEAAcLPVEcg0hFBheXQfQOqqLiRgckk69o2KTAsq
                                       3lNRY0c9mnEjzZDGsGmXNy2EQ6yelkIYYus7KLor2
                                       Fzx59hEqcM82zqkdHV6hXvZyjxxSHG3nl8xQS6gF8
                                       mdIYouDTWWhTInfjSKoIeDokHq3S67EjSngV7/wVC
                                       MTbIamS0NF4H
        -- Flags: ZONE_KEY
        -- Key tag: 37022
org IN DNSKEY 256 3 RSASHA1-NSEC3-SHA1 AwEAAeDsADaJg3/dnppzytgK+V0cnEE89Uhn4X5Ci
                                       hDr1g4Xe/CawmO3vSLURrMr9n7XbBUf7Fu26z8TyH
                                       cMrBIwwigQz891VPQNZc5spPOsQcz43KGQVmbl0ag
                                       f2TJFZihBGsuG895Q9kzJ1ls7TRpTXQYtzrdkJUxy
                                       +3xQzbNrYsIX
        -- Flags: ZONE_KEY
        -- Key tag: 27074
org IN DNS============== /usr/lib/systemd/tests/testdata/test-resolve/org~20200417.pkts canonical ==============
KEY 257 3 RSASHA1-NSEC3-SHA1 AwEAAZTjbIO5kIpxWUtyXc8avsKyHIIZ+LjC2Dv8n
                                       aO+Tz6X2fqzDC1bdq7HlZwtkaqTkMVVJ+8gE9FIre
                                       GJ4c8G1GdbjQgbP1OyYIG7OHTc4hv5T2NlyWr6k6Q
                                       Fz98Q4zwFIGTFVvwBhmrMDYsOTtXakK6QwHovA1+8
                                       3BsUACxlidpwB0hQacbD6x+I2RCDzYuTzj64Jv0/9
                                       XsX6AYV3ebcgn4hL1jIR2eJYyXlrAoWxdzxcW//5y
                                       eL5RVWuhRxejmnSVnCuxkfS4AQ485KH2tpdbWcCop
                                       LJZs6tw8q3jWcpTGzdh/v3xdYfNpQNcPImFlxAun3
                                       BtORPA2r8ti6MNoJEHU=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 9795
org IN DNSKEY 257 3 RSASHA1-NSEC3-SHA1 AwEAAcMnWBKLuvG/LwnPVykcmpvnntwxfshHlHRhl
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

org IN DNSKEY 256 3 RSASHA1-NSEC3-SHA1 AwEAAcLPVEcg0hFBheXQfQOqqLiRgckk69o2KTAsq
                                       3lNRY0c9mnEjzZDGsGmXNy2EQ6yelkIYYus7KLor2
                                       Fzx59hEqcM82zqkdHV6hXvZyjxxSHG3nl8xQS6gF8
                                       mdIYouDTWWhTInfjSKoIeDokHq3S67EjSngV7/wVC
                                       MTbIamS0NF4H
        -- Flags: ZONE_KEY
        -- Key tag: 37022
org IN DNSKEY 256 3 RSASHA1-NSEC3-SHA1 AwEAAeDsADaJg3/dnppzytgK+V0cnEE89Uhn4X5Ci
                                       hDr1g4Xe/CawmO3vSLURrMr9n7XbBUf7Fu26z8TyH
                                       cMrBIwwigQz891VPQNZc5spPOsQcz43KGQVmbl0ag
                                       f2TJFZihBGsuG895Q9kzJ1ls7TRpTXQYtzrdkJUxy
                                       +3xQzbNrYsIX
        -- Flags: ZONE_KEY
        -- Key tag: 27074
org IN DNSKEY 257 3 RSASHA1-NSEC3-SHA1 AwEAAZTjbIO5kIpxWUtyXc8avsKyHIIZ+LjC2Dv8n
                                       aO+Tz6X2fqzDC1bdq7HlZwtkaqTkMVVJ+8gE9FIre
                                       GJ4c8G1GdbjQgbP1OyYIG7OHTc4hv5T2NlyWr6k6Q
                                       Fz98Q4zwFIGTFVvwBhmrMDYsOTtXakK6QwHovA1+8
                                       3BsUACxlidpwB0hQacbD6x+I2RCDzYuTzj64Jv0/9
                                       XsX6AYV3ebcgn4hL1jIR2eJYyXlrAoWxdzxcW//5y
                                       eL5RVWuhRxejmnSVnCuxkfS4AQ485KH2tpdbWcCop
                                       LJZs6tw8q3jWcpTGzdh/v3xdYfNpQNcPImFlxAun3
                                       BtORPA2r8ti6MNoJEHU=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 9795
org IN DNSKEY 257 3 RSASHA1-NSEC3-SHA1 AwEAAcMnWBKLuvG/LwnPVykcmpvnntwxfshHlHRhl
                                       Y0F3oz8AMcuF8gw9McCw+BoC2YxWaiTpNPuxjSNhU
                                       lBtcJmcdkz3/r7PIn0oDf14ept1Y9pdPh8SbIBIWx
                                       50ZPfVRlj8oQXv2Y6yKiQik7bi3MT37zMRU2kw2oy
                                       3cgrsGAzGN4s/C6SFYon5N1Q2O4hGDbeOq538kATO
                                       y0GFELjuauV9guX/431msYu4Rgb5lLuQ3Mx5FSIxX
                                       pI/RaAn2mhM4nEZ/5IeRPKZVGydcuLBS8GZlxW4qb
                                       b8MgRZ8bwMg0pqWRHmhirGmJIt3UuzvN1pSFBfX7y
                ============== /usr/lib/systemd/tests/testdata/test-resolve/root.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/root.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/sw1a1aa-sw1a2aa-sw1a2ab-sw1a2ac.find.me.uk.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts ==============
                       sI9PPhSnwXCNDXk0kk0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 17883
org IN DS 17883 7 1 38c5cf93b369c7557e0515faaa57060f1bfb12c1
org IN DS 17883 7 2 d889cad790f01979e860d6627b58f85ab554e0e491fe06515f35548d1eb4e6ee
org IN DS 9795 7 1 364dfab3daf254cab477b5675b10766ddaa24982
org IN DS 9795 7 2 3922b31b6f3a4ea92b19eb7b52120f031fd8e05ff0b03bafcf9f891bfe7ff8e5

. IN DNSKEY 257 3 RSASHA256 AwEAAagAIKlVZrpC6Ia7gEzahOR+9W29euxhJhVVLOyQbSEW0O8g
                            cCjFFVQUTf6v58fLjwBd0YI0EzrAcQqBGCzh/RStIoO8g0NfnfL2
                            MTJRkxoXbfDaUeVPQuYEhg37NZWAJQ9VnMVDxP/VHL496M/QZxkj
                            f5/Efucp2gaDX6RS6CXpoY68LsvPVjR0ZSwzz1apAzvN9dlzEheX
                            7ICJBBtuA6G3LQpzW5hOA2hzCTMjJPJ8LbqF6dsV6DoBQzgul0sG
                            IcGOYl7OyQdXfZ57relSQageu+ipAdTTJ25AsRTAoub8ONGcLmqr
                            AmRLKBP1dfwhYB4N7knNnulqQxA+Uk1ihz0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 19036
. IN DNSKEY 256 3 RSASHA256 AwEAAbr/RV0stAWYbmKOldjShp4AOQGOyY3ATI1NUpP4X1qBs6ls
                            Xpc+1ABgv6zkg02IktjZrHnmD0HsElu3wqXMrT5KL1W7Spmg0Pou
                            9WZ8QttdTKXwrVXrASsaGI2z/pLBSnK8EdzqUrTVxY4TEGZtxV51
                            9isM06CCMihxTn5cfFBF
        -- Flags: ZONE_KEY
        -- Key tag: 54549
. IN NSEC aaa ( NS SOA RRSIG NSEC DNSKEY )
. IN SOA a.root-servers.net nstld.verisign-grs.com 2016020101 1800 900 604800 86400
. IN NS d.root-servers.net
. IN NS i.root-servers.net
. IN NS a.root-servers.net
. IN NS l.root-servers.net
. IN NS f.root-servers.net
. IN NS b.root-servers.net
. IN NS h.root-servers.net
. IN NS k.root-servers.net
. IN NS m.root-servers.net
. IN NS c.root-servers.net
. IN NS e.root-servers.net
. IN NS j.root-servers.net
. IN NS g.root-servers.net

. IN DNSKEY 257 3 RSASHA256 AwEAAagAIKlVZrpC6Ia7gEzahOR+9W29euxhJhVVLOyQbSEW0O8g
                            cCjFFVQUTf6v58fLjwBd0YI0EzrAcQqBGCzh/RStIoO8g0NfnfL2
                            MTJRkxoXbfDaUeVPQuYEhg37NZWAJQ9VnMVDxP/VHL496M/QZxkj
                            f5/Efucp2gaDX6RS6CXpoY68LsvPVjR0ZSwzz1apAzvN9dlzEheX
                            7ICJBBtuA6G3LQpzW5hOA2hzCTMjJPJ8LbqF6dsV6DoBQzgul0sG
                            IcGOYl7OyQdXfZ57relSQageu+ipAdTTJ25AsRTAoub8ONGcLmqr
                            AmRLKBP1dfwhYB4N7knNnulqQxA+Uk1ihz0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 19036
. IN DNSKEY 256 3 RSASHA256 AwEAAbr/RV0stAWYbmKOldjShp4AOQGOyY3ATI1NUpP4X1qBs6ls
                            Xpc+1ABgv6zkg02IktjZrHnmD0HsElu3wqXMrT5KL1W7Spmg0Pou
                            9WZ8QttdTKXwrVXrASsaGI2z/pLBSnK8EdzqUrTVxY4TEGZtxV51
                            9isM06CCMihxTn5cfFBF
        -- Flags: ZONE_KEY
        -- Key tag: 54549
. IN NSEC aaa ( NS SOA RRSIG NSEC DNSKEY )
. IN SOA a.root-servers.net nstld.verisign-grs.com 2016020101 1800 900 604800 86400
. IN NS d.root-servers.net
. IN NS i.root-servers.net
. IN NS a.root-servers.net
. IN NS l.root-servers.net
. IN NS f.root-servers.net
. IN NS b.root-servers.net
. IN NS h.root-servers.net
. IN NS k.root-servers.net
. IN NS m.root-servers.net
. IN NS c.root-servers.net
. IN NS e.root-servers.net
. IN NS j.root-servers.net
. IN NS g.root-servers.net

SW1A1AA.find.me.uk IN LOC 51 30 3.637 N 0 8 29.624 W 0.00m 0.00m 0.00m 0.00m
SW1A2AA.find.me.uk IN LOC 51 30 12.748 N 0 7 39.611 W 0.00m 0.00m 0.00m 0.00m
SW1A2AB.find.me.uk IN LOC 51 30 12.240 N 0 7 40.254 W 0.00m 0.00m 0.00m 0.00m
SW1A2AC.find.me.uk IN AAAA 2001:8b0:0:30::51bb:1e51
SW1A2AC.find.me.uk IN MX 20 find.me.uk.incoming-mail.co.uk
SW1A2AC.find.me.uk IN A 81.187.30.81

SW1A1AA.find.me.uk IN LOC 51 30 3.637 N 0 8 29.624 W 0.00m 0.00m 0.00m 0.00m
SW1A2AA.find.me.uk IN LOC 51 30 12.748 N 0 7 39.611 W 0.00m 0.00m 0.00m 0.00m
SW1A2AB.find.me.uk IN LOC 51 30 12.240 N 0 7 40.254 W 0.00m 0.00m 0.00m 0.00m
SW1A2AC.find.me.uk IN AAAA 2001:8b0:0:30::51bb:1e51
SW1A2AC.find.me.uk IN MX 20 find.me.uk.incoming-mail.co.uk
SW1A2AC.find.me.uk IN A 81.187.30.81

teamits.com IN TXT "v=spf1 ip4:173.165.105.42 ip4:74.122.194.17 ip4:74.122.1============== /usr/lib/systemd/tests/testdata/test-resolve/teamits.com.pkts canonical ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/vdwaa.nl~20200417.pkts ==============
============== /usr/lib/systemd/tests/testdata/test-resolve/vdwaa.nl~20200417.pkts canonical ==============
94.11 ip4:74.122.194.15 ip6:2607:ff50:0:4c::2:1 ?ip4:192.67.9.0/24 ?ip4:208.65.144.0/21 ?ip4:208.81.64.0/21 ?include:mxlogic.net ?include:spf.myconnectwise.net -all"
teamits.com IN TXT "spf2.0/mfrom ip4:173.165.105.42 ip4:74.122.194.17 ip4:74.122.194.11 ip4:74.122.194.15 ip6:2607:ff50:0:4c::2:1 ?ip4:192.67.9.0/24 ?ip4:208.65.144.0/21 ?ip4:208.81.64.0/21 ?include:mxlogic.net ?include:spf.myconnectwise.net -all"
teamits.com IN A 74.122.194.100
teamits.com IN MX 20 itsmailguard.mx2.fusemail.net
teamits.com IN MX 30 itsmailguard.mx3.fusemail.net
teamits.com IN MX 10 itsmailguard.mx1.fusemail.net
teamits.com IN AAAA 2607:ff50:0:4c::2:1
teamits.com IN SOA ns10.teamits.net support.teamits.com 4204 43200 600 2419200 3600
teamits.com IN NS ns12.teamits.net
teamits.com IN NS ns11.teamits.net
teamits.com IN NS ns10.teamits.net

teamits.com IN TXT "v=spf1 ip4:173.165.105.42 ip4:74.122.194.17 ip4:74.122.194.11 ip4:74.122.194.15 ip6:2607:ff50:0:4c::2:1 ?ip4:192.67.9.0/24 ?ip4:208.65.144.0/21 ?ip4:208.81.64.0/21 ?include:mxlogic.net ?include:spf.myconnectwise.net -all"
teamits.com IN TXT "spf2.0/mfrom ip4:173.165.105.42 ip4:74.122.194.17 ip4:74.122.194.11 ip4:74.122.194.15 ip6:2607:ff50:0:4c::2:1 ?ip4:192.67.9.0/24 ?ip4:208.65.144.0/21 ?ip4:208.81.64.0/21 ?include:mxlogic.net ?include:spf.myconnectwise.net -all"
teamits.com IN A 74.122.194.100
teamits.com IN MX 20 itsmailguard.mx2.fusemail.net
teamits.com IN MX 30 itsmailguard.mx3.fusemail.net
teamits.com IN MX 10 itsmailguard.mx1.fusemail.net
teamits.com IN AAAA 2607:ff50:0:4c::2:1
teamits.com IN SOA ns10.teamits.net support.teamits.com 4204 43200 600 2419200 3600
teamits.com IN NS ns12.teamits.net
teamits.com IN NS ns11.teamits.net
teamits.com IN NS ns10.teamits.net

vdwaa.nl IN DNSKEY 256 3 RSASHA256 AwEAAa4QEzj6tmL9fdxHCqT7THwjHXmKRJSrmpk7QapVg
                                   YvT2Bapl+Ay9NsqNslAAQilvmX4eO9K8xrPNmuYu+3+Ok
                                   iz2WcifKgQq6w2B2SeKvMhGn9MfS6FA4ezfXjc+hXq/8U
                                   B0NnvmUUv3MXGPwa4j6S6F6ZeUwWSon2MVs9wewAj
        -- Flags: ZONE_KEY
        -- Key tag: 31065
vdwaa.nl IN DNSKEY 257 3 RSASHA256 AwEAAYUtMflxncVHVctblBCW5Y16YXydP2D5hZ1iLmcbg
                                   ZUapK2vq4J+RvnLclRXu96xqBd/OIfqSG84N4zljUF0mG
                                   XTjQF7mH+P0bWsq35hGOm4AYddjxdYFtrpFlHi4JYyjZw
                                   aut6HpTZqvykZIuVQ9DlG7yCA5zl/0J4YlgGchpMBfq+d
                                   HmC9DolWXVI3I59VxhBZxbKAjn8BcqfX4payOfkFsD5kG
                                   ExGUF9nPIUQ1dG1CU5k5eyxRuMRp8IsHhTQrcoMKpySlx
                                   ZyKtiUN0CLXMe5U2wSGTLIVSG2sp8gZlx8dJq519mny3z
                                   qULSs726PJZLa4ID0lgz/+w1gb0U8DK0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 39775
vdwaa.nl IN NSEC vdwaa.nl ( A NS SOA MX TXT RRSIG NSEC DNSKEY CAA )
vdwaa.nl IN TXT "google-site-verification=IKMuXyhaByD9wnDrOEtMPf4VHQFU29f991XyInlWkRU"
vdwaa.nl IN NS nszero1.axc.nl
vdwaa.nl IN NS nszero2.axc.nl
vdwaa.nl IN SOA nszero1.axc.nl hostmaster.vdwaa.nl 2020041601 14400 3600 1209600 86400
vdwaa.nl IN A 95.216.147.220
vdwaa.nl IN CAA 128 issue "letsencrypt.org"
        -- Flags: critical
vdwaa.nl IN MX 10 ASPMX.L.GOOGLE.COM
vdwaa.nl IN MX 30 ASPMX5.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX4.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX3.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX2.GOOGLEMAIL.COM
vdwaa.nl IN MX 20 ALT2.ASPMX.L.GOOGLE.COM
vdwaa.nl IN MX 20 ALT1.ASPMX.L.GOOGLE.COM

vdwaa.nl IN DNSKEY 256 3 RSASHA256 AwEAAa4QEzj6tmL9fdxHCqT7THwjHXmKRJSrmpk7QapVg
                                   YvT2Bapl+Ay9NsqNslAAQilvmX4eO9K8xrPNmuYu+3+Ok
                                   iz2WcifKgQq6w2B2SeKvMhGn9MfS6FA4ezfXjc+hXq/8U
                                   B0NnvmUUv3MXGPwa4j6S6F6ZeUwWSon2MVs9wewAj
        -- Flags: ZONE_KEY
        -- Key tag: 31065
vdwaa.nl IN DNSKEY 257 3 RSASHA256 AwEAAYUtMflxncVHVctblBCW5Y16YXydP2D5hZ1iLmcbg
                                   ZUapK2vq4J+RvnLclRXu96xqBd/OIfqSG84N4zljUF0mG
                                   XTjQF7mH+P0bWsq35hGOm4AYddjxdYFtrpFlHi4JYy============== /usr/lib/systemd/tests/testdata/test-resolve/zbyszek@fedoraproject.org.pkts ==============
jZw
                                   aut6HpTZqvykZIuVQ9DlG7yCA5zl/0J4YlgGchpMBfq+d
                                   HmC9DolWXVI3I59VxhBZxbKAjn8BcqfX4payOfkFsD5kG
                                   ExGUF9nPIUQ1dG1CU5k5eyxRuMRp8IsHhTQrcoMKpySlx
                                   ZyKtiUN0CLXMe5U2wSGTLIVSG2sp8gZlx8dJq519mny3z
                                   qULSs726PJZLa4ID0lgz/+w1gb0U8DK0=
        -- Flags: SEP ZONE_KEY
        -- Key tag: 39775
vdwaa.nl IN NSEC vdwaa.nl ( A NS SOA MX TXT RRSIG NSEC DNSKEY CAA )
vdwaa.nl IN TXT "google-site-verification=IKMuXyhaByD9wnDrOEtMPf4VHQFU29f991XyInlWkRU"
vdwaa.nl IN NS nszero1.axc.nl
vdwaa.nl IN NS nszero2.axc.nl
vdwaa.nl IN SOA nszero1.axc.nl hostmaster.vdwaa.nl 2020041601 14400 3600 1209600 86400
vdwaa.nl IN A 95.216.147.220
vdwaa.nl IN CAA 128 issue "letsencrypt.org"
        -- Flags: critical
vdwaa.nl IN MX 10 ASPMX.L.GOOGLE.COM
vdwaa.nl IN MX 30 ASPMX5.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX4.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX3.GOOGLEMAIL.COM
vdwaa.nl IN MX 30 ASPMX2.GOOGLEMAIL.COM
vdwaa.nl IN MX 20 ALT2.ASPMX.L.GOOGLE.COM
vdwaa.nl IN MX 20 ALT1.ASPMX.L.GOOGLE.COM

d08ee310438ca124a6149ea5cc21b6313b390dce485576eff96f8722._openpgpkey.fedoraproject.org IN NSEC d0923c4576bcb8b053c6250bac5dabdaaccdaaf986e31a7dacf92dca._openpgpkey.fedoraproject.org ( RRSIG NSEC OPENPGPKEY )
d08ee310438ca124a6149ea5cc21b6313b390dce485576eff96f8722._openpgpkey.fedoraproject.org IN OPENPGPKEY
        mQINBFBHPMsBEACeInGYJCb+7TurKfb6wGyTottCDtiSJB310i37/6ZYoeIay/5soJjlMyfM
        FQ9T2XNT/0LM6gTa0MpC1st9LnzYTMsT6tzRly1D1UbVI6xw0g0vE5y2Cjk3xUwAynCsSsgg
        5KrjdYWRqLSTZ3zEABm/gNg6OgA5l6QU+geXcQ9+P285WoUuj0j7HN6T217Bd+RcVxNWOMxs
        qx+b0rjWa8db1KiwM95wddCwzMPB2S/6IswD1P8nVfGnkgp7pfoTyMuDkVU6hmO5RHq9M26e
        NoQ4sJZuXe5YjODnjgxkKKilFLY8hUkjwa1VPrx4QnTwzIn16JlUO03At9tpe+9SnShDV0cB
        lHxo3DhnHmCPWJ0HquLGpdDVi8d9tn0nlit96z9Svb9ii6Uq/J8zR1Bp+hxCMN/ON1c4U+cf
        1jfADPO5c3KV89y5wvvQvzjTjuzVolR4ZZmkNSql+4vspo94JrssymEv9WWiMJyOjN50QhLb
        gmWiuzYjodZiL0CTB4MAC+hTrDZrZfyAnbAttBLfNWd/jcdK+AGVRXtqU997sZPzj8z3b7v2
        N5YJqgm2aQTiDehtHtHDJ8rKh7kcsssnhzzoZluTKl96JHgllFWUC6sedAFVxHDmb7cxb+Sr
        0krwbt22is+41gPCuoz1MRKwQYQPTYgcCzX/PzyOHj6KEYZCIQARAQABtDBaYmlnbmlldyBK
        xJlkcnplamV3c2tpLVN6bWVrIDx6YnlzemVrQGluLndhdy5wbD6JAjgEEwECACIFAlBHPMsC
        GwMGCwkIBwMCBhUIAgkKCwQWAgMBAh4BAheAAAoJEMVMozbP61V+T80QAIHvIeDdKKrqiN98
        ob+aNe4McpqXWgiLoDMWaxQ7R8K+2UiaHMn2J6abhKidvUr7mnixkyBZaRxi1JiT8uzX4HTQ
        3B/UVJgf2QiRHRvZpdSVn7O7OF0u4SqH6BEw5UaA30hMWtgz7m6aXSAN1aitd4efgKjBYKtf
        sHJ63HhFrpJyIyOGg0eLGObXJxjW04cUbzPoCoNuFcpphzW3WhdaJ5PXblfjNxWxKzwvAzRh
        evDjrrKU4jARNAIkLUMi4gUoC+7th6ATGWjYV8iOvju1cLExn8ktYMZl+BhbkYiRMddMZaZ/
        nY2T2SqQ8kkEXJyY6SNtd/BWuCPyt0RlTgPSK4SK9JGArVJ/PSXJrn53JUl1MUc4/75JE2KE
        BPkN4jQpeshlPfm0mzo/+opyi6iyVnPTZT7m7r9P7Vxc18J+IlPdfl0ws0YPnR+0oUvo370z
        oNqqhJ9aNU+5d4VCPUHVIvEWEF3MHuXHKq0mnnI/4jJMvZn30+okZZfYABYXkMZVTA0XprkI
        xZm38X9s/uw886xvMqPh8fhqpVdTHD5/2h8ahkMMG1zKs6W6gCfM7gYh+BT37Ce1szo/7RHt
        bvYq5BTwcWXhpSKzywluRe6rYUPJ0MCZ17Jk6AXStD1aRYS6rCykryRL0OvMz/4Gd8f+dcQj
        g5Si23mAj8VJtyrX1MaXuQINBFBHPMsBEACtDR2e2G4uL/MKtDsJu3cwQFlK9kmGEX4UqePB
        c29xn1BTfU6o1Y4pAXRoLrGvXuVruOwznNdkpjF8kb1BpO/li8qNU6LKyv2n9Hyg0bxRQA24
        TVC4bF4mfdqaGGYLqxe3iXI/TRmhsmiSg7WoEWxj0NEaEjydTAieT4kz2ASCYtnzhGM8iS2T
        e+scUXYcGNyE2nPjiacJGiLeKiOj21+j6sICTrKX8TAcXSU7btPEy2IIocxBoxZeOfp0rNw4
        293cLVu0kEasB4h43lE1Uax7JYX1q9LC4TkqLaLDa3YyDGvK2FOPNNIrsKcoYG6Y43DcmaSP
        ZCJ1ApVvoxPct7UI+EYy9VBu3wwY0obRadweXSNgscZZNvExZgdjRXJypv8A9A+nvc2xBMWw
        /9fAlHzrpjds+3Z2RxbGC4Qav/sdP0WqQZ8xo5U2YPxBSHwWCjSxvQWcoDLLOgMlB05oheR2
        g1VDk4QA+AXDwmxurpvJLh/fyX3mi7nPVUynTLV/UeWaXbZneh+mT3Lc1ZVYnntSoZv7aYQq
        nA+a2ajm08lVMmpb5v8L7ZiadvW2xptVATlWI1DeBTyNwZYyx7GuUsfFTSyQJixtjuWim0ac
        pqNUp8z6TgXj02HtRfk9SwzvBCgJT5mWoGlSu04FR/0pn5ReVCM8RSb6/HOROnrfswGeGQAR
        AQABiQIfBBgBAgAJBQJQRzzLAhsMAAoJEMVMozbP61V+qg8P/1BuLn6+bVgDdye37GV4kXSV
        xB5SQZj8ElwTj+daWq8ZEIoZ0ySyRz2uC7Haeh5XulF1hj13A============== /usr/lib/systemd/tests/testdata/test-resolve/zbyszek@fedoraproject.org.pkts canonical ==============
YfM4Ary9Whx9hCQ98D4+JK5
        eiagBuSpIApCkQk+jj44q7VKLanyZV0kWRNBSfr0TnE6GoBSL1gTjpsqt/mUR2R5zgCE59Ex
        4HHBwvosIcXgGopbPGNtX9S4Rm7f2wWOSdXGc6pfnuFsVtkbk8z+uITyK3WX+jHiW5JRgyHW
        aFyYqwDjds8q0LkmIL80scPa3sEl9QzfT7+7xqcviKfemg6XgCwYmSOhPHSK/E6MIC6Wb4QY
        6H3ixCuMfaic6AsB4sH4vFPoPnJWmIGmQlU3L1UJz4VNvzCaClaxWPa5nZZAWyFRMof4VtO2
        Q1LTZa6NQbGNFRRLPDBXpcOqCNicjZjSaHO9Zxp/V+9W9GgH6u7i/eAnxifwUFvN0BfkwbDn
        p4BNyvyA+fpZ4oPWInygfP1P/fvALssBvJjo/q6eZ4b5O11Ut/13JzO4IYNISK8uKnt5AbU9
        YUnSKClg1MtTRlBCD3v+UYy102F7p8rJnVTHelfgmjP9UPhP7AUwZ0UQYq9QypNeoRvR4GjL
        /3Yz53yHFeYaN/lBglm4jNQOmHTQSibvz8lx8ALGbLxTaUr8j+UG4Gu2z3tFpYo0NHq9Ahd8
        L7JVIsbKtcoP

d08ee310438ca124a6149ea5cc21b6313b390dce485576eff96f8722._openpgpkey.fedoraproject.org IN NSEC d0923c4576bcb8b053c6250bac5dabdaaccdaaf986e31a7dacf92dca._openpgpkey.fedoraproject.org ( RRSIG NSEC OPENPGPKEY )
d08ee310438ca124a6149ea5cc21b6313b390dce485576eff96f8722._openpgpkey.fedoraproject.org IN OPENPGPKEY
        mQINBFBHPMsBEACeInGYJCb+7TurKfb6wGyTottCDtiSJB310i37/6ZYoeIay/5soJjlMyfM
        FQ9T2XNT/0LM6gTa0MpC1st9LnzYTMsT6tzRly1D1UbVI6xw0g0vE5y2Cjk3xUwAynCsSsgg
        5KrjdYWRqLSTZ3zEABm/gNg6OgA5l6QU+geXcQ9+P285WoUuj0j7HN6T217Bd+RcVxNWOMxs
        qx+b0rjWa8db1KiwM95wddCwzMPB2S/6IswD1P8nVfGnkgp7pfoTyMuDkVU6hmO5RHq9M26e
        NoQ4sJZuXe5YjODnjgxkKKilFLY8hUkjwa1VPrx4QnTwzIn16JlUO03At9tpe+9SnShDV0cB
        lHxo3DhnHmCPWJ0HquLGpdDVi8d9tn0nlit96z9Svb9ii6Uq/J8zR1Bp+hxCMN/ON1c4U+cf
        1jfADPO5c3KV89y5wvvQvzjTjuzVolR4ZZmkNSql+4vspo94JrssymEv9WWiMJyOjN50QhLb
        gmWiuzYjodZiL0CTB4MAC+hTrDZrZfyAnbAttBLfNWd/jcdK+AGVRXtqU997sZPzj8z3b7v2
        N5YJqgm2aQTiDehtHtHDJ8rKh7kcsssnhzzoZluTKl96JHgllFWUC6sedAFVxHDmb7cxb+Sr
        0krwbt22is+41gPCuoz1MRKwQYQPTYgcCzX/PzyOHj6KEYZCIQARAQABtDBaYmlnbmlldyBK
        xJlkcnplamV3c2tpLVN6bWVrIDx6YnlzemVrQGluLndhdy5wbD6JAjgEEwECACIFAlBHPMsC
        GwMGCwkIBwMCBhUIAgkKCwQWAgMBAh4BAheAAAoJEMVMozbP61V+T80QAIHvIeDdKKrqiN98
        ob+aNe4McpqXWgiLoDMWaxQ7R8K+2UiaHMn2J6abhKidvUr7mnixkyBZaRxi1JiT8uzX4HTQ
        3B/UVJgf2QiRHRvZpdSVn7O7OF0u4SqH6BEw5UaA30hMWtgz7m6aXSAN1aitd4efgKjBYKtf
        sHJ63HhFrpJyIyOGg0eLGObXJxjW04cUbzPoCoNuFcpphzW3WhdaJ5PXblfjNxWxKzwvAzRh
        evDjrrKU4jARNAIkLUMi4gUoC+7th6ATGWjYV8iOvju1cLExn8ktYMZl+BhbkYiRMddMZaZ/
        nY2T2SqQ8kkEXJyY6SNtd/BWuCPyt0RlTgPSK4SK9JGArVJ/PSXJrn53JUl1MUc4/75JE2KE
        BPkN4jQpeshlPfm0mzo/+opyi6iyVnPTZT7m7r9P7Vxc18J+IlPdfl0ws0YPnR+0oUvo370z
        oNqqhJ9aNU+5d4VCPUHVIvEWEF3MHuXHKq0mnnI/4jJMvZn30+okZZfYABYXkMZVTA0XprkI
        xZm38X9s/uw886xvMqPh8fhqpVdTHD5/2h8ahkMMG1zKs6W6gCfM7gYh+BT37Ce1szo/7RHt
        bvYq5BTwcWXhpSKzywluRe6rYUPJ0MCZ17Jk6AXStD1aRYS6rCykryRL0OvMz/4Gd8f+dcQj
        g5Si23mAj8VJtyrX1MaXuQINBFBHPMsBEACtDR2e2G4uL/MKtDsJu3cwQFlK9kmGEX4UqePB
        c29xn1BTfU6o1Y4pAXRoLrGvXuVruOwznNdkpjF8kb1BpO/li8qNU6LKyv2n9Hyg0bxRQA24
        TVC4bF4mfdqaGGYLqxe3iXI/TRmhsmiSg7WoEWxj0NEaEjydTAieT4kz2ASCYtnzhGM8iS2T
        e+scUXYcGNyE2nPjiacJGiLeKiOj21+j6sICTrKX8TAcXSU7btPEy2IIocxBoxZeOfp0rNw4
        293cLVu0kEasB4h43lE1Uax7JYX1q9LC4TkqLaLDa3YyDGvK2FOPNNIrsKcoYG6Y43DcmaSP
        ZCJ1ApVvoxPct7UI+EYy9VBu3wwY0obRadweXSNgscZZNvExZgdjRXJypv8A9A+nvc2xBMWw
        /9fAlHzrpjds+3Z2RxbGC4Qav/sdP0WqQZ8xo5U2YPxBSHwWCjSxvQWcoDLLOgMlB05oheR2
        g1VDk4QA+AXDwmxurpvJLh/fyX3mi7nPVUynTLV/UeWaXbZneh+mT3Lc1ZVYnntSoZv7aYQq
        nA+a2ajm08lVMmpb5v8L7ZiadvW2xptVATlWI1DeBTyNwZYyx7GuUsfFTSyQJixtjuWim0ac
        pqNUp8z6TgXj02HtRfk9SwzvBCgJT5mWoGlSu04FR/0pn5ReVCM8RSb6/HOROnrfswGeGQAR
        AQABiQIfBBgBAgAJBQJQRzzLAhsMAAoJEMVMozbP61V+qg8P/1BuLn6+bVgDdye37GV4kXSV
        xB5SQZj8ElwTj+daWq8ZEIoZ0ySyRz2uC7Haeh5XulF1hj13AYfM4Ary9Whx9hCQ98D4+JK5
        eiagBuSpIApCkQk+jj44q7VKLanyZV0kWRNBSfr0TnE6GoBSL1gTjpsqt/mUR2R5zgCE59Ex
        4HHBwvosIcXgGopbPGNtX9S4Rm7f2wWOSdXGc6pfnuFsVtkbk8z+uITyK3WX+jHiW5JRgyHW
        aFyYqwDjds8q0LkmIL80scPa3sEl9QzfT7+7xqcviKfemg6XgCwYmSOhPHSK/E6MIC6Wb4QY
        6H3ixCuMfaic6AsB4sH4vFPoPnJWmIGmQlU3L1UJz4VNvzCaClaxWPa5nZZAWyFRMof4VtO2
        Q1LTZa6NQbGNFRRLPDBXpcOqCNicjZjSaHO9Zxp/V+9W9GgH6u7i/eAnxifwUFvN0BfkwbDn
        p4BNyvyA+fpZ4oPWInygfP1P/fvALssBvJjo/q6eZ4b5O11Ut/13JzO4IYNISK8uKnt5AbU9
        YUnSKClg1MtTRlBCD3v+UYy102F7p8rJnVTHelfgmjP9UPhP7AUwZ0UQYq9QypNeoRvR4GjL
        /3Yz53yHFeYaN/lBglm4jNQOmHTQSibvz8lx8ALGbLxTaUr8j+UG4Gu2z3tFpYo0NHq9Ahd8
        L7JVIsbKtcoP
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

<a id="on-524"></a>

## 524. test-dns-packet-append · PASS

```sh
/usr/lib/systemd/tests/unit-tests/test-dns-packet-append
```

<details>
<summary>Command output · exit 0</summary>

```text
/* test_packet_append_name_past_compression_offset_max */
/* test_packet_append_name_at_compression_offset_max */
/* test_packet_append_name_beyond_compression_pointer_range */
/* test_packet_read_name_rejects_reserved_label_types */
/* test_packet_append_key_name_too_long */
r = -22, size = 12
key name = <www.aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa.com>
packet bytes: 0 2a 1 0 0 1 0 0 0 0 0 0
/* test_packet_append_answer_single_svcb */
/* test_packet_append_answer_rrsig_with_a */
/* test_packet_append_answer_single_naptr */
/* test_packet_append_answer_single_srv */
/* test_packet_append_answer_single_loc */
/* test_packet_append_answer_single_txt */
/* test_packet_append_answer_single_mx */
/* test_packet_append_answer_single_ptr_ip6_cache_flush */
/* test_packet_append_answer_single_ptr */
/* test_packet_append_answer_single_hinfo */
/* test_packet_append_answer_single_cname */
/* test_packet_append_answer_single_ns */
/* test_packet_append_answer_single_a */
/* test_packet_dup */
/* test_packet_patch_max_udp_size_no_opt */
/* test_packet_patch_max_udp_size */
/* test_packet_truncate_opt */
/* test_packet_append_key_and_opt */
/* test_packet_append_opt_nsid */
/* test_packet_append_opt_rcode */
/* test_packet_append_opt_dnssec_ok */
/* test_packet_append_opt_change_max_udp */
/* test_packet_append_opt_basic */
/* test_packet_append_question_compression */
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
