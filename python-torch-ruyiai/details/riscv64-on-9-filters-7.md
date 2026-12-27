# test_lazy · FAIL · 610 cases · 607 passed, 3 skipped · riscv64

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "HOME": "/tmp/tester",
    "USER": "tester",
    "LOGNAME": "tester",
    "XDG_RUNTIME_DIR": "/tmp/tester/run",
    "LANG": "C.UTF-8",
    "OMP_NUM_THREADS": "2",
    "MKL_NUM_THREADS": "2",
    "OPENBLAS_NUM_THREADS": "2",
    "CTEST_PARALLEL_LEVEL": "2",
    "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
  }
}
```

</details>

### LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale · SKIP

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_lazy_ops.cpp:11265: Skipped


[  SKIPPED ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale (1 ms)
[----------] 1 test from LazyOpsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 0 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] LazyOpsTest.TestAmpForeachNonFiniteCheckAndUnscale
```

</details>

### LazyOpsTest.TestAmpUpdateScale · SKIP

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmpUpdateScale
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmpUpdateScale-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmpUpdateScale
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_lazy_ops.cpp:11314: Skipped


[  SKIPPED ] LazyOpsTest.TestAmpUpdateScale (0 ms)
[----------] 1 test from LazyOpsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 0 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] LazyOpsTest.TestAmpUpdateScale
```

</details>

### LazyOpsTest.TestEarlySyncLiveTensors · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestEarlySyncLiveTensors
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestEarlySyncLiveTensors-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestEarlySyncLiveTensors
[       OK ] LazyOpsTest.TestEarlySyncLiveTensors (1 ms)
[----------] 1 test from LazyOpsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerp · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerp
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerp-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerp
[       OK ] LazyOpsTest.TestLerp (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerpScalar · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerpScalar
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerpScalar-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerpScalar
[       OK ] LazyOpsTest.TestLerpScalar (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerpInplace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerpInplace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerpInplace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerpInplace
[       OK ] LazyOpsTest.TestLerpInplace (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerpScalarInplace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerpScalarInplace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerpScalarInplace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerpScalarInplace
[       OK ] LazyOpsTest.TestLerpScalarInplace (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerpOut · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerpOut
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerpOut-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerpOut
[       OK ] LazyOpsTest.TestLerpOut (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLerpScalarOut · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLerpScalarOut
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLerpScalarOut-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLerpScalarOut
[       OK ] LazyOpsTest.TestLerpScalarOut (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.IsAliasOf · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.IsAliasOf
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.IsAliasOf-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.IsAliasOf
[       OK ] LazyOpsTest.IsAliasOf (1 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>
