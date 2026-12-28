# rtkit · riscv64 · Record some test commands and actual outputs


**1 entry (1 passed)**

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. rtkit-test · PASS

Check whether the service grants higher scheduling priorities.

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

<details>
<summary>Command output · exit 0</summary>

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
	SCHED_RESET_ON_FORK: yes
	SCHED_RR with priority 10
```

</details>

<a id="command-1"></a>
