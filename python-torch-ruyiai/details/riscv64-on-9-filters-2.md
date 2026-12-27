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

### LazyOpsTest.TestTriangularSolve · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestTriangularSolve
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestTriangularSolve-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestTriangularSolve
[W1221 01:44:35.892379361 BatchLinearAlgebra.cpp:2260] Warning: torch.triangular_solve is deprecated in favor of torch.linalg.solve_triangularand will be removed in a future PyTorch release.
torch.linalg.solve_triangular has its arguments reversed and does not return a copy of one of the inputs.
X = torch.triangular_solve(B, A).solution
should be replaced with
X = torch.linalg.solve_triangular(A, B). (function operator())
[       OK ] LazyOpsTest.TestTriangularSolve (61 ms)
[----------] 1 test from LazyOpsTest (61 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (62 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestKthValue · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestKthValue
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestKthValue-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestKthValue
[       OK ] LazyOpsTest.TestKthValue (12 ms)
[----------] 1 test from LazyOpsTest (12 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (13 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestTopK · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestTopK
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestTopK-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestTopK
[       OK ] LazyOpsTest.TestTopK (202 ms)
[----------] 1 test from LazyOpsTest (202 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (202 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSort · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSort
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSort-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSort
[       OK ] LazyOpsTest.TestSort (175 ms)
[----------] 1 test from LazyOpsTest (175 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (176 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSortDescWithMinValue · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSortDescWithMinValue
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSortDescWithMinValue-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSortDescWithMinValue
[       OK ] LazyOpsTest.TestSortDescWithMinValue (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (158 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgSort · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgSort
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgSort-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgSort
[       OK ] LazyOpsTest.TestArgSort (165 ms)
[----------] 1 test from LazyOpsTest (165 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (166 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMin
[       OK ] LazyOpsTest.TestMin (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMax · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMax
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMax-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMax
[       OK ] LazyOpsTest.TestMax (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestUnaryMin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestUnaryMin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestUnaryMin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestUnaryMin
[       OK ] LazyOpsTest.TestUnaryMin (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (161 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestUnaryMax · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestUnaryMax
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestUnaryMax-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestUnaryMax
[       OK ] LazyOpsTest.TestUnaryMax (157 ms)
[----------] 1 test from LazyOpsTest (158 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (158 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAll · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAll
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAll-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAll
[       OK ] LazyOpsTest.TestAll (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (161 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAllDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAllDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAllDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAllDim
[       OK ] LazyOpsTest.TestAllDim (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAllDimKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAllDimKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAllDimKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAllDimKeep
[       OK ] LazyOpsTest.TestAllDimKeep (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAmax · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmax
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmax-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmax
[       OK ] LazyOpsTest.TestAmax (14 ms)
[----------] 1 test from LazyOpsTest (14 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (15 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAmin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAmin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAmin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAmin
[       OK ] LazyOpsTest.TestAmin (14 ms)
[----------] 1 test from LazyOpsTest (14 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (15 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAny · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAny
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAny-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAny
[       OK ] LazyOpsTest.TestAny (159 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAnyDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAnyDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAnyDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAnyDim
[       OK ] LazyOpsTest.TestAnyDim (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAnyDimKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAnyDimKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAnyDimKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAnyDimKeep
[       OK ] LazyOpsTest.TestAnyDimKeep (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMean · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMean
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMean-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMean
[       OK ] LazyOpsTest.TestMean (155 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMeanCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMeanCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMeanCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMeanCast
[       OK ] LazyOpsTest.TestMeanCast (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (158 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMeanInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMeanInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMeanInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMeanInDim
[       OK ] LazyOpsTest.TestMeanInDim (159 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMeanInDims · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMeanInDims
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMeanInDims-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMeanInDims
[       OK ] LazyOpsTest.TestMeanInDims (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMeanInDimsKeepCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMeanInDimsKeepCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMeanInDimsKeepCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMeanInDimsKeepCast
[       OK ] LazyOpsTest.TestMeanInDimsKeepCast (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMeanInDimOut · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMeanInDimOut
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMeanInDimOut-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMeanInDimOut
[       OK ] LazyOpsTest.TestMeanInDimOut (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestStd · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestStd
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestStd-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestStd
[       OK ] LazyOpsTest.TestStd (158 ms)
[----------] 1 test from LazyOpsTest (158 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestStdInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestStdInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestStdInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestStdInDim
[       OK ] LazyOpsTest.TestStdInDim (172 ms)
[----------] 1 test from LazyOpsTest (172 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (172 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestStdWithCorrection · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestStdWithCorrection
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestStdWithCorrection-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestStdWithCorrection
[       OK ] LazyOpsTest.TestStdWithCorrection (166 ms)
[----------] 1 test from LazyOpsTest (166 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (167 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestStdMeanWithCorrection · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestStdMeanWithCorrection
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestStdMeanWithCorrection-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestStdMeanWithCorrection
[       OK ] LazyOpsTest.TestStdMeanWithCorrection (6 ms)
[----------] 1 test from LazyOpsTest (6 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (7 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSum · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSum
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSum-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSum
[       OK ] LazyOpsTest.TestSum (154 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (155 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumCast
[       OK ] LazyOpsTest.TestSumCast (155 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (155 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumU8 · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumU8
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumU8-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumU8
[       OK ] LazyOpsTest.TestSumU8 (154 ms)
[----------] 1 test from LazyOpsTest (154 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (155 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumInDim
[       OK ] LazyOpsTest.TestSumInDim (159 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumInDims · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumInDims
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumInDims-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumInDims
[       OK ] LazyOpsTest.TestSumInDims (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumInDimsKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumInDimsKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumInDimsKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumInDimsKeep
[       OK ] LazyOpsTest.TestSumInDimsKeep (155 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSumInDimsKeepCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSumInDimsKeepCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSumInDimsKeepCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSumInDimsKeepCast
[       OK ] LazyOpsTest.TestSumInDimsKeepCast (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestVar · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestVar
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestVar-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestVar
[       OK ] LazyOpsTest.TestVar (5 ms)
[----------] 1 test from LazyOpsTest (5 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (5 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestVarWithDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestVarWithDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestVarWithDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestVarWithDim
[       OK ] LazyOpsTest.TestVarWithDim (3 ms)
[----------] 1 test from LazyOpsTest (4 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestVarWithCorrection · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestVarWithCorrection
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestVarWithCorrection-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestVarWithCorrection
[       OK ] LazyOpsTest.TestVarWithCorrection (4 ms)
[----------] 1 test from LazyOpsTest (4 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (5 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestVarMeanWithCorrection · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestVarMeanWithCorrection
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestVarMeanWithCorrection-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestVarMeanWithCorrection
[       OK ] LazyOpsTest.TestVarMeanWithCorrection (6 ms)
[----------] 1 test from LazyOpsTest (6 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (7 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMaxInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMaxInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMaxInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMaxInDim
[       OK ] LazyOpsTest.TestMaxInDim (175 ms)
[----------] 1 test from LazyOpsTest (175 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (175 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMinInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMinInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMinInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMinInDim
[       OK ] LazyOpsTest.TestMinInDim (8 ms)
[----------] 1 test from LazyOpsTest (8 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (9 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNorm · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNorm
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNorm-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNorm
[       OK ] LazyOpsTest.TestNorm (155 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormInDim
[       OK ] LazyOpsTest.TestNormInDim (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormInDims · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormInDims
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormInDims-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormInDims
[       OK ] LazyOpsTest.TestNormInDims (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormInDimsKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormInDimsKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormInDimsKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormInDimsKeep
[       OK ] LazyOpsTest.TestNormInDimsKeep (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormalTwoTensor · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormalTwoTensor
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormalTwoTensor-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormalTwoTensor
[       OK ] LazyOpsTest.TestNormalTwoTensor (159 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormalDoubleMean · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormalDoubleMean
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormalDoubleMean-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormalDoubleMean
[       OK ] LazyOpsTest.TestNormalDoubleMean (158 ms)
[----------] 1 test from LazyOpsTest (158 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormalDoubleStd · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormalDoubleStd
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormalDoubleStd-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormalDoubleStd
[       OK ] LazyOpsTest.TestNormalDoubleStd (159 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormalInPlace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormalInPlace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormalInPlace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormalInPlace
[       OK ] LazyOpsTest.TestNormalInPlace (159 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestUniformInPlace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestUniformInPlace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestUniformInPlace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestUniformInPlace
[       OK ] LazyOpsTest.TestUniformInPlace (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (158 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestRandomInPlace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestRandomInPlace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestRandomInPlace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestRandomInPlace
[       OK ] LazyOpsTest.TestRandomInPlace (173 ms)
[----------] 1 test from LazyOpsTest (173 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (173 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestRandomInPlaceDefaultFrom · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestRandomInPlaceDefaultFrom
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestRandomInPlaceDefaultFrom-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestRandomInPlaceDefaultFrom
[       OK ] LazyOpsTest.TestRandomInPlaceDefaultFrom (171 ms)
[----------] 1 test from LazyOpsTest (171 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (171 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestRandomInPlaceDefault · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestRandomInPlaceDefault
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestRandomInPlaceDefault-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestRandomInPlaceDefault
[       OK ] LazyOpsTest.TestRandomInPlaceDefault (158 ms)
[----------] 1 test from LazyOpsTest (159 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormGeneral · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormGeneral
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormGeneral-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormGeneral
[       OK ] LazyOpsTest.TestNormGeneral (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNormNuclear · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNormNuclear
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNormNuclear-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNormNuclear
[       OK ] LazyOpsTest.TestNormNuclear (155 ms)
[----------] 1 test from LazyOpsTest (155 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (156 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestFrobeniusNormInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestFrobeniusNormInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestFrobeniusNormInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestFrobeniusNormInDim
[W1221 01:45:38.095396189 LinearAlgebra.cpp:3207] Warning: at::frobenius_norm is deprecated and it is just left for JIT compatibility. It will be removed in a future PyTorch release. Please use `linalg.vector_norm(A, 2., dim, keepdim)` instead (function operator())
[       OK ] LazyOpsTest.TestFrobeniusNormInDim (156 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestFrobeniusNormInDims · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestFrobeniusNormInDims
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestFrobeniusNormInDims-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestFrobeniusNormInDims
[W1221 01:45:39.278648311 LinearAlgebra.cpp:3207] Warning: at::frobenius_norm is deprecated and it is just left for JIT compatibility. It will be removed in a future PyTorch release. Please use `linalg.vector_norm(A, 2., dim, keepdim)` instead (function operator())
[       OK ] LazyOpsTest.TestFrobeniusNormInDims (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestGroupNorm · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestGroupNorm
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestGroupNorm-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestGroupNorm
[       OK ] LazyOpsTest.TestGroupNorm (164 ms)
[----------] 1 test from LazyOpsTest (164 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (164 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestGroupNormBackward · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestGroupNormBackward
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestGroupNormBackward-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestGroupNormBackward
[       OK ] LazyOpsTest.TestGroupNormBackward (362 ms)
[----------] 1 test from LazyOpsTest (363 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (363 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestInstanceNorm · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestInstanceNorm
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestInstanceNorm-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestInstanceNorm
[       OK ] LazyOpsTest.TestInstanceNorm (166 ms)
[----------] 1 test from LazyOpsTest (166 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (167 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLayerNorm · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLayerNorm
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLayerNorm-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLayerNorm
[       OK ] LazyOpsTest.TestLayerNorm (166 ms)
[----------] 1 test from LazyOpsTest (166 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (167 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestLayerNormBackward · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestLayerNormBackward
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestLayerNormBackward-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestLayerNormBackward
[       OK ] LazyOpsTest.TestLayerNormBackward (243 ms)
[----------] 1 test from LazyOpsTest (243 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (243 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestNuclearNorm · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestNuclearNorm
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestNuclearNorm-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestNuclearNorm
[W1221 01:45:47.703783689 LinearAlgebra.cpp:3261] Warning: at::nuclear_norm is deprecated and it is just left for JIT compatibility. It will be removed in a future PyTorch release. Please use `linalg.matrix_norm(A, 'nuc', dim, keepdim)` instead (function operator())
[       OK ] LazyOpsTest.TestNuclearNorm (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (158 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestPairwiseDistance · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestPairwiseDistance
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestPairwiseDistance-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestPairwiseDistance
[       OK ] LazyOpsTest.TestPairwiseDistance (166 ms)
[----------] 1 test from LazyOpsTest (166 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (167 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCosineSimilarity · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCosineSimilarity
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCosineSimilarity-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCosineSimilarity
[       OK ] LazyOpsTest.TestCosineSimilarity (164 ms)
[----------] 1 test from LazyOpsTest (164 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (165 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCosineEmbeddingLoss · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCosineEmbeddingLoss
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCosineEmbeddingLoss-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCosineEmbeddingLoss
[       OK ] LazyOpsTest.TestCosineEmbeddingLoss (181 ms)
[----------] 1 test from LazyOpsTest (181 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (182 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestHingeEmbeddingLoss · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestHingeEmbeddingLoss
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestHingeEmbeddingLoss-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestHingeEmbeddingLoss
[       OK ] LazyOpsTest.TestHingeEmbeddingLoss (167 ms)
[----------] 1 test from LazyOpsTest (167 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (167 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestTripletMarginLoss · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestTripletMarginLoss
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestTripletMarginLoss-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestTripletMarginLoss
[       OK ] LazyOpsTest.TestTripletMarginLoss (210 ms)
[----------] 1 test from LazyOpsTest (210 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (211 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestBinaryCrossEntropy · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestBinaryCrossEntropy
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestBinaryCrossEntropy-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestBinaryCrossEntropy
[       OK ] LazyOpsTest.TestBinaryCrossEntropy (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestMarginRankingLoss · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestMarginRankingLoss
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestMarginRankingLoss-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestMarginRankingLoss
[       OK ] LazyOpsTest.TestMarginRankingLoss (165 ms)
[----------] 1 test from LazyOpsTest (165 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (165 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestBCEWithLogits · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestBCEWithLogits
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestBCEWithLogits-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestBCEWithLogits
[       OK ] LazyOpsTest.TestBCEWithLogits (8 ms)
[----------] 1 test from LazyOpsTest (8 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (8 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestKlDiv · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestKlDiv
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestKlDiv-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestKlDiv
[       OK ] LazyOpsTest.TestKlDiv (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestProd · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestProd
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestProd-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestProd
[       OK ] LazyOpsTest.TestProd (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestProdCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestProdCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestProdCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestProdCast
[       OK ] LazyOpsTest.TestProdCast (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestProdInDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestProdInDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestProdInDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestProdInDim
[       OK ] LazyOpsTest.TestProdInDim (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestProdInDimKeepCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestProdInDimKeepCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestProdInDimKeepCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestProdInDimKeepCast
[       OK ] LazyOpsTest.TestProdInDimKeepCast (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestProdInDimKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestProdInDimKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestProdInDimKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestProdInDimKeep
[       OK ] LazyOpsTest.TestProdInDimKeep (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumSum · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumSum
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumSum-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumSum
[       OK ] LazyOpsTest.TestCumSum (158 ms)
[----------] 1 test from LazyOpsTest (158 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumSumCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumSumCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumSumCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumSumCast
[       OK ] LazyOpsTest.TestCumSumCast (158 ms)
[----------] 1 test from LazyOpsTest (158 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (159 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumSumLong · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumSumLong
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumSumLong-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumSumLong
[       OK ] LazyOpsTest.TestCumSumLong (161 ms)
[----------] 1 test from LazyOpsTest (161 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (161 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumSumCastLong · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumSumCastLong
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumSumCastLong-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumSumCastLong
[       OK ] LazyOpsTest.TestCumSumCastLong (157 ms)
[----------] 1 test from LazyOpsTest (157 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumProd · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumProd
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumProd-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumProd
[       OK ] LazyOpsTest.TestCumProd (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumProdCast · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumProdCast
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumProdCast-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumProdCast
[       OK ] LazyOpsTest.TestCumProdCast (3 ms)
[----------] 1 test from LazyOpsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumProdLong · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumProdLong
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumProdLong-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumProdLong
[       OK ] LazyOpsTest.TestCumProdLong (156 ms)
[----------] 1 test from LazyOpsTest (156 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (157 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestCumProdCastLong · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestCumProdCastLong
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestCumProdCastLong-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestCumProdCastLong
[       OK ] LazyOpsTest.TestCumProdCastLong (160 ms)
[----------] 1 test from LazyOpsTest (160 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (160 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMin
[       OK ] LazyOpsTest.TestArgMin (1 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMinDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMinDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMinDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMinDim
[       OK ] LazyOpsTest.TestArgMinDim (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMinDimKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMinDimKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMinDimKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMinDimKeep
[       OK ] LazyOpsTest.TestArgMinDimKeep (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMinSameValue · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMinSameValue
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMinSameValue-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMinSameValue
[       OK ] LazyOpsTest.TestArgMinSameValue (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMinWrapper · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMinWrapper
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMinWrapper-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMinWrapper
[       OK ] LazyOpsTest.TestArgMinWrapper (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMax · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMax
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMax-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMax
[       OK ] LazyOpsTest.TestArgMax (1 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMaxDim · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMaxDim
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMaxDim-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMaxDim
[       OK ] LazyOpsTest.TestArgMaxDim (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMaxDimKeep · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMaxDimKeep
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMaxDimKeep-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMaxDimKeep
[       OK ] LazyOpsTest.TestArgMaxDimKeep (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMaxSameValue · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMaxSameValue
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMaxSameValue-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMaxSameValue
[       OK ] LazyOpsTest.TestArgMaxSameValue (1 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestArgMaxWrapper · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestArgMaxWrapper
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestArgMaxWrapper-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestArgMaxWrapper
[       OK ] LazyOpsTest.TestArgMaxWrapper (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAsin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAsin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAsin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAsin
[       OK ] LazyOpsTest.TestAsin (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAsinh · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAsinh
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAsinh-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAsinh
[       OK ] LazyOpsTest.TestAsinh (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestAsinhInPlace · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestAsinhInPlace
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestAsinhInPlace-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestAsinhInPlace
[       OK ] LazyOpsTest.TestAsinhInPlace (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (3 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSin · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSin
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSin-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSin
[       OK ] LazyOpsTest.TestSin (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

### LazyOpsTest.TestSinh · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy --gtest_filter=LazyOpsTest.TestSinh
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = LazyOpsTest.TestSinh-*_CUDA:*_MultiCUDA
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from LazyOpsTest
[ RUN      ] LazyOpsTest.TestSinh
[       OK ] LazyOpsTest.TestSinh (2 ms)
[----------] 1 test from LazyOpsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>
