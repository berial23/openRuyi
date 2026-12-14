# Passed — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/libexec/installed-tests/rtkit/rtkit-test</code>](#entry-1) | Executed | <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code> | 0 | Recorded command completed successfully. |

---

<a id="entry-1"></a>

## rtkit-test

- File / descriptor: <code>/usr/libexec/installed-tests/rtkit/rtkit-test</code>
- Final result: **Passed**
- Attempt: Executed
- Recorded exit code: 0

Recorded command completed successfully.

Recorded command and arguments:

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

Key recorded output (14 total output lines):

```text
Max realtime priority is: 20
Min nice level is: -15
Rttime limit is: 200000 ns
before:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
Successfully became high priority.
after high priority:
	SCHED_RESET_ON_FORK: yes
	SCHED_OTHER with nice level: -10
Successfully became realtime.
after realtime:
	SCHED_RR with priority 10
```

Original output member: <code>runtime/test-0000.log</code>. The [artifact guide](artifact-guide.md) maps archive filenames to their commands and purpose.
