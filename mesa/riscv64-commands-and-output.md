# Mesa 26.3.2 — riscv64 commands and output

[Validation report](README.md) · [Scripts and output](appendix.md)

## Final result coverage

| Tests | Installed programs | Passed | Upstream skips at runtime | Hardware prerequisites missing | Cases that failed in setup |
|---|---|---|---|---|---|
| OFF | 0 | 0 | 0 | 0 | 0 |
| ON | 9 | 0 | 0 | 9 | 220 |

<a id="riscv64-off"></a>

## OFF

The harness confirmed that the nine programs and the GoogleTest license were absent. No installed test command applied. [Install and smoke commands](README.md#riscv64-off) · [File check and smoke output](appendix.md#riscv64-off)

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
Ok:                20
Fail:              0
```

<a id="riscv64-on"></a>

## ON

[Install and smoke commands](README.md#riscv64-on) · [Program inventory](README.md#installed-files) · [Checksums](appendix.md#riscv64-on)

### Build-time rounding check and skip

```sh
/usr/bin/meson test -C riscv64-openruyi-linux -j6 --print-errorlogs
```

```text
 79/107 nouveau - mesa:nvk_rs                                 SKIP             0.02s
 98/107 llvmpipe - mesa:lp_test_arit                          OK               0.49s
Ok:                106
Fail:              0
Skipped:           1
```

Meson reported `nvk_rs` as skipped. The captured output has no separate invocation, exit code or reason for that case. [Build summary](appendix.md#riscv64-on)

## Skipped, prerequisite-limited and failed entries

Each program requires an accessible Intel DRM render node matching its GPU generation. The container had only `/dev/dri/card0` with the SpacemiT display driver `spacemit-dpu-drv`. All cases stopped at the device lookup in `mi_builder_test.cpp:217`. The harness ran both commands from `/tmp/tester` with the inherited container environment. Lists and runs below show excerpts. The complete output is retained locally.

### intel_gfx11_mi_builder_test

26 cases failed during device discovery.

```sh
/usr/bin/intel_gfx11_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx11_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 26 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 26 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx125_mi_builder_test

33 cases failed during device discovery.

```sh
/usr/bin/intel_gfx125_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx125_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 33 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 33 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx12_mi_builder_test

26 cases failed during device discovery.

```sh
/usr/bin/intel_gfx12_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx12_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 26 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 26 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx20_mi_builder_test

33 cases failed during device discovery.

```sh
/usr/bin/intel_gfx20_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx20_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 33 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 33 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx30_mi_builder_test

33 cases failed during device discovery.

```sh
/usr/bin/intel_gfx30_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx30_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 33 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 33 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx7_mi_builder_test

5 cases failed during device discovery.

```sh
/usr/bin/intel_gfx7_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  imm_reg
```

```sh
/usr/bin/intel_gfx7_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx8_mi_builder_test

20 cases failed during device discovery.

```sh
/usr/bin/intel_gfx8_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx8_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 20 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 20 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_gfx9_mi_builder_test

26 cases failed during device discovery.

```sh
/usr/bin/intel_gfx9_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_gfx9_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 26 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 26 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```

### intel_hsw_mi_builder_test

18 cases failed during device discovery.

```sh
/usr/bin/intel_hsw_mi_builder_test --gtest_list_tests
```

Exit 0

```text
Running main() from ../src/gtest/src/gtest_main.cc
mi_builder_test.
  imm_mem
  mem_mem
```

```sh
/usr/bin/intel_hsw_mi_builder_test
```

Exit 1

```text
Running main() from ../src/gtest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from mi_builder_test
[ RUN      ] mi_builder_test.imm_mem
../src/intel/common/tests/mi_builder_test.cpp:217: Failure
Value of: i < max_devices
  Actual: false
Expected: true
Failed to find a DRM device
```
