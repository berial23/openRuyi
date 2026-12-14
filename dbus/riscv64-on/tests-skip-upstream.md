# Skipped by upstream — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh.test</code>](#entry-1) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap</code> | 0 | - this test can only be run as root |
| [<code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test</code>](#entry-2) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap</code> | 0 | - this test can only be run as root |
| [<code>/usr/share/installed-tests/dbus/test-assertions.test</code>](#entry-3) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-assertions --tap</code> | 0 | Assertions disabled; Assertions or checks disabled |
| [<code>/usr/share/installed-tests/dbus/test-assertions_with_config.test</code>](#entry-4) | Executed | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap</code> | 0 | Assertions disabled; Assertions or checks disabled |
| [<code>/usr/share/installed-tests/dbus/test-sd-activation.test</code>](#entry-5) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-sd-activation --tap</code> | 0 | DBUS_TEST_DATA not set |
| [<code>/usr/share/installed-tests/dbus/test-uid-permissions.test</code>](#entry-6) | Executed | <code>env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap</code> | 0 | DBUS_TEST_DATA not set |

---

<a id="entry-1"></a>

## test-apparmor-activation.sh.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

- this test can only be run as root

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap"
}
```

Key recorded output (1 total output lines):

```text
1..0 # SKIP - this test can only be run as root
```

Upstream skip output:

```text
1 × - this test can only be run as root
```

Original output member: <code>runtime/entry-00002.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## test-apparmor-activation.sh_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

- this test can only be run as root

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap"
}
```

Key recorded output (1 total output lines):

```text
1..0 # SKIP - this test can only be run as root
```

Upstream skip output:

```text
1 × - this test can only be run as root
```

Original output member: <code>runtime/entry-00003.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## test-assertions.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-assertions.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Assertions disabled; Assertions or checks disabled

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-assertions --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-assertions --tap"
}
```

Key recorded output (10 total output lines):

```text
TAP version 14
# random seed: R02Sea9e010054d3975d8272f3e48096cbe9
1..5
# Start of assertions tests
ok 1 /assertions/assert # SKIP Assertions disabled
ok 2 /assertions/assert_error_is_set # SKIP Assertions or checks disabled
ok 3 /assertions/assert_error_is_clear # SKIP Assertions or checks disabled
ok 4 /assertions/assert_error_xor_true # SKIP Assertions or checks disabled
ok 5 /assertions/assert_error_xor_false # SKIP Assertions or checks disabled
# End of assertions tests
```

Upstream skip output:

```text
1 × Assertions disabled
4 × Assertions or checks disabled
```

Original output member: <code>runtime/entry-00004.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-4"></a>

## test-assertions_with_config.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-assertions_with_config.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

Assertions disabled; Assertions or checks disabled

Recorded command and arguments:

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap"
}
```

Key recorded output (10 total output lines):

```text
TAP version 14
# random seed: R02Sc08ab980891b98252388c6dfe3913119
1..5
# Start of assertions tests
ok 1 /assertions/assert # SKIP Assertions disabled
ok 2 /assertions/assert_error_is_set # SKIP Assertions or checks disabled
ok 3 /assertions/assert_error_is_clear # SKIP Assertions or checks disabled
ok 4 /assertions/assert_error_xor_true # SKIP Assertions or checks disabled
ok 5 /assertions/assert_error_xor_false # SKIP Assertions or checks disabled
# End of assertions tests
```

Upstream skip output:

```text
1 × Assertions disabled
4 × Assertions or checks disabled
```

Original output member: <code>runtime/entry-00005.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-5"></a>

## test-sd-activation.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-sd-activation.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

DBUS_TEST_DATA not set

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-sd-activation --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-sd-activation --tap"
}
```

Key recorded output (27 total output lines):

```text
TAP version 14
# random seed: R02S77172e0fd166d01d553ccd59d4517dab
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

Upstream skip output:

```text
8 × DBUS_TEST_DATA not set
```

Original output member: <code>runtime/entry-00040.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-6"></a>

## test-uid-permissions.test

- File / descriptor: <code>/usr/share/installed-tests/dbus/test-uid-permissions.test</code>
- Final result: **Skipped by upstream**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 2000

DBUS_TEST_DATA not set

Recorded command and arguments:

```sh
env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap
```

Installed descriptor fields:

```json
{
  "type": "session",
  "output": "TAP",
  "exec": "env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap"
}
```

Key recorded output (17 total output lines):

```text
TAP version 14
# random seed: R02S2e1243ab0b25a2903ebaecb0c203395d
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

Upstream skip output:

```text
4 × DBUS_TEST_DATA not set
```

Original output member: <code>runtime/entry-00054.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
