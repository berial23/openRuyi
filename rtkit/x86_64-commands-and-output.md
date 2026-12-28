# rtkit · x86_64 · Record some test commands and actual outputs

**1 entry (1 failed)**

Scheduling changes were denied in the x86_64 container. The test process returned zero despite reporting both denials.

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
