# colord 1.4.8 — installation validation

This report covers the unchanged openRuyi SPEC with `%bcond tests 0`. Each architecture was tested in fresh openRuyi Creek containers with optional test installation disabled and enabled.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (native) | PASS / PASS / PASS | 1 passed; 1 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (native) | PASS / PASS / PASS | 1 passed; 1 passed with upstream skips |

## Findings and limits

Both native builds with tests enabled passed. The corresponding OBS builds failed the ICC store check because the fixture was identified as `application/octet-stream`. The dependency list did not include `shared-mime-info`. The daemon entry passed on both architectures, and the private API entry passed with upstream skips.

## Installed test results

The tables list the upstream test entries and process exit codes for builds with tests enabled. A passing entry can include skipped subtests.

<a id="x86_64-off"></a>

### x86_64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="x86_64-on"></a>

### x86_64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `colord-private.test` | Passed with upstream skips | 0 |
| `colord-daemon.test` | Passed | 0 |

<a id="riscv64-off"></a>

### riscv64 with tests disabled

Installation and smoke checks passed. The optional test files were absent.

<a id="riscv64-on"></a>

### riscv64 with tests enabled

| Test entry | Result | Exit code |
|---|---|---:|
| `colord-private.test` | Passed with upstream skips | 0 |
| `colord-daemon.test` | Passed | 0 |

## Source revision

Upstream commit [`1adeed772015`](https://github.com/openRuyi-Project/openRuyi/commit/1adeed772015c2d82090029aa5163dc5a6797a99) · SPEC SHA-256 `0810dd2abbd7931a2f83d55aa2fff826c4a7be47ab52624f0a222e065a763bfe`
