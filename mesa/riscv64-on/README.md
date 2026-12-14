# mesa 26.3.1 — riscv64 / tests ON

[Package result overview](../README.md)

## Result at a glance

| Build | Installation | Test file check | Smoke | Installed test results |
|---|---|---|---|---|
| FAIL | NOT RUN | NOT RUN | NOT RUN | Not run: build failed |

| Read this section | What it shows |
|---|---|
| [Build details](build.md) | Actual build command/method, outcome, check output and build failure if any |
| [Installation / smoke commands](commands.md) | Exact installation, ownership, dependency, fixture and smoke commands with exit status and key output |
| [Every installed test file](files.md) | Complete named file lists, ownership, permissions, roles, and test-entry links |
| [Every test command and result](tests.md) | Commands, arguments, execution status, output, and failure/skip/prerequisite reasons |
| [Archive file guide](artifact-guide.md) | Meaning of every file in the retained original archive; downloading is optional |

<a id="failure-explanations"></a>

## Failure and prerequisite explanations

The %check lp_test_arit case reports round.v1/round.v4 mismatches at +/-0.5 (expected signed zero, produced +/-1). No successful ON RPMs were produced.


## Test environment

| Item | Recorded value |
|---|---|
| Architecture | riscv64 |
| Test container | openRuyi Creek |
| Host | openRuyi Creek |
| Platform | SpacemiT K3 Pico-ITX |
| Kernel | Linux openruyi 7.3.4-2.0_561.1.or #1 SMP PREEMPT_DYNAMIC Wed Nov 11 12:08:11 UTC 2026 riscv64 GNU/Linux |
| Podman | 5.8.2 |
| Firmware | 2022.10-g1f3cd97b |
<a id="build"></a>

## Build

**FAIL** — native openRuyi container rpmbuild. [Command, checks and output](build.md).

<a id="installation"></a>

## Installation, file checks and smoke

**NOT RUN**: no successful RPMs were produced for this profile.
<a id="test-results"></a>

## Installed test results

**NOT RUN: build failed before successful RPM generation.** [Recorded build failure and runtime status](tests.md).

<a id="files"></a>

## Installed test files

0 recorded installed test-related paths in this profile. [Complete grouped file inventory](files.md).

<a id="scripts-and-files"></a>

## Execution scripts and file guide

These are the actual saved execution files. The report above explains their commands and outcomes without requiring the reader to run them.

| File | Purpose | View |
|---|---|---|
| <code>native-build.py</code> | Builds the unchanged recipe and records build stages and outputs. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-on/scripts/native-build.py) |
| <code>native-host-driver.py</code> | Prepares matching build dependencies and runs the OFF/ON native containers. | [View saved file](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-on/scripts/native-host-driver.py) |

[Guide to every original archive member](artifact-guide.md).

## Source and RPM identity

- Tested source commit: <code>78a3c527b4561326d06fee310ec4cf1482487cec</code>
- SPEC SHA256: <code>798e96efc5669083cc03c89d410d76448c0ecd183589c5236955e08df6d955bb</code>
- PR: [https://github.com/openRuyi-Project/openRuyi/pull/2100](https://github.com/openRuyi-Project/openRuyi/pull/2100)
- PR head checked for this documentation: <code>2545a548efc51ec89d49df9fd85a5f1f8bd09e67</code>
- Complete PR package files match the tested inputs: **yes**.

| Installed RPM | SHA256 |
|---|---|

## Optional original artifacts

The results, commands and explanations above can be read directly in the browser. These original artifacts are retained for deeper inspection:

- [Full original execution archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-on/logs.tar.gz)
- [Original build output archive](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-on/build-logs.tar.gz)
- [Original machine-readable result](https://github.com/berial23/openRuyi/blob/00be7d13aaa87619e686d295983ab1b0e35a10cb/mesa/riscv64-on/results.json)
