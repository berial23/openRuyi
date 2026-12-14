# Passed — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/lib/systemd/tests/unit-tests/test-web-util</code>](#entry-1) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-web-util</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-xattr-util</code>](#entry-2) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-xattr-util</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-xdg-autostart</code>](#entry-3) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-xdg-autostart</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/lib/systemd/tests/unit-tests/test-xml</code>](#entry-4) | Executed | <code>/usr/lib/systemd/tests/unit-tests/test-xml</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm</code>](#entry-5) | Executed | <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm</code> | 0 | Recorded command completed successfully. |
| [<code>/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog</code>](#entry-6) | Executed | <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog</code> | 0 | Recorded command completed successfully. |

---

<a id="entry-1"></a>

## test-web-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-web-util</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-web-util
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
/* test_is_valid_documentation_url */
```

Original output member: <code>runtime/entry-00803.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-2"></a>

## test-xattr-util

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-xattr-util</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-xattr-util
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
/* test_xsetxattr */
/* test_getcrtime */
btime: Fri 2026-12-11 04:41:30 UTC
/* test_getxattr_at_malloc */
```

Original output member: <code>runtime/entry-00804.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-3"></a>

## test-xdg-autostart

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-xdg-autostart</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-xdg-autostart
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

Key recorded output (16 total output lines):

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

Original output member: <code>runtime/entry-00805.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-4"></a>

## test-xml

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/test-xml</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/test-xml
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

Key recorded output (0 total output lines):

```text

```

Original output member: <code>runtime/entry-00806.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-5"></a>

## test-ipcrm

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-ipcrm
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

Key recorded output (0 total output lines):

```text

```

Original output member: <code>runtime/entry-00808.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.

---

<a id="entry-6"></a>

## test-watchdog

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0
- Execution UID: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/lib/systemd/tests/unit-tests/unsafe/test-watchdog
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

Key recorded output (15 total output lines):

```text
Initializing watchdog with timeout of 2s
Failed to open any watchdog device.
Failed to open watchdog: No such file or directory
Sleeping 1s…
Pinging...
Failed to ping watchdog: No such file or directory
```

Original output member: <code>runtime/entry-00809.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
