# dbus — x86_64 individual commands and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **65 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Manual interaction required | 1 | 0 | 1 |
| Passed | 44 | 44 | 0 |
| Skipped by upstream | 6 | 6 | 0 |
| Passed with upstream skips | 14 | 14 | 0 |

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | 7.3.6-200.fc44.x86_64 |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

</details>

This architecture log includes every installed entry: successful commands, upstream skips, failures, hardware-limited probes and commands not run because prerequisites were missing. Recorded output is retained when a process ran; entries not executed explicitly have no process output. No result is hidden behind numbered pages.

**65 installed entries:** 14 passed with upstream skips; 6 skipped by upstream; 44 passed; 1 manual interaction required.

Recorded process runs: **64** (including **0** prerequisite-limited probes); not executed: **1**.

Execution UID: **2000** unless an entry explicitly records another UID.

## Recorded environments

Repeated overrides are defined once; each command names its environment below.

### E1

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/run/bus"
}
```

### E2

```json
{
  "DBUS_TEST_DATA": "/usr/libexec/installed-tests/dbus/data",
  "DBUS_TEST_EXEC": "/usr/libexec/installed-tests/dbus",
  "DBUS_TEST_TIMEOUT_MULTIPLIER": "4"
}
```

## Skipped, prerequisite-limited and failed entries

14 passed with upstream skips; 6 skipped by upstream; 1 manual interaction required.

### Executed commands with upstream skips or failures

Each record below shows its command, full arguments, raw exit and corresponding captured output.

<a id="command-1"></a>

<details open>
<summary>transient-services.sh.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/integration/transient-services.sh.test</code>
- Environment: **E1**
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap&quot;}</code>

1 × session bus does not appear to be managed by systemd

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

**Output:**

```text
1..2
# method return time=1796964273.578371 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
# method return time=1796964273.598917 sender=org.freedesktop.DBus -> destination=:1.1 serial=3 reply_serial=2
# Error org.freedesktop.DBus.Error.Spawn.ChildExited: Process com.example.DBusTests.t369fae7dd81f556fa9127b526b1b7fb1 exited with status 1
ok 1 - attempted to run transient service directly
# Error org.freedesktop.DBus.Error.Spawn.ChildExited: Process org.freedesktop.systemd1 exited with status 1
ok 2 # SKIP session bus does not appear to be managed by systemd
# Done.
```

**Upstream skip messages:**

```text
1 × session bus does not appear to be managed by systemd
```

</details>

<a id="command-2"></a>

<details open>
<summary>transient-services.sh_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test</code>
- Environment: **E1**
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap&quot;}</code>

1 × session bus does not appear to be managed by systemd

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

**Output:**

```text
1..2
# method return time=1796964273.716844 sender=org.freedesktop.DBus -> destination=:1.4 serial=3 reply_serial=2
# method return time=1796964273.734469 sender=org.freedesktop.DBus -> destination=:1.5 serial=3 reply_serial=2
# Error org.freedesktop.DBus.Error.Spawn.ChildExited: Process com.example.DBusTests.tca2dee7af3d149d5144c77116b1b7fb1 exited with status 1
ok 1 - attempted to run transient service directly
# Error org.freedesktop.DBus.Error.Spawn.ChildExited: Process org.freedesktop.systemd1 exited with status 1
ok 2 # SKIP session bus does not appear to be managed by systemd
# Done.
```

**Upstream skip messages:**

```text
1 × session bus does not appear to be managed by systemd
```

</details>

<a id="command-3"></a>

<details open>
<summary>test-apparmor-activation.sh.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap&quot;}</code>

1 × - this test can only be run as root

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

**Output:**

```text
1..0 # SKIP - this test can only be run as root
```

**Upstream skip messages:**

```text
1 × - this test can only be run as root
```

</details>

<a id="command-4"></a>

<details open>
<summary>test-apparmor-activation.sh_with_config.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap&quot;}</code>

1 × - this test can only be run as root

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

**Output:**

```text
1..0 # SKIP - this test can only be run as root
```

**Upstream skip messages:**

```text
1 × - this test can only be run as root
```

</details>

<a id="command-5"></a>

<details open>
<summary>test-assertions.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-assertions.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-assertions --tap&quot;}</code>

1 × Assertions disabled
4 × Assertions or checks disabled

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-assertions --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S58b3b9bfc3f7580599de8fe17fd29ebc
1..5
# Start of assertions tests
ok 1 /assertions/assert # SKIP Assertions disabled
ok 2 /assertions/assert_error_is_set # SKIP Assertions or checks disabled
ok 3 /assertions/assert_error_is_clear # SKIP Assertions or checks disabled
ok 4 /assertions/assert_error_xor_true # SKIP Assertions or checks disabled
ok 5 /assertions/assert_error_xor_false # SKIP Assertions or checks disabled
# End of assertions tests
```

**Upstream skip messages:**

```text
1 × Assertions disabled
4 × Assertions or checks disabled
```

</details>

<a id="command-6"></a>

<details open>
<summary>test-assertions_with_config.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-assertions_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap&quot;}</code>

1 × Assertions disabled
4 × Assertions or checks disabled

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S2e82c5fdf84daa7d5b3f9b0e08c7ec13
1..5
# Start of assertions tests
ok 1 /assertions/assert # SKIP Assertions disabled
ok 2 /assertions/assert_error_is_set # SKIP Assertions or checks disabled
ok 3 /assertions/assert_error_is_clear # SKIP Assertions or checks disabled
ok 4 /assertions/assert_error_xor_true # SKIP Assertions or checks disabled
ok 5 /assertions/assert_error_xor_false # SKIP Assertions or checks disabled
# End of assertions tests
```

**Upstream skip messages:**

```text
1 × Assertions disabled
4 × Assertions or checks disabled
```

</details>

<a id="command-7"></a>

<details open>
<summary>test-atomic.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-atomic.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-atomic --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-atomic --tap
```

**Output:**

```text
# No test data!
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: atomic_inc/dec
ok 2 - atomic_inc/dec
# atomic_inc/dec test took 0 seconds
# Running test: atomic_set_[non]zero
ok 3 - atomic_set_[non]zero
# atomic_set_[non]zero test took 0 seconds
# 2 tests passed (1 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-8"></a>

<details open>
<summary>test-atomic_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-atomic_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap
```

**Output:**

```text
# Test data in /usr/libexec/installed-tests/dbus/data
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: atomic_inc/dec
ok 2 - atomic_inc/dec
# atomic_inc/dec test took 0 seconds
# Running test: atomic_set_[non]zero
ok 3 - atomic_set_[non]zero
# atomic_set_[non]zero test took 0 seconds
# 2 tests passed (1 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-15"></a>

<details open>
<summary>test-dbus-daemon.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap&quot;}</code>

15 × DBUS_TEST_DATA not set
1 × Cannot test, only uid 0 is expected to raise fd limit

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sb2d6ae82f1d847010038b8cd4dd6c962
1..37
# Resetting test timeout (reference: 0x56541638f010; factor: 1)
# ProcessID of this process is 123
# UnixUserID of this process is 2000
# UnixGroupIDs of this process present (1 groups)
# LinuxSecurityLabel of this process is unconfined_u:unconfined_r:spc_t:s0
ok 20 /properties/get-invalid-path
ok 21 /properties/get-invalid
ok 22 /properties/get-all-invalid-iface
ok 23 /properties/get-all-invalid-path
ok 24 /properties/set-invalid-iface
ok 25 /properties/set-invalid-path
ok 26 /properties/set-invalid
ok 27 /properties/set
ok 28 /properties/features
ok 29 /properties/interfaces
ok 30 /properties/get-all
ok 31 /policy/count-fds # SKIP DBUS_TEST_DATA not set
ok 32 /system-policy/reply-matching # SKIP DBUS_TEST_DATA not set
ok 33 /system-policy/allow-signals # SKIP DBUS_TEST_DATA not set
ok 34 /system-policy/send-destination/prefix # SKIP DBUS_TEST_DATA not set
ok 35 /fd-limit/session # SKIP Cannot test, only uid 0 is expected to raise fd limit
ok 36 /fd-limit/system # SKIP DBUS_TEST_DATA not set
ok 37 /activation/forking # SKIP DBUS_TEST_DATA not set
# Resetting test timeout (reference: 0x56541638ffa0; factor: 1)
# Time since timeout reset 0x56541638ffa0: 0.006 seconds
# Resetting test timeout (reference: 0x565416544ac0; factor: 1)
# set DBUS_TEST_DATA to a directory containing valid-config-files/as-another-user.conf
# Time since timeout reset 0x565416544ac0: 0.000 seconds
# End of fd-limit tests
# Start of activation tests
# Resetting test timeout (reference: 0x56541638ff80; factor: 1)
# set DBUS_TEST_DATA to a directory containing valid-config-files/tmp-session.conf
# Time since timeout reset 0x56541638ff80: 0.000 seconds
# End of activation tests
```

**Upstream skip messages:**

```text
15 × DBUS_TEST_DATA not set
1 × Cannot test, only uid 0 is expected to raise fd limit
```

</details>

<a id="command-16"></a>

<details open>
<summary>test-dbus-daemon_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test</code>
- Execution UID: 0
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap&quot;}</code>

1 × Cannot test, uid 0 is immune to this limit

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S466220bc88c4f2c08acf5f7d35cff8ff
1..37
# Resetting test timeout (reference: 0x5588ff826fd0; factor: 1)
dbus[62]: Unable to set up transient service directory: XDG_RUNTIME_DIR "/tmp/tester/run" is owned by uid 2000, not our uid 0
# ProcessID of this process is 61
# UnixUserID of this process is 0
# UnixGroupIDs of this process present (1 groups)
ok 20 /properties/get-invalid-path
ok 21 /properties/get-invalid
ok 22 /properties/get-all-invalid-iface
ok 23 /properties/get-all-invalid-path
ok 24 /properties/set-invalid-iface
ok 25 /properties/set-invalid-path
ok 26 /properties/set-invalid
ok 27 /properties/set
ok 28 /properties/features
ok 29 /properties/interfaces
ok 30 /properties/get-all
ok 31 /policy/count-fds
ok 32 /system-policy/reply-matching
ok 33 /system-policy/allow-signals
ok 34 /system-policy/send-destination/prefix
ok 35 /fd-limit/session
ok 36 /fd-limit/system
ok 37 /activation/forking
# owner of "org.freedesktop.DBus.TestSuiteForkingEchoService": ":1.6" -> ""
# owner of ":1.6": ":1.6" -> ""
dbus-daemon[101]: [session uid=0 pid=101 pidfd=4] Activating service name='org.freedesktop.DBus.TestSuiteForkingEchoService' requested by ':1.0' (uid=0 pid=61 comm="/usr/libexec/installed-tests/dbus/test-dbus-daemon" label="unconfined_u:unconfined_r:spc_t:s0")
# owner of ":1.7": "" -> ":1.7"
dbus-daemon[101]: [session uid=0 pid=101 pidfd=4] Successfully activated service 'org.freedesktop.DBus.TestSuiteForkingEchoService'
Echo service echoed string: "counter 9"
# owner of "org.freedesktop.DBus.TestSuiteForkingEchoService": "" -> ":1.7"
# owner of "org.freedesktop.DBus.TestSuiteForkingEchoService": ":1.7" -> ""
# owner of ":1.7": ":1.7" -> ""
# Time since timeout reset 0x5588ff829910: 6.066 seconds
# slow test /activation/forking executed in 6.07 secs
# End of activation tests
```

**Upstream skip messages:**

```text
1 × Cannot test, uid 0 is immune to this limit
```

</details>

<a id="command-21"></a>

<details open>
<summary>test-hash.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-hash.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-hash --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-hash --tap
```

**Output:**

```text
# No test data!
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: hash
# Computing test hash keys...
# ... done.
ok 2 - hash
# hash test took 0 seconds
ok 3 # SKIP unable to determine whether hash leaked memory (not compiled with memory instrumentation)
# 1 tests passed (2 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-22"></a>

<details open>
<summary>test-hash_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-hash_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap
```

**Output:**

```text
# Test data in /usr/libexec/installed-tests/dbus/data
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: hash
# Computing test hash keys...
# ... done.
ok 2 - hash
# hash test took 1 seconds
ok 3 # SKIP unable to determine whether hash leaked memory (not compiled with memory instrumentation)
# 1 tests passed (2 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-31"></a>

<details open>
<summary>test-misc-internals.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-misc-internals.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-misc-internals --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

**Output:**

```text
# No test data!
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: misc
ok 2 - misc
# misc test took 0 seconds
ok 3 # SKIP unable to determine whether misc leaked memory (not compiled with memory instrumentation)
# Running test: address
ok 4 - address
ok 5 # SKIP unable to determine whether address leaked memory (not compiled with memory instrumentation)
ok 6 - server
ok 7 # SKIP unable to determine whether server leaked memory (not compiled with memory instrumentation)
ok 8 - signature
ok 9 # SKIP unable to determine whether signature leaked memory (not compiled with memory instrumentation)
ok 10 - mem-pool
ok 11 # SKIP unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
ok 12 - list
ok 13 # SKIP unable to determine whether list leaked memory (not compiled with memory instrumentation)
# Invocation was OK: yes
ok 14 - userdb
ok 15 # SKIP unable to determine whether userdb leaked memory (not compiled with memory instrumentation)
# 7 tests passed (8 skipped)
# Running test: userdb
#     Current user: tester homedir: /tmp/tester gids:
# - 2000
# Is Console user: 0
# Is Console user 4711: 0
# userdb test took 0 seconds
1..15
# removed test socket directory /tmp/dbus-test-DxyNJv
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-32"></a>

<details open>
<summary>test-misc-internals_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-misc-internals_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

**Output:**

```text
# Test data in /usr/libexec/installed-tests/dbus/data
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: misc
ok 2 - misc
# misc test took 0 seconds
ok 3 # SKIP unable to determine whether misc leaked memory (not compiled with memory instrumentation)
# Running test: address
ok 4 - address
ok 5 # SKIP unable to determine whether address leaked memory (not compiled with memory instrumentation)
ok 6 - server
ok 7 # SKIP unable to determine whether server leaked memory (not compiled with memory instrumentation)
ok 8 - signature
ok 9 # SKIP unable to determine whether signature leaked memory (not compiled with memory instrumentation)
ok 10 - mem-pool
ok 11 # SKIP unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
ok 12 - list
ok 13 # SKIP unable to determine whether list leaked memory (not compiled with memory instrumentation)
# Invocation was OK: yes
ok 14 - userdb
ok 15 # SKIP unable to determine whether userdb leaked memory (not compiled with memory instrumentation)
# 7 tests passed (8 skipped)
# Running test: userdb
#     Current user: tester homedir: /tmp/tester gids:
# - 2000
# Is Console user: 0
# Is Console user 4711: 0
# userdb test took 0 seconds
1..15
# removed test socket directory /tmp/dbus-test-AUi3JM
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-33"></a>

<details open>
<summary>test-monitor.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-monitor.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-monitor --tap&quot;}</code>

6 × DBUS_TEST_DATA not set

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-monitor --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S30f7d310f9e25b8d51e6e91b4a0843d6
1..19
# Start of monitor tests
# Monitor received message:
# ../test/monitor.c:382: message type 4 (signal)
# 	from: org.freedesktop.DBus
# 	to: :1.0
ok 2 /monitor/become
ok 3 /monitor/broadcast
ok 4 /monitor/forbidden-broadcast # SKIP DBUS_TEST_DATA not set
ok 5 /monitor/forbidden-name-owner-changed # SKIP DBUS_TEST_DATA not set
ok 6 /monitor/unicast-signal
ok 7 /monitor/forbidden # SKIP DBUS_TEST_DATA not set
ok 8 /monitor/method-call
ok 9 /monitor/forbidden-method # SKIP DBUS_TEST_DATA not set
ok 10 /monitor/forbidden-reply # SKIP DBUS_TEST_DATA not set
ok 11 /monitor/dbus-daemon
ok 12 /monitor/selective
ok 13 /monitor/well-known-destination
ok 14 /monitor/unique-destination
ok 15 /monitor/wildcard
ok 16 /monitor/no-rule
ok 17 /monitor/eavesdrop
ok 18 /monitor/no-eavesdrop
ok 19 /monitor/activation # SKIP DBUS_TEST_DATA not set
# 	from: :1.1
# 	to: :1.2
# 	path: /foo
# 	interface: com.example.bar
# 	member: UnicastSignal3
# 	signature: 
# 	error name: (null)
# 	serial number: 4
# 	in reply to: 0
dbus-daemon[245]: [session uid=2000 pid=245 pidfd=4] Monitoring connection :1.0 closed.
# set DBUS_TEST_DATA to a directory containing valid-config-files/systemd-activation.conf
# End of monitor tests
```

**Upstream skip messages:**

```text
6 × DBUS_TEST_DATA not set
```

</details>

<a id="command-41"></a>

<details open>
<summary>test-sd-activation.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sd-activation.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-sd-activation --tap&quot;}</code>

8 × DBUS_TEST_DATA not set

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-sd-activation --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S5fd2b697ea6be038cb02000f0678cfa0
1..8
# Start of sd-activation tests
# set DBUS_TEST_DATA to a directory containing valid-config-files/systemd-activation.conf
ok 1 /sd-activation/activation # SKIP DBUS_TEST_DATA not set
ok 2 /sd-activation/uae # SKIP DBUS_TEST_DATA not set
ok 3 /sd-activation/deny-send/com.example.SendDenied # SKIP DBUS_TEST_DATA not set
ok 4 /sd-activation/deny-send/com.example.SendPrefixDenied # SKIP DBUS_TEST_DATA not set
ok 5 /sd-activation/deny-send/com.example.SendPrefixDenied.internal # SKIP DBUS_TEST_DATA not set
ok 6 /sd-activation/deny-receive/com.example.ReceiveDenied # SKIP DBUS_TEST_DATA not set
ok 7 /sd-activation/transient-services/later # SKIP DBUS_TEST_DATA not set
ok 8 /sd-activation/transient-services/in-advance # SKIP DBUS_TEST_DATA not set
# End of deny-send tests
# Start of deny-receive tests
# End of deny-receive tests
# Start of transient-services tests
# End of transient-services tests
# End of sd-activation tests
```

**Upstream skip messages:**

```text
8 × DBUS_TEST_DATA not set
```

</details>

<a id="command-47"></a>

<details open>
<summary>test-strings.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-strings.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-strings --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-strings --tap
```

**Output:**

```text
# No test data!
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: skip_blank
ok 2 - skip_blank
# skip_blank test took 0 seconds
ok 3 # SKIP unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
# 1 tests passed (2 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-48"></a>

<details open>
<summary>test-strings_with_config.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-strings_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap&quot;}</code>

1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)

**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap
```

**Output:**

```text
# Test data in /usr/libexec/installed-tests/dbus/data
ok 1 # SKIP unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
# Running test: skip_blank
ok 2 - skip_blank
# skip_blank test took 0 seconds
ok 3 # SKIP unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
# 1 tests passed (2 skipped)
1..3
```

**Upstream skip messages:**

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
```

</details>

<a id="command-51"></a>

<details open>
<summary>test-sysdeps.test — PASS + upstream skips (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sysdeps.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-sysdeps --tap&quot;}</code>

1 × DBUS_TEST_EXEC not set

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-sysdeps --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sf3e59ad33efa7595cd83a7f7a83fb530
1..6
# Start of sysdeps tests
ok 1 /sysdeps/command_for_pid # SKIP DBUS_TEST_EXEC not set
ok 2 /sysdeps/close_all
ok 3 /sysdeps/poll_invalid
# Obtained high fd 1024
ok 4 /sysdeps/poll_high_fd
ok 5 /sysdeps/poll_negative
ok 6 /sysdeps/set_all_close_on_exec
# _dbus_poll() is implemented in terms of poll()
# 1 event(s) ready immediately
# A copy of stdout was ready
# End of sysdeps tests
```

**Upstream skip messages:**

```text
1 × DBUS_TEST_EXEC not set
```

</details>

<a id="command-55"></a>

<details open>
<summary>test-uid-permissions.test — UPSTREAM SKIP (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-uid-permissions.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap&quot;}</code>

4 × DBUS_TEST_DATA not set

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S679356cd63d09c016ec0eb66d33e541d
1..4
# Start of uid-permissions tests
# Start of uae tests
# set DBUS_TEST_DATA to a directory containing valid-config-files/multi-user.conf
ok 1 /uid-permissions/uae/other # SKIP DBUS_TEST_DATA not set
# End of uae tests
ok 2 /uid-permissions/monitor/root # SKIP DBUS_TEST_DATA not set
ok 3 /uid-permissions/monitor/messagebus # SKIP DBUS_TEST_DATA not set
ok 4 /uid-permissions/monitor/other # SKIP DBUS_TEST_DATA not set
# Start of monitor tests
# End of monitor tests
# End of uid-permissions tests
```

**Upstream skip messages:**

```text
4 × DBUS_TEST_DATA not set
```

</details>

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**1 entries — Manual interaction required:** Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required. Required setup: the ordinary session regression descriptors run separately with their own fixtures

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/dbus/manual-authz</code> |

</details>

## Build-time skipped and failed checks

<details>
<summary>tests ON — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C x86_64-openruyi-linux -j2 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
 6/28 dbus - dbus:assertions                        SKIP             0.01s   0 subtests passed
23/28 runs-dbus-daemon - dbus:uid-permissions       SKIP             0.01s   0 subtests passed
```

These are the preserved build-runner records. A separate per-case command/stdout was not retained for these build-time skips; no per-case invocation or output is reconstructed.

</details>

## Passed command records

The original successful command records and their output excerpts are retained below.

<a id="command-9"></a>

<details>
<summary>test-corrupt.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-corrupt.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-corrupt --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-corrupt --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S7e2c192c7eccacd703063fd04d496ac3
1..4
# Start of corrupt tests
ok 1 /corrupt/tcp
ok 2 /corrupt/unix
# Start of byte-order tests
ok 3 /corrupt/byte-order/tcp
ok 4 /corrupt/byte-order/unix
# End of byte-order tests
# End of corrupt tests
```

</details>

<a id="command-10"></a>

<details>
<summary>test-corrupt_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-corrupt_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-corrupt --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-corrupt --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S7d9b91989b55a3dfce025e0c0e4bf0e5
1..4
# Start of corrupt tests
ok 1 /corrupt/tcp
ok 2 /corrupt/unix
# Start of byte-order tests
ok 3 /corrupt/byte-order/tcp
ok 4 /corrupt/byte-order/unix
# End of byte-order tests
# End of corrupt tests
```

</details>

<a id="command-11"></a>

<details>
<summary>test-dbus-daemon-eavesdrop.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S35a0905fdfa864b4a5dee31d560052f7
1..3
# Start of eavedrop tests
# Start of match_keyword tests
ok 1 /eavedrop/match_keyword/broadcast
ok 2 /eavedrop/match_keyword/unicast_to_receiver
ok 3 /eavedrop/match_keyword/unicast_to_sender
# End of match_keyword tests
# End of eavedrop tests
```

</details>

<a id="command-12"></a>

<details>
<summary>test-dbus-daemon-eavesdrop_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S3339cd6c65789542bec3b6826309431c
1..3
# Start of eavedrop tests
# Start of match_keyword tests
ok 1 /eavedrop/match_keyword/broadcast
ok 2 /eavedrop/match_keyword/unicast_to_receiver
ok 3 /eavedrop/match_keyword/unicast_to_sender
# End of match_keyword tests
# End of eavedrop tests
```

</details>

<a id="command-13"></a>

<details>
<summary>test-dbus-daemon-fork.sh.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap
```

**Output:**

```text
# dbus-daemon binary: dbus-daemon
# dbus-send binary: dbus-send
# using standard session bus configuration
1..3
method return time=1796963898.104271 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
ok 1 - normal dbus-daemon
ok 2 - dbus-daemon with stdin closed
ok 3 - dbus-daemon with stdin, stdout, stderr closed
   ]
method return time=1796963898.175868 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
method return time=1796963898.194335 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
```

</details>

<a id="command-14"></a>

<details>
<summary>test-dbus-daemon-fork.sh_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap
```

**Output:**

```text
# dbus-daemon binary: dbus-daemon
# dbus-send binary: dbus-send
# test data: /usr/libexec/installed-tests/dbus/data
1..3
method return time=1796963898.292285 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
ok 1 - normal dbus-daemon
ok 2 - dbus-daemon with stdin closed
ok 3 - dbus-daemon with stdin, stdout, stderr closed
   ]
method return time=1796963898.310898 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
method return time=1796963898.332513 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
```

</details>

<a id="command-17"></a>

<details>
<summary>test-desktop-file.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-desktop-file.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-desktop-file --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-desktop-file --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S7fc19c1de4b9a950c0f26d984e780ff5
1..25
# Start of desktop-file tests
# Start of valid tests
ok 1 /desktop-file/valid/newlines
ok 2 /desktop-file/valid/spaces
ok 3 /desktop-file/valid/normal
ok 8 /desktop-file/valid/Misc printable ASCII in section heading
ok 9 /desktop-file/valid/Backslash in section heading
ok 10 /desktop-file/valid/empty
ok 11 /desktop-file/invalid/unterminated section heading
ok 12 /desktop-file/invalid/newline in section heading
ok 13 /desktop-file/invalid/tab in section heading
ok 14 /desktop-file/invalid/junk after section heading
ok 15 /desktop-file/invalid/opening square bracket in section heading
ok 16 /desktop-file/invalid/closing square bracket in section heading
ok 17 /desktop-file/invalid/control character in section heading
ok 18 /desktop-file/invalid/backspace in section heading
ok 19 /desktop-file/invalid/NUL in section heading
ok 20 /desktop-file/invalid/non-ASCII in section heading
ok 21 /desktop-file/invalid/bare string not in section
ok 22 /desktop-file/invalid/key-value not in section
ok 23 /desktop-file/invalid/contains control character
ok 24 /desktop-file/invalid/contains nul
ok 25 /desktop-file/invalid/empty section name
# End of invalid tests
# End of desktop-file tests
```

</details>

<a id="command-18"></a>

<details>
<summary>test-desktop-file_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-desktop-file_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-desktop-file --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-desktop-file --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sfea6da05abf205d2af67437431d9241c
1..25
# Start of desktop-file tests
# Start of valid tests
ok 1 /desktop-file/valid/newlines
ok 2 /desktop-file/valid/spaces
ok 3 /desktop-file/valid/normal
ok 8 /desktop-file/valid/Misc printable ASCII in section heading
ok 9 /desktop-file/valid/Backslash in section heading
ok 10 /desktop-file/valid/empty
ok 11 /desktop-file/invalid/unterminated section heading
ok 12 /desktop-file/invalid/newline in section heading
ok 13 /desktop-file/invalid/tab in section heading
ok 14 /desktop-file/invalid/junk after section heading
ok 15 /desktop-file/invalid/opening square bracket in section heading
ok 16 /desktop-file/invalid/closing square bracket in section heading
ok 17 /desktop-file/invalid/control character in section heading
ok 18 /desktop-file/invalid/backspace in section heading
ok 19 /desktop-file/invalid/NUL in section heading
ok 20 /desktop-file/invalid/non-ASCII in section heading
ok 21 /desktop-file/invalid/bare string not in section
ok 22 /desktop-file/invalid/key-value not in section
ok 23 /desktop-file/invalid/contains control character
ok 24 /desktop-file/invalid/contains nul
ok 25 /desktop-file/invalid/empty section name
# End of invalid tests
# End of desktop-file tests
```

</details>

<a id="command-19"></a>

<details>
<summary>test-fdpass.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-fdpass.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-fdpass --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-fdpass --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sdf7671994237b01cf25c393a23050160
1..15
ok 1 /unsupported
ok 2 /relay
ok 3 /limit
# Start of too-many tests
ok 4 /too-many/plus1
ok 5 /too-many/plus2
ok 6 /too-many/plus17
ok 7 /too-many/split
ok 8 /flood/1
ok 9 /flood/half-limit
ok 10 /flood/over-half-limit
ok 11 /flood/limit
ok 12 /odd-limit/minus1
ok 13 /odd-limit/at
ok 14 /odd-limit/plus1
ok 15 /odd-limit/plus2
# End of too-many tests
# Start of flood tests
# End of flood tests
# Start of odd-limit tests
# End of odd-limit tests
```

</details>

<a id="command-20"></a>

<details>
<summary>test-fdpass_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-fdpass_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-fdpass --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-fdpass --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S307c50ef71feb50bc669136a790f51a5
1..15
ok 1 /unsupported
ok 2 /relay
ok 3 /limit
# Start of too-many tests
ok 4 /too-many/plus1
ok 5 /too-many/plus2
ok 6 /too-many/plus17
ok 7 /too-many/split
ok 8 /flood/1
ok 9 /flood/half-limit
ok 10 /flood/over-half-limit
ok 11 /flood/limit
ok 12 /odd-limit/minus1
ok 13 /odd-limit/at
ok 14 /odd-limit/plus1
ok 15 /odd-limit/plus2
# End of too-many tests
# Start of flood tests
# End of flood tests
# Start of odd-limit tests
# End of odd-limit tests
```

</details>

<a id="command-23"></a>

<details>
<summary>test-header-fields.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-header-fields.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-header-fields --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-header-fields --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S10190f808fab6fecf1ae6dd48fa6f1ac
1..5
# Start of message tests
# Start of weird-header-field tests
# Resetting test timeout (reference: 0x5611347532a0; factor: 1)
# Time since timeout reset 0x5611347532a0: 0.001 seconds
ok 1 /message/weird-header-field/none
ok 2 /message/weird-header-field/append
ok 3 /message/weird-header-field/change
ok 4 /message/weird-header-field/prepend
ok 5 /message/weird-header-field/multi
# Resetting test timeout (reference: 0x561134754740; factor: 1)
# Time since timeout reset 0x561134754740: 0.003 seconds
# Resetting test timeout (reference: 0x561134756c70; factor: 1)
# Time since timeout reset 0x561134756c70: 0.004 seconds
# Resetting test timeout (reference: 0x561134755740; factor: 1)
# Time since timeout reset 0x561134755740: 0.002 seconds
# Resetting test timeout (reference: 0x561134756f00; factor: 1)
# Time since timeout reset 0x561134756f00: 0.002 seconds
# End of weird-header-field tests
# End of message tests
```

</details>

<a id="command-24"></a>

<details>
<summary>test-header-fields_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-header-fields_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-header-fields --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-header-fields --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S4da1a2f8859e70536a0d14f781a4f974
1..5
# Start of message tests
# Start of weird-header-field tests
# Resetting test timeout (reference: 0x55bde6ba92b0; factor: 1)
# Time since timeout reset 0x55bde6ba92b0: 0.002 seconds
ok 1 /message/weird-header-field/none
ok 2 /message/weird-header-field/append
ok 3 /message/weird-header-field/change
ok 4 /message/weird-header-field/prepend
ok 5 /message/weird-header-field/multi
# Resetting test timeout (reference: 0x55bde6bacef0; factor: 1)
# Time since timeout reset 0x55bde6bacef0: 0.002 seconds
# Resetting test timeout (reference: 0x55bde6bac970; factor: 1)
# Time since timeout reset 0x55bde6bac970: 0.003 seconds
# Resetting test timeout (reference: 0x55bde6baad10; factor: 1)
# Time since timeout reset 0x55bde6baad10: 0.002 seconds
# Resetting test timeout (reference: 0x55bde6bacbb0; factor: 1)
# Time since timeout reset 0x55bde6bacbb0: 0.002 seconds
# End of weird-header-field tests
# End of message tests
```

</details>

<a id="command-25"></a>

<details>
<summary>test-loopback.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-loopback.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-loopback --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-loopback --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Se3736055526656c54747aa89376093c3
1..15
# listening at tcp:host=127.0.0.1,port=43487,family=ipv4,guid=6f838ea95cf692354c6449876b1b7e44
# Credentials: uid=2000
ok 1 /builtin-filters
# Start of connect tests
# listening at tcp:host=127.0.0.1,port=46645,family=ipv4,guid=d7e504b38dd1848d15f963036b1b7e44
ok 2 /connect/tcp
ok 3 /connect/nonce-tcp
ok 4 /connect/unix/tmpdir
ok 5 /connect/unix/dir
ok 6 /connect/unix/runtime
ok 7 /connect/unix/no-runtime
ok 8 /message/tcp
ok 9 /message/nonce-tcp
ok 10 /message/bad-guid/tcp
ok 11 /message/bad-guid/unix
ok 12 /message/unix/tmpdir
ok 13 /message/unix/dir
ok 14 /stall/nonce-tcp
ok 15 /epipe/unix
# End of unix tests
# End of message tests
# Start of stall tests
# listening at nonce-tcp:host=127.0.0.1,port=38745,family=ipv4,noncefile=/tmp/dbus_nonce-FrlGZgkd/nonce,guid=4268a825cb3cb754c5532f746b1b7e44
# slow test /stall/nonce-tcp executed in 1.08 secs
# End of stall tests
# Start of epipe tests
# listening at unix:path=/tmp/dbus-PwsPbtiB5f,guid=e6152a9a96898a74d6f2daf96b1b7e45
# Credentials: uid=2000 pid=224 gid=2000 lsm='unconfined_u:unconfined_r:spc_t:s0' pidfd=10
# Client disconnected after 0 iterations
# End of epipe tests
```

</details>

<a id="command-26"></a>

<details>
<summary>test-loopback_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-loopback_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-loopback --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-loopback --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Scaccf9d21a8e070c5bd101c2b4f96642
1..15
# listening at tcp:host=127.0.0.1,port=37625,family=ipv4,guid=fcd2be1f3572d1a910a4bc3f6b1b7e45
# Credentials: uid=2000
ok 1 /builtin-filters
# Start of connect tests
# listening at tcp:host=127.0.0.1,port=34197,family=ipv4,guid=bf2f33efae512e82200d684b6b1b7e45
ok 2 /connect/tcp
ok 3 /connect/nonce-tcp
ok 4 /connect/unix/tmpdir
ok 5 /connect/unix/dir
ok 6 /connect/unix/runtime
ok 7 /connect/unix/no-runtime
ok 8 /message/tcp
ok 9 /message/nonce-tcp
ok 10 /message/bad-guid/tcp
ok 11 /message/bad-guid/unix
ok 12 /message/unix/tmpdir
ok 13 /message/unix/dir
ok 14 /stall/nonce-tcp
ok 15 /epipe/unix
# End of unix tests
# End of message tests
# Start of stall tests
# listening at nonce-tcp:host=127.0.0.1,port=33629,family=ipv4,noncefile=/tmp/dbus_nonce-MviGOm7S/nonce,guid=26893d2adaeb72f5a48f237a6b1b7e45
# slow test /stall/nonce-tcp executed in 1.05 secs
# End of stall tests
# Start of epipe tests
# listening at unix:path=/tmp/dbus-aypWranI17,guid=121ad32a47137ecff700beb36b1b7e46
# Credentials: uid=2000 pid=225 gid=2000 lsm='unconfined_u:unconfined_r:spc_t:s0' pidfd=10
# Client disconnected after 0 iterations
# End of epipe tests
```

</details>

<a id="command-27"></a>

<details>
<summary>test-marshal.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-marshal.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-marshal --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-marshal --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sfd9a39f0d7aac5b4bfa626d1586c4738
1..4
# Start of demarshal tests
ok 1 /demarshal/le
ok 2 /demarshal/be
# Start of needed tests
ok 3 /demarshal/needed/le
ok 4 /demarshal/needed/be
# End of needed tests
# End of demarshal tests
```

</details>

<a id="command-28"></a>

<details>
<summary>test-marshal_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-marshal_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-marshal --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-marshal --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S514d5951de30030167499406615a5e82
1..4
# Start of demarshal tests
ok 1 /demarshal/le
ok 2 /demarshal/be
# Start of needed tests
ok 3 /demarshal/needed/le
ok 4 /demarshal/needed/be
# End of needed tests
# End of demarshal tests
```

</details>

<a id="command-29"></a>

<details>
<summary>test-message.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-message.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-message --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-message --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S4a31f2d1722f31068ded805a92cb8823
1..13
# Start of message tests
ok 1 /message/fd
ok 2 /message/zero-iter
# Start of array tests
ok 3 /message/array/array
ok 4 /message/array/dict
ok 5 /message/array/variant
ok 6 /message/valid/byteswap-fd-index
ok 7 /message/valid/minimal
ok 8 /message/invalid/boolean-has-no-value
ok 9 /message/invalid/fixed-array-not-divisible
ok 10 /message/invalid/issue418
ok 11 /message/invalid/mis-nested-sig
ok 12 /message/invalid/truncated-variant-sig
ok 13 /message/invalid/zero-length-variant-sig
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/boolean-has-no-value.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Array length incorrect)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature length out of bounds)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature empty)
# End of invalid tests
# End of message tests
```

</details>

<a id="command-30"></a>

<details>
<summary>test-message_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-message_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-message --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-message --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S1116966578e2c3908d501e60a411291c
1..13
# Start of message tests
ok 1 /message/fd
ok 2 /message/zero-iter
# Start of array tests
ok 3 /message/array/array
ok 4 /message/array/dict
ok 5 /message/array/variant
ok 6 /message/valid/byteswap-fd-index
ok 7 /message/valid/minimal
ok 8 /message/invalid/boolean-has-no-value
ok 9 /message/invalid/fixed-array-not-divisible
ok 10 /message/invalid/issue418
ok 11 /message/invalid/mis-nested-sig
ok 12 /message/invalid/truncated-variant-sig
ok 13 /message/invalid/zero-length-variant-sig
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/boolean-has-no-value.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Array length incorrect)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature bad)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature length out of bounds)
# Parsing /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw reported error as expected: org.freedesktop.DBus.Error.InvalidArgs: Message is corrupted (Variant signature empty)
# End of invalid tests
# End of message tests
```

</details>

<a id="command-34"></a>

<details>
<summary>test-monitor_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-monitor_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-monitor --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-monitor --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sb774cb142e0c54bf683777d357d46a24
1..19
# Start of monitor tests
# Monitor received message:
# ../test/monitor.c:382: message type 4 (signal)
# 	from: org.freedesktop.DBus
# 	to: :1.0
ok 2 /monitor/become
ok 3 /monitor/broadcast
ok 4 /monitor/forbidden-broadcast
ok 5 /monitor/forbidden-name-owner-changed
ok 6 /monitor/unicast-signal
ok 7 /monitor/forbidden
ok 8 /monitor/method-call
ok 9 /monitor/forbidden-method
ok 10 /monitor/forbidden-reply
ok 11 /monitor/dbus-daemon
ok 12 /monitor/selective
ok 13 /monitor/well-known-destination
ok 14 /monitor/unique-destination
ok 15 /monitor/wildcard
ok 16 /monitor/no-rule
ok 17 /monitor/eavesdrop
ok 18 /monitor/no-eavesdrop
ok 19 /monitor/activation
# 	from: :1.3
# 	to: org.freedesktop.DBus
# 	path: /org/freedesktop/systemd1
# 	interface: org.freedesktop.systemd1.Activator
# 	member: ActivationFailure
# 	signature: sss
# 	error name: (null)
# 	serial number: 3
# 	in reply to: 0
dbus-daemon[265]: Monitoring connection :1.0 closed.
# End of monitor tests
```

</details>

<a id="command-35"></a>

<details>
<summary>test-printf.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-printf.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-printf --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-printf --tap
```

**Output:**

```text
ok 1
ok 2
ok 3
ok 4
ok 5
ok 6
ok 7
ok 8
1..8
```

</details>

<a id="command-36"></a>

<details>
<summary>test-printf_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-printf_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-printf --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-printf --tap
```

**Output:**

```text
ok 1
ok 2
ok 3
ok 4
ok 5
ok 6
ok 7
ok 8
1..8
```

</details>

<a id="command-37"></a>

<details>
<summary>test-refs.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-refs.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-refs --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-refs --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Se22c7002d0fa91e797efdf4f68d9a9b9
1..4
# Start of refs tests
# Resetting test timeout (reference: 0x562515246bf0; factor: 1)
# Time since timeout reset 0x562515246bf0: 0.303 seconds
ok 1 /refs/connection
# Resetting test timeout (reference: 0x562515249030; factor: 1)
ok 2 /refs/message
ok 3 /refs/pending-call
ok 4 /refs/server
# Time since timeout reset 0x562515249030: 0.163 seconds
# Resetting test timeout (reference: 0x562515247cb0; factor: 1)
# Time since timeout reset 0x562515247cb0: 0.320 seconds
# Resetting test timeout (reference: 0x56251525b310; factor: 1)
# Time since timeout reset 0x56251525b310: 0.277 seconds
# End of refs tests
```

</details>

<a id="command-38"></a>

<details>
<summary>test-refs_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-refs_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-refs --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-refs --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S056bf84f27b74a4d3a58d953f2ec1e49
1..4
# Start of refs tests
# Resetting test timeout (reference: 0x56402d32bc00; factor: 1)
# Time since timeout reset 0x56402d32bc00: 0.318 seconds
ok 1 /refs/connection
# Resetting test timeout (reference: 0x56402d32e040; factor: 1)
ok 2 /refs/message
ok 3 /refs/pending-call
ok 4 /refs/server
# Time since timeout reset 0x56402d32e040: 0.175 seconds
# Resetting test timeout (reference: 0x56402d32ccc0; factor: 1)
# Time since timeout reset 0x56402d32ccc0: 0.305 seconds
# Resetting test timeout (reference: 0x56402d340320; factor: 1)
# Time since timeout reset 0x56402d340320: 0.265 seconds
# End of refs tests
```

</details>

<a id="command-39"></a>

<details>
<summary>test-relay.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-relay.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-relay --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-relay --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S36131256bb2842c7cdb24aa2ec020f39
1..8
# Start of connect tests
# Resetting test timeout (reference: 0x55e83c6c4410; factor: 1)
# Time since timeout reset 0x55e83c6c4410: 0.002 seconds
ok 1 /connect/tcp
# Resetting test timeout (reference: 0x55e83c6c5ac0; factor: 1)
ok 2 /connect/unix
ok 3 /relay/tcp
ok 4 /relay/unix
ok 5 /call/tcp
ok 6 /call/unix
ok 7 /limit/tcp
ok 8 /limit/unix
# There should be no extraneous messages
# Time since timeout reset 0x55e83c6c5580: 0.001 seconds
# End of call tests
# Start of limit tests
# Resetting test timeout (reference: 0x55e83c6c9120; factor: 1)
# Bug Reference: https://bugs.freedesktop.org/show_bug.cgi?id=34393
# Time since timeout reset 0x55e83c6c9120: 0.213 seconds
# Resetting test timeout (reference: 0x55e83c6ce870; factor: 1)
# Time since timeout reset 0x55e83c6ce870: 0.189 seconds
# End of limit tests
```

</details>

<a id="command-40"></a>

<details>
<summary>test-relay_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-relay_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-relay --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-relay --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S845b6722d03f950c534782e256c71c5b
1..8
# Start of connect tests
# Resetting test timeout (reference: 0x55dabff18450; factor: 1)
# Time since timeout reset 0x55dabff18450: 0.002 seconds
ok 1 /connect/tcp
# Resetting test timeout (reference: 0x55dabff19ad0; factor: 1)
ok 2 /connect/unix
ok 3 /relay/tcp
ok 4 /relay/unix
ok 5 /call/tcp
ok 6 /call/unix
ok 7 /limit/tcp
ok 8 /limit/unix
# There should be no extraneous messages
# Time since timeout reset 0x55dabff19590: 0.002 seconds
# End of call tests
# Start of limit tests
# Resetting test timeout (reference: 0x55dabff1d130; factor: 1)
# Bug Reference: https://bugs.freedesktop.org/show_bug.cgi?id=34393
# Time since timeout reset 0x55dabff1d130: 0.322 seconds
# Resetting test timeout (reference: 0x55dabff1c390; factor: 1)
# Time since timeout reset 0x55dabff1c390: 0.213 seconds
# End of limit tests
```

</details>

<a id="command-42"></a>

<details>
<summary>test-sd-activation_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sd-activation_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sd-activation --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sd-activation --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S346b9aa7a2e5231ef48e281c540ae2b7
1..8
# Start of sd-activation tests
dbus-daemon[5074]: Activating systemd to hand-off: service name='com.example.SystemdActivatable1' unit='dbus-com.example.SystemdActivatable1.service' requested by ':1.0' (uid=2000 pid=5073 comm="/usr/libexec/installed-tests/dbus/test-sd-activati" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[5074]: Successfully activated service 'org.freedesktop.systemd1'
# sender org.freedesktop.DBus iface org.freedesktop.systemd1.Activator member ActivationRequest
dbus-daemon[5074]: Successfully activated service 'com.example.SystemdActivatable1'
ok 1 /sd-activation/activation
ok 2 /sd-activation/uae
ok 3 /sd-activation/deny-send/com.example.SendDenied
ok 4 /sd-activation/deny-send/com.example.SendPrefixDenied
ok 5 /sd-activation/deny-send/com.example.SendPrefixDenied.internal
ok 6 /sd-activation/deny-receive/com.example.ReceiveDenied
ok 7 /sd-activation/transient-services/later
ok 8 /sd-activation/transient-services/in-advance
# End of deny-receive tests
# Start of transient-services tests
dbus-daemon[5080]: Reloaded configuration
dbus-daemon[5080]: Activating via systemd: service name='com.example.TransientActivatable1' unit='dbus-com.example.TransientActivatable1.service' requested by ':1.0' (uid=2000 pid=5073 comm="/usr/libexec/installed-tests/dbus/test-sd-activati" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[5080]: Successfully activated service 'com.example.TransientActivatable1'
dbus-daemon[5081]: Activating via systemd: service name='com.example.TransientActivatable1' unit='dbus-com.example.TransientActivatable1.service' requested by ':1.0' (uid=2000 pid=5073 comm="/usr/libexec/installed-tests/dbus/test-sd-activati" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[5081]: Successfully activated service 'com.example.TransientActivatable1'
# End of transient-services tests
# End of sd-activation tests
```

</details>

<a id="command-43"></a>

<details>
<summary>test-server-oom.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-server-oom.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-server-oom --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-server-oom --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S19a9cf87df13cc68cf6a152749975bb1
1..5
# Start of server tests
ok 1 /server/new-tcp
ok 2 /server/new-nonce-tcp
ok 3 /server/new-tcp-star
ok 4 /server/new-tcp-v4
ok 5 /server/unix
# End of server tests
```

</details>

<a id="command-44"></a>

<details>
<summary>test-server-oom_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-server-oom_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-server-oom --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-server-oom --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S2c850205ced3267d2126730460a3a406
1..5
# Start of server tests
ok 1 /server/new-tcp
ok 2 /server/new-nonce-tcp
ok 3 /server/new-tcp-star
ok 4 /server/new-tcp-v4
ok 5 /server/unix
# End of server tests
```

</details>

<a id="command-45"></a>

<details>
<summary>test-shell.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-shell.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-shell --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-shell --tap
```

**Output:**

```text
# Testing command line 'command -s --force-shutdown "a string" 123'
# Number of arguments: 5
# Argument 0 = command
# Argument 1 = -s
# Argument 2 = --force-shutdown
# Argument 3 = a string
# Argument 4 = 123
# Testing command line 'command -s'
ok 1
ok 2
ok 3
ok 4
ok 5
ok 6
ok 7
ok 8
ok 9
ok 10
ok 11
# Testing command line 'ls "a wrong string''
# Error (as expected) parsing command line: Unclosed quotes in command line
1..11
```

</details>

<a id="command-46"></a>

<details>
<summary>test-shell_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-shell_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-shell --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-shell --tap
```

**Output:**

```text
# Testing command line 'command -s --force-shutdown "a string" 123'
# Number of arguments: 5
# Argument 0 = command
# Argument 1 = -s
# Argument 2 = --force-shutdown
# Argument 3 = a string
# Argument 4 = 123
# Testing command line 'command -s'
ok 1
ok 2
ok 3
ok 4
ok 5
ok 6
ok 7
ok 8
ok 9
ok 10
ok 11
# Testing command line 'ls "a wrong string''
# Error (as expected) parsing command line: Unclosed quotes in command line
1..11
```

</details>

<a id="command-49"></a>

<details>
<summary>test-syntax.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-syntax.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-syntax --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-syntax --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sed016ab0872a0ebe3d839b83ff8faa78
1..8
# Start of syntax tests
ok 1 /syntax/path
ok 2 /syntax/interface
ok 3 /syntax/error
ok 4 /syntax/member
ok 5 /syntax/bus-name
ok 6 /syntax/signature
ok 7 /syntax/single-signature
ok 8 /syntax/utf8
# End of syntax tests
```

</details>

<a id="command-50"></a>

<details>
<summary>test-syntax_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-syntax_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syntax --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syntax --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S465b5b5c91eaefb1886bdc543cb349bd
1..8
# Start of syntax tests
ok 1 /syntax/path
ok 2 /syntax/interface
ok 3 /syntax/error
ok 4 /syntax/member
ok 5 /syntax/bus-name
ok 6 /syntax/signature
ok 7 /syntax/single-signature
ok 8 /syntax/utf8
# End of syntax tests
```

</details>

<a id="command-52"></a>

<details>
<summary>test-sysdeps_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sysdeps_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sysdeps --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sysdeps --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S3bb65d3f80ef1fb76fb004d651a825bf
1..6
# Start of sysdeps tests
# Process ID of process handle 5092: 5092
# Process 5092: "/usr/libexec/installed-tests/dbus/test-sleep-forever bees"
# Process 5092 (truncated): "/usr/libex"
ok 1 /sysdeps/command_for_pid
ok 2 /sysdeps/close_all
ok 3 /sysdeps/poll_invalid
ok 4 /sysdeps/poll_high_fd
ok 5 /sysdeps/poll_negative
ok 6 /sysdeps/set_all_close_on_exec
# Obtained high fd 1024
# _dbus_poll() is implemented in terms of poll()
# 1 event(s) ready immediately
# A copy of stdout was ready
# End of sysdeps tests
```

</details>

<a id="command-53"></a>

<details>
<summary>test-syslog.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-syslog.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-syslog --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-syslog --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sf356cc085fb4a75650b3b865e599d94f
1..1
# Start of syslog tests
ok 1 /syslog/normal
# End of syslog tests
```

</details>

<a id="command-54"></a>

<details>
<summary>test-syslog_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-syslog_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syslog --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syslog --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sb9cac2efb3b263b8d123fc60f6d5f39b
1..1
# Start of syslog tests
ok 1 /syslog/normal
# End of syslog tests
```

</details>

<a id="command-56"></a>

<details>
<summary>test-uid-permissions_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-uid-permissions_with_config.test</code>
- Execution UID: 0
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sd611176b334c59915a92faf2b73faf51
1..4
# Start of uid-permissions tests
# Start of uae tests
dbus-daemon[124]: rejected attempt to call UpdateActivationEnvironment by connection :1.0 (uid=65534 pid=122 comm="/usr/libexec/installed-tests/dbus/test-uid-permiss" label="unconfined_u:unconfined_r:spc_t:s0") with uid 65534
ok 1 /uid-permissions/uae/other
# End of uae tests
ok 2 /uid-permissions/monitor/root
ok 3 /uid-permissions/monitor/messagebus
ok 4 /uid-permissions/monitor/other
# Start of monitor tests
dbus-daemon[126]: Connection :1.0 (uid=0 pid=122 comm="/usr/libexec/installed-tests/dbus/test-uid-permiss" label="unconfined_u:unconfined_r:spc_t:s0") became a monitor.
dbus-daemon[126]: Monitoring connection :1.0 closed.
dbus-daemon[128]: Connection :1.0 (uid=977 pid=122 comm="/usr/libexec/installed-tests/dbus/test-uid-permiss" label="unconfined_u:unconfined_r:spc_t:s0") became a monitor.
dbus-daemon[128]: Monitoring connection :1.0 closed.
dbus-daemon[130]: rejected attempt to call BecomeMonitor by connection :1.0 (uid=65534 pid=122 comm="/usr/libexec/installed-tests/dbus/test-uid-permiss" label="unconfined_u:unconfined_r:spc_t:s0") with uid 65534
# End of monitor tests
# End of uid-permissions tests
```

</details>

<a id="command-57"></a>

<details>
<summary>test-userdb.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-userdb.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-userdb --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-userdb --tap
```

**Output:**

```text
TAP version 14
# random seed: R02Sbeb21db9e4e4f9d69af8e865828e7848
1..1
# Start of userdb tests
# Groups of uid 0:
# [0]: 0
# Groups of uid 2000:
# [0]: 2000
ok 1 /userdb/groups_from_uid
# Total: 1 groups
# uid 31337 doesn't exist: (no errno)
# Getting groups from non-uid failed as expected: org.freedesktop.DBus.Error.Failed: Looking up user ID 31337: not found
# End of userdb tests
```

</details>

<a id="command-58"></a>

<details>
<summary>test-userdb_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-userdb_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-userdb --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-userdb --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S284e6f562dadf5f261e288010662f6f1
1..1
# Start of userdb tests
# Groups of uid 0:
# [0]: 0
# Groups of uid 2000:
# [0]: 2000
ok 1 /userdb/groups_from_uid
# Total: 1 groups
# uid 31337 doesn't exist: (no errno)
# Getting groups from non-uid failed as expected: org.freedesktop.DBus.Error.Failed: Looking up user ID 31337: not found
# End of userdb tests
```

</details>

<a id="command-59"></a>

<details>
<summary>test-variant.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-variant.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env /usr/libexec/installed-tests/dbus/test-variant --tap&quot;}</code>
**Command and arguments:**

```sh
env /usr/libexec/installed-tests/dbus/test-variant --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S4544a79db519fb753317b8a59f1a4a33
1..2
# Start of variant tests
ok 1 /variant/simple
ok 2 /variant/oom
# End of variant tests
```

</details>

<a id="command-60"></a>

<details>
<summary>test-variant_with_config.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-variant_with_config.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;output&quot;: &quot;TAP&quot;, &quot;exec&quot;: &quot;env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-variant --tap&quot;}</code>
**Command and arguments:**

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-variant --tap
```

**Output:**

```text
TAP version 14
# random seed: R02S8d6f727361b00d53cb14973b8a9dc31d
1..2
# Start of variant tests
ok 1 /variant/simple
ok 2 /variant/oom
# End of variant tests
```

</details>

<a id="command-61"></a>

<details>
<summary>manual-backtrace — PASS (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/dbus/manual-backtrace
```

**Output:**

```text
  D-Bus not built with -rdynamic so unable to print a backtrace
```

</details>

<a id="command-62"></a>

<details>
<summary>manual-dir-iter — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/libexec/installed-tests/dbus/manual-dir-iter</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/dbus/manual-dir-iter /usr/libexec/installed-tests/dbus/data
```

**Output:**

```text
+++ manual-dir-iter: auth
+++ manual-dir-iter: equiv-config-files
+++ manual-dir-iter: invalid-config-files
+++ manual-dir-iter: invalid-messages
+++ manual-dir-iter: invalid-service-files-system
+++ manual-dir-iter: sha-1
+++ manual-dir-iter: systemd-activation
+++ manual-dir-iter: valid-config-files
+++ manual-dir-iter: valid-config-files-system
+++ manual-dir-iter: valid-messages
+++ manual-dir-iter: valid-service-files
+++ manual-dir-iter: valid-service-files-system
+++ manual-dir-iter: dbus-installed-tests.aaprofile
```

</details>

<a id="command-63"></a>

<details>
<summary>manual-tcp — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/libexec/installed-tests/dbus/manual-tcp</code>
**Command and arguments:**

Executable: <code>python3</code>. Program option: <code>-c</code>.

Recorded program passed as one argument:

```python
import subprocess,sys;rc=0
for f in ["ipv4","ipv6"]:
 print("ADDRESS FAMILY",f,flush=True);r=subprocess.run([sys.argv[1],f]);rc=rc or r.returncode
sys.exit(rc)
```

Arguments after the program (in order):

```json
[
  "/usr/libexec/installed-tests/dbus/manual-tcp"
]
```

**Output:**

```text
ADDRESS FAMILY ipv4
0: tcp:host=localhost,port=34923,family=ipv4,guid=9ce1702de47d9a84c93f610c6b1b7e4c 
1: tcp:host=localhost,port=37223,family=ipv4,guid=7a55a300fb5ef36a319d2b556b1b7e4c 
2: tcp:host=localhost,port=34923,family=ipv4,guid=1f1cb84474940b85158bd1d66b1b7e4c 
3: tcp:host=localhost,port=46311,family=ipv4,guid=2982bb6c856f32608c3ee3786b1b7e4c 
4: tcp:host=localhost,port=41037,family=ipv4,guid=51b35d2beaa77b244d438cf16b1b7e4c 
5: tcp:host=localhost,port=42191,family=ipv4,guid=65c69e725a1986d8d53645d76b1b7e4c 
6: tcp:host=localhost,port=33461,family=ipv4,guid=81cf6ba63976516a10ed51a16b1b7e4c 
986: tcp:host=localhost,port=38943,family=ipv6,guid=bad3f36d0f02827e0ce4eab96b1b7e4d 
987: tcp:host=localhost,port=39007,family=ipv6,guid=eb0800fc0ab8ad42b1c295526b1b7e4d 
988: tcp:host=localhost,port=38371,family=ipv6,guid=a0fae9836a1bbe060b414c726b1b7e4d 
989: tcp:host=localhost,port=34319,family=ipv6,guid=131a000c0a3c7645e83725e26b1b7e4d 
990: tcp:host=localhost,port=35761,family=ipv6,guid=01d9ee6427a39b70d725b15c6b1b7e4d 
991: tcp:host=localhost,port=43779,family=ipv6,guid=bf0ce49fa8f6a7b94b09d18b6b1b7e4d 
992: tcp:host=localhost,port=34269,family=ipv6,guid=8f137d2ea1124258e84254176b1b7e4d 
993: tcp:host=localhost,port=42077,family=ipv6,guid=61c11c0ba3381ce1f55d13ef6b1b7e4d 
994: tcp:host=localhost,port=36727,family=ipv6,guid=bbe4ed1fcb67a2108be868026b1b7e4d 
995: tcp:host=localhost,port=39841,family=ipv6,guid=d5171f1ac23b90cce0bb2bab6b1b7e4d 
996: tcp:host=localhost,port=39835,family=ipv6,guid=2c2d6547181887678ebdd8206b1b7e4d 
997: tcp:host=localhost,port=33401,family=ipv6,guid=2c1694367dd013ea0200b82d6b1b7e4d 
998: tcp:host=localhost,port=33487,family=ipv6,guid=be9fc6165f0834326b0ea8ae6b1b7e4d 
999: tcp:host=localhost,port=44345,family=ipv6,guid=381b235eb109ee25527a960b6b1b7e4d
```

</details>

<a id="command-64"></a>

<details>
<summary>manual-test-thread-blocking — PASS (exit 0)</summary>

- Environment: **E2**
**Command and arguments:**

```sh
/usr/libexec/installed-tests/dbus/manual-test-thread-blocking
```

**Output:**

```text
TAP version 14
# random seed: R02S92896eb9ec49b8c6962f8e2f3b33822c
1..1
# Bug Reference: https://bugs.freedesktop.org/show_bug.cgi?id=102839
# Resetting test timeout (reference: 0x55f09483f220; factor: 1)
# thread 0x55f0948418a0: 0/1000
# thread 0x55f094841560: 0/1000
# thread 0x55f094841700: 0/1000
ok 1 /thread-blocking
# thread 0x55f094841a40: 800/1000
# thread 0x55f094841700: 800/1000
# thread 0x55f094841700: 900/1000
# thread 0x55f094841a40: 900/1000
# thread 0x55f094841560: 800/1000
# thread 0x55f094841700: finishing
# thread 0x55f0948418a0: 900/1000
# thread 0x55f094841a40: finishing
# thread 0x55f094841560: 900/1000
# thread 0x55f0948418a0: finishing
# thread 0x55f094841560: finishing
# Time since timeout reset 0x55f09483f220: 8.028 seconds
# slow test /thread-blocking executed in 9.05 secs
```

</details>

[Saved scripts and complete original logs](appendix.md).
