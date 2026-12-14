# Failed — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code>](#entry-1) | Executed | <code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code> | -6 | ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)<br>ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)<br>not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000) |

---

<a id="entry-1"></a>

## manual-test-thread-blocking

- File / descriptor: <code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code>
- Final result: **Failed**
- Attempt: Executed
- Recorded exit code: -6
- Execution UID: 2000

ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)

The program aborted because a threaded D-Bus call exceeded its fixed reply-latency assertion: the captured value is 13,527,365 microseconds against a 10,000,000-microsecond limit. The recorded process exit is `-6` (SIGABRT).

Recorded command and arguments:

```sh
/usr/libexec/installed-tests/dbus/manual-test-thread-blocking
```

Recorded environment:

```json
{
  "DBUS_TEST_DATA": "/usr/libexec/installed-tests/dbus/data",
  "DBUS_TEST_EXEC": "/usr/libexec/installed-tests/dbus",
  "DBUS_TEST_TIMEOUT_MULTIPLIER": "4"
}
```

Key recorded output (25 total output lines):

```text
TAP version 14
# random seed: R02S849aa4945174c1811adaffe2f7cbf31f
1..1
# Bug Reference: https://bugs.freedesktop.org/show_bug.cgi?id=102839
# Resetting test timeout (reference: 0x2b1474a220; factor: 1)
# thread 0x2b1474c570: 0/1000
# thread 0x2b1474c710: 0/1000
# thread 0x2b1474c8b0: 0/1000
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
Bail out!
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527453 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527784 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527453 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527784 <= 10000000)
**
```

Original output member: <code>runtime/normal-thread-scenario/entry-00064.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
