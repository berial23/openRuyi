# Passed with upstream skips — x86_64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/share/installed-tests/dbus/integration/transient-services.sh.test</code>](#entry-1) | Executed | <code>env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test</code>](#entry-2) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-atomic.test</code>](#entry-3) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-atomic --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-atomic_with_config.test</code>](#entry-4) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-dbus-daemon.test</code>](#entry-5) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test</code>](#entry-6) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-hash.test</code>](#entry-7) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-hash --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-hash_with_config.test</code>](#entry-8) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-misc-internals.test</code>](#entry-9) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-misc-internals --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-misc-internals_with_config.test</code>](#entry-10) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-monitor.test</code>](#entry-11) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-monitor --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-strings.test</code>](#entry-12) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-strings --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-strings_with_config.test</code>](#entry-13) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap</code> | 0 | Command completed; upstream skip output is shown below. |
| [<code>/usr/share/installed-tests/dbus/test-sysdeps.test</code>](#entry-14) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-sysdeps --tap</code> | 0 | Command completed; upstream skip output is shown below. |

---

<a id="entry-1"></a>

## transient-services.sh.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/integration/transient-services.sh.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

Recorded environment:

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/run/bus"
}
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap"
}
```

Key recorded output (8 total output lines):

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

Upstream skip output:

```text
1 × session bus does not appear to be managed by systemd
```

Original output member: <code>runtime/private-fixtures/entry-00000.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## transient-services.sh_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

Recorded environment:

```json
{
  "DBUS_SESSION_BUS_ADDRESS": "unix:path=/tmp/tester/run/bus"
}
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap"
}
```

Key recorded output (8 total output lines):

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

Upstream skip output:

```text
1 × session bus does not appear to be managed by systemd
```

Original output member: <code>runtime/private-fixtures/entry-00001.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## test-atomic.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-atomic.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-atomic --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-atomic --tap"
}
```

Key recorded output (10 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00006.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-4"></a>

## test-atomic_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-atomic_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap"
}
```

Key recorded output (10 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00007.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-5"></a>

## test-dbus-daemon.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap"
}
```

Key recorded output (173 total output lines):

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

Upstream skip output:

```text
15 × DBUS_TEST_DATA not set
1 × Cannot test, only uid 0 is expected to raise fd limit
```

Original output member: <code>runtime/entry-00014.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-6"></a>

## test-dbus-daemon_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap"
}
```

Key recorded output (1344 total output lines):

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

Upstream skip output:

```text
1 × Cannot test, uid 0 is immune to this limit
```

Original output member: <code>runtime/fd-limits/entry-00015.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-7"></a>

## test-hash.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-hash.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-hash --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-hash --tap"
}
```

Key recorded output (10 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00020.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-8"></a>

## test-hash_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-hash_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap"
}
```

Key recorded output (10 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00021.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-9"></a>

## test-misc-internals.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-misc-internals.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-misc-internals --tap"
}
```

Key recorded output (47 total output lines):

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

Upstream skip output:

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

Original output member: <code>runtime/entry-00030.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-10"></a>

## test-misc-internals_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-misc-internals_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap"
}
```

Key recorded output (47 total output lines):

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

Upstream skip output:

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

Original output member: <code>runtime/entry-00031.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-11"></a>

## test-monitor.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-monitor.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-monitor --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-monitor --tap"
}
```

Key recorded output (839 total output lines):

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

Upstream skip output:

```text
6 × DBUS_TEST_DATA not set
```

Original output member: <code>runtime/entry-00032.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-12"></a>

## test-strings.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-strings.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-strings --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-strings --tap"
}
```

Key recorded output (8 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00046.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-13"></a>

## test-strings_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-strings_with_config.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap"
}
```

Key recorded output (8 total output lines):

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

Upstream skip output:

```text
1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)
1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation)
```

Original output member: <code>runtime/entry-00047.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-14"></a>

## test-sysdeps.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sysdeps.test</code>
- Final result: **Passed with upstream skips**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Command completed; upstream skip output is shown below.

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-sysdeps --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-sysdeps --tap"
}
```

Key recorded output (15 total output lines):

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

Upstream skip output:

```text
1 × DBUS_TEST_EXEC not set
```

Original output member: <code>runtime/entry-00050.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
