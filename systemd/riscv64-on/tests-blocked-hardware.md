# Hardware prerequisites missing — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual</code>](#entry-1) | Not executed | <code>/usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual</code> | — | Required fixture/environment: a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed. |

---

<a id="entry-1"></a>

## test-reread-partition-table-manual

- File / descriptor: <code>/usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual</code>
- Final result: **Hardware prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Required fixture/environment: a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed.

Prerequisites / supplied fixture requirements:

- a disposable partitioned block device and permission to issue BLKRRPART; no disposable block device is exposed

Recorded candidate command (not executed for this result):

```sh
/usr/lib/systemd/tests/unit-tests/manual/test-reread-partition-table-manual
```

No process output exists for this entry because the required scenario was not executed.
