# openRuyi installed-test runner

[简体中文](README.zh-CN.md) · [Runner self-tests](#self-tests) · [Download the complete bundle](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/installed-test-runner.tar.gz) · [Download runner.py](https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/runner.py) · [SHA-256 checksums](SHA256SUMS)

Run installed tests by package or case name and collect a [JSON report](#results) with per-case logs. The standalone [runner.py](runner.py) needs Python 3.9 or newer on Linux and uses only the standard library. It runs commands as the current user. Use trusted manifests in an isolated environment.


Package selection: [Source screening tool](screening/README.md) · [243 initial candidates](screening/curated/initial_candidates_243.txt) · [36 reviewed packages](screening/curated/reviewed_capability_36.txt) · [29 selected packages](screening/curated/final_candidates_29.txt).

The `screening/` directory contains the complete source screening tool, configuration snapshot and review results. See its [download and replay instructions](screening/README.md#使用方法). The runner bundle below provides the installed-test execution tools.

## Quick start

The bundle includes a two-case demo that works without installing any test RPMs. Run these commands in an empty directory with curl, tar and sha256sum available.

```sh
base=https://raw.githubusercontent.com/berial23/openRuyi/test-reports/installed-tests-reviewer-guide-20261214/installed-test-runner/
curl -fsSLO "${base}installed-test-runner.tar.gz"
curl -fsSLO "${base}SHA256SUMS"
grep '  installed-test-runner.tar.gz$' SHA256SUMS | sha256sum -c -
tar -xzf installed-test-runner.tar.gz
cd installed-test-runner
python3 runner.py --suite examples/demo.json --list
python3 runner.py --suite examples/demo.json --output test-results
```

Expect one `PASS`, one `SKIP` and an overall exit code of 0. The first output line gives the new run directory. See [Runner self-tests](#self-tests) for the nine checks.

## Run a package

Install the matching tests-enabled RPMs, runtime dependencies and fixtures first. For gcab, check that `/usr/share/installed-tests/libgcab-1.0/` contains the upstream descriptors.

```sh
python3 runner.py --suite examples/gcab.json --list
python3 runner.py --suite examples/gcab.json --case '*self-test*' --timeout 120
```

| Option | Behavior |
|---|---|
| `--suite FILE_OR_DIR` | Read one JSON manifest or the top-level JSON files in a directory. |
| `--inventory PACKAGE=FILE` | Read an installed-test inventory with an `entries` array. Only `PENDING` entries run. `BLOCKED_*` entries keep their reason. |
| `--package GLOB`, `--case GLOB` | Quote shell patterns. Repeated values of one option are alternatives. Both package and case filters must match. |
| `--list` | Show matching cases without executing them. |
| `-j N` | Default is 1. Use concurrency only for independent tests. |
| `--timeout SECONDS` | Override each case's timeout. The default is 300 seconds. |
| `--output DIR` | Create a unique run directory under DIR, which defaults to `test-results`. |

Both input options can be repeated. Without either option, the runner reads manifests from `/usr/share/openruyi/installed-tests/`. Use a pre-execution inventory from the matching installation. A historical inventory can help inspect names with `--list`. Its commands may depend on a specific test user, bus, hardware or data.

## Add a package

Give each case a unique name within its package. Commands are argument arrays. Set `cwd` relative to the manifest, or supply an absolute directory. The default for explicit cases is the manifest directory.

```json
{
  "version": 1,
  "package": "example",
  "cases": [
    {
      "name": "parser/utf8",
      "command": ["sh", "check.sh", "utf8"],
      "environment": {"LANG": "C.UTF-8"},
      "timeout": 60
    }
  ]
}
```

Provide `check.sh` alongside the manifest. The runner passes a private writable directory in `OPENRUYI_TEST_WORKDIR`, closes stdin and combines stdout and stderr into a case log. The package script must check package-specific assertions. Return 0 for success, 77 for an upstream skip, or another nonzero code for failure. The runner also detects common TAP and GoogleTest failure markers.

- [Demo](examples/demo.json) is self-contained.
- [gcab](examples/gcab.json) loads `[Test] Exec` and `TestEnvironment` from upstream `.test` descriptors recursively. Descriptors and inventories use the caller's working directory by default.
- [HDF5](examples/hdf5.json) uses [a shared script](examples/hdf5.sh). Export `srcdir` with the absolute path to the matching test data.
- [MariaDB](examples/mariadb.json) illustrates [a suite wrapper](examples/mariadb.sh) for `main.select`. This example has not been validated against an installed RPM.

## Results

Each `run-*/results.json` records the architecture, UTC timestamps, totals, status counts and individual results. Each case includes `package`, `name`, `status`, `exit_code`, `duration_s` and `log_path` relative to its run directory. A signal produces a negative exit code. A case that never started has a null exit code. On timeout the standalone runner sends TERM to the process group, then KILL after 0.3 seconds. Do not detach test processes. Keep secrets out of test output.

| Exit code | Meaning |
|---|---|
| 0 | Listing succeeded or all cases passed or skipped |
| 1 | At least one FAIL, TIMEOUT, ERROR or BLOCKED |
| 2 | Invalid arguments, input or output error, or no matches |
| 130 | Interrupted execution |

<a id="self-tests"></a>
## Runner self-tests

[CLI tests](test_runner.py) cover items 1–5 and [plan and adapter tests](test_plan.py) cover items 6–9. Follow Quick start to extract the complete bundle. Run the commands below in `installed-test-runner/` on Linux with Python 3.9 or later, `sh` and standard shell utilities. The tests run offline without target RPMs, Podman or root access.

```sh
python3 -B -m unittest -v test_runner test_plan
```

Expect nine `ok` lines, then `Ran 9 tests in …s` and `OK`, with exit code 0. Each command below runs one test and should report `Ran 1 test` and `OK`. The samples intentionally produce failures, skips, timeouts and nonzero exits. Check the final unittest result. Temporary directories are cleaned up automatically.

| # | Coverage | Run individually | Expected behavior |
|---|---|---|---|
| 1 | Filtering and script I/O | `python3 -B -m unittest -v test_runner.RunnerTests.test_filter_list_and_script` | Listing selects only first / run/test and creates no results. The log contains a b yes followed by err. Two runs use distinct work directories. |
| 2 | Parallel execution and status mapping | `python3 -B -m unittest -v test_runner.RunnerTests.test_outcomes` | Two workers handle six samples. Expect 1 PASS, 3 FAIL, 1 SKIP and 1 ERROR. The runner returns 1 and preserves codes 5 and 77. A missing command has a null exit code. |
| 3 | Timeout and process cleanup | `python3 -B -m unittest -v test_runner.RunnerTests.test_timeout_kills_descendant_and_continues` | The 0.2 s override takes precedence over 5 s. The first case times out, retains begin in the log and leaves no leaked marker. The next case passes. |
| 4 | Descriptor and inventory inputs | `python3 -B -m unittest -v test_runner.RunnerTests.test_inventory_and_descriptor` | The .test and JSON cases print a=b and ran. The manual case is BLOCKED with reason needs display and a null exit code. |
| 5 | Preflight validation | `python3 -B -m unittest -v test_runner.RunnerTests.test_invalid_before_execution` | An empty selection, NaN timeout, zero workers, duplicate case, string command and negative timeout each return 2. No unexpected marker is created. |
| 6 | Timeout signals | `python3 -B -m unittest -v test_plan.PlanTests.test_timeout_policy_preserves_process_status` | Zero grace records SIGKILL (−9). A 0.3 s grace period records SIGTERM (−15). Both outcomes remain TIMEOUT. |
| 7 | Difference classification | `python3 -B -m unittest -v test_plan.PlanTests.test_strict_difference_categories` | Distinguish a changed timeout exit code, a changed skip marker on a passing entry and a new failure. |
| 8 | Plan coverage and isolation | `python3 -B -m unittest -v test_plan.PlanTests.test_unique_paths_and_private_environments` | Each reference path occurs exactly once per package. Check the colord ICC directory and the private mount assignments for dbus and systemd. |
| 9 | Selection during setup | `python3 -B -m unittest -v test_plan.PlanTests.test_preparation_cannot_reschedule_a_case` | After enumeration and setup, excluded entries remain NOT_SELECTED and selected entries stay PENDING even if setup resets an excluded entry. |

Item 8 reads bundled snapshots for [x86_64](fixtures/x86_64.json) (29 packages, 3,291 paths) and [riscv64](fixtures/riscv64.json) (27 packages, 3,158 paths). It checks path and environment assignments without executing the 6,449 entries.

## Optional native container adapter

[Host scheduler](native.py) · [Container adapter](acceptance.py)

For maintainers with an existing openRuyi validation bundle, `python3 runner.py native RUN_ID PACKAGE` uses the trusted `plan.json` one directory above the runner. It requires matching local Podman images, RPMs, scripts, mounts and fixture data. Review all commands, users, permissions and mounts before running. The adapter verifies frozen inputs and uses the archived harness's immediate KILL policy at timeout. Inspect each suite's `result.json`, `runner.jsonl` and `done.json` for test verdicts. A completed queue can contain test failures.

The public bundle includes the runner, adapters, examples and unit tests. It does not include a prepared test host, machine-specific plans or RPMs. For a portable run, use the manifest interface above.
