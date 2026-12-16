# mesa — riscv64 commands, skipped/failed entries and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

The tests ON build failed before RPM generation. Installed-test entries: **0**; ON installation and runtime execution: **not run**. The recorded build-time skip and failure commands and their output are retained below.

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | riscv64 |
| Test container | openRuyi Creek |
| Host | openRuyi Creek |
| Platform | SpacemiT K3 Pico-ITX |
| Kernel | 7.3.4-2.0_561.1.or |
| Podman | 5.8.2 |
| Firmware | 2022.10-g1f3cd97b |

</details>

**tests ON build failed. No ON installation or installed-test process ran.**

## Skipped, prerequisite-limited and failed entries

## Build-time skipped and failed checks

<details>
<summary>tests ON — build-time skipped/failed checks</summary>

**Recorded build-check invocation:**

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

**Recorded skipped/failed case output:**

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.02s
 96/107 llvmpipe - mesa:lp_test_arit                          FAIL             0.42s   exit status 1
```

### nouveau - mesa:nvk_rs

Result: **SKIP**; process exit: **0**.

```sh
/tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/src/nouveau/vulkan/nvk_rs --test --format pretty
```

Recorded test overrides:

```json
{
  "LD_LIBRARY_PATH": "/tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/subprojects/paste-1.0.15:/tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/src/nouveau/compiler",
  "MESON_TEST_ITERATION": "1",
  "MALLOC_PERTURB_": "27",
  "ASAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1",
  "UBSAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1",
  "MSAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1"
}
```

Recorded output:

```text

running 0 tests

test result: ok. 0 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.00s
```

The Rust harness reported zero tests and Meson classified the case as SKIP.

### llvmpipe - mesa:lp_test_arit

Result: **FAIL**; process exit: **1**.

```sh
/tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/src/gallium/drivers/llvmpipe/lp_test_arit
```

Recorded test overrides:

```json
{
  "MESON_TEST_ITERATION": "1",
  "MALLOC_PERTURB_": "90",
  "ASAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1",
  "UBSAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1",
  "MSAN_OPTIONS": "halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1"
}
```

Recorded output:

```text
round.v1(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v1(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
round.v4(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v4(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
```

The rounding output differs from the reference at ±0.5; this is the retained build failure.

</details>

## Build failure commands and output

- Final build result: **FAIL**
- Actual build method: native openRuyi container rpmbuild
- OBS result: unresolvable: nothing provides python3.15dist(packaging) needed by python3-rpm-generators, nothing provides python(abi) = 3.15 needed by python3-rpm-generators, (got version 3.14 provided by python3), (got version 3.14 provided by python3), (got version 3.14 provided by python3-bootstrap)

## Recorded RPM build invocation

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/mesa' \
  --define \
  '_smp_build_ncpus 6' \
  /bundle/mesa/mesa.spec
```

Exit: **1**.

## Build failure

The %check lp_test_arit case reports round.v1/round.v4 mismatches at +/-0.5 (expected signed zero, produced +/-1). No successful ON RPMs were produced.

## build/rpmbuild.log

Key recorded output:

```text
Reading /var/tmp/rpm-tmp.7UNxOL
Executing(%mkbuilddir): /usr/bin/bash -e /var/tmp/rpm-tmp.xIkyEF
Executing(%prep): /usr/bin/bash -e /var/tmp/rpm-tmp.gxHgbd
Executing(%generate_buildrequires): /usr/bin/bash -e /var/tmp/rpm-tmp.VtF9AR
Executing(%conf): /usr/bin/bash -e /var/tmp/rpm-tmp.Fkvd32
The Meson build system
Version: 1.12.1
Source dir: /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1
Dependency valgrind for host machine skipped: feature valgrind disabled
Program sphinx-build skipped: feature html-docs disabled
 34/107 compiler+rs - mesa:compiler_test                      OK               0.11s   47 subtests passed
 76/107 nouveau - mesa:nil                                    OK               0.02s   1 subtests passed
 77/107 nouveau - mesa:nak                                    OK               0.02s   5 subtests passed
Ok:                105 
Fail:              1   
Skipped:           1   
106/107 llvmpipe - mesa:lp_test_format                        OK               3.55s
107/107 llvmpipe - mesa:lp_test_blend                         OK               9.58s

Summary of Failures:
 96/107 llvmpipe - mesa:lp_test_arit                          FAIL             0.42s   exit status 1
Full log written to /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/meson-logs/testlog.txt
RPM build errors:
```
## build/rpmbuild.stderr.log

Key recorded output:

```text
+ export LLVM_CONFIG=/usr/bin/llvm-config-22
+ LLVM_CONFIG=/usr/bin/llvm-config-22
+ set +x
+ umask 022
+ cd /tmp/rpmbuild/BUILD/mesa-26.3.1-build
+ rm -rf mesa-26.3.1
+ /usr/lib/rpm/rpmuncompress -x -C mesa-26.3.1 /bundle/mesa/mesa-26.3.1.tar.xz
+ /usr/bin/meson install -C riscv64-openruyi-linux --no-rebuild
+ /usr/lib/rpm/find-debuginfo -j6 --build-id-seed 26.3.1-1.nor.it20261211on --unique-debug-suffix -26.3.1-1.nor.it20261211on.riscv64 --unique-debug-src-base mesa-26.3.1-1.nor.it20261211on.riscv64 /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1
+ /usr/lib/rpm/brp-compress
+ /usr/lib/rpm/brp-remove-la-files
+ /usr/lib/rpm/brp-openruyi
+ cd mesa-26.3.1
+ /usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
error: Bad exit status from /var/tmp/rpm-tmp.d74f8R (%check)
    Bad exit status from /var/tmp/rpm-tmp.d74f8R (%check)
```

Structured build-check result:

```json
{
  "Ok": 105,
  "Fail": 1,
  "Skipped": 1
}
```

RPM generation did not complete successfully. Installation, OFF/ON file checks and installed-test execution for this profile are **NOT RUN**.

## Failing arithmetic cases from the build test log

```text
command:      MESON_TEST_ITERATION=1 MSAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1 ASAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1 MALLOC_PERTURB_=90 UBSAN_OPTIONS=halt_on_error=1:abort_on_error=1:print_summary=1:print_stacktrace=1 /tmp/rpmbuild/BUILD/mesa-26.3.1-build/mesa-26.3.1/riscv64-openruyi-linux/src/gallium/drivers/llvmpipe/lp_test_arit
----------------------------------- stdout -----------------------------------
round.v1(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v1(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
round.v4(-0.5): ref = -0, out = -1, precision = -inf bits, FAIL
round.v4(0.5): ref = 0, out = 1, precision = -inf bits, FAIL
==============================================================================

=================================== 97/107 ===================================
test:         zink - mesa:zink_format_test
```

[Saved scripts and complete original logs](appendix.md).
