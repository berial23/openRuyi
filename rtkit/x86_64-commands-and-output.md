# rtkit · x86_64 · Record some test commands and actual outputs

**Installed tests** · With `-Dinstalled_tests=true`, RealtimeKit installs `rtkit-test` to check high-priority and real-time scheduling over D-Bus.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – |
| x86_64 | 1 (on) | 1 | 0 | 0 | 1 |
| riscv64 | 0 (off) | 0 | – | – | – |
| riscv64 | 1 (on) | 1 | 1 | 0 | 0 |

On x86_64, `rtkit-test` exited with code 0 but reported that both scheduling requests were denied. Both requests succeeded on riscv64.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<a id="on-1"></a>

## 1. rtkit-test · FAIL

Check whether the service grants higher scheduling priorities.

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

<details>
<summary>Command output · exit 0</summary>

```text
Failed to become high priority: Permission denied
Failed to become realtime: Permission denied
Max realtime priority is: 20
Min nice level is: -15
Rttime limit is: 200000 ns
before:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
after high priority:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
after realtime:
	SCHED_RESET_ON_FORK: no
	SCHED_OTHER with nice level: 0
```

</details>

The daemon could not raise priority. Exit 0 does not establish success.

<a id="command-1"></a>
