# rtkit — x86_64 individual commands and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **1 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Passed | 1 | 1 | 0 |

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | 7.3.6-200.fc44.x86_64 |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

</details>

This architecture log includes every installed entry: successful commands, upstream skips, failures, hardware-limited probes and commands not run because prerequisites were missing. Recorded output is retained when a process ran; entries not executed explicitly have no process output. No result is hidden behind numbered pages.

**1 installed entries:** 1 passed.

Recorded process runs: **1** (including **0** prerequisite-limited probes); not executed: **0**.

## Skipped, prerequisite-limited and failed entries

**No skipped, failed or prerequisite-limited installed entries were recorded for this architecture.**

## Passed command records

The original successful command records and their output excerpts are retained below.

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

[Saved scripts and complete original logs](appendix.md).
