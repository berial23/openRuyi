# rtkit — riscv64 individual commands and output

[Return to the reviewer report](README.md#test-results).

Every executed installed-test entry is recorded below, including its exact arguments, environment, final result, exit status, prerequisites and the complete output excerpt retained in the original report. No entry is hidden behind numbered pages. The main report separately lists every unexecuted entry, candidate command and missing prerequisite; those entries have no process output.

**1 executed entries:** 1 passed.

## Individual command records

Expand a named entry to read its command and output. Failed entries are expanded by default.

<a id="command-1"></a>

<details>
<summary>rtkit-test — PASS (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/rtkit/rtkit-test
```

**Output:**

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

</details>

[Saved scripts, complete logs and original filename mapping](appendix.md).
