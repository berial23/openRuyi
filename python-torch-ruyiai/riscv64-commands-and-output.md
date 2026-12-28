# python-torch-ruyiai · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With the switch on, `BUILD_TEST=ON` builds the C++ tests and `INSTALL_TEST=ON` installs the 124 programs and their support files.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed | Timed out | Incomplete |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – | – | – |
| x86_64 | 1 (on) | 124 | 3,594 | 3,576 | 4 | 12 | 1 | 1 |
| riscv64 | 0 (off) | 0 | – | – | – | – | – | – |
| riscv64 | 1 (on) | 124 | 4,157 | 4,151 | 6 | 0 | 0 | 0 |

On x86_64, 122 programs passed, `test_lazy` crashed after 12 allocation failures and `inline_container_test` timed out.

On riscv64, 122 programs passed and both suites crashed. Of their 623 individual cases, 620 passed and 3 were skipped.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
  }
}
```

</details>

<a id="on-1"></a>

## 1. FileStoreTest · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from FileStoreTest
[ RUN      ] FileStoreTest.testGetAndSet
[       OK ] FileStoreTest.testGetAndSet (1 ms)
[ RUN      ] FileStoreTest.testGetAndSetWithPrefix
[       OK ] FileStoreTest.testGetAndSetWithPrefix (1 ms)
[ RUN      ] FileStoreTest.testStressStore
[       OK ] FileStoreTest.testStressStore (27 ms)
[ RUN      ] FileStoreTest.testStressStoreWithPrefix
[       OK ] FileStoreTest.testStressStoreWithPrefix (26 ms)
[----------] 4 tests from FileStoreTest (56 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (56 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `FileStoreTest.testGetAndSet` | PASS |
| `FileStoreTest.testGetAndSetWithPrefix` | PASS |
| `FileStoreTest.testStressStore` | PASS |
| `FileStoreTest.testStressStoreWithPrefix` | PASS |

<a id="on-2"></a>

## 2. HashStoreTest · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from HashStoreTest
[ RUN      ] HashStoreTest.testGetAndSet
[       OK ] HashStoreTest.testGetAndSet (101 ms)
[ RUN      ] HashStoreTest.testGetAndSetWithPrefix
[       OK ] HashStoreTest.testGetAndSetWithPrefix (100 ms)
[ RUN      ] HashStoreTest.testStressStore
[       OK ] HashStoreTest.testStressStore (1 ms)
[ RUN      ] HashStoreTest.testStressStoreWithPrefix
[       OK ] HashStoreTest.testStressStoreWithPrefix (0 ms)
[----------] 4 tests from HashStoreTest (203 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (203 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `HashStoreTest.testGetAndSet` | PASS |
| `HashStoreTest.testGetAndSetWithPrefix` | PASS |
| `HashStoreTest.testStressStore` | PASS |
| `HashStoreTest.testStressStoreWithPrefix` | PASS |

<a id="on-3"></a>

## 3. TCPStoreTest · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from TCPStoreTest
[ RUN      ] TCPStoreTest.testHelper
[W1220 13:54:18.757415726 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) returned 0, likely a timeout
[W1220 13:54:18.757611135 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=6, addr=[localhost]:40378, remote=[localhost]:45047) timed out after 100ms
[       OK ] TCPStoreTest.testHelper (1394 ms)
[ RUN      ] TCPStoreTest.testHelperUV
[W1220 13:54:19.151427529 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) returned 0, likely a timeout
[W1220 13:54:19.151578523 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:45110, remote=[localhost]:42923) timed out after 100ms
[       OK ] TCPStoreTest.testHelperUV (1380 ms)
[ RUN      ] TCPStoreTest.testHelperPrefix
[W1220 13:54:21.532834658 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) returned 0, likely a timeout
[W1220 13:54:21.532984152 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:53682, remote=[localhost]:36023) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefix (1375 ms)
[ RUN      ] TCPStoreTest.testHelperPrefixUV
[W1220 13:54:22.907029192 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) returned 0, likely a timeout
[W1220 13:54:22.907171312 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:52542, remote=[localhost]:33137) timed out after 100ms
[       OK ] TCPStoreTest.testHelperPrefixUV (1394 ms)
[ RUN      ] TCPStoreTest.testCleanShutdown
[W1220 13:54:23.183382438 TCPStore.cpp:139] [c10d] recvValueWithTimeout failed on SocketImpl(fd=14, addr=[localhost]:56142, remote=[localhost]:43473): Failed to recv, got 0 bytes. Connection was likely closed. Did the remote server shutdown or crash?
Exception raised from recvBytes at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/torch/csrc/distributed/c10d/Utils.hpp:794 (most recent call first):
frame #0: c10::Error::Error(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xfc (0x3f89233e78 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #1: c10::DistNetworkError::DistNetworkError(c10::SourceLocation, std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> >) + 0xd6 (0x3f89234f90 in /usr/lib64/python3.15/site-packages/torch/lib/libc10.so)
frame #2: <unknown function> + 0x6eccda4 (0x3f905f0da4 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #3: <unknown function> + 0x6ecc804 (0x3f905f0804 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #4: c10d::TCPStore::doWait(c10::ArrayRef<std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > >, std::chrono::duration<long, std::ratio<1l, 1000l> >) + 0x114 (0x3f905ed082 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #5: c10d::TCPStore::doGet(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x36 (0x3f905ecc38 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #6: c10d::TCPStore::get(std::__cxx11::basic_string<char, std::char_traits<char>, std::allocator<char> > const&) + 0x88 (0x3f905e7404 in /usr/lib64/python3.15/site-packages/torch/lib/libtorch_cpu.so)
frame #7: <unknown function> + 0x234aa (0x2ad33bb4aa in /usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest)
frame #8: <unknown function> + 0xe13ec (0x3f88ffc3ec in /usr/lib64/libstdc++.so.6)
frame #9: <unknown function> + 0x7b1e2 (0x3f88d3c1e2 in /usr/lib64/libc.so.6)
frame #10: <unknown function> + 0xd37cc (0x3f88d947cc in /usr/lib64/libc.so.6)

[       OK ] TCPStoreTest.testCleanShutdown (3 ms)
[ RUN      ] TCPStoreTest.testLibUVPartialRead
[       OK ] TCPStoreTest.testLibUVPartialRead (10004 ms)
[ RUN      ] TCPStoreTest.testLibUVSetAndWait
[       OK ] TCPStoreTest.testLibUVSetAndWait (106 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStores
[       OK ] TCPStoreTest.testMultiTenantStores (1 ms)
[ RUN      ] TCPStoreTest.testMultiTenantStoresUV
[       OK ] TCPStoreTest.testMultiTenantStoresUV (1 ms)
[ RUN      ] TCPStoreTest.testBarrier
[       OK ] TCPStoreTest.testBarrier (1 ms)
[ RUN      ] TCPStoreTest.testBarrierUV
[       OK ] TCPStoreTest.testBarrierUV (2 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeout
[W1220 13:54:33.404579383 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) returned 0, likely a timeout
[W1220 13:54:33.404708461 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=8, addr=[localhost]:60040, remote=[localhost]:38029) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeout (101 ms)
[ RUN      ] TCPStoreTest.testBarrierTimeoutUV
[W1220 13:54:34.505921899 socket.cpp:471] [c10d] waitForInput: poll for socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) returned 0, likely a timeout
[W1220 13:54:34.505996771 socket.cpp:495] [c10d] waitForInput: socket SocketImpl(fd=12, addr=[localhost]:47514, remote=[localhost]:37069) timed out after 100ms
[       OK ] TCPStoreTest.testBarrierTimeoutUV (101 ms)
[----------] 13 tests from TCPStoreTest (15869 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (15870 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `TCPStoreTest.testHelper` | PASS |
| `TCPStoreTest.testHelperUV` | PASS |
| `TCPStoreTest.testHelperPrefix` | PASS |
| `TCPStoreTest.testHelperPrefixUV` | PASS |
| `TCPStoreTest.testCleanShutdown` | PASS |
| `TCPStoreTest.testLibUVPartialRead` | PASS |
| `TCPStoreTest.testLibUVSetAndWait` | PASS |
| `TCPStoreTest.testMultiTenantStores` | PASS |
| `TCPStoreTest.testMultiTenantStoresUV` | PASS |
| `TCPStoreTest.testBarrier` | PASS |
| `TCPStoreTest.testBarrierUV` | PASS |
| `TCPStoreTest.testBarrierTimeout` | PASS |
| `TCPStoreTest.testBarrierTimeoutUV` | PASS |

<a id="on-4"></a>

## 4. test_aoti_abi_check · 104 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check
```

<details>
<summary>Command output · exit 0</summary>

```text
[==========] Running 104 tests from 21 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestAccessor
[ RUN      ] TestAccessor.HeaderOnlyTensorAccessor
[       OK ] TestAccessor.HeaderOnlyTensorAccessor (0 ms)
[ RUN      ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor
[       OK ] TestAccessor.HeaderOnlyGenericPackedTensorAccessor (0 ms)
[----------] 2 tests from TestAccessor (0 ms total)

[----------] 2 tests from TestCast
[ RUN      ] TestCast.TestConvert
[       OK ] TestCast.TestConvert (0 ms)
[ RUN      ] TestCast.TestBitcast
[       OK ] TestCast.TestBitcast (0 ms)
[----------] 2 tests from TestCast (0 ms total)

[----------] 2 tests from TestCopysign
[ RUN      ] TestCopysign.TestFloatingPoint
[       OK ] TestCopysign.TestFloatingPoint (0 ms)
[ RUN      ] TestCopysign.TestHalfAndBFloat16
[       OK ] TestCopysign.TestHalfAndBFloat16 (0 ms)
[----------] 2 tests from TestCopysign (0 ms total)

[----------] 1 test from TestDeviceType
[ RUN      ] TestDeviceType.TestDeviceType
[       OK ] TestDeviceType.TestDeviceType (0 ms)
[----------] 1 test from TestDeviceType (0 ms total)

[----------] 9 tests from TestDispatchV2
[ RUN      ] TestDispatchV2.AT_FLOAT8_TYPES_
[       OK ] TestDispatchV2.AT_FLOAT8_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_INTEGRAL_TYPES_
[       OK ] TestDispatchV2.AT_INTEGRAL_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_FLOATING_TYPES_
[       OK ] TestDispatchV2.AT_FLOATING_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_
[       OK ] TestDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_INTEGRAL_TYPES_V2_
[       OK ] TestDispatchV2.AT_INTEGRAL_TYPES_V2_ (0 ms)
[ RUN      ] TestDispatchV2.AT_COMPLEX_TYPES_
[       OK ] TestDispatchV2.AT_COMPLEX_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_QINT_TYPES_
[       OK ] TestDispatchV2.AT_QINT_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_ALL_TYPES_
[       OK ] TestDispatchV2.AT_ALL_TYPES_ (0 ms)
[ RUN      ] TestDispatchV2.AT_ALL_TYPES_AND_COMPLEX_
[       OK ] TestDispatchV2.AT_ALL_TYPES_AND_COMPLEX_ (0 ms)
[----------] 9 tests from TestDispatchV2 (0 ms total)

[----------] 9 tests from TestThoDispatchV2
[ RUN      ] TestThoDispatchV2.AT_FLOAT8_TYPES_
[       OK ] TestThoDispatchV2.AT_FLOAT8_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_INTEGRAL_TYPES_
[       OK ] TestThoDispatchV2.AT_INTEGRAL_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_FLOATING_TYPES_
[       OK ] TestThoDispatchV2.AT_FLOATING_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_
[       OK ] TestThoDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_INTEGRAL_TYPES_V2_
[       OK ] TestThoDispatchV2.AT_INTEGRAL_TYPES_V2_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_COMPLEX_TYPES_
[       OK ] TestThoDispatchV2.AT_COMPLEX_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_QINT_TYPES_
[       OK ] TestThoDispatchV2.AT_QINT_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_ALL_TYPES_
[       OK ] TestThoDispatchV2.AT_ALL_TYPES_ (0 ms)
[ RUN      ] TestThoDispatchV2.AT_ALL_TYPES_AND_COMPLEX_
[       OK ] TestThoDispatchV2.AT_ALL_TYPES_AND_COMPLEX_ (0 ms)
[----------] 9 tests from TestThoDispatchV2 (2 ms total)

[----------] 14 tests from TestDtype
[ RUN      ] TestDtype.TestBFloat16
[       OK ] TestDtype.TestBFloat16 (0 ms)
[ RUN      ] TestDtype.TestFloat8_e4m3fn
[       OK ] TestDtype.TestFloat8_e4m3fn (0 ms)
[ RUN      ] TestDtype.TestFloat8_e4m3fuz
[       OK ] TestDtype.TestFloat8_e4m3fuz (0 ms)
[ RUN      ] TestDtype.TestFloat8_e5m2
[       OK ] TestDtype.TestFloat8_e5m2 (0 ms)
[ RUN      ] TestDtype.TestFloat8_e5m2fnuz
[       OK ] TestDtype.TestFloat8_e5m2fnuz (0 ms)
[ RUN      ] TestDtype.TestFloat8_e8m0fnu
[       OK ] TestDtype.TestFloat8_e8m0fnu (0 ms)
[ RUN      ] TestDtype.TestFloat4
[       OK ] TestDtype.TestFloat4 (0 ms)
[ RUN      ] TestDtype.TestHalf
[       OK ] TestDtype.TestHalf (0 ms)
[ RUN      ] TestDtype.TestComplexFloat
[       OK ] TestDtype.TestComplexFloat (0 ms)
[ RUN      ] TestDtype.TestIsComplex
[       OK ] TestDtype.TestIsComplex (0 ms)
[ RUN      ] TestDtype.TestScalarValueType
[       OK ] TestDtype.TestScalarValueType (0 ms)
[ RUN      ] TestDtype.TestComplexNumericLimitsAndIsnan
[       OK ] TestDtype.TestComplexNumericLimitsAndIsnan (0 ms)
[ RUN      ] TestDtype.TestQuintsQintsAndBits
[       OK ] TestDtype.TestQuintsQintsAndBits (0 ms)
[ RUN      ] TestDtype.TestScalarType
[       OK ] TestDtype.TestScalarType (0 ms)
[----------] 14 tests from TestDtype (0 ms total)

[----------] 2 tests from TestExceptions
[ RUN      ] TestExceptions.TestStdTorchCheck
[       OK ] TestExceptions.TestStdTorchCheck (0 ms)
[ RUN      ] TestExceptions.TestTorchErrorCodeCheck
[       OK ] TestExceptions.TestTorchErrorCodeCheck (0 ms)
[----------] 2 tests from TestExceptions (0 ms total)

[----------] 6 tests from TestHeaderOnlyArrayRef
[ RUN      ] TestHeaderOnlyArrayRef.TestEmpty
[       OK ] TestHeaderOnlyArrayRef.TestEmpty (0 ms)
[ RUN      ] TestHeaderOnlyArrayRef.TestSingleton
[       OK ] TestHeaderOnlyArrayRef.TestSingleton (0 ms)
[ RUN      ] TestHeaderOnlyArrayRef.TestAPIs
[       OK ] TestHeaderOnlyArrayRef.TestAPIs (0 ms)
[ RUN      ] TestHeaderOnlyArrayRef.TestFromInitializerList
[       OK ] TestHeaderOnlyArrayRef.TestFromInitializerList (0 ms)
[ RUN      ] TestHeaderOnlyArrayRef.TestFromRange
[       OK ] TestHeaderOnlyArrayRef.TestFromRange (0 ms)
[ RUN      ] TestHeaderOnlyArrayRef.TestEqualityOperators
[       OK ] TestHeaderOnlyArrayRef.TestEqualityOperators (0 ms)
[----------] 6 tests from TestHeaderOnlyArrayRef (0 ms total)

[----------] 3 tests from TestIrange
[ RUN      ] TestIrange.TestRange
[       OK ] TestIrange.TestRange (0 ms)
[ RUN      ] TestIrange.TestEnd
[       OK ] TestIrange.TestEnd (0 ms)
[ RUN      ] TestIrange.TestEmptyReverseRange
[       OK ] TestIrange.TestEmptyReverseRange (0 ms)
[----------] 3 tests from TestIrange (0 ms total)

[----------] 1 test from TestLayout
[ RUN      ] TestLayout.TestLayout
[       OK ] TestLayout.TestLayout (0 ms)
[----------] 1 test from TestLayout (0 ms total)

[----------] 2 tests from TestLoad
[ RUN      ] TestLoad.TestLoadScalar
[       OK ] TestLoad.TestLoadScalar (0 ms)
[ RUN      ] TestLoad.TestLoadBool
[       OK ] TestLoad.TestLoadBool (0 ms)
[----------] 2 tests from TestLoad (0 ms total)

[----------] 1 test from TestMacros
[ RUN      ] TestMacros.TestC10API
[       OK ] TestMacros.TestC10API (0 ms)
[----------] 1 test from TestMacros (0 ms total)

[----------] 4 tests from TestMath
[ RUN      ] TestMath.TestDivFloor
[       OK ] TestMath.TestDivFloor (0 ms)
[ RUN      ] TestMath.TestIsNan
[       OK ] TestMath.TestIsNan (0 ms)
[ RUN      ] TestMath.TestIsInf
[       OK ] TestMath.TestIsInf (0 ms)
[ RUN      ] TestMath.TestIsReducedFloatingPoint
[       OK ] TestMath.TestIsReducedFloatingPoint (0 ms)
[----------] 4 tests from TestMath (0 ms total)

[----------] 2 tests from TestMathConstants
[ RUN      ] TestMathConstants.TestDoubleConstants
[       OK ] TestMathConstants.TestDoubleConstants (0 ms)
[ RUN      ] TestMathConstants.TestReducedPrecisionSpecializations
[       OK ] TestMathConstants.TestReducedPrecisionSpecializations (0 ms)
[----------] 2 tests from TestMathConstants (0 ms total)

[----------] 2 tests from TestMemoryFormat
[ RUN      ] TestMemoryFormat.TestMemoryFormat
[       OK ] TestMemoryFormat.TestMemoryFormat (0 ms)
[ RUN      ] TestMemoryFormat.get_contiguous_memory_format
[       OK ] TestMemoryFormat.get_contiguous_memory_format (0 ms)
[----------] 2 tests from TestMemoryFormat (0 ms total)

[----------] 16 tests from MetaprogrammingTest
[ RUN      ] MetaprogrammingTest.TupleElements_subsetSelection
[       OK ] MetaprogrammingTest.TupleElements_subsetSelection (0 ms)
[ RUN      ] MetaprogrammingTest.TupleElements_reorderSelection
[       OK ] MetaprogrammingTest.TupleElements_reorderSelection (0 ms)
[ RUN      ] MetaprogrammingTest.TupleTake_nonemptyPrefix
[       OK ] MetaprogrammingTest.TupleTake_nonemptyPrefix (0 ms)
[ RUN      ] MetaprogrammingTest.TupleTake_fullPrefix
[       OK ] MetaprogrammingTest.TupleTake_fullPrefix (0 ms)
[ RUN      ] MetaprogrammingTest.TupleTake_negative
[       OK ] MetaprogrammingTest.TupleTake_negative (0 ms)
[ RUN      ] MetaprogrammingTest.TupleSlice_middle
[       OK ] MetaprogrammingTest.TupleSlice_middle (0 ms)
[ RUN      ] MetaprogrammingTest.TupleSlice_full
[       OK ] MetaprogrammingTest.TupleSlice_full (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_simple
[       OK ] MetaprogrammingTest.TupleMap_simple (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_mapperTakesDifferentButConvertibleType
[       OK ] MetaprogrammingTest.TupleMap_mapperTakesDifferentButConvertibleType (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_mapperTakesConstRef
[       OK ] MetaprogrammingTest.TupleMap_mapperTakesConstRef (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_mapsToDifferentTypes
[       OK ] MetaprogrammingTest.TupleMap_mapsToDifferentTypes (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_differentiatesLRValueReferences
[       OK ] MetaprogrammingTest.TupleMap_differentiatesLRValueReferences (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_canWorkWithMovableOnlyType
[       OK ] MetaprogrammingTest.TupleMap_canWorkWithMovableOnlyType (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_doesntUnecessarilyCopyValues
[       OK ] MetaprogrammingTest.TupleMap_doesntUnecessarilyCopyValues (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_doesntUnecessarilyMoveValues
[       OK ] MetaprogrammingTest.TupleMap_doesntUnecessarilyMoveValues (0 ms)
[ RUN      ] MetaprogrammingTest.TupleMap_canBeUsedWithAutoLambdas
[       OK ] MetaprogrammingTest.TupleMap_canBeUsedWithAutoLambdas (0 ms)
[----------] 16 tests from MetaprogrammingTest (0 ms total)

[----------] 2 tests from TestRand
[ RUN      ] TestRand.TestRandn
[       OK ] TestRand.TestRandn (0 ms)
[ RUN      ] TestRand.TestRandint64
[       OK ] TestRand.TestRandint64 (0 ms)
[----------] 2 tests from TestRand (0 ms total)

[----------] 18 tests from TestScalarType
[ RUN      ] TestScalarType.ScalarTypeToCPPTypeT
[       OK ] TestScalarType.ScalarTypeToCPPTypeT (0 ms)
[ RUN      ] TestScalarType.CppTypeToScalarType
[       OK ] TestScalarType.CppTypeToScalarType (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_EXCEPT_COMPLEX_HALF_F8NZ
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_EXCEPT_COMPLEX_HALF_F8NZ (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_AND_QINTS
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_AND_QINTS (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_INT_TYPES
[       OK ] TestScalarType.AT_FORALL_INT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND2 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND3 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7
[       OK ] TestScalarType.AT_FORALL_SCALAR_TYPES_AND7 (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_QINT_TYPES
[       OK ] TestScalarType.AT_FORALL_QINT_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_FLOAT8_TYPES
[       OK ] TestScalarType.AT_FORALL_FLOAT8_TYPES (0 ms)
[ RUN      ] TestScalarType.AT_FORALL_COMPLEX_TYPES
[       OK ] TestScalarType.AT_FORALL_COMPLEX_TYPES (0 ms)
[ RUN      ] TestScalarType.toString
[       OK ] TestScalarType.toString (0 ms)
[ RUN      ] TestScalarType.operator_left_shift
[       OK ] TestScalarType.operator_left_shift (0 ms)
[ RUN      ] TestScalarType.toUnderlying
[       OK ] TestScalarType.toUnderlying (0 ms)
[ RUN      ] TestScalarType.isQIntType
[       OK ] TestScalarType.isQIntType (0 ms)
[----------] 18 tests from TestScalarType (0 ms total)

[----------] 5 tests from TestVec
[ RUN      ] TestVec.TestAdd
[       OK ] TestVec.TestAdd (0 ms)
[ RUN      ] TestVec.TestMax
[       OK ] TestVec.TestMax (0 ms)
[ RUN      ] TestVec.TestMin
[       OK ] TestVec.TestMin (0 ms)
[ RUN      ] TestVec.TestConvert
[       OK ] TestVec.TestConvert (0 ms)
[ RUN      ] TestVec.TestClampMin
[       OK ] TestVec.TestClampMin (0 ms)
[----------] 5 tests from TestVec (0 ms total)

[----------] 1 test from TestVecHalf
[ RUN      ] TestVecHalf.TestConversion
[       OK ] TestVecHalf.TestConversion (0 ms)
[----------] 1 test from TestVecHalf (0 ms total)

[----------] Global test environment tear-down
[==========] 104 tests from 21 test suites ran. (4 ms total)
[  PASSED  ] 104 tests.
```

</details>

| Case | Result |
|---|---|
| `TestAccessor.HeaderOnlyTensorAccessor` | PASS |
| `TestAccessor.HeaderOnlyGenericPackedTensorAccessor` | PASS |
| `TestCast.TestConvert` | PASS |
| `TestCast.TestBitcast` | PASS |
| `TestCopysign.TestFloatingPoint` | PASS |
| `TestCopysign.TestHalfAndBFloat16` | PASS |
| `TestDeviceType.TestDeviceType` | PASS |
| `TestDispatchV2.AT_FLOAT8_TYPES_` | PASS |
| `TestDispatchV2.AT_INTEGRAL_TYPES_` | PASS |
| `TestDispatchV2.AT_FLOATING_TYPES_` | PASS |
| `TestDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_` | PASS |
| `TestDispatchV2.AT_INTEGRAL_TYPES_V2_` | PASS |
| `TestDispatchV2.AT_COMPLEX_TYPES_` | PASS |
| `TestDispatchV2.AT_QINT_TYPES_` | PASS |
| `TestDispatchV2.AT_ALL_TYPES_` | PASS |
| `TestDispatchV2.AT_ALL_TYPES_AND_COMPLEX_` | PASS |
| `TestThoDispatchV2.AT_FLOAT8_TYPES_` | PASS |
| `TestThoDispatchV2.AT_INTEGRAL_TYPES_` | PASS |
| `TestThoDispatchV2.AT_FLOATING_TYPES_` | PASS |
| `TestThoDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_` | PASS |
| `TestThoDispatchV2.AT_INTEGRAL_TYPES_V2_` | PASS |
| `TestThoDispatchV2.AT_COMPLEX_TYPES_` | PASS |
| `TestThoDispatchV2.AT_QINT_TYPES_` | PASS |
| `TestThoDispatchV2.AT_ALL_TYPES_` | PASS |
| `TestThoDispatchV2.AT_ALL_TYPES_AND_COMPLEX_` | PASS |
| `TestDtype.TestBFloat16` | PASS |
| `TestDtype.TestFloat8_e4m3fn` | PASS |
| `TestDtype.TestFloat8_e4m3fuz` | PASS |
| `TestDtype.TestFloat8_e5m2` | PASS |
| `TestDtype.TestFloat8_e5m2fnuz` | PASS |
| `TestDtype.TestFloat8_e8m0fnu` | PASS |
| `TestDtype.TestFloat4` | PASS |
| `TestDtype.TestHalf` | PASS |
| `TestDtype.TestComplexFloat` | PASS |
| `TestDtype.TestIsComplex` | PASS |
| `TestDtype.TestScalarValueType` | PASS |
| `TestDtype.TestComplexNumericLimitsAndIsnan` | PASS |
| `TestDtype.TestQuintsQintsAndBits` | PASS |
| `TestDtype.TestScalarType` | PASS |
| `TestExceptions.TestStdTorchCheck` | PASS |
| `TestExceptions.TestTorchErrorCodeCheck` | PASS |
| `TestHeaderOnlyArrayRef.TestEmpty` | PASS |
| `TestHeaderOnlyArrayRef.TestSingleton` | PASS |
| `TestHeaderOnlyArrayRef.TestAPIs` | PASS |
| `TestHeaderOnlyArrayRef.TestFromInitializerList` | PASS |
| `TestHeaderOnlyArrayRef.TestFromRange` | PASS |
| `TestHeaderOnlyArrayRef.TestEqualityOperators` | PASS |
| `TestIrange.TestRange` | PASS |
| `TestIrange.TestEnd` | PASS |
| `TestIrange.TestEmptyReverseRange` | PASS |
| `TestLayout.TestLayout` | PASS |
| `TestLoad.TestLoadScalar` | PASS |
| `TestLoad.TestLoadBool` | PASS |
| `TestMacros.TestC10API` | PASS |
| `TestMath.TestDivFloor` | PASS |
| `TestMath.TestIsNan` | PASS |
| `TestMath.TestIsInf` | PASS |
| `TestMath.TestIsReducedFloatingPoint` | PASS |
| `TestMathConstants.TestDoubleConstants` | PASS |
| `TestMathConstants.TestReducedPrecisionSpecializations` | PASS |
| `TestMemoryFormat.TestMemoryFormat` | PASS |
| `TestMemoryFormat.get_contiguous_memory_format` | PASS |
| `MetaprogrammingTest.TupleElements_subsetSelection` | PASS |
| `MetaprogrammingTest.TupleElements_reorderSelection` | PASS |
| `MetaprogrammingTest.TupleTake_nonemptyPrefix` | PASS |
| `MetaprogrammingTest.TupleTake_fullPrefix` | PASS |
| `MetaprogrammingTest.TupleTake_negative` | PASS |
| `MetaprogrammingTest.TupleSlice_middle` | PASS |
| `MetaprogrammingTest.TupleSlice_full` | PASS |
| `MetaprogrammingTest.TupleMap_simple` | PASS |
| `MetaprogrammingTest.TupleMap_mapperTakesDifferentButConvertibleType` | PASS |
| `MetaprogrammingTest.TupleMap_mapperTakesConstRef` | PASS |
| `MetaprogrammingTest.TupleMap_mapsToDifferentTypes` | PASS |
| `MetaprogrammingTest.TupleMap_differentiatesLRValueReferences` | PASS |
| `MetaprogrammingTest.TupleMap_canWorkWithMovableOnlyType` | PASS |
| `MetaprogrammingTest.TupleMap_doesntUnecessarilyCopyValues` | PASS |
| `MetaprogrammingTest.TupleMap_doesntUnecessarilyMoveValues` | PASS |
| `MetaprogrammingTest.TupleMap_canBeUsedWithAutoLambdas` | PASS |
| `TestRand.TestRandn` | PASS |
| `TestRand.TestRandint64` | PASS |
| `TestScalarType.ScalarTypeToCPPTypeT` | PASS |
| `TestScalarType.CppTypeToScalarType` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_EXCEPT_COMPLEX_HALF_F8NZ` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_AND_QINTS` | PASS |
| `TestScalarType.AT_FORALL_INT_TYPES` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_AND` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_AND2` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_AND3` | PASS |
| `TestScalarType.AT_FORALL_SCALAR_TYPES_AND7` | PASS |
| `TestScalarType.AT_FORALL_QINT_TYPES` | PASS |
| `TestScalarType.AT_FORALL_FLOAT8_TYPES` | PASS |
| `TestScalarType.AT_FORALL_COMPLEX_TYPES` | PASS |
| `TestScalarType.toString` | PASS |
| `TestScalarType.operator_left_shift` | PASS |
| `TestScalarType.toUnderlying` | PASS |
| `TestScalarType.isQIntType` | PASS |
| `TestVec.TestAdd` | PASS |
| `TestVec.TestMax` | PASS |
| `TestVec.TestMin` | PASS |
| `TestVec.TestConvert` | PASS |
| `TestVec.TestClampMin` | PASS |
| `TestVecHalf.TestConversion` | PASS |

<a id="on-5"></a>

## 5. test_api · 1,024 passed

[Command, output and results](details/riscv64-on-5.md)

<a id="on-6"></a>

## 6. test_cpp_rpc · 8 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from WireSerialize
[ RUN      ] WireSerialize.Base
[       OK ] WireSerialize.Base (1 ms)
[ RUN      ] WireSerialize.RecopySparseTensors
[       OK ] WireSerialize.RecopySparseTensors (106 ms)
[ RUN      ] WireSerialize.CloneSparseTensors
[       OK ] WireSerialize.CloneSparseTensors (105 ms)
[ RUN      ] WireSerialize.Errors
[       OK ] WireSerialize.Errors (2 ms)
[ DISABLED ] WireSerialize.DISABLED_Sparse
[----------] 4 tests from WireSerialize (216 ms total)

[----------] 1 test from TestE2ETensorPipe
[ RUN      ] TestE2ETensorPipe.TestTrainingLoop
[W1220 13:57:10.118256011 tensorpipe_agent.cpp:723] RPC agent for worker encountered error when reading incoming request from worker: pipe closed (this error originated at tensorpipe/core/pipe_impl.cc:356)
[       OK ] TestE2ETensorPipe.TestTrainingLoop (968 ms)
[----------] 1 test from TestE2ETensorPipe (968 ms total)

[----------] 3 tests from TensorpipeSerialize
[ RUN      ] TensorpipeSerialize.Base
[       OK ] TensorpipeSerialize.Base (0 ms)
[ RUN      ] TensorpipeSerialize.RecopySparseTensors
[       OK ] TensorpipeSerialize.RecopySparseTensors (107 ms)
[ RUN      ] TensorpipeSerialize.NoDeleterTensors
[       OK ] TensorpipeSerialize.NoDeleterTensors (0 ms)
[----------] 3 tests from TensorpipeSerialize (108 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (1293 ms total)
[  PASSED  ] 8 tests.

  YOU HAVE 1 DISABLED TEST

```

</details>

| Case | Result |
|---|---|
| `WireSerialize.Base` | PASS |
| `WireSerialize.RecopySparseTensors` | PASS |
| `WireSerialize.CloneSparseTensors` | PASS |
| `WireSerialize.Errors` | PASS |
| `TestE2ETensorPipe.TestTrainingLoop` | PASS |
| `TensorpipeSerialize.Base` | PASS |
| `TensorpipeSerialize.RecopySparseTensors` | PASS |
| `TensorpipeSerialize.NoDeleterTensors` | PASS |

<a id="on-7"></a>

## 7. test_dist_autograd · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from DistAutogradTest
[ RUN      ] DistAutogradTest.TestSendFunctionInvalidInputs
[       OK ] DistAutogradTest.TestSendFunctionInvalidInputs (3 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanup
[       OK ] DistAutogradTest.TestInitializedContextCleanup (5 ms)
[ RUN      ] DistAutogradTest.TestInitializedContextCleanupSendFunction
[       OK ] DistAutogradTest.TestInitializedContextCleanupSendFunction (1 ms)
[----------] 3 tests from DistAutogradTest (10 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (10 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `DistAutogradTest.TestSendFunctionInvalidInputs` | PASS |
| `DistAutogradTest.TestInitializedContextCleanup` | PASS |
| `DistAutogradTest.TestInitializedContextCleanupSendFunction` | PASS |

<a id="on-8"></a>

## 8. test_jit · 588 cases · 587 passed, 1 skipped

[Command, output and results](details/riscv64-on-8.md)

<a id="on-9"></a>

## 9. test_lazy · FAIL · 610 cases · 607 passed, 3 skipped

The suite received SIGSEGV during `LazyOpsTest.TestAddMixedPrecision`. The individual results cover 607 passes and 3 skips.

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy
```

<details>
<summary>Command output · exit -11</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 610 tests from 11 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from BackendDeviceTest
[ RUN      ] BackendDeviceTest.BackendDeviceType
[       OK ] BackendDeviceTest.BackendDeviceType (0 ms)
[ RUN      ] BackendDeviceTest.Basic1
[       OK ] BackendDeviceTest.Basic1 (0 ms)
[ RUN      ] BackendDeviceTest.Basic2
[       OK ] BackendDeviceTest.Basic2 (0 ms)
[ RUN      ] BackendDeviceTest.Basic3
[       OK ] BackendDeviceTest.Basic3 (0 ms)
[ RUN      ] BackendDeviceTest.Basic4
[       OK ] BackendDeviceTest.Basic4 (0 ms)
[ RUN      ] BackendDeviceTest.Compare
[       OK ] BackendDeviceTest.Compare (0 ms)
[ RUN      ] BackendDeviceTest.Ostream
[       OK ] BackendDeviceTest.Ostream (0 ms)
[ RUN      ] BackendDeviceTest.FromAten
[       OK ] BackendDeviceTest.FromAten (0 ms)
[ RUN      ] BackendDeviceTest.ToAten
[       OK ] BackendDeviceTest.ToAten (0 ms)
[ RUN      ] BackendDeviceTest.GetBackendDevice1
[       OK ] BackendDeviceTest.GetBackendDevice1 (0 ms)
[ RUN      ] BackendDeviceTest.GetBackendDevice2
[       OK ] BackendDeviceTest.GetBackendDevice2 (0 ms)
[----------] 11 tests from BackendDeviceTest (0 ms total)

[----------] 2 tests from CacheTest
[ RUN      ] CacheTest.BasicTest
[       OK ] CacheTest.BasicTest (0 ms)
[ RUN      ] CacheTest.ShapeCacheTestForDynamicShape
[       OK ] CacheTest.ShapeCacheTestForDynamicShape (0 ms)
[----------] 2 tests from CacheTest (0 ms total)

[----------] 5 tests from IrTest
[ RUN      ] IrTest.BasicTest
[       OK ] IrTest.BasicTest (0 ms)
[ RUN      ] IrTest.MetaDataTest
[       OK ] IrTest.MetaDataTest (0 ms)
[ RUN      ] IrTest.TsNodeTest
[       OK ] IrTest.TsNodeTest (0 ms)
[ RUN      ] IrTest.DimensionNodeTest
[       OK ] IrTest.DimensionNodeTest (0 ms)
[ RUN      ] IrTest.DimensionIsDynamicTest
[       OK ] IrTest.DimensionIsDynamicTest (0 ms)
[----------] 5 tests from IrTest (0 ms total)

[----------] 2 tests from IrUtilTest
[ RUN      ] IrUtilTest.BasicTest
[       OK ] IrUtilTest.BasicTest (0 ms)
[ RUN      ] IrUtilTest.TestCircle
[       OK ] IrUtilTest.TestCircle (0 ms)
[----------] 2 tests from IrUtilTest (0 ms total)

[----------] 2 tests from HashTest
[ RUN      ] HashTest.Scalar
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/lazy/test_misc.cpp:24: Skipped
Broken test. See https://github.com/pytorch/pytorch/issues/99883

[  SKIPPED ] HashTest.Scalar (0 ms)
[ RUN      ] HashTest.Sanity
[       OK ] HashTest.Sanity (0 ms)
[----------] 2 tests from HashTest (0 ms total)

[----------] 3 tests from PermutationUtilTest
[ RUN      ] PermutationUtilTest.TestInversePermutation
[       OK ] PermutationUtilTest.TestInversePermutation (0 ms)
[ RUN      ] PermutationUtilTest.TestIsPermutation
[       OK ] PermutationUtilTest.TestIsPermutation (0 ms)
[ RUN      ] PermutationUtilTest.TestPermute
[       OK ] PermutationUtilTest.TestPermute (0 ms)
[----------] 3 tests from PermutationUtilTest (0 ms total)

[----------] 7 tests from ShapeTest
[ RUN      ] ShapeTest.Basic1
[       OK ] ShapeTest.Basic1 (0 ms)
[ RUN      ] ShapeTest.Basic2
[       OK ] ShapeTest.Basic2 (0 ms)
[ RUN      ] ShapeTest.Basic3
[       OK ] ShapeTest.Basic3 (0 ms)
[ RUN      ] ShapeTest.SetScalarType
[       OK ] ShapeTest.SetScalarType (0 ms)
[ RUN      ] ShapeTest.SetSize
[       OK ] ShapeTest.SetSize (0 ms)
[ RUN      ] ShapeTest.Equal
[       OK ] ShapeTest.Equal (0 ms)
[ RUN      ] ShapeTest.Ostream
[       OK ] ShapeTest.Ostream (0 ms)
[----------] 7 tests from ShapeTest (0 ms total)

[----------] 2 tests from TrieCacheTest
[ RUN      ] TrieCacheTest.TestSinglePath
[       OK ] TrieCacheTest.TestSinglePath (0 ms)
[ RUN      ] TrieCacheTest.TestTwoPaths
[       OK ] TrieCacheTest.TestTwoPaths (0 ms)
[----------] 2 tests from TrieCacheTest (0 ms total)

[----------] 3 tests from UtilTest
[ RUN      ] UtilTest.ExceptionCleanup
[       OK ] UtilTest.ExceptionCleanup (0 ms)
[ RUN      ] UtilTest.MaybeRef
[       OK ] UtilTest.MaybeRef (0 ms)
[ RUN      ] UtilTest.Iota
[       OK ] UtilTest.Iota (0 ms)
[----------] 3 tests from UtilTest (0 ms total)

[----------] 2 tests from LazyGraphExecutorTest
[ RUN      ] LazyGraphExecutorTest.TestClearComputationCache
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyGraphExecutorTest.TestClearComputationCache (2 ms)
[ RUN      ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyGraphExecutorTest.TestRemoveSpecificCacheEntry (0 ms)
[----------] 2 tests from LazyGraphExecutorTest (2 ms total)

[----------] 571 tests from LazyOpsTest
[ RUN      ] LazyOpsTest.TestScalarTensor
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestScalarTensor (0 ms)
[ RUN      ] LazyOpsTest.TestClone
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestClone (0 ms)
[ RUN      ] LazyOpsTest.TestTo
[       OK ] LazyOpsTest.TestTo (0 ms)
[ RUN      ] LazyOpsTest.TestIsFloatingPoint
[       OK ] LazyOpsTest.TestIsFloatingPoint (0 ms)
[ RUN      ] LazyOpsTest.TestIsSigned
[       OK ] LazyOpsTest.TestIsSigned (0 ms)
[ RUN      ] LazyOpsTest.TestCastByte
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastByte (0 ms)
[ RUN      ] LazyOpsTest.TestCastChar
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastChar (0 ms)
[ RUN      ] LazyOpsTest.TestCastShort
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastShort (0 ms)
[ RUN      ] LazyOpsTest.TestCastInt
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastInt (0 ms)
[ RUN      ] LazyOpsTest.TestCastLong
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestCastLong (0 ms)
[ RUN      ] LazyOpsTest.TestCastFloat
[       OK ] LazyOpsTest.TestCastFloat (0 ms)
[ RUN      ] LazyOpsTest.TestRetainType
[       OK ] LazyOpsTest.TestRetainType (0 ms)
[ RUN      ] LazyOpsTest.TestLogicalTypeWithInterop
[       OK ] LazyOpsTest.TestLogicalTypeWithInterop (1 ms)
[ RUN      ] LazyOpsTest.TestAdd
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAdd (0 ms)
[ RUN      ] LazyOpsTest.TestAddHalf
unknown file: Failure
C++ exception with description "std::bad_alloc" thrown in the test body.

[  FAILED  ] LazyOpsTest.TestAddHalf (0 ms)
[ RUN      ] LazyOpsTest.TestAddMixedPrecision
```

</details>

Individual cases · [1–100](details/riscv64-on-9-filters-1.md) · [101–200](details/riscv64-on-9-filters-2.md) · [201–300](details/riscv64-on-9-filters-3.md) · [301–400](details/riscv64-on-9-filters-4.md) · [401–500](details/riscv64-on-9-filters-5.md) · [501–600](details/riscv64-on-9-filters-6.md) · [601–610](details/riscv64-on-9-filters-7.md)

<a id="on-10"></a>

## 10. test_shim · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_shim
```

<details>
<summary>Command output · exit 0</summary>

```text
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TorchStableIValue
[ RUN      ] TorchStableIValue.TestStableIValueUse
[       OK ] TorchStableIValue.TestStableIValueUse (0 ms)
[ RUN      ] TorchStableIValue.TestStableIValueLargeAmount
[       OK ] TorchStableIValue.TestStableIValueLargeAmount (127 ms)
[ RUN      ] TorchStableIValue.TestStringRoundtrip
[       OK ] TorchStableIValue.TestStringRoundtrip (0 ms)
[----------] 3 tests from TorchStableIValue (127 ms total)

[----------] 1 test from TorchPyObjectConversion
[ RUN      ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython
[       OK ] TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython (2 ms)
[----------] 1 test from TorchPyObjectConversion (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (130 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `TorchStableIValue.TestStableIValueUse` | PASS |
| `TorchStableIValue.TestStableIValueLargeAmount` | PASS |
| `TorchStableIValue.TestStringRoundtrip` | PASS |
| `TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython` | PASS |

<a id="on-11"></a>

## 11. CppSignature_test · 5 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from CppSignatureTest
[ RUN      ] CppSignatureTest.given_equalSignature_then_areEqual
[       OK ] CppSignatureTest.given_equalSignature_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentSignature_then_areDifferent
[       OK ] CppSignatureTest.given_differentSignature_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual
[       OK ] CppSignatureTest.given_equalFunctorAndFunction_then_areEqual (0 ms)
[ RUN      ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent
[       OK ] CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent (0 ms)
[ RUN      ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing
[       OK ] CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing (0 ms)
[----------] 5 tests from CppSignatureTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

</details>

| Case | Result |
|---|---|
| `CppSignatureTest.given_equalSignature_then_areEqual` | PASS |
| `CppSignatureTest.given_differentSignature_then_areDifferent` | PASS |
| `CppSignatureTest.given_equalFunctorAndFunction_then_areEqual` | PASS |
| `CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent` | PASS |
| `CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing` | PASS |

<a id="on-12"></a>

## 12. Dict_test · 47 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/Dict_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 47 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 46 tests from DictTest
[ RUN      ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue
[       OK ] DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse
[       OK ] DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero
[       OK ] DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements
[       OK ] DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty
[       OK ] DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement
[       OK ] DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement (0 ms)
[ RUN      ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict
[       OK ] DictTest.whenInsertingExistingKey_thenDoesNotModifyDict (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement
[       OK ] DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement
[       OK ] DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement (0 ms)
[ RUN      ] DictTest.whenInsertOrAssigningExistingKey_thenDoesModifyDict
[       OK ] DictTest.whenInsertOrAssigningExistingKey_thenDoesModifyDict (0 ms)
[ RUN      ] DictTest.givenEmptyDict_whenIterating_thenBeginIsEnd
[       OK ] DictTest.givenEmptyDict_whenIterating_thenBeginIsEnd (0 ms)
[ RUN      ] DictTest.givenMutableDict_whenIterating_thenFindsElements
[       OK ] DictTest.givenMutableDict_whenIterating_thenFindsElements (0 ms)
[ RUN      ] DictTest.givenMutableDict_whenIteratingWithForeach_thenFindsElements
[       OK ] DictTest.givenMutableDict_whenIteratingWithForeach_thenFindsElements (0 ms)
[ RUN      ] DictTest.givenConstDict_whenIterating_thenFindsElements
[       OK ] DictTest.givenConstDict_whenIterating_thenFindsElements (0 ms)
[ RUN      ] DictTest.givenConstDict_whenIteratingWithForeach_thenFindsElements
[       OK ] DictTest.givenConstDict_whenIteratingWithForeach_thenFindsElements (0 ms)
[ RUN      ] DictTest.givenIterator_thenCanModifyValue
[       OK ] DictTest.givenIterator_thenCanModifyValue (0 ms)
[ RUN      ] DictTest.givenOneElementDict_whenErasingByIterator_thenDictIsEmpty
[       OK ] DictTest.givenOneElementDict_whenErasingByIterator_thenDictIsEmpty (0 ms)
[ RUN      ] DictTest.givenOneElementDict_whenErasingByKey_thenReturnsOneAndDictIsEmpty
[       OK ] DictTest.givenOneElementDict_whenErasingByKey_thenReturnsOneAndDictIsEmpty (0 ms)
[ RUN      ] DictTest.givenOneElementDict_whenErasingByNonexistingKey_thenReturnsZeroAndDictIsUnchanged
[       OK ] DictTest.givenOneElementDict_whenErasingByNonexistingKey_thenReturnsZeroAndDictIsUnchanged (0 ms)
[ RUN      ] DictTest.whenCallingAtWithExistingKey_thenReturnsCorrectElement
[       OK ] DictTest.whenCallingAtWithExistingKey_thenReturnsCorrectElement (0 ms)
[ RUN      ] DictTest.whenCallingAtWithNonExistingKey_thenReturnsCorrectElement
[       OK ] DictTest.whenCallingAtWithNonExistingKey_thenReturnsCorrectElement (0 ms)
[ RUN      ] DictTest.givenMutableDict_whenCallingFindOnExistingKey_thenFindsCorrectElement
[       OK ] DictTest.givenMutableDict_whenCallingFindOnExistingKey_thenFindsCorrectElement (0 ms)
[ RUN      ] DictTest.givenMutableDict_whenCallingFindOnNonExistingKey_thenReturnsEnd
[       OK ] DictTest.givenMutableDict_whenCallingFindOnNonExistingKey_thenReturnsEnd (0 ms)
[ RUN      ] DictTest.givenConstDict_whenCallingFindOnExistingKey_thenFindsCorrectElement
[       OK ] DictTest.givenConstDict_whenCallingFindOnExistingKey_thenFindsCorrectElement (0 ms)
[ RUN      ] DictTest.givenConstDict_whenCallingFindOnNonExistingKey_thenReturnsEnd
[       OK ] DictTest.givenConstDict_whenCallingFindOnNonExistingKey_thenReturnsEnd (0 ms)
[ RUN      ] DictTest.whenCallingContainsWithExistingKey_thenReturnsTrue
[       OK ] DictTest.whenCallingContainsWithExistingKey_thenReturnsTrue (0 ms)
[ RUN      ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse
[       OK ] DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse (0 ms)
[ RUN      ] DictTest.whenCallingReserve_thenDoesntCrash
[       OK ] DictTest.whenCallingReserve_thenDoesntCrash (0 ms)
[ RUN      ] DictTest.whenCopyConstructingDict_thenAreEqual
[       OK ] DictTest.whenCopyConstructingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyAssigningDict_thenAreEqual
[       OK ] DictTest.whenCopyAssigningDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenCopyingDict_thenAreEqual
[       OK ] DictTest.whenCopyingDict_thenAreEqual (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveConstructingDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenNewIsCorrect
[       OK ] DictTest.whenMoveAssigningDict_thenNewIsCorrect (0 ms)
[ RUN      ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveConstructingDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged
[       OK ] DictTest.whenMoveAssigningDict_thenOldIsUnchanged (0 ms)
[ RUN      ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] DictTest.givenEqualIterators_thenAreEqual
[       OK ] DictTest.givenEqualIterators_thenAreEqual (0 ms)
[ RUN      ] DictTest.givenDifferentIterators_thenAreNotEqual
[       OK ] DictTest.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] DictTest.givenIterator_whenWritingToValue_thenChangesValue
[       OK ] DictTest.givenIterator_whenWritingToValue_thenChangesValue (0 ms)
[ RUN      ] DictTest.isReferenceType
[       OK ] DictTest.isReferenceType (0 ms)
[ RUN      ] DictTest.copyHasSeparateStorage
[       OK ] DictTest.copyHasSeparateStorage (0 ms)
[ RUN      ] DictTest.dictTensorAsKey
[       OK ] DictTest.dictTensorAsKey (0 ms)
[ RUN      ] DictTest.dictEquality
[       OK ] DictTest.dictEquality (0 ms)
[----------] 46 tests from DictTest (1 ms total)

[----------] 1 test from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue (0 ms)
[----------] 1 test from ListTestIValueBasedList (0 ms total)

[----------] Global test environment tear-down
[==========] 47 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 47 tests.
```

</details>

| Case | Result |
|---|---|
| `DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue` | PASS |
| `DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse` | PASS |
| `DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero` | PASS |
| `DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements` | PASS |
| `DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty` | PASS |
| `DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement` | PASS |
| `DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement` | PASS |
| `DictTest.whenInsertingExistingKey_thenDoesNotModifyDict` | PASS |
| `DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement` | PASS |
| `DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement` | PASS |
| `DictTest.whenInsertOrAssigningExistingKey_thenDoesModifyDict` | PASS |
| `DictTest.givenEmptyDict_whenIterating_thenBeginIsEnd` | PASS |
| `DictTest.givenMutableDict_whenIterating_thenFindsElements` | PASS |
| `DictTest.givenMutableDict_whenIteratingWithForeach_thenFindsElements` | PASS |
| `DictTest.givenConstDict_whenIterating_thenFindsElements` | PASS |
| `DictTest.givenConstDict_whenIteratingWithForeach_thenFindsElements` | PASS |
| `DictTest.givenIterator_thenCanModifyValue` | PASS |
| `DictTest.givenOneElementDict_whenErasingByIterator_thenDictIsEmpty` | PASS |
| `DictTest.givenOneElementDict_whenErasingByKey_thenReturnsOneAndDictIsEmpty` | PASS |
| `DictTest.givenOneElementDict_whenErasingByNonexistingKey_thenReturnsZeroAndDictIsUnchanged` | PASS |
| `DictTest.whenCallingAtWithExistingKey_thenReturnsCorrectElement` | PASS |
| `DictTest.whenCallingAtWithNonExistingKey_thenReturnsCorrectElement` | PASS |
| `DictTest.givenMutableDict_whenCallingFindOnExistingKey_thenFindsCorrectElement` | PASS |
| `DictTest.givenMutableDict_whenCallingFindOnNonExistingKey_thenReturnsEnd` | PASS |
| `DictTest.givenConstDict_whenCallingFindOnExistingKey_thenFindsCorrectElement` | PASS |
| `DictTest.givenConstDict_whenCallingFindOnNonExistingKey_thenReturnsEnd` | PASS |
| `DictTest.whenCallingContainsWithExistingKey_thenReturnsTrue` | PASS |
| `DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse` | PASS |
| `DictTest.whenCallingReserve_thenDoesntCrash` | PASS |
| `DictTest.whenCopyConstructingDict_thenAreEqual` | PASS |
| `DictTest.whenCopyAssigningDict_thenAreEqual` | PASS |
| `DictTest.whenCopyingDict_thenAreEqual` | PASS |
| `DictTest.whenMoveConstructingDict_thenNewIsCorrect` | PASS |
| `DictTest.whenMoveAssigningDict_thenNewIsCorrect` | PASS |
| `DictTest.whenMoveConstructingDict_thenOldIsUnchanged` | PASS |
| `DictTest.whenMoveAssigningDict_thenOldIsUnchanged` | PASS |
| `DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition` | PASS |
| `DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `DictTest.givenEqualIterators_thenAreEqual` | PASS |
| `DictTest.givenDifferentIterators_thenAreNotEqual` | PASS |
| `DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement` | PASS |
| `DictTest.givenIterator_whenWritingToValue_thenChangesValue` | PASS |
| `DictTest.isReferenceType` | PASS |
| `DictTest.copyHasSeparateStorage` | PASS |
| `DictTest.dictTensorAsKey` | PASS |
| `DictTest.dictEquality` | PASS |
| `ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue` | PASS |

<a id="on-13"></a>

## 13. IListRef_test · 21 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 21 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 12 tests from ITensorListRefTest
[ RUN      ] ITensorListRefTest.CtorEmpty_IsNone_Throws
[       OK ] ITensorListRefTest.CtorEmpty_IsNone_Throws (0 ms)
[ RUN      ] ITensorListRefTest.CtorBoxed_IsBoxed
[       OK ] ITensorListRefTest.CtorBoxed_IsBoxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxed_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxed_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed
[       OK ] ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.CtorTemp_IsUnboxed
[       OK ] ITensorListRefTest.CtorTemp_IsUnboxed (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Boxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_GetConstRefTensor
[       OK ] ITensorListRefTest.Unboxed_GetConstRefTensor (0 ms)
[ RUN      ] ITensorListRefTest.Boxed_Equal
[       OK ] ITensorListRefTest.Boxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.Unboxed_Equal
[       OK ] ITensorListRefTest.Unboxed_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedIndirect_Equal
[       OK ] ITensorListRefTest.UnboxedIndirect_Equal (0 ms)
[ RUN      ] ITensorListRefTest.BoxedMaterialize_Equal
[       OK ] ITensorListRefTest.BoxedMaterialize_Equal (0 ms)
[ RUN      ] ITensorListRefTest.UnboxedMaterialize_Equal
[       OK ] ITensorListRefTest.UnboxedMaterialize_Equal (0 ms)
[----------] 12 tests from ITensorListRefTest (0 ms total)

[----------] 7 tests from ITensorListRefIteratorTest
[ RUN      ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError
[       OK ] ITensorListRefIteratorTest.CtorEmpty_ThrowsError (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Boxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_GetFirstElement
[       OK ] ITensorListRefIteratorTest.Unboxed_GetFirstElement (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Equality
[       OK ] ITensorListRefIteratorTest.Boxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Equality
[       OK ] ITensorListRefIteratorTest.Unboxed_Equality (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Boxed_Iterate
[       OK ] ITensorListRefIteratorTest.Boxed_Iterate (0 ms)
[ RUN      ] ITensorListRefIteratorTest.Unboxed_Iterate
[       OK ] ITensorListRefIteratorTest.Unboxed_Iterate (0 ms)
[----------] 7 tests from ITensorListRefIteratorTest (0 ms total)

[----------] 2 tests from IOptTensorListRefTest
[ RUN      ] IOptTensorListRefTest.Boxed_Iterate
[       OK ] IOptTensorListRefTest.Boxed_Iterate (0 ms)
[ RUN      ] IOptTensorListRefTest.Unboxed_Iterate
[       OK ] IOptTensorListRefTest.Unboxed_Iterate (0 ms)
[----------] 2 tests from IOptTensorListRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 21 tests from 3 test suites ran. (1 ms total)
[  PASSED  ] 21 tests.
```

</details>

| Case | Result |
|---|---|
| `ITensorListRefTest.CtorEmpty_IsNone_Throws` | PASS |
| `ITensorListRefTest.CtorBoxed_IsBoxed` | PASS |
| `ITensorListRefTest.CtorUnboxed_IsUnboxed` | PASS |
| `ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed` | PASS |
| `ITensorListRefTest.CtorTemp_IsUnboxed` | PASS |
| `ITensorListRefTest.Boxed_GetConstRefTensor` | PASS |
| `ITensorListRefTest.Unboxed_GetConstRefTensor` | PASS |
| `ITensorListRefTest.Boxed_Equal` | PASS |
| `ITensorListRefTest.Unboxed_Equal` | PASS |
| `ITensorListRefTest.UnboxedIndirect_Equal` | PASS |
| `ITensorListRefTest.BoxedMaterialize_Equal` | PASS |
| `ITensorListRefTest.UnboxedMaterialize_Equal` | PASS |
| `ITensorListRefIteratorTest.CtorEmpty_ThrowsError` | PASS |
| `ITensorListRefIteratorTest.Boxed_GetFirstElement` | PASS |
| `ITensorListRefIteratorTest.Unboxed_GetFirstElement` | PASS |
| `ITensorListRefIteratorTest.Boxed_Equality` | PASS |
| `ITensorListRefIteratorTest.Unboxed_Equality` | PASS |
| `ITensorListRefIteratorTest.Boxed_Iterate` | PASS |
| `ITensorListRefIteratorTest.Unboxed_Iterate` | PASS |
| `IOptTensorListRefTest.Boxed_Iterate` | PASS |
| `IOptTensorListRefTest.Unboxed_Iterate` | PASS |

<a id="on-14"></a>

## 14. KernelFunction_test · 28 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 28 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 28 tests from KernelFunctionTest
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks (1 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks (0 ms)
[ RUN      ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks
[       OK ] KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks (0 ms)
[----------] 28 tests from KernelFunctionTest (1 ms total)

[----------] Global test environment tear-down
[==========] 28 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 28 tests.
```

</details>

| Case | Result |
|---|---|
| `KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks` | PASS |
| `KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks` | PASS |

<a id="on-15"></a>

## 15. List_test · 142 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/List_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 142 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 68 tests from ListTestIValueBasedList
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty
[       OK ] ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid
[       OK ] ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement
[       OK ] ListTestIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement
[       OK ] ListTestIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement
[       OK ] ListTestIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement
[       OK ] ListTestIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement
[       OK ] ListTestIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements
[       OK ] ListTestIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException
[       OK ] ListTestIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement
[       OK ] ListTestIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement
[       OK ] ListTestIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement
[       OK ] ListTestIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd
[       OK ] ListTestIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd (0 ms)
[ RUN      ] ListTestIValueBasedList.whenIterating_thenFindsElements
[       OK ] ListTestIValueBasedList.whenIterating_thenFindsElements (0 ms)
[ RUN      ] ListTestIValueBasedList.whenIteratingWithForeach_thenFindsElements
[       OK ] ListTestIValueBasedList.whenIteratingWithForeach_thenFindsElements (0 ms)
[ RUN      ] ListTestIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty
[       OK ] ListTestIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.givenList_whenErasing_thenReturnsIterator
[       OK ] ListTestIValueBasedList.givenList_whenErasing_thenReturnsIterator (0 ms)
[ RUN      ] ListTestIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty
[       OK ] ListTestIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCallingReserve_thenDoesntCrash
[       OK ] ListTestIValueBasedList.whenCallingReserve_thenDoesntCrash (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCopyConstructingList_thenAreEqual
[       OK ] ListTestIValueBasedList.whenCopyConstructingList_thenAreEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCopyAssigningList_thenAreEqual
[       OK ] ListTestIValueBasedList.whenCopyAssigningList_thenAreEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.whenCopyingList_thenAreEqual
[       OK ] ListTestIValueBasedList.whenCopyingList_thenAreEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.whenMoveConstructingList_thenNewIsCorrect
[       OK ] ListTestIValueBasedList.whenMoveConstructingList_thenNewIsCorrect (0 ms)
[ RUN      ] ListTestIValueBasedList.whenMoveAssigningList_thenNewIsCorrect
[       OK ] ListTestIValueBasedList.whenMoveAssigningList_thenNewIsCorrect (0 ms)
[ RUN      ] ListTestIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged
[       OK ] ListTestIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged (0 ms)
[ RUN      ] ListTestIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged
[       OK ] ListTestIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator
[       OK ] ListTestIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator
[       OK ] ListTestIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber
[       OK ] ListTestIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEqualIterators_thenAreEqual
[       OK ] ListTestIValueBasedList.givenEqualIterators_thenAreEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.givenDifferentIterators_thenAreNotEqual
[       OK ] ListTestIValueBasedList.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] ListTestIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue
[       OK ] ListTestIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty
[       OK ] ListTestIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue
[       OK ] ListTestIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue (0 ms)
[ RUN      ] ListTestIValueBasedList.isReferenceType
[       OK ] ListTestIValueBasedList.isReferenceType (0 ms)
[ RUN      ] ListTestIValueBasedList.useCountCountsSharedStorage
[       OK ] ListTestIValueBasedList.useCountCountsSharedStorage (0 ms)
[ RUN      ] ListTestIValueBasedList.copyHasSeparateStorage
[       OK ] ListTestIValueBasedList.copyHasSeparateStorage (0 ms)
[ RUN      ] ListTestIValueBasedList.givenEqualLists_thenIsEqual
[       OK ] ListTestIValueBasedList.givenEqualLists_thenIsEqual (0 ms)
[ RUN      ] ListTestIValueBasedList.givenDifferentLists_thenIsNotEqual
[       OK ] ListTestIValueBasedList.givenDifferentLists_thenIsNotEqual (0 ms)
[----------] 68 tests from ListTestIValueBasedList (1 ms total)

[----------] 70 tests from ListTestNonIValueBasedList
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse
[       OK ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements
[       OK ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty
[       OK ] ListTestNonIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement
[       OK ] ListTestNonIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestNonIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement
[       OK ] ListTestNonIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException
[       OK ] ListTestNonIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement
[       OK ] ListTestNonIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement
[       OK ] ListTestNonIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestNonIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException
[       OK ] ListTestNonIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement
[       OK ] ListTestNonIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement
[       OK ] ListTestNonIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement
[       OK ] ListTestNonIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements
[       OK ] ListTestNonIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException
[       OK ] ListTestNonIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement
[       OK ] ListTestNonIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement
[       OK ] ListTestNonIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement
[       OK ] ListTestNonIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenIterating_thenFindsElements
[       OK ] ListTestNonIValueBasedList.whenIterating_thenFindsElements (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenIteratingWithForeach_thenFindsElements
[       OK ] ListTestNonIValueBasedList.whenIteratingWithForeach_thenFindsElements (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty
[       OK ] ListTestNonIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenList_whenErasing_thenReturnsIterator
[       OK ] ListTestNonIValueBasedList.givenList_whenErasing_thenReturnsIterator (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty
[       OK ] ListTestNonIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCallingReserve_thenDoesntCrash
[       OK ] ListTestNonIValueBasedList.whenCallingReserve_thenDoesntCrash (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCopyConstructingList_thenAreEqual
[       OK ] ListTestNonIValueBasedList.whenCopyConstructingList_thenAreEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCopyAssigningList_thenAreEqual
[       OK ] ListTestNonIValueBasedList.whenCopyAssigningList_thenAreEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenCopyingList_thenAreEqual
[       OK ] ListTestNonIValueBasedList.whenCopyingList_thenAreEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenMoveConstructingList_thenNewIsCorrect
[       OK ] ListTestNonIValueBasedList.whenMoveConstructingList_thenNewIsCorrect (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenMoveAssigningList_thenNewIsCorrect
[       OK ] ListTestNonIValueBasedList.whenMoveAssigningList_thenNewIsCorrect (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged
[       OK ] ListTestNonIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged (0 ms)
[ RUN      ] ListTestNonIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged
[       OK ] ListTestNonIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition
[       OK ] ListTestNonIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator
[       OK ] ListTestNonIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber
[       OK ] ListTestNonIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEqualIterators_thenAreEqual
[       OK ] ListTestNonIValueBasedList.givenEqualIterators_thenAreEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement
[       OK ] ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue
[       OK ] ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty
[       OK ] ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue
[       OK ] ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isReferenceType
[       OK ] ListTestNonIValueBasedList.isReferenceType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.useCountCountsSharedStorage
[       OK ] ListTestNonIValueBasedList.useCountCountsSharedStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType
[       OK ] ListTestNonIValueBasedList.emplaceConvertsToTheElementType (0 ms)
[ RUN      ] ListTestNonIValueBasedList.copyHasSeparateStorage
[       OK ] ListTestNonIValueBasedList.copyHasSeparateStorage (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual
[       OK ] ListTestNonIValueBasedList.givenEqualLists_thenIsEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual
[       OK ] ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual (0 ms)
[ RUN      ] ListTestNonIValueBasedList.isChecksIdentity
[       OK ] ListTestNonIValueBasedList.isChecksIdentity (0 ms)
[ RUN      ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse
[       OK ] ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse (0 ms)
[----------] 70 tests from ListTestNonIValueBasedList (0 ms total)

[----------] 4 tests from ListTest
[ RUN      ] ListTest.canAccessStringByReference
[       OK ] ListTest.canAccessStringByReference (0 ms)
[ RUN      ] ListTest.canAccessOptionalStringByReference
[       OK ] ListTest.canAccessOptionalStringByReference (0 ms)
[ RUN      ] ListTest.canAccessTensorByReference
[       OK ] ListTest.canAccessTensorByReference (0 ms)
[ RUN      ] ListTest.toTypedList
[       OK ] ListTest.toTypedList (0 ms)
[----------] 4 tests from ListTest (0 ms total)

[----------] Global test environment tear-down
[==========] 142 tests from 3 test suites ran. (2 ms total)
[  PASSED  ] 142 tests.
```

</details>

| Case | Result |
|---|---|
| `ListTestIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue` | PASS |
| `ListTestIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse` | PASS |
| `ListTestIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero` | PASS |
| `ListTestIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements` | PASS |
| `ListTestIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty` | PASS |
| `ListTestIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestIValueBasedList.whenCallingExtractWithExistingPosition_thenListElementBecomesInvalid` | PASS |
| `ListTestIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement` | PASS |
| `ListTestIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement` | PASS |
| `ListTestIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement` | PASS |
| `ListTestIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement` | PASS |
| `ListTestIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements` | PASS |
| `ListTestIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement` | PASS |
| `ListTestIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement` | PASS |
| `ListTestIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement` | PASS |
| `ListTestIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd` | PASS |
| `ListTestIValueBasedList.whenIterating_thenFindsElements` | PASS |
| `ListTestIValueBasedList.whenIteratingWithForeach_thenFindsElements` | PASS |
| `ListTestIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty` | PASS |
| `ListTestIValueBasedList.givenList_whenErasing_thenReturnsIterator` | PASS |
| `ListTestIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty` | PASS |
| `ListTestIValueBasedList.whenCallingReserve_thenDoesntCrash` | PASS |
| `ListTestIValueBasedList.whenCopyConstructingList_thenAreEqual` | PASS |
| `ListTestIValueBasedList.whenCopyAssigningList_thenAreEqual` | PASS |
| `ListTestIValueBasedList.whenCopyingList_thenAreEqual` | PASS |
| `ListTestIValueBasedList.whenMoveConstructingList_thenNewIsCorrect` | PASS |
| `ListTestIValueBasedList.whenMoveAssigningList_thenNewIsCorrect` | PASS |
| `ListTestIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged` | PASS |
| `ListTestIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged` | PASS |
| `ListTestIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator` | PASS |
| `ListTestIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator` | PASS |
| `ListTestIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber` | PASS |
| `ListTestIValueBasedList.givenEqualIterators_thenAreEqual` | PASS |
| `ListTestIValueBasedList.givenDifferentIterators_thenAreNotEqual` | PASS |
| `ListTestIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement` | PASS |
| `ListTestIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue` | PASS |
| `ListTestIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue` | PASS |
| `ListTestIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue` | PASS |
| `ListTestIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty` | PASS |
| `ListTestIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue` | PASS |
| `ListTestIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue` | PASS |
| `ListTestIValueBasedList.isReferenceType` | PASS |
| `ListTestIValueBasedList.useCountCountsSharedStorage` | PASS |
| `ListTestIValueBasedList.copyHasSeparateStorage` | PASS |
| `ListTestIValueBasedList.givenEqualLists_thenIsEqual` | PASS |
| `ListTestIValueBasedList.givenDifferentLists_thenIsNotEqual` | PASS |
| `ListTestNonIValueBasedList.givenEmptyList_whenCallingEmpty_thenReturnsTrue` | PASS |
| `ListTestNonIValueBasedList.givenNonemptyList_whenCallingEmpty_thenReturnsFalse` | PASS |
| `ListTestNonIValueBasedList.givenEmptyList_whenCallingSize_thenReturnsZero` | PASS |
| `ListTestNonIValueBasedList.givenNonemptyList_whenCallingSize_thenReturnsNumberOfElements` | PASS |
| `ListTestNonIValueBasedList.givenNonemptyList_whenCallingClear_thenIsEmpty` | PASS |
| `ListTestNonIValueBasedList.whenCallingGetWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingGetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestNonIValueBasedList.whenCallingExtractWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingExtractWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestNonIValueBasedList.whenCallingCopyingSetWithExistingPosition_thenChangesElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingMovingSetWithExistingPosition_thenChangesElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingCopyingSetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestNonIValueBasedList.whenCallingMovingSetWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestNonIValueBasedList.whenCallingAccessOperatorWithExistingPosition_thenReturnsElement` | PASS |
| `ListTestNonIValueBasedList.whenAssigningToAccessOperatorWithExistingPosition_thenSetsElement` | PASS |
| `ListTestNonIValueBasedList.whenAssigningToAccessOperatorFromAccessOperator_thenSetsElement` | PASS |
| `ListTestNonIValueBasedList.whenSwappingFromAccessOperator_thenSwapsElements` | PASS |
| `ListTestNonIValueBasedList.whenCallingAccessOperatorWithNonExistingPosition_thenThrowsException` | PASS |
| `ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithLValue_thenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingInsertOnIteratorWithRValue_thenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingInsertWithLValue_thenReturnsIteratorToNewElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingInsertWithRValue_thenReturnsIteratorToNewElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceWithLValue_thenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceWithRValue_thenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceWithConstructorArg_thenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingPushBackWithLValue_ThenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingPushBackWithRValue_ThenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceBackWithLValue_ThenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceBackWithRValue_ThenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.whenCallingEmplaceBackWithConstructorArg_ThenInsertsElement` | PASS |
| `ListTestNonIValueBasedList.givenEmptyList_whenIterating_thenBeginIsEnd` | PASS |
| `ListTestNonIValueBasedList.whenIterating_thenFindsElements` | PASS |
| `ListTestNonIValueBasedList.whenIteratingWithForeach_thenFindsElements` | PASS |
| `ListTestNonIValueBasedList.givenOneElementList_whenErasing_thenListIsEmpty` | PASS |
| `ListTestNonIValueBasedList.givenList_whenErasing_thenReturnsIterator` | PASS |
| `ListTestNonIValueBasedList.givenList_whenErasingFullRange_thenIsEmpty` | PASS |
| `ListTestNonIValueBasedList.whenCallingReserve_thenDoesntCrash` | PASS |
| `ListTestNonIValueBasedList.whenCopyConstructingList_thenAreEqual` | PASS |
| `ListTestNonIValueBasedList.whenCopyAssigningList_thenAreEqual` | PASS |
| `ListTestNonIValueBasedList.whenCopyingList_thenAreEqual` | PASS |
| `ListTestNonIValueBasedList.whenMoveConstructingList_thenNewIsCorrect` | PASS |
| `ListTestNonIValueBasedList.whenMoveAssigningList_thenNewIsCorrect` | PASS |
| `ListTestNonIValueBasedList.whenMoveConstructingList_thenOldIsUnchanged` | PASS |
| `ListTestNonIValueBasedList.whenMoveAssigningList_thenOldIsUnchanged` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenPostfixDecrementing_thenMovesToNextAndReturnsOldPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenPrefixDecrementing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenIncreasing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenDecreasing_thenMovesToNextAndReturnsNewPosition` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenAdding_thenReturnsNewIterator` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenSubtracting_thenReturnsNewIterator` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenCalculatingDifference_thenReturnsCorrectNumber` | PASS |
| `ListTestNonIValueBasedList.givenEqualIterators_thenAreEqual` | PASS |
| `ListTestNonIValueBasedList.givenDifferentIterators_thenAreNotEqual` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenDereferencing_thenPointsToCorrectElement` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenAssigningNewValue_thenChangesValue` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenAssigningNewValueFromIterator_thenChangesValue` | PASS |
| `ListTestNonIValueBasedList.givenIterator_whenSwappingValuesFromIterator_thenChangesValue` | PASS |
| `ListTestNonIValueBasedList.givenOneElementList_whenCallingPopBack_thenIsEmpty` | PASS |
| `ListTestNonIValueBasedList.givenEmptyList_whenCallingResize_thenResizesAndSetsEmptyValue` | PASS |
| `ListTestNonIValueBasedList.givenEmptyList_whenCallingResizeWithValue_thenResizesAndSetsValue` | PASS |
| `ListTestNonIValueBasedList.isReferenceType` | PASS |
| `ListTestNonIValueBasedList.useCountCountsSharedStorage` | PASS |
| `ListTestNonIValueBasedList.emplaceConvertsToTheElementType` | PASS |
| `ListTestNonIValueBasedList.copyHasSeparateStorage` | PASS |
| `ListTestNonIValueBasedList.givenEqualLists_thenIsEqual` | PASS |
| `ListTestNonIValueBasedList.givenDifferentLists_thenIsNotEqual` | PASS |
| `ListTestNonIValueBasedList.isChecksIdentity` | PASS |
| `ListTestNonIValueBasedList.sameValueDifferentStorage_thenIsReturnsFalse` | PASS |
| `ListTest.canAccessStringByReference` | PASS |
| `ListTest.canAccessOptionalStringByReference` | PASS |
| `ListTest.canAccessTensorByReference` | PASS |
| `ListTest.toTypedList` | PASS |

<a id="on-16"></a>

## 16. MaybeOwned_test · 30 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 30 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 10 tests from MaybeOwnedTest/0, where TypeParam = c10::intrusive_ptr<(anonymous namespace)::MyString,c10::detail::intrusive_target_default_null_type<(anonymous namespace)::MyString> >
[ RUN      ] MaybeOwnedTest/0.SimpleDereferencingString
[       OK ] MaybeOwnedTest/0.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/0.DefaultCtor
[       OK ] MaybeOwnedTest/0.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyConstructor
[       OK ] MaybeOwnedTest/0.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveDereferencing
[       OK ] MaybeOwnedTest/0.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveConstructor
[       OK ] MaybeOwnedTest/0.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/0.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/0.SelfAssignment
[       OK ] MaybeOwnedTest/0.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/0 (0 ms total)

[----------] 10 tests from MaybeOwnedTest/1, where TypeParam = at::Tensor
[ RUN      ] MaybeOwnedTest/1.SimpleDereferencingString
[       OK ] MaybeOwnedTest/1.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/1.DefaultCtor
[       OK ] MaybeOwnedTest/1.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyConstructor
[       OK ] MaybeOwnedTest/1.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveDereferencing
[       OK ] MaybeOwnedTest/1.MoveDereferencing (1 ms)
[ RUN      ] MaybeOwnedTest/1.MoveConstructor
[       OK ] MaybeOwnedTest/1.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/1.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/1.SelfAssignment
[       OK ] MaybeOwnedTest/1.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/1 (1 ms total)

[----------] 10 tests from MaybeOwnedTest/2, where TypeParam = c10::IValue
[ RUN      ] MaybeOwnedTest/2.SimpleDereferencingString
[       OK ] MaybeOwnedTest/2.SimpleDereferencingString (0 ms)
[ RUN      ] MaybeOwnedTest/2.DefaultCtor
[       OK ] MaybeOwnedTest/2.DefaultCtor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyConstructor
[       OK ] MaybeOwnedTest/2.CopyConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveDereferencing
[       OK ] MaybeOwnedTest/2.MoveDereferencing (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveConstructor
[       OK ] MaybeOwnedTest/2.MoveConstructor (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.CopyAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoOwned
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoOwned (0 ms)
[ RUN      ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed
[       OK ] MaybeOwnedTest/2.MoveAssignmentIntoBorrowed (0 ms)
[ RUN      ] MaybeOwnedTest/2.SelfAssignment
[       OK ] MaybeOwnedTest/2.SelfAssignment (0 ms)
[----------] 10 tests from MaybeOwnedTest/2 (0 ms total)

[----------] Global test environment tear-down
[==========] 30 tests from 3 test suites ran. (2 ms total)
[  PASSED  ] 30 tests.
```

</details>

| Case | Result |
|---|---|
| `MaybeOwnedTest/0.SimpleDereferencingString` | PASS |
| `MaybeOwnedTest/0.DefaultCtor` | PASS |
| `MaybeOwnedTest/0.CopyConstructor` | PASS |
| `MaybeOwnedTest/0.MoveDereferencing` | PASS |
| `MaybeOwnedTest/0.MoveConstructor` | PASS |
| `MaybeOwnedTest/0.CopyAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/0.CopyAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/0.MoveAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/0.MoveAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/0.SelfAssignment` | PASS |
| `MaybeOwnedTest/1.SimpleDereferencingString` | PASS |
| `MaybeOwnedTest/1.DefaultCtor` | PASS |
| `MaybeOwnedTest/1.CopyConstructor` | PASS |
| `MaybeOwnedTest/1.MoveDereferencing` | PASS |
| `MaybeOwnedTest/1.MoveConstructor` | PASS |
| `MaybeOwnedTest/1.CopyAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/1.CopyAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/1.MoveAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/1.MoveAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/1.SelfAssignment` | PASS |
| `MaybeOwnedTest/2.SimpleDereferencingString` | PASS |
| `MaybeOwnedTest/2.DefaultCtor` | PASS |
| `MaybeOwnedTest/2.CopyConstructor` | PASS |
| `MaybeOwnedTest/2.MoveDereferencing` | PASS |
| `MaybeOwnedTest/2.MoveConstructor` | PASS |
| `MaybeOwnedTest/2.CopyAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/2.CopyAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/2.MoveAssignmentIntoOwned` | PASS |
| `MaybeOwnedTest/2.MoveAssignmentIntoBorrowed` | PASS |
| `MaybeOwnedTest/2.SelfAssignment` | PASS |

<a id="on-17"></a>

## 17. StorageUtils_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StorageUtilsTest
[ RUN      ] StorageUtilsTest.shm_storage_refcount
[       OK ] StorageUtilsTest.shm_storage_refcount (1 ms)
[----------] 1 test from StorageUtilsTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `StorageUtilsTest.shm_storage_refcount` | PASS |

<a id="on-18"></a>

## 18. accelerator_graph_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AcceleratorGraphTest
[ RUN      ] AcceleratorGraphTest.graphRegistrationAndCapture
[       OK ] AcceleratorGraphTest.graphRegistrationAndCapture (0 ms)
[----------] 1 test from AcceleratorGraphTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `AcceleratorGraphTest.graphRegistrationAndCapture` | PASS |

<a id="on-19"></a>

## 19. apply_utils_test · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from ApplyUtilsTest
[ RUN      ] ApplyUtilsTest.Contiguous2D
[       OK ] ApplyUtilsTest.Contiguous2D (1 ms)
[ RUN      ] ApplyUtilsTest.Small2D
[       OK ] ApplyUtilsTest.Small2D (0 ms)
[ RUN      ] ApplyUtilsTest._2D
[       OK ] ApplyUtilsTest._2D (4 ms)
[ RUN      ] ApplyUtilsTest._3D
[       OK ] ApplyUtilsTest._3D (0 ms)
[ RUN      ] ApplyUtilsTest.Medium3D
[       OK ] ApplyUtilsTest.Medium3D (4 ms)
[ RUN      ] ApplyUtilsTest._10D
[       OK ] ApplyUtilsTest._10D (345 ms)
[----------] 6 tests from ApplyUtilsTest (357 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (357 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `ApplyUtilsTest.Contiguous2D` | PASS |
| `ApplyUtilsTest.Small2D` | PASS |
| `ApplyUtilsTest._2D` | PASS |
| `ApplyUtilsTest._3D` | PASS |
| `ApplyUtilsTest.Medium3D` | PASS |
| `ApplyUtilsTest._10D` | PASS |

<a id="on-20"></a>

## 20. atest · 16 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/atest
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from atest
[ RUN      ] atest.operators
[       OK ] atest.operators (1 ms)
[ RUN      ] atest.logical_and_operators
[       OK ] atest.logical_and_operators (0 ms)
[ RUN      ] atest.logical_or_operators
[       OK ] atest.logical_or_operators (0 ms)
[ RUN      ] atest.logical_xor_operators
[       OK ] atest.logical_xor_operators (0 ms)
[ RUN      ] atest.lt_operators
[       OK ] atest.lt_operators (0 ms)
[ RUN      ] atest.le_operators
[       OK ] atest.le_operators (0 ms)
[ RUN      ] atest.gt_operators
[       OK ] atest.gt_operators (0 ms)
[ RUN      ] atest.ge_operators
[       OK ] atest.ge_operators (0 ms)
[ RUN      ] atest.eq_operators
[       OK ] atest.eq_operators (0 ms)
[ RUN      ] atest.ne_operators
[       OK ] atest.ne_operators (0 ms)
[ RUN      ] atest.add_operators
[       OK ] atest.add_operators (0 ms)
[ RUN      ] atest.max_operators
[       OK ] atest.max_operators (0 ms)
[ RUN      ] atest.min_operators
[       OK ] atest.min_operators (0 ms)
[ RUN      ] atest.sigmoid_backward_operator
[       OK ] atest.sigmoid_backward_operator (0 ms)
[ RUN      ] atest.fmod_tensor_operators
[       OK ] atest.fmod_tensor_operators (0 ms)
[ RUN      ] atest.atest
[       OK ] atest.atest (1 ms)
[----------] 16 tests from atest (4 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 16 tests.
```

</details>

| Case | Result |
|---|---|
| `atest.operators` | PASS |
| `atest.logical_and_operators` | PASS |
| `atest.logical_or_operators` | PASS |
| `atest.logical_xor_operators` | PASS |
| `atest.lt_operators` | PASS |
| `atest.le_operators` | PASS |
| `atest.gt_operators` | PASS |
| `atest.ge_operators` | PASS |
| `atest.eq_operators` | PASS |
| `atest.ne_operators` | PASS |
| `atest.add_operators` | PASS |
| `atest.max_operators` | PASS |
| `atest.min_operators` | PASS |
| `atest.sigmoid_backward_operator` | PASS |
| `atest.fmod_tensor_operators` | PASS |
| `atest.atest` | PASS |

<a id="on-21"></a>

## 21. backend_fallback_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from BackendFallbackTest
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithMode
[       OK ] BackendFallbackTest.TestBackendFallbackWithMode (15 ms)
[ RUN      ] BackendFallbackTest.TestBackendFallbackWithWrapper
[       OK ] BackendFallbackTest.TestBackendFallbackWithWrapper (10 ms)
[ RUN      ] BackendFallbackTest.TestFallthroughBackendFallback
[       OK ] BackendFallbackTest.TestFallthroughBackendFallback (10 ms)
[----------] 3 tests from BackendFallbackTest (36 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (37 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `BackendFallbackTest.TestBackendFallbackWithMode` | PASS |
| `BackendFallbackTest.TestBackendFallbackWithWrapper` | PASS |
| `BackendFallbackTest.TestFallthroughBackendFallback` | PASS |

<a id="on-22"></a>

## 22. basic · 8 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/basic
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from BasicTest
[ RUN      ] BasicTest.BasicTestCPU
   11 ms
   2 ms
   3 ms
[       OK ] BasicTest.BasicTestCPU (26 ms)
[ RUN      ] BasicTest.BasicTestHalfCPU
   5 ms
   3 ms
   4 ms
[       OK ] BasicTest.BasicTestHalfCPU (16 ms)
[ RUN      ] BasicTest.BasicTestCUDA
[       OK ] BasicTest.BasicTestCUDA (0 ms)
[ RUN      ] BasicTest.FactoryMethodsTest
[       OK ] BasicTest.FactoryMethodsTest (0 ms)
[ RUN      ] BasicTest.BasicStdTestCPU
Simple example: called once
throw: call_once will retry
throw: call_once will retry
Didn't throw, call_once will not attempt again
[       OK ] BasicTest.BasicStdTestCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobResizeCPU
[       OK ] BasicTest.TestForBlobResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesResizeCPU
[       OK ] BasicTest.TestForBlobStridesResizeCPU (0 ms)
[ RUN      ] BasicTest.TestForBlobStridesOverflow
[       OK ] BasicTest.TestForBlobStridesOverflow (2 ms)
[----------] 8 tests from BasicTest (47 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (47 ms total)
[  PASSED  ] 8 tests.
```

</details>

| Case | Result |
|---|---|
| `BasicTest.BasicTestCPU` | PASS |
| `BasicTest.BasicTestHalfCPU` | PASS |
| `BasicTest.BasicTestCUDA` | PASS |
| `BasicTest.FactoryMethodsTest` | PASS |
| `BasicTest.BasicStdTestCPU` | PASS |
| `BasicTest.TestForBlobResizeCPU` | PASS |
| `BasicTest.TestForBlobStridesResizeCPU` | PASS |
| `BasicTest.TestForBlobStridesOverflow` | PASS |

<a id="on-23"></a>

## 23. broadcast_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BroadcastTest
[ RUN      ] BroadcastTest.Broadcast
[       OK ] BroadcastTest.Broadcast (4 ms)
[----------] 1 test from BroadcastTest (4 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (4 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `BroadcastTest.Broadcast` | PASS |

<a id="on-24"></a>

## 24. c10_AllocatorConfig_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorConfigTest
[ RUN      ] AllocatorConfigTest.allocator_config_test
[       OK ] AllocatorConfigTest.allocator_config_test (0 ms)
[----------] 1 test from AllocatorConfigTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `AllocatorConfigTest.allocator_config_test` | PASS |

<a id="on-25"></a>

## 25. c10_ArrayRef_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ArrayRefTest
[ RUN      ] ArrayRefTest.ctor_from_container_test
[       OK ] ArrayRefTest.ctor_from_container_test (0 ms)
[----------] 1 test from ArrayRefTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `ArrayRefTest.ctor_from_container_test` | PASS |

<a id="on-26"></a>

## 26. c10_Bitset_test · 12 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from BitsetTest
[ RUN      ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero
[       OK ] BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset
[       OK ] BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset (0 ms)
[ RUN      ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue
[       OK ] BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue (0 ms)
[ RUN      ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall
[       OK ] BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[ RUN      ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit
[       OK ] BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit (0 ms)
[----------] 12 tests from BitsetTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 12 tests.
```

</details>

| Case | Result |
|---|---|
| `BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero` | PASS |
| `BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero` | PASS |
| `BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero` | PASS |
| `BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet` | PASS |
| `BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset` | PASS |
| `BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet` | PASS |
| `BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue` | PASS |
| `BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset` | PASS |
| `BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue` | PASS |
| `BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall` | PASS |
| `BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit` | PASS |
| `BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit` | PASS |

<a id="on-27"></a>

## 27. c10_CPUCachingAllocator_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from CPUCachingAllocatorTest
[ RUN      ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction
[       OK ] CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction (0 ms)
[----------] 1 test from CPUCachingAllocatorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction` | PASS |

<a id="on-28"></a>

## 28. c10_CompileTimeFunctionPointer_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CompileTimeFunctionPointerTest
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughType
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughType (0 ms)
[ RUN      ] CompileTimeFunctionPointerTest.runFunctionThroughValue
[       OK ] CompileTimeFunctionPointerTest.runFunctionThroughValue (0 ms)
[----------] 2 tests from CompileTimeFunctionPointerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `CompileTimeFunctionPointerTest.runFunctionThroughType` | PASS |
| `CompileTimeFunctionPointerTest.runFunctionThroughValue` | PASS |

<a id="on-29"></a>

## 29. c10_ConstexprCrc_test · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

</details>

<a id="on-30"></a>

## 30. c10_DeadlockDetection_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from DeadlockDetection
[ RUN      ] DeadlockDetection.basic
[       OK ] DeadlockDetection.basic (0 ms)
[ RUN      ] DeadlockDetection.disable
[       OK ] DeadlockDetection.disable (0 ms)
[----------] 2 tests from DeadlockDetection (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `DeadlockDetection.basic` | PASS |
| `DeadlockDetection.disable` | PASS |

<a id="on-31"></a>

## 31. c10_DeviceGuard_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceGuard
[ RUN      ] DeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] DeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from DeviceGuard (0 ms total)

[----------] 1 test from OptionalDeviceGuard
[ RUN      ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType
[       OK ] OptionalDeviceGuard.ResetDeviceDifferentDeviceType (0 ms)
[----------] 1 test from OptionalDeviceGuard (0 ms total)

[----------] 1 test from EnsureCUDADeviceGuard
[ RUN      ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit
[       OK ] EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit (0 ms)
[----------] 1 test from EnsureCUDADeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `DeviceGuard.ResetDeviceDifferentDeviceType` | PASS |
| `OptionalDeviceGuard.ResetDeviceDifferentDeviceType` | PASS |
| `EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit` | PASS |

<a id="on-32"></a>

## 32. c10_Device_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from DeviceTest
[ RUN      ] DeviceTest.BasicConstruction
[       OK ] DeviceTest.BasicConstruction (0 ms)
[----------] 1 test from DeviceTest (0 ms total)

[----------] 2 tests from DeviceTypeTest
[ RUN      ] DeviceTypeTest.PrivateUseOneDeviceType
[       OK ] DeviceTypeTest.PrivateUseOneDeviceType (0 ms)
[ RUN      ] DeviceTypeTest.PrivateUseOneRegister
[       OK ] DeviceTypeTest.PrivateUseOneRegister (0 ms)
[----------] 2 tests from DeviceTypeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `DeviceTest.BasicConstruction` | PASS |
| `DeviceTypeTest.PrivateUseOneDeviceType` | PASS |
| `DeviceTypeTest.PrivateUseOneRegister` | PASS |

<a id="on-33"></a>

## 33. c10_DispatchKeySet_test · 17 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 17 tests from DispatchKeySet
[ RUN      ] DispatchKeySet.ShowSemantics
[       OK ] DispatchKeySet.ShowSemantics (0 ms)
[ RUN      ] DispatchKeySet.Empty
[       OK ] DispatchKeySet.Empty (0 ms)
[ RUN      ] DispatchKeySet.SingletonBackendComponent
[       OK ] DispatchKeySet.SingletonBackendComponent (0 ms)
[ RUN      ] DispatchKeySet.SingletonFunctionalityKeys
[       OK ] DispatchKeySet.SingletonFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.SingletonPerBackendFunctionalityKeys
[       OK ] DispatchKeySet.SingletonPerBackendFunctionalityKeys (0 ms)
[ RUN      ] DispatchKeySet.DoubletonPerBackend
[       OK ] DispatchKeySet.DoubletonPerBackend (5 ms)
[ RUN      ] DispatchKeySet.Full
[       OK ] DispatchKeySet.Full (0 ms)
[ RUN      ] DispatchKeySet.IteratorBasicOps
[       OK ] DispatchKeySet.IteratorBasicOps (0 ms)
[ RUN      ] DispatchKeySet.getHighestPriorityBackendTypeId
[       OK ] DispatchKeySet.getHighestPriorityBackendTypeId (0 ms)
[ RUN      ] DispatchKeySet.IteratorEmpty
[       OK ] DispatchKeySet.IteratorEmpty (0 ms)
[ RUN      ] DispatchKeySet.IteratorCrossProduct
[       OK ] DispatchKeySet.IteratorCrossProduct (0 ms)
[ RUN      ] DispatchKeySet.IteratorFull
[       OK ] DispatchKeySet.IteratorFull (0 ms)
[ RUN      ] DispatchKeySet.FailAtEndIterator
[       OK ] DispatchKeySet.FailAtEndIterator (0 ms)
[ RUN      ] DispatchKeySet.TestBackendComponentToString
[       OK ] DispatchKeySet.TestBackendComponentToString (0 ms)
[ RUN      ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate
[       OK ] DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate (0 ms)
[ RUN      ] DispatchKeySet.TestFunctionalityDispatchKeyToString
[       OK ] DispatchKeySet.TestFunctionalityDispatchKeyToString (0 ms)
[ RUN      ] DispatchKeySet.TestGetRuntimeDispatchKeySet
[       OK ] DispatchKeySet.TestGetRuntimeDispatchKeySet (0 ms)
[----------] 17 tests from DispatchKeySet (6 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 1 test suite ran. (6 ms total)
[  PASSED  ] 17 tests.
```

</details>

| Case | Result |
|---|---|
| `DispatchKeySet.ShowSemantics` | PASS |
| `DispatchKeySet.Empty` | PASS |
| `DispatchKeySet.SingletonBackendComponent` | PASS |
| `DispatchKeySet.SingletonFunctionalityKeys` | PASS |
| `DispatchKeySet.SingletonPerBackendFunctionalityKeys` | PASS |
| `DispatchKeySet.DoubletonPerBackend` | PASS |
| `DispatchKeySet.Full` | PASS |
| `DispatchKeySet.IteratorBasicOps` | PASS |
| `DispatchKeySet.getHighestPriorityBackendTypeId` | PASS |
| `DispatchKeySet.IteratorEmpty` | PASS |
| `DispatchKeySet.IteratorCrossProduct` | PASS |
| `DispatchKeySet.IteratorFull` | PASS |
| `DispatchKeySet.FailAtEndIterator` | PASS |
| `DispatchKeySet.TestBackendComponentToString` | PASS |
| `DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate` | PASS |
| `DispatchKeySet.TestFunctionalityDispatchKeyToString` | PASS |
| `DispatchKeySet.TestGetRuntimeDispatchKeySet` | PASS |

<a id="on-34"></a>

## 34. c10_Enumerate_test · 18 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from Enumerate
[ RUN      ] Enumerate.Basic
[       OK ] Enumerate.Basic (0 ms)
[ RUN      ] Enumerate.BasicRRef
[       OK ] Enumerate.BasicRRef (0 ms)
[ RUN      ] Enumerate.BasicConst
[       OK ] Enumerate.BasicConst (0 ms)
[ RUN      ] Enumerate.BasicConstRef
[       OK ] Enumerate.BasicConstRef (0 ms)
[ RUN      ] Enumerate.BasicConstRRef
[       OK ] Enumerate.BasicConstRRef (0 ms)
[ RUN      ] Enumerate.BasicVecBool
[       OK ] Enumerate.BasicVecBool (0 ms)
[ RUN      ] Enumerate.BasicVecBoolRRef
[       OK ] Enumerate.BasicVecBoolRRef (0 ms)
[ RUN      ] Enumerate.Temporary
[       OK ] Enumerate.Temporary (0 ms)
[ RUN      ] Enumerate.BasicConstArg
[       OK ] Enumerate.BasicConstArg (0 ms)
[ RUN      ] Enumerate.TemporaryConstEnumerate
[       OK ] Enumerate.TemporaryConstEnumerate (0 ms)
[ RUN      ] Enumerate.EmptyRange
[       OK ] Enumerate.EmptyRange (0 ms)
[ RUN      ] Enumerate.Cpp17Support
[       OK ] Enumerate.Cpp17Support (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstRRef
[       OK ] Enumerate.Cpp17StructuredBindingConstRRef (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstVector
[       OK ] Enumerate.Cpp17StructuredBindingConstVector (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingModify
[       OK ] Enumerate.Cpp17StructuredBindingModify (0 ms)
[ RUN      ] Enumerate.BasicConstexpr
[       OK ] Enumerate.BasicConstexpr (0 ms)
[ RUN      ] Enumerate.Cpp17StructuredBindingConstexpr
[       OK ] Enumerate.Cpp17StructuredBindingConstexpr (0 ms)
[----------] 18 tests from Enumerate (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

</details>

| Case | Result |
|---|---|
| `Enumerate.Basic` | PASS |
| `Enumerate.BasicRRef` | PASS |
| `Enumerate.BasicConst` | PASS |
| `Enumerate.BasicConstRef` | PASS |
| `Enumerate.BasicConstRRef` | PASS |
| `Enumerate.BasicVecBool` | PASS |
| `Enumerate.BasicVecBoolRRef` | PASS |
| `Enumerate.Temporary` | PASS |
| `Enumerate.BasicConstArg` | PASS |
| `Enumerate.TemporaryConstEnumerate` | PASS |
| `Enumerate.EmptyRange` | PASS |
| `Enumerate.Cpp17Support` | PASS |
| `Enumerate.Cpp17StructuredBindingConstRef` | PASS |
| `Enumerate.Cpp17StructuredBindingConstRRef` | PASS |
| `Enumerate.Cpp17StructuredBindingConstVector` | PASS |
| `Enumerate.Cpp17StructuredBindingModify` | PASS |
| `Enumerate.BasicConstexpr` | PASS |
| `Enumerate.Cpp17StructuredBindingConstexpr` | PASS |

<a id="on-35"></a>

## 35. c10_Half_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from HalfConversionTest
[ RUN      ] HalfConversionTest.TestPorableConversion
[       OK ] HalfConversionTest.TestPorableConversion (0 ms)
[----------] 1 test from HalfConversionTest (0 ms total)

[----------] 2 tests from HalfConversion
[ RUN      ] HalfConversion.TestNativeConversionToFloat
[       OK ] HalfConversion.TestNativeConversionToFloat (0 ms)
[ RUN      ] HalfConversion.TestNativeConversionToHalf
[       OK ] HalfConversion.TestNativeConversionToHalf (1 ms)
[----------] 2 tests from HalfConversion (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 2 test suites ran. (2 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `HalfConversionTest.TestPorableConversion` | PASS |
| `HalfConversion.TestNativeConversionToFloat` | PASS |
| `HalfConversion.TestNativeConversionToHalf` | PASS |

<a id="on-36"></a>

## 36. c10_InlineDeviceGuard_test · 9 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from InlineDeviceGuard
[ RUN      ] InlineDeviceGuard.Constructor
[       OK ] InlineDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineDeviceGuard.ConstructorError
[       OK ] InlineDeviceGuard.ConstructorError (0 ms)
[ RUN      ] InlineDeviceGuard.SetDevice
[       OK ] InlineDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.ResetDevice
[       OK ] InlineDeviceGuard.ResetDevice (0 ms)
[ RUN      ] InlineDeviceGuard.SetIndex
[       OK ] InlineDeviceGuard.SetIndex (0 ms)
[----------] 5 tests from InlineDeviceGuard (0 ms total)

[----------] 4 tests from InlineOptionalDeviceGuard
[ RUN      ] InlineOptionalDeviceGuard.Constructor
[       OK ] InlineOptionalDeviceGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.NullaryConstructor
[       OK ] InlineOptionalDeviceGuard.NullaryConstructor (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetDevice
[       OK ] InlineOptionalDeviceGuard.SetDevice (0 ms)
[ RUN      ] InlineOptionalDeviceGuard.SetIndex
[       OK ] InlineOptionalDeviceGuard.SetIndex (0 ms)
[----------] 4 tests from InlineOptionalDeviceGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

</details>

| Case | Result |
|---|---|
| `InlineDeviceGuard.Constructor` | PASS |
| `InlineDeviceGuard.ConstructorError` | PASS |
| `InlineDeviceGuard.SetDevice` | PASS |
| `InlineDeviceGuard.ResetDevice` | PASS |
| `InlineDeviceGuard.SetIndex` | PASS |
| `InlineOptionalDeviceGuard.Constructor` | PASS |
| `InlineOptionalDeviceGuard.NullaryConstructor` | PASS |
| `InlineOptionalDeviceGuard.SetDevice` | PASS |
| `InlineOptionalDeviceGuard.SetIndex` | PASS |

<a id="on-37"></a>

## 37. c10_InlineStreamGuard_test · 8 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from InlineStreamGuard
[ RUN      ] InlineStreamGuard.Constructor
[       OK ] InlineStreamGuard.Constructor (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamSameSameDevice
[       OK ] InlineStreamGuard.ResetStreamSameSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentSameDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentSameDevice (0 ms)
[ RUN      ] InlineStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 4 tests from InlineStreamGuard (0 ms total)

[----------] 3 tests from InlineOptionalStreamGuard
[ RUN      ] InlineOptionalStreamGuard.Constructor
[       OK ] InlineOptionalStreamGuard.Constructor (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamSameDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamSameDevice (0 ms)
[ RUN      ] InlineOptionalStreamGuard.ResetStreamDifferentDevice
[       OK ] InlineOptionalStreamGuard.ResetStreamDifferentDevice (0 ms)
[----------] 3 tests from InlineOptionalStreamGuard (0 ms total)

[----------] 1 test from InlineMultiStreamGuard
[ RUN      ] InlineMultiStreamGuard.Constructor
[       OK ] InlineMultiStreamGuard.Constructor (0 ms)
[----------] 1 test from InlineMultiStreamGuard (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

</details>

| Case | Result |
|---|---|
| `InlineStreamGuard.Constructor` | PASS |
| `InlineStreamGuard.ResetStreamSameSameDevice` | PASS |
| `InlineStreamGuard.ResetStreamDifferentSameDevice` | PASS |
| `InlineStreamGuard.ResetStreamDifferentDevice` | PASS |
| `InlineOptionalStreamGuard.Constructor` | PASS |
| `InlineOptionalStreamGuard.ResetStreamSameDevice` | PASS |
| `InlineOptionalStreamGuard.ResetStreamDifferentDevice` | PASS |
| `InlineMultiStreamGuard.Constructor` | PASS |

<a id="on-38"></a>

## 38. c10_IntrusiveList_test · 7 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from IntrusiveList
[ RUN      ] IntrusiveList.TestInsert
[       OK ] IntrusiveList.TestInsert (0 ms)
[ RUN      ] IntrusiveList.TestUnlink
[       OK ] IntrusiveList.TestUnlink (0 ms)
[ RUN      ] IntrusiveList.TestMoveElement
[       OK ] IntrusiveList.TestMoveElement (0 ms)
[ RUN      ] IntrusiveList.TestEmpty
[       OK ] IntrusiveList.TestEmpty (0 ms)
[ RUN      ] IntrusiveList.TestUnlinkUnlinked
[       OK ] IntrusiveList.TestUnlinkUnlinked (0 ms)
[ RUN      ] IntrusiveList.TestInitializerListCtro
[       OK ] IntrusiveList.TestInitializerListCtro (0 ms)
[ RUN      ] IntrusiveList.TestNullListIterator
[       OK ] IntrusiveList.TestNullListIterator (0 ms)
[----------] 7 tests from IntrusiveList (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

</details>

| Case | Result |
|---|---|
| `IntrusiveList.TestInsert` | PASS |
| `IntrusiveList.TestUnlink` | PASS |
| `IntrusiveList.TestMoveElement` | PASS |
| `IntrusiveList.TestEmpty` | PASS |
| `IntrusiveList.TestUnlinkUnlinked` | PASS |
| `IntrusiveList.TestInitializerListCtro` | PASS |
| `IntrusiveList.TestNullListIterator` | PASS |

<a id="on-39"></a>

## 39. c10_LeftRight_test · 12 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 12 tests from LeftRightTest
[ RUN      ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent
[       OK ] LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned
[       OK ] LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned (0 ms)
[ RUN      ] LeftRightTest.readsCanBeConcurrent
[       OK ] LeftRightTest.readsCanBeConcurrent (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite (0 ms)
[ RUN      ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead
[       OK ] LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead (0 ms)
[ RUN      ] LeftRightTest.writesCannotBeConcurrentWithWrites
[       OK ] LeftRightTest.writesCannotBeConcurrentWithWrites (100 ms)
[ RUN      ] LeftRightTest.whenReadThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenReadThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough
[       OK ] LeftRightTest.whenWriteThrowsException_thenThrowsThrough (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState (0 ms)
[ RUN      ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState
[       OK ] LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState (0 ms)
[ RUN      ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState
[       OK ] LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState (0 ms)
[----------] 12 tests from LeftRightTest (101 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 1 test suite ran. (101 ms total)
[  PASSED  ] 12 tests.
```

</details>

| Case | Result |
|---|---|
| `LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent` | PASS |
| `LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent` | PASS |
| `LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned` | PASS |
| `LeftRightTest.readsCanBeConcurrent` | PASS |
| `LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite` | PASS |
| `LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead` | PASS |
| `LeftRightTest.writesCannotBeConcurrentWithWrites` | PASS |
| `LeftRightTest.whenReadThrowsException_thenThrowsThrough` | PASS |
| `LeftRightTest.whenWriteThrowsException_thenThrowsThrough` | PASS |
| `LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState` | PASS |
| `LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState` | PASS |
| `LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState` | PASS |

<a id="on-40"></a>

## 40. c10_NetworkFlow_test · 7 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from NetworkFlowTest
[ RUN      ] NetworkFlowTest.basic
[       OK ] NetworkFlowTest.basic (0 ms)
[ RUN      ] NetworkFlowTest.loop
[       OK ] NetworkFlowTest.loop (0 ms)
[ RUN      ] NetworkFlowTest.disconnected_vertices
[       OK ] NetworkFlowTest.disconnected_vertices (0 ms)
[ RUN      ] NetworkFlowTest.invalid_endpoints
[       OK ] NetworkFlowTest.invalid_endpoints (0 ms)
[ RUN      ] NetworkFlowTest.unbounded
[       OK ] NetworkFlowTest.unbounded (0 ms)
[ RUN      ] NetworkFlowTest.overflow
[       OK ] NetworkFlowTest.overflow (0 ms)
[ RUN      ] NetworkFlowTest.reverse_edge
[       OK ] NetworkFlowTest.reverse_edge (0 ms)
[----------] 7 tests from NetworkFlowTest (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

</details>

| Case | Result |
|---|---|
| `NetworkFlowTest.basic` | PASS |
| `NetworkFlowTest.loop` | PASS |
| `NetworkFlowTest.disconnected_vertices` | PASS |
| `NetworkFlowTest.invalid_endpoints` | PASS |
| `NetworkFlowTest.unbounded` | PASS |
| `NetworkFlowTest.overflow` | PASS |
| `NetworkFlowTest.reverse_edge` | PASS |

<a id="on-41"></a>

## 41. c10_Scalar_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from ScalarTest
[ RUN      ] ScalarTest.UnsignedConstructor
[       OK ] ScalarTest.UnsignedConstructor (0 ms)
[ RUN      ] ScalarTest.Equality
[       OK ] ScalarTest.Equality (0 ms)
[ RUN      ] ScalarTest.LongsAndLongLongs
[       OK ] ScalarTest.LongsAndLongLongs (0 ms)
[----------] 3 tests from ScalarTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `ScalarTest.UnsignedConstructor` | PASS |
| `ScalarTest.Equality` | PASS |
| `ScalarTest.LongsAndLongLongs` | PASS |

<a id="on-42"></a>

## 42. c10_Semaphore_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from SemaphoreTest
[ RUN      ] SemaphoreTest.TestConcurrency
[       OK ] SemaphoreTest.TestConcurrency (19 ms)
[----------] 1 test from SemaphoreTest (19 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (19 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `SemaphoreTest.TestConcurrency` | PASS |

<a id="on-43"></a>

## 43. c10_SizesAndStrides_test · 18 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 18 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 18 tests from SizesAndStridesTest
[ RUN      ] SizesAndStridesTest.DefaultConstructor
[       OK ] SizesAndStridesTest.DefaultConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.SetSizes
[       OK ] SizesAndStridesTest.SetSizes (0 ms)
[ RUN      ] SizesAndStridesTest.Resize
[       OK ] SizesAndStridesTest.Resize (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIndex
[       OK ] SizesAndStridesTest.SetAtIndex (0 ms)
[ RUN      ] SizesAndStridesTest.SetAtIterator
[       OK ] SizesAndStridesTest.SetAtIterator (0 ms)
[ RUN      ] SizesAndStridesTest.SetViaData
[       OK ] SizesAndStridesTest.SetViaData (0 ms)
[ RUN      ] SizesAndStridesTest.MoveConstructor
[       OK ] SizesAndStridesTest.MoveConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyConstructor
[       OK ] SizesAndStridesTest.CopyConstructor (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSmallToBig
[       OK ] SizesAndStridesTest.CopyAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSmallToBig
[       OK ] SizesAndStridesTest.MoveAssignmentSmallToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToBig
[       OK ] SizesAndStridesTest.CopyAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToBig
[       OK ] SizesAndStridesTest.MoveAssignmentBigToBig (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentBigToSmall
[       OK ] SizesAndStridesTest.CopyAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentBigToSmall
[       OK ] SizesAndStridesTest.MoveAssignmentBigToSmall (0 ms)
[ RUN      ] SizesAndStridesTest.CopyAssignmentSelf
[       OK ] SizesAndStridesTest.CopyAssignmentSelf (0 ms)
[ RUN      ] SizesAndStridesTest.MoveAssignmentSelf
[       OK ] SizesAndStridesTest.MoveAssignmentSelf (0 ms)
[----------] 18 tests from SizesAndStridesTest (0 ms total)

[----------] Global test environment tear-down
[==========] 18 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 18 tests.
```

</details>

| Case | Result |
|---|---|
| `SizesAndStridesTest.DefaultConstructor` | PASS |
| `SizesAndStridesTest.SetSizes` | PASS |
| `SizesAndStridesTest.Resize` | PASS |
| `SizesAndStridesTest.SetAtIndex` | PASS |
| `SizesAndStridesTest.SetAtIterator` | PASS |
| `SizesAndStridesTest.SetViaData` | PASS |
| `SizesAndStridesTest.MoveConstructor` | PASS |
| `SizesAndStridesTest.CopyConstructor` | PASS |
| `SizesAndStridesTest.CopyAssignmentSmallToSmall` | PASS |
| `SizesAndStridesTest.MoveAssignmentSmallToSmall` | PASS |
| `SizesAndStridesTest.CopyAssignmentSmallToBig` | PASS |
| `SizesAndStridesTest.MoveAssignmentSmallToBig` | PASS |
| `SizesAndStridesTest.CopyAssignmentBigToBig` | PASS |
| `SizesAndStridesTest.MoveAssignmentBigToBig` | PASS |
| `SizesAndStridesTest.CopyAssignmentBigToSmall` | PASS |
| `SizesAndStridesTest.MoveAssignmentBigToSmall` | PASS |
| `SizesAndStridesTest.CopyAssignmentSelf` | PASS |
| `SizesAndStridesTest.MoveAssignmentSelf` | PASS |

<a id="on-44"></a>

## 44. c10_StreamGuard_test · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

</details>

<a id="on-45"></a>

## 45. c10_SymInt_test · 11 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 11 tests from SymIntTest
[ RUN      ] SymIntTest.ConcreteInts
[       OK ] SymIntTest.ConcreteInts (0 ms)
[ RUN      ] SymIntTest.CheckRange
[       OK ] SymIntTest.CheckRange (0 ms)
[ RUN      ] SymIntTest.Overflows
[       OK ] SymIntTest.Overflows (0 ms)
[ RUN      ] SymIntTest.BinaryPlus
[       OK ] SymIntTest.BinaryPlus (0 ms)
[ RUN      ] SymIntTest.BinaryMinus
[       OK ] SymIntTest.BinaryMinus (0 ms)
[ RUN      ] SymIntTest.BinaryMultiplies
[       OK ] SymIntTest.BinaryMultiplies (0 ms)
[ RUN      ] SymIntTest.BinaryDivides
[       OK ] SymIntTest.BinaryDivides (0 ms)
[ RUN      ] SymIntTest.BinaryModulus
[       OK ] SymIntTest.BinaryModulus (0 ms)
[ RUN      ] SymIntTest.BinaryComparisonOperators
[       OK ] SymIntTest.BinaryComparisonOperators (0 ms)
[ RUN      ] SymIntTest.MinMax
[       OK ] SymIntTest.MinMax (0 ms)
[ RUN      ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy
[       OK ] SymIntTest.MaterializedShapeSurvivesTensorImplCopy (0 ms)
[----------] 11 tests from SymIntTest (0 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 11 tests.
```

</details>

| Case | Result |
|---|---|
| `SymIntTest.ConcreteInts` | PASS |
| `SymIntTest.CheckRange` | PASS |
| `SymIntTest.Overflows` | PASS |
| `SymIntTest.BinaryPlus` | PASS |
| `SymIntTest.BinaryMinus` | PASS |
| `SymIntTest.BinaryMultiplies` | PASS |
| `SymIntTest.BinaryDivides` | PASS |
| `SymIntTest.BinaryModulus` | PASS |
| `SymIntTest.BinaryComparisonOperators` | PASS |
| `SymIntTest.MinMax` | PASS |
| `SymIntTest.MaterializedShapeSurvivesTensorImplCopy` | PASS |

<a id="on-46"></a>

## 46. c10_Synchronized_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from Synchronized
[ RUN      ] Synchronized.TestSingleThreadExecution
[       OK ] Synchronized.TestSingleThreadExecution (0 ms)
[ RUN      ] Synchronized.TestMultiThreadedExecution
[       OK ] Synchronized.TestMultiThreadedExecution (30 ms)
[----------] 2 tests from Synchronized (30 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (30 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `Synchronized.TestSingleThreadExecution` | PASS |
| `Synchronized.TestMultiThreadedExecution` | PASS |

<a id="on-47"></a>

## 47. c10_ThreadLocalDebugInfo_test · 8 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from ThreadLocalDebugInfo
[ RUN      ] ThreadLocalDebugInfo.GetCustomKind
[       OK ] ThreadLocalDebugInfo.GetCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekCustomKind
[       OK ] ThreadLocalDebugInfo.PeekCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopCustomKind
[       OK ] ThreadLocalDebugInfo.PopCustomKind (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PopThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PopThrowsOnMismatch (0 ms)
[ RUN      ] ThreadLocalDebugInfo.PeekThrowsOnMismatch
[       OK ] ThreadLocalDebugInfo.PeekThrowsOnMismatch (0 ms)
[----------] 5 tests from ThreadLocalDebugInfo (0 ms total)

[----------] 3 tests from DebugInfoKind
[ RUN      ] DebugInfoKind.CtorThrowsOnNull
[       OK ] DebugInfoKind.CtorThrowsOnNull (0 ms)
[ RUN      ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds
[       OK ] DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds (0 ms)
[ RUN      ] DebugInfoKind.CanBePutInSet
[       OK ] DebugInfoKind.CanBePutInSet (0 ms)
[----------] 3 tests from DebugInfoKind (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 8 tests.
```

</details>

| Case | Result |
|---|---|
| `ThreadLocalDebugInfo.GetCustomKind` | PASS |
| `ThreadLocalDebugInfo.PeekCustomKind` | PASS |
| `ThreadLocalDebugInfo.PopCustomKind` | PASS |
| `ThreadLocalDebugInfo.PopThrowsOnMismatch` | PASS |
| `ThreadLocalDebugInfo.PeekThrowsOnMismatch` | PASS |
| `DebugInfoKind.CtorThrowsOnNull` | PASS |
| `DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds` | PASS |
| `DebugInfoKind.CanBePutInSet` | PASS |

<a id="on-48"></a>

## 48. c10_ThreadLocal_test · 12 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from ThreadLocal
[ RUN      ] ThreadLocal.TestNoOpScopeWithOneVar
[       OK ] ThreadLocal.TestNoOpScopeWithOneVar (0 ms)
[----------] 1 test from ThreadLocal (0 ms total)

[----------] 11 tests from ThreadLocalTest
[ RUN      ] ThreadLocalTest.TestNoOpScopeWithTwoVars
[       OK ] ThreadLocalTest.TestNoOpScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithOneVar
[       OK ] ThreadLocalTest.TestScopeWithOneVar (0 ms)
[ RUN      ] ThreadLocalTest.TestScopeWithTwoVars
[       OK ] ThreadLocalTest.TestScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestInnerScopeWithTwoVars
[       OK ] ThreadLocalTest.TestInnerScopeWithTwoVars (0 ms)
[ RUN      ] ThreadLocalTest.TestClassScope
[       OK ] ThreadLocalTest.TestClassScope (0 ms)
[ RUN      ] ThreadLocalTest.TestTwoGlobalScopeVars
[       OK ] ThreadLocalTest.TestTwoGlobalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestGlobalWithLocalScopeVars
[       OK ] ThreadLocalTest.TestGlobalWithLocalScopeVars (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithLocalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithLocalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestThreadWithGlobalScopeVar
[       OK ] ThreadLocalTest.TestThreadWithGlobalScopeVar (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleased
[       OK ] ThreadLocalTest.TestObjectsAreReleased (0 ms)
[ RUN      ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal
[       OK ] ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal (0 ms)
[----------] 11 tests from ThreadLocalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 12 tests.
```

</details>

| Case | Result |
|---|---|
| `ThreadLocal.TestNoOpScopeWithOneVar` | PASS |
| `ThreadLocalTest.TestNoOpScopeWithTwoVars` | PASS |
| `ThreadLocalTest.TestScopeWithOneVar` | PASS |
| `ThreadLocalTest.TestScopeWithTwoVars` | PASS |
| `ThreadLocalTest.TestInnerScopeWithTwoVars` | PASS |
| `ThreadLocalTest.TestClassScope` | PASS |
| `ThreadLocalTest.TestTwoGlobalScopeVars` | PASS |
| `ThreadLocalTest.TestGlobalWithLocalScopeVars` | PASS |
| `ThreadLocalTest.TestThreadWithLocalScopeVar` | PASS |
| `ThreadLocalTest.TestThreadWithGlobalScopeVar` | PASS |
| `ThreadLocalTest.TestObjectsAreReleased` | PASS |
| `ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal` | PASS |

<a id="on-49"></a>

## 49. c10_TypeIndex_test · 7 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 7 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 7 tests from TypeIndex
[ RUN      ] TypeIndex.TopLevelName
[       OK ] TypeIndex.TopLevelName (0 ms)
[ RUN      ] TypeIndex.NestedName
[       OK ] TypeIndex.NestedName (0 ms)
[ RUN      ] TypeIndex.TypeTemplateParameter
[       OK ] TypeIndex.TypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.NonTypeTemplateParameter
[       OK ] TypeIndex.NonTypeTemplateParameter (0 ms)
[ RUN      ] TypeIndex.TypeComputationsAreResolved
[       OK ] TypeIndex.TypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionTypeComputationsAreResolved
[       OK ] TypeIndex.FunctionTypeComputationsAreResolved (0 ms)
[ RUN      ] TypeIndex.FunctionArgumentsAndReturns
[       OK ] TypeIndex.FunctionArgumentsAndReturns (0 ms)
[----------] 7 tests from TypeIndex (0 ms total)

[----------] Global test environment tear-down
[==========] 7 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 7 tests.
```

</details>

| Case | Result |
|---|---|
| `TypeIndex.TopLevelName` | PASS |
| `TypeIndex.NestedName` | PASS |
| `TypeIndex.TypeTemplateParameter` | PASS |
| `TypeIndex.NonTypeTemplateParameter` | PASS |
| `TypeIndex.TypeComputationsAreResolved` | PASS |
| `TypeIndex.FunctionTypeComputationsAreResolved` | PASS |
| `TypeIndex.FunctionArgumentsAndReturns` | PASS |

<a id="on-50"></a>

## 50. c10_TypeSafeSignMath_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TypeSafeSignMathTest
[ RUN      ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources
[       OK ] TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources (3 ms)
[ RUN      ] TypeSafeSignMathTest.BoundarySeedsWideSources
[       OK ] TypeSafeSignMathTest.BoundarySeedsWideSources (0 ms)
[ RUN      ] TypeSafeSignMathTest.CriticalRows
[       OK ] TypeSafeSignMathTest.CriticalRows (0 ms)
[----------] 3 tests from TypeSafeSignMathTest (4 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (4 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources` | PASS |
| `TypeSafeSignMathTest.BoundarySeedsWideSources` | PASS |
| `TypeSafeSignMathTest.CriticalRows` | PASS |

<a id="on-51"></a>

## 51. c10_WaitCounter_test · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from WaitCounter
[ RUN      ] WaitCounter.BackendRegistration
[       OK ] WaitCounter.BackendRegistration (0 ms)
[ RUN      ] WaitCounter.WaitGuardStartStop
[       OK ] WaitCounter.WaitGuardStartStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardExplicitStop
[       OK ] WaitCounter.WaitGuardExplicitStop (0 ms)
[ RUN      ] WaitCounter.WaitGuardMoveConstruction
[       OK ] WaitCounter.WaitGuardMoveConstruction (0 ms)
[ RUN      ] WaitCounter.StaticWaitCounterMacro
[       OK ] WaitCounter.StaticWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.StaticScopedWaitCounterMacro
[       OK ] WaitCounter.StaticScopedWaitCounterMacro (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroAssign
[       OK ] WaitCounter.WithWaitCounterMacroAssign (0 ms)
[ RUN      ] WaitCounter.WithWaitCounterMacroReturn
[       OK ] WaitCounter.WithWaitCounterMacroReturn (0 ms)
[ RUN      ] WaitCounter.SameHandleMultipleTimes
[       OK ] WaitCounter.SameHandleMultipleTimes (0 ms)
[ RUN      ] WaitCounter.ConcurrentUsage
[       OK ] WaitCounter.ConcurrentUsage (0 ms)
[ RUN      ] WaitCounter.StaticHandlePerCallSite
[       OK ] WaitCounter.StaticHandlePerCallSite (0 ms)
[ RUN      ] WaitCounter.FactoryReturnsNullptr
[       OK ] WaitCounter.FactoryReturnsNullptr (0 ms)
[ RUN      ] WaitCounter.TimeMeasurement
[       OK ] WaitCounter.TimeMeasurement (10 ms)
[----------] 13 tests from WaitCounter (11 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (11 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `WaitCounter.BackendRegistration` | PASS |
| `WaitCounter.WaitGuardStartStop` | PASS |
| `WaitCounter.WaitGuardExplicitStop` | PASS |
| `WaitCounter.WaitGuardMoveConstruction` | PASS |
| `WaitCounter.StaticWaitCounterMacro` | PASS |
| `WaitCounter.StaticScopedWaitCounterMacro` | PASS |
| `WaitCounter.WithWaitCounterMacroAssign` | PASS |
| `WaitCounter.WithWaitCounterMacroReturn` | PASS |
| `WaitCounter.SameHandleMultipleTimes` | PASS |
| `WaitCounter.ConcurrentUsage` | PASS |
| `WaitCounter.StaticHandlePerCallSite` | PASS |
| `WaitCounter.FactoryReturnsNullptr` | PASS |
| `WaitCounter.TimeMeasurement` | PASS |

<a id="on-52"></a>

## 52. c10_accumulate_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from accumulateTest
[ RUN      ] accumulateTest.vector_test
[       OK ] accumulateTest.vector_test (0 ms)
[ RUN      ] accumulateTest.list_test
[       OK ] accumulateTest.list_test (0 ms)
[ RUN      ] accumulateTest.base_cases
[       OK ] accumulateTest.base_cases (0 ms)
[ RUN      ] accumulateTest.errors
[       OK ] accumulateTest.errors (0 ms)
[----------] 4 tests from accumulateTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `accumulateTest.vector_test` | PASS |
| `accumulateTest.list_test` | PASS |
| `accumulateTest.base_cases` | PASS |
| `accumulateTest.errors` | PASS |

<a id="on-53"></a>

## 53. c10_bfloat16_test · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from BFloat16Conversion
[ RUN      ] BFloat16Conversion.FloatToBFloat16AndBack
[       OK ] BFloat16Conversion.FloatToBFloat16AndBack (0 ms)
[ RUN      ] BFloat16Conversion.FloatToBFloat16RNEAndBack
[       OK ] BFloat16Conversion.FloatToBFloat16RNEAndBack (0 ms)
[ RUN      ] BFloat16Conversion.NaN
[       OK ] BFloat16Conversion.NaN (0 ms)
[ RUN      ] BFloat16Conversion.Inf
[       OK ] BFloat16Conversion.Inf (0 ms)
[ RUN      ] BFloat16Conversion.SmallestDenormal
[       OK ] BFloat16Conversion.SmallestDenormal (0 ms)
[----------] 5 tests from BFloat16Conversion (0 ms total)

[----------] 3 tests from BFloat16Math
[ RUN      ] BFloat16Math.Addition
[       OK ] BFloat16Math.Addition (0 ms)
[ RUN      ] BFloat16Math.Subtraction
[       OK ] BFloat16Math.Subtraction (0 ms)
[ RUN      ] BFloat16Math.NextAfterZero
[       OK ] BFloat16Math.NextAfterZero (0 ms)
[----------] 3 tests from BFloat16Math (0 ms total)

[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3 (0 ms)
[ RUN      ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4
[       OK ] BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4 (0 ms)
[----------] 5 tests from BFloat16TestInstantiation/BFloat16Test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `BFloat16Conversion.FloatToBFloat16AndBack` | PASS |
| `BFloat16Conversion.FloatToBFloat16RNEAndBack` | PASS |
| `BFloat16Conversion.NaN` | PASS |
| `BFloat16Conversion.Inf` | PASS |
| `BFloat16Conversion.SmallestDenormal` | PASS |
| `BFloat16Math.Addition` | PASS |
| `BFloat16Math.Subtraction` | PASS |
| `BFloat16Math.NextAfterZero` | PASS |
| `BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0` | PASS |
| `BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1` | PASS |
| `BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2` | PASS |
| `BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3` | PASS |
| `BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4` | PASS |

<a id="on-54"></a>

## 54. c10_bit_cast_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from bitCastTest
[ RUN      ] bitCastTest.basic
[       OK ] bitCastTest.basic (0 ms)
[----------] 1 test from bitCastTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `bitCastTest.basic` | PASS |

<a id="on-55"></a>

## 55. c10_complex_math_test · 17 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 17 tests from 13 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestExponential
[ RUN      ] TestExponential.IPi
[       OK ] TestExponential.IPi (0 ms)
[ RUN      ] TestExponential.EulerFormula
[       OK ] TestExponential.EulerFormula (0 ms)
[----------] 2 tests from TestExponential (0 ms total)

[----------] 2 tests from TestExpm1
[ RUN      ] TestExpm1.Normal
[       OK ] TestExpm1.Normal (0 ms)
[ RUN      ] TestExpm1.Small
[       OK ] TestExpm1.Small (0 ms)
[----------] 2 tests from TestExpm1 (0 ms total)

[----------] 1 test from TestLog
[ RUN      ] TestLog.Definition
[       OK ] TestLog.Definition (0 ms)
[----------] 1 test from TestLog (0 ms total)

[----------] 1 test from TestLog10
[ RUN      ] TestLog10.Rev
[       OK ] TestLog10.Rev (0 ms)
[----------] 1 test from TestLog10 (0 ms total)

[----------] 1 test from TestLog2
[ RUN      ] TestLog2.Rev
[       OK ] TestLog2.Rev (0 ms)
[----------] 1 test from TestLog2 (0 ms total)

[----------] 3 tests from TestLog1p
[ RUN      ] TestLog1p.Normal
[       OK ] TestLog1p.Normal (0 ms)
[ RUN      ] TestLog1p.Small
[       OK ] TestLog1p.Small (0 ms)
[ RUN      ] TestLog1p.Extreme
[       OK ] TestLog1p.Extreme (0 ms)
[----------] 3 tests from TestLog1p (0 ms total)

[----------] 1 test from TestPowSqrt
[ RUN      ] TestPowSqrt.Equal
[       OK ] TestPowSqrt.Equal (0 ms)
[----------] 1 test from TestPowSqrt (0 ms total)

[----------] 1 test from TestPow
[ RUN      ] TestPow.Square
[       OK ] TestPow.Square (0 ms)
[----------] 1 test from TestPow (0 ms total)

[----------] 1 test from TestSinCosSinhCosh
[ RUN      ] TestSinCosSinhCosh.Identity
[       OK ] TestSinCosSinhCosh.Identity (0 ms)
[----------] 1 test from TestSinCosSinhCosh (0 ms total)

[----------] 1 test from TestTan
[ RUN      ] TestTan.Identity
[       OK ] TestTan.Identity (0 ms)
[----------] 1 test from TestTan (0 ms total)

[----------] 1 test from TestTanh
[ RUN      ] TestTanh.Identity
[       OK ] TestTanh.Identity (0 ms)
[----------] 1 test from TestTanh (0 ms total)

[----------] 1 test from TestRevTrigonometric
[ RUN      ] TestRevTrigonometric.Rev
[       OK ] TestRevTrigonometric.Rev (0 ms)
[----------] 1 test from TestRevTrigonometric (0 ms total)

[----------] 1 test from TestRevHyperbolic
[ RUN      ] TestRevHyperbolic.Rev
[       OK ] TestRevHyperbolic.Rev (0 ms)
[----------] 1 test from TestRevHyperbolic (0 ms total)

[----------] Global test environment tear-down
[==========] 17 tests from 13 test suites ran. (0 ms total)
[  PASSED  ] 17 tests.
```

</details>

| Case | Result |
|---|---|
| `TestExponential.IPi` | PASS |
| `TestExponential.EulerFormula` | PASS |
| `TestExpm1.Normal` | PASS |
| `TestExpm1.Small` | PASS |
| `TestLog.Definition` | PASS |
| `TestLog10.Rev` | PASS |
| `TestLog2.Rev` | PASS |
| `TestLog1p.Normal` | PASS |
| `TestLog1p.Small` | PASS |
| `TestLog1p.Extreme` | PASS |
| `TestPowSqrt.Equal` | PASS |
| `TestPow.Square` | PASS |
| `TestSinCosSinhCosh.Identity` | PASS |
| `TestTan.Identity` | PASS |
| `TestTanh.Identity` | PASS |
| `TestRevTrigonometric.Rev` | PASS |
| `TestRevHyperbolic.Rev` | PASS |

<a id="on-56"></a>

## 56. c10_complex_test · 5 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 5 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TestMemory
[ RUN      ] TestMemory.ReinterpretCast
[       OK ] TestMemory.ReinterpretCast (0 ms)
[----------] 1 test from TestMemory (0 ms total)

[----------] 1 test from TestConstructors
[ RUN      ] TestConstructors.UnorderedMap
[       OK ] TestConstructors.UnorderedMap (0 ms)
[----------] 1 test from TestConstructors (0 ms total)

[----------] 1 test from TestArithmeticIntScalar
[ RUN      ] TestArithmeticIntScalar.All
[       OK ] TestArithmeticIntScalar.All (0 ms)
[----------] 1 test from TestArithmeticIntScalar (0 ms total)

[----------] 1 test from TestIO
[ RUN      ] TestIO.All
[       OK ] TestIO.All (0 ms)
[----------] 1 test from TestIO (0 ms total)

[----------] 1 test from TestStd
[ RUN      ] TestStd.BasicFunctions
[       OK ] TestStd.BasicFunctions (0 ms)
[----------] 1 test from TestStd (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 5 test suites ran. (0 ms total)
[  PASSED  ] 5 tests.
```

</details>

| Case | Result |
|---|---|
| `TestMemory.ReinterpretCast` | PASS |
| `TestConstructors.UnorderedMap` | PASS |
| `TestArithmeticIntScalar.All` | PASS |
| `TestIO.All` | PASS |
| `TestStd.BasicFunctions` | PASS |

<a id="on-57"></a>

## 57. c10_cow_test · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from ContextTest
[ RUN      ] ContextTest.Basic
[       OK ] ContextTest.Basic (0 ms)
[ RUN      ] ContextTest.cow_deleter
[       OK ] ContextTest.cow_deleter (0 ms)
[----------] 2 tests from ContextTest (0 ms total)

[----------] 4 tests from lazy_clone_storage_test
[ RUN      ] lazy_clone_storage_test.no_context
[       OK ] lazy_clone_storage_test.no_context (0 ms)
[ RUN      ] lazy_clone_storage_test.different_context
[       OK ] lazy_clone_storage_test.different_context (0 ms)
[ RUN      ] lazy_clone_storage_test.already_copy_on_write
[       OK ] lazy_clone_storage_test.already_copy_on_write (0 ms)
[ RUN      ] lazy_clone_storage_test.sets_materializer
[       OK ] lazy_clone_storage_test.sets_materializer (0 ms)
[----------] 4 tests from lazy_clone_storage_test (0 ms total)

[----------] 7 tests from materialize_test
[ RUN      ] materialize_test.not_copy_on_write_context
[       OK ] materialize_test.not_copy_on_write_context (0 ms)
[ RUN      ] materialize_test.copy_on_write_single_reference
[       OK ] materialize_test.copy_on_write_single_reference (0 ms)
[ RUN      ] materialize_test.copy_on_write
[       OK ] materialize_test.copy_on_write (0 ms)
[ RUN      ] materialize_test.one_shot_materializer
[       OK ] materialize_test.one_shot_materializer (0 ms)
[ RUN      ] materialize_test.read_does_not_materialize_cow
[       OK ] materialize_test.read_does_not_materialize_cow (0 ms)
[ RUN      ] materialize_test.set_data_ptr_materializes
[       OK ] materialize_test.set_data_ptr_materializes (0 ms)
[ RUN      ] materialize_test.swap_data_ptr_materializes_both
[       OK ] materialize_test.swap_data_ptr_materializes_both (0 ms)
[----------] 7 tests from materialize_test (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `ContextTest.Basic` | PASS |
| `ContextTest.cow_deleter` | PASS |
| `lazy_clone_storage_test.no_context` | PASS |
| `lazy_clone_storage_test.different_context` | PASS |
| `lazy_clone_storage_test.already_copy_on_write` | PASS |
| `lazy_clone_storage_test.sets_materializer` | PASS |
| `materialize_test.not_copy_on_write_context` | PASS |
| `materialize_test.copy_on_write_single_reference` | PASS |
| `materialize_test.copy_on_write` | PASS |
| `materialize_test.one_shot_materializer` | PASS |
| `materialize_test.read_does_not_materialize_cow` | PASS |
| `materialize_test.set_data_ptr_materializes` | PASS |
| `materialize_test.swap_data_ptr_materializes_both` | PASS |

<a id="on-58"></a>

## 58. c10_error_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StrErrorTest
[ RUN      ] StrErrorTest.cmp_test
[       OK ] StrErrorTest.cmp_test (0 ms)
[----------] 1 test from StrErrorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `StrErrorTest.cmp_test` | PASS |

<a id="on-59"></a>

## 59. c10_exception_test · 5 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from ExceptionTest
[ RUN      ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY
[       OK ] ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY (0 ms)
[ RUN      ] ExceptionTest.CUDA_KERNEL_ASSERT
[       OK ] ExceptionTest.CUDA_KERNEL_ASSERT (160 ms)
[ RUN      ] ExceptionTest.ErrorFormatting
[       OK ] ExceptionTest.ErrorFormatting (0 ms)
[ RUN      ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure
[       OK ] ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure (0 ms)
[----------] 4 tests from ExceptionTest (161 ms total)

[----------] 1 test from WarningTest
[ RUN      ] WarningTest.JustPrintWarning
[W1220 13:58:36.761866147 exception_test.cpp:46] Warning: I'm a warning (function TestBody)
[       OK ] WarningTest.JustPrintWarning (0 ms)
[----------] 1 test from WarningTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 2 test suites ran. (161 ms total)
[  PASSED  ] 5 tests.
```

</details>

| Case | Result |
|---|---|
| `ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY` | PASS |
| `ExceptionTest.CUDA_KERNEL_ASSERT` | PASS |
| `ExceptionTest.ErrorFormatting` | PASS |
| `ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure` | PASS |
| `WarningTest.JustPrintWarning` | PASS |

<a id="on-60"></a>

## 60. c10_flags_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from FlagsTest
[ RUN      ] FlagsTest.TestGflagsCorrectness
Caffe2 is not built with gflags. Nothing to test here.
[       OK ] FlagsTest.TestGflagsCorrectness (0 ms)
[----------] 1 test from FlagsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `FlagsTest.TestGflagsCorrectness` | PASS |

<a id="on-61"></a>

## 61. c10_generic_math_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from GenericMathTest
[ RUN      ] GenericMathTest.div_floor_test
[       OK ] GenericMathTest.div_floor_test (0 ms)
[----------] 1 test from GenericMathTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `GenericMathTest.div_floor_test` | PASS |

<a id="on-62"></a>

## 62. c10_intrusive_ptr_benchmark · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
```

<details>
<summary>Command output · exit 0</summary>

```text
2026-12-20T13:58:37+00:00
Running /usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
Run on (8 X 24.001 MHz CPU s)
CPU Caches:
  L1 Instruction 64 KiB (x8)
  L1 Data 64 KiB (x8)
  L2 Unified 4096 KiB (x2)
Load Average: 1.17, 0.88, 0.42
----------------------------------------------------------------------------
Benchmark                                  Time             CPU   Iterations
----------------------------------------------------------------------------
BM_IntrusivePtrCtorDtor                 36.4 ns         36.4 ns     19245728
BM_SharedPtrCtorDtor                    6.37 ns         6.37 ns    109978523
BM_IntrusivePtrArray/16                  560 ns          559 ns      1252949
BM_IntrusivePtrArray/32                 1155 ns         1154 ns       606659
BM_IntrusivePtrArray/64                 2255 ns         2253 ns       309098
BM_IntrusivePtrArray/128                4497 ns         4493 ns       155772
BM_IntrusivePtrArray/256                8984 ns         8974 ns        77996
BM_IntrusivePtrArray/512               17956 ns        17935 ns        39027
BM_IntrusivePtrArray/1024              35897 ns        35860 ns        19520
BM_IntrusivePtrArray/2048              71819 ns        71713 ns         9762
BM_IntrusivePtrArray/4096             143594 ns       143410 ns         4881
BM_SharedPtrArray/16                    93.0 ns         92.9 ns      7621706
BM_SharedPtrArray/32                     189 ns          189 ns      3692302
BM_SharedPtrArray/64                     364 ns          364 ns      1923219
BM_SharedPtrArray/128                    732 ns          731 ns       959257
BM_SharedPtrArray/256                   1445 ns         1444 ns       484519
BM_SharedPtrArray/512                   2865 ns         2862 ns       244548
BM_SharedPtrArray/1024                  5717 ns         5711 ns       122578
BM_SharedPtrArray/2048                 11425 ns        11411 ns        61347
BM_SharedPtrArray/4096                 23789 ns        23748 ns        29480
BM_IntrusivePtrExclusiveOwnership       65.6 ns         65.5 ns     10674555
BM_SharedPtrExclusiveOwnership          75.7 ns         75.6 ns      9266987
```

</details>

<a id="on-63"></a>

## 63. c10_intrusive_ptr_test · 324 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 324 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from MakeIntrusiveTest
[ RUN      ] MakeIntrusiveTest.ClassWith0Parameters
[       OK ] MakeIntrusiveTest.ClassWith0Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith1Parameter
[       OK ] MakeIntrusiveTest.ClassWith1Parameter (0 ms)
[ RUN      ] MakeIntrusiveTest.ClassWith2Parameters
[       OK ] MakeIntrusiveTest.ClassWith2Parameters (0 ms)
[ RUN      ] MakeIntrusiveTest.TypeIsAutoDeductible
[       OK ] MakeIntrusiveTest.TypeIsAutoDeductible (0 ms)
[ RUN      ] MakeIntrusiveTest.CanAssignToBaseClassPtr
[       OK ] MakeIntrusiveTest.CanAssignToBaseClassPtr (0 ms)
[----------] 5 tests from MakeIntrusiveTest (0 ms total)

[----------] 1 test from IntrusivePtrTargetTest
[ RUN      ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash
[       OK ] IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash (0 ms)
[----------] 1 test from IntrusivePtrTargetTest (0 ms total)

[----------] 146 tests from IntrusivePtrTest
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCallingConstGet_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCallingConstGet_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenCallingGet_thenReturnsNullptr
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenCallingGet_thenReturnsNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenNullptr_whenCallingGet_thenReturnsNullptr
[       OK ] IntrusivePtrTest.givenNullptr_whenCallingGet_thenReturnsNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenDereferencing_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenDereferencing_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenConstDereferencing_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenConstDereferencing_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenArrowDereferencing_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenArrowDereferencing_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenConstArrowDereferencing_thenReturnsObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenConstArrowDereferencing_thenReturnsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr
[       OK ] IntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr
[       OK ] IntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr
[       OK ] IntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr
[       OK ] IntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.SwapFunction
[       OK ] IntrusivePtrTest.SwapFunction (0 ms)
[ RUN      ] IntrusivePtrTest.SwapMethod
[       OK ] IntrusivePtrTest.SwapMethod (0 ms)
[ RUN      ] IntrusivePtrTest.SwapFunctionFromInvalid
[       OK ] IntrusivePtrTest.SwapFunctionFromInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.SwapMethodFromInvalid
[       OK ] IntrusivePtrTest.SwapMethodFromInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.SwapFunctionWithInvalid
[       OK ] IntrusivePtrTest.SwapFunctionWithInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.SwapMethodWithInvalid
[       OK ] IntrusivePtrTest.SwapMethodWithInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.SwapFunctionInvalidWithInvalid
[       OK ] IntrusivePtrTest.SwapFunctionInvalidWithInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.SwapMethodInvalidWithInvalid
[       OK ] IntrusivePtrTest.SwapMethodInvalidWithInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.CanBePutInContainer
[       OK ] IntrusivePtrTest.CanBePutInContainer (0 ms)
[ RUN      ] IntrusivePtrTest.CanBePutInSet
[       OK ] IntrusivePtrTest.CanBePutInSet (0 ms)
[ RUN      ] IntrusivePtrTest.CanBePutInUnorderedSet
[       OK ] IntrusivePtrTest.CanBePutInUnorderedSet (0 ms)
[ RUN      ] IntrusivePtrTest.CanBePutInMap
[       OK ] IntrusivePtrTest.CanBePutInMap (0 ms)
[ RUN      ] IntrusivePtrTest.CanBePutInUnorderedMap
[       OK ] IntrusivePtrTest.CanBePutInUnorderedMap (0 ms)
[ RUN      ] IntrusivePtrTest.Equality_AfterCopyConstructor
[       OK ] IntrusivePtrTest.Equality_AfterCopyConstructor (0 ms)
[ RUN      ] IntrusivePtrTest.Equality_AfterCopyAssignment
[       OK ] IntrusivePtrTest.Equality_AfterCopyAssignment (0 ms)
[ RUN      ] IntrusivePtrTest.Equality_Nullptr
[       OK ] IntrusivePtrTest.Equality_Nullptr (0 ms)
[ RUN      ] IntrusivePtrTest.Inequality
[       OK ] IntrusivePtrTest.Inequality (0 ms)
[ RUN      ] IntrusivePtrTest.Inequality_NullptrLeft
[       OK ] IntrusivePtrTest.Inequality_NullptrLeft (0 ms)
[ RUN      ] IntrusivePtrTest.Inequality_NullptrRight
[       OK ] IntrusivePtrTest.Inequality_NullptrRight (0 ms)
[ RUN      ] IntrusivePtrTest.HashIsDifferent
[       OK ] IntrusivePtrTest.HashIsDifferent (0 ms)
[ RUN      ] IntrusivePtrTest.HashIsDifferent_ValidAndInvalid
[       OK ] IntrusivePtrTest.HashIsDifferent_ValidAndInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.HashIsSame_AfterCopyConstructor
[       OK ] IntrusivePtrTest.HashIsSame_AfterCopyConstructor (0 ms)
[ RUN      ] IntrusivePtrTest.HashIsSame_AfterCopyAssignment
[       OK ] IntrusivePtrTest.HashIsSame_AfterCopyAssignment (0 ms)
[ RUN      ] IntrusivePtrTest.HashIsSame_BothNullptr
[       OK ] IntrusivePtrTest.HashIsSame_BothNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.OneIsLess
[       OK ] IntrusivePtrTest.OneIsLess (0 ms)
[ RUN      ] IntrusivePtrTest.NullptrIsLess1
[       OK ] IntrusivePtrTest.NullptrIsLess1 (0 ms)
[ RUN      ] IntrusivePtrTest.NullptrIsLess2
[       OK ] IntrusivePtrTest.NullptrIsLess2 (0 ms)
[ RUN      ] IntrusivePtrTest.NullptrIsNotLessThanNullptr
[       OK ] IntrusivePtrTest.NullptrIsNotLessThanNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCallingReset_thenIsInvalid
[       OK ] IntrusivePtrTest.givenPtr_whenCallingReset_thenIsInvalid (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCallingReset_thenHoldsNullptr
[       OK ] IntrusivePtrTest.givenPtr_whenCallingReset_thenHoldsNullptr (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject
[       OK ] IntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed
[       OK ] IntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject
[       OK ] IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject
[       OK ] IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed
[       OK ] IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed
[       OK ] IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject
[       OK ] IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs
[       OK ] IntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed
[       OK ] IntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed
[       OK ] IntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately
[       OK ] IntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately (0 ms)
[ RUN      ] IntrusivePtrTest.AllowsMoveConstructingToConst
[       OK ] IntrusivePtrTest.AllowsMoveConstructingToConst (0 ms)
[ RUN      ] IntrusivePtrTest.AllowsCopyConstructingToConst
[       OK ] IntrusivePtrTest.AllowsCopyConstructingToConst (0 ms)
[ RUN      ] IntrusivePtrTest.AllowsMoveAssigningToConst
[       OK ] IntrusivePtrTest.AllowsMoveAssigningToConst (0 ms)
[ RUN      ] IntrusivePtrTest.AllowsCopyAssigningToConst
[       OK ] IntrusivePtrTest.AllowsCopyAssigningToConst (0 ms)
[ RUN      ] IntrusivePtrTest.givenNewPtr_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenNewPtr_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenNewPtr_thenIsUnique
[       OK ] IntrusivePtrTest.givenNewPtr_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenEmptyPtr_thenHasUseCount0
[       OK ] IntrusivePtrTest.givenEmptyPtr_thenHasUseCount0 (0 ms)
[ RUN      ] IntrusivePtrTest.givenEmptyPtr_thenIsNotUnique
[       OK ] IntrusivePtrTest.givenEmptyPtr_thenIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenResetPtr_thenHasUseCount0
[       OK ] IntrusivePtrTest.givenResetPtr_thenHasUseCount0 (0 ms)
[ RUN      ] IntrusivePtrTest.givenResetPtr_thenIsNotUnique
[       OK ] IntrusivePtrTest.givenResetPtr_thenIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveConstructedPtr_thenIsUnique
[       OK ] IntrusivePtrTest.givenMoveConstructedPtr_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0
[       OK ] IntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0 (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveConstructedPtr_thenOldIsNotUnique
[       OK ] IntrusivePtrTest.givenMoveConstructedPtr_thenOldIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveAssignedPtr_thenIsUnique
[       OK ] IntrusivePtrTest.givenMoveAssignedPtr_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0
[       OK ] IntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0 (0 ms)
[ RUN      ] IntrusivePtrTest.givenMoveAssignedPtr_thenOldIsNotUnique
[       OK ] IntrusivePtrTest.givenMoveAssignedPtr_thenOldIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount2
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount2 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_thenIsNotUnique
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_thenIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount2
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount2 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotUnique
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenIsUnique
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenIsUnique
[       OK ] IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_thenHasUseCount2
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_thenHasUseCount2 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_thenIsNotUnique
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_thenIsNotUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenIsUnique
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenHasUseCount1
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenHasUseCount1 (0 ms)
[ RUN      ] IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenIsUnique
[       OK ] IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenIsUnique (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenDoesntCrash
[       OK ] IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenIsDestructedAtEnd
[       OK ] IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenIsDestructedAtEnd (0 ms)
[----------] 146 tests from IntrusivePtrTest (1 ms total)

[----------] 172 tests from WeakIntrusivePtrTest
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCreatingAndDestructing_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCreatingAndDestructing_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenLocking_thenReturnsCorrectObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenLocking_thenReturnsCorrectObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.expiredPtr_whenLocking_thenReturnsNullType
[       OK ] WeakIntrusivePtrTest.expiredPtr_whenLocking_thenReturnsNullType (0 ms)
[ RUN      ] WeakIntrusivePtrTest.weakNullPtr_locking
[       OK ] WeakIntrusivePtrTest.weakNullPtr_locking (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.vector_insert_weak_intrusive
[       OK ] WeakIntrusivePtrTest.vector_insert_weak_intrusive (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenStaysInvalid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromWeakOnlyPtr_thenNewInstanceIsInvalid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromWeakOnlyPtr_thenNewInstanceIsInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr
[       OK ] WeakIntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenStaysInvalid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenStaysInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigningWeakOnlyPtrToBaseClass_thenNewInstanceIsValid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigningWeakOnlyPtrToBaseClass_thenNewInstanceIsValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr
[       OK ] WeakIntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromWeakOnlyPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromWeakOnlyPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr
[       OK ] WeakIntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromWeakOnlyPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromWeakOnlyPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr
[       OK ] WeakIntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunction
[       OK ] WeakIntrusivePtrTest.SwapFunction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethod
[       OK ] WeakIntrusivePtrTest.SwapMethod (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionFromInvalid
[       OK ] WeakIntrusivePtrTest.SwapFunctionFromInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodFromInvalid
[       OK ] WeakIntrusivePtrTest.SwapMethodFromInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionWithInvalid
[       OK ] WeakIntrusivePtrTest.SwapFunctionWithInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodWithInvalid
[       OK ] WeakIntrusivePtrTest.SwapMethodWithInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionInvalidWithInvalid
[       OK ] WeakIntrusivePtrTest.SwapFunctionInvalidWithInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodInvalidWithInvalid
[       OK ] WeakIntrusivePtrTest.SwapMethodInvalidWithInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionFromWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapFunctionFromWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodFromWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapMethodFromWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionWithWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapFunctionWithWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodWithWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapMethodWithWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapFunctionWeakOnlyPtrWithWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapFunctionWeakOnlyPtrWithWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.SwapMethodWeakOnlyPtrWithWeakOnlyPtr
[       OK ] WeakIntrusivePtrTest.SwapMethodWeakOnlyPtrWithWeakOnlyPtr (0 ms)
[ RUN      ] WeakIntrusivePtrTest.CanBePutInContainer
[       OK ] WeakIntrusivePtrTest.CanBePutInContainer (0 ms)
[ RUN      ] WeakIntrusivePtrTest.CanBePutInSet
[       OK ] WeakIntrusivePtrTest.CanBePutInSet (0 ms)
[ RUN      ] WeakIntrusivePtrTest.CanBePutInUnorderedSet
[       OK ] WeakIntrusivePtrTest.CanBePutInUnorderedSet (0 ms)
[ RUN      ] WeakIntrusivePtrTest.CanBePutInMap
[       OK ] WeakIntrusivePtrTest.CanBePutInMap (0 ms)
[ RUN      ] WeakIntrusivePtrTest.CanBePutInUnorderedMap
[       OK ] WeakIntrusivePtrTest.CanBePutInUnorderedMap (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Equality_AfterCopyConstructor
[       OK ] WeakIntrusivePtrTest.Equality_AfterCopyConstructor (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Equality_AfterCopyAssignment
[       OK ] WeakIntrusivePtrTest.Equality_AfterCopyAssignment (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Equality_AfterCopyAssignment_WeakOnly
[       OK ] WeakIntrusivePtrTest.Equality_AfterCopyAssignment_WeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Equality_Invalid
[       OK ] WeakIntrusivePtrTest.Equality_Invalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Inequality
[       OK ] WeakIntrusivePtrTest.Inequality (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Inequality_InvalidLeft
[       OK ] WeakIntrusivePtrTest.Inequality_InvalidLeft (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Inequality_InvalidRight
[       OK ] WeakIntrusivePtrTest.Inequality_InvalidRight (0 ms)
[ RUN      ] WeakIntrusivePtrTest.Inequality_WeakOnly
[       OK ] WeakIntrusivePtrTest.Inequality_WeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsDifferent
[       OK ] WeakIntrusivePtrTest.HashIsDifferent (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsDifferent_ValidAndInvalid
[       OK ] WeakIntrusivePtrTest.HashIsDifferent_ValidAndInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsDifferent_ValidAndWeakOnly
[       OK ] WeakIntrusivePtrTest.HashIsDifferent_ValidAndWeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsDifferent_WeakOnlyAndWeakOnly
[       OK ] WeakIntrusivePtrTest.HashIsDifferent_WeakOnlyAndWeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor
[       OK ] WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor_WeakOnly
[       OK ] WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor_WeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment
[       OK ] WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment_WeakOnly
[       OK ] WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment_WeakOnly (0 ms)
[ RUN      ] WeakIntrusivePtrTest.HashIsSame_BothInvalid
[       OK ] WeakIntrusivePtrTest.HashIsSame_BothInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.OneIsLess
[       OK ] WeakIntrusivePtrTest.OneIsLess (0 ms)
[ RUN      ] WeakIntrusivePtrTest.InvalidIsLess1
[       OK ] WeakIntrusivePtrTest.InvalidIsLess1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.InvalidIsLess2
[       OK ] WeakIntrusivePtrTest.InvalidIsLess2 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.InvalidIsNotLessThanInvalid
[       OK ] WeakIntrusivePtrTest.InvalidIsNotLessThanInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingResetOnWeakPtr_thenIsInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingResetOnWeakPtr_thenIsInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingResetOnStrongPtr_thenIsInvalid
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingResetOnStrongPtr_thenIsInvalid (0 ms)
[ RUN      ] WeakIntrusivePtrTest.AllowsMoveConstructingToConst
[       OK ] WeakIntrusivePtrTest.AllowsMoveConstructingToConst (0 ms)
[ RUN      ] WeakIntrusivePtrTest.AllowsCopyConstructingToConst
[       OK ] WeakIntrusivePtrTest.AllowsCopyConstructingToConst (0 ms)
[ RUN      ] WeakIntrusivePtrTest.AllowsMoveAssigningToConst
[       OK ] WeakIntrusivePtrTest.AllowsMoveAssigningToConst (0 ms)
[ RUN      ] WeakIntrusivePtrTest.AllowsCopyAssigningToConst
[       OK ] WeakIntrusivePtrTest.AllowsCopyAssigningToConst (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNewPtr_thenHasUseCount1
[       OK ] WeakIntrusivePtrTest.givenNewPtr_thenHasUseCount1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenNewPtr_thenIsNotExpired
[       OK ] WeakIntrusivePtrTest.givenNewPtr_thenIsNotExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_thenHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_thenHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenInvalidPtr_thenIsExpired
[       OK ] WeakIntrusivePtrTest.givenInvalidPtr_thenIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_thenHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_thenHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_thenIsExpired
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_thenIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenIsExpired
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenIsExpired
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1
[       OK ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenIsNotExpired
[       OK ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenIsNotExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldIsExpired
[       OK ] WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1
[       OK ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenIsNotExpired
[       OK ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenIsNotExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0
[       OK ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldIsExpired
[       OK ] WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldIsExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount1
[       OK ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenIsNotExpired
[       OK ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenIsNotExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount1
[       OK ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount1 (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotExpired
[       OK ] WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotExpired (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenLastStrongPointerResets_thenReleasesResources
[       OK ] WeakIntrusivePtrTest.givenPtr_whenLastStrongPointerResets_thenReleasesResources (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenDestructedButStillHasStrongPointers_thenDoesntReleaseResources
[       OK ] WeakIntrusivePtrTest.givenPtr_whenDestructedButStillHasStrongPointers_thenDoesntReleaseResources (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed
[       OK ] WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs
[       OK ] WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately
[       OK ] WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd
[       OK ] WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes
[       OK ] WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes (0 ms)
[ RUN      ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash
[       OK ] WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash (0 ms)
[----------] 172 tests from WeakIntrusivePtrTest (1 ms total)

[----------] Global test environment tear-down
[==========] 324 tests from 4 test suites ran. (2 ms total)
[  PASSED  ] 324 tests.
```

</details>

| Case | Result |
|---|---|
| `MakeIntrusiveTest.ClassWith0Parameters` | PASS |
| `MakeIntrusiveTest.ClassWith1Parameter` | PASS |
| `MakeIntrusiveTest.ClassWith2Parameters` | PASS |
| `MakeIntrusiveTest.TypeIsAutoDeductible` | PASS |
| `MakeIntrusiveTest.CanAssignToBaseClassPtr` | PASS |
| `IntrusivePtrTargetTest.whenAllocatedOnStack_thenDoesntCrash` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCallingGet_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCallingConstGet_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenCallingGet_thenReturnsNullptr` | PASS |
| `IntrusivePtrTest.givenNullptr_whenCallingGet_thenReturnsNullptr` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenDereferencing_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenConstDereferencing_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenArrowDereferencing_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenConstArrowDereferencing_thenReturnsObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid` | PASS |
| `IntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `IntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid` | PASS |
| `IntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `IntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr` | PASS |
| `IntrusivePtrTest.SwapFunction` | PASS |
| `IntrusivePtrTest.SwapMethod` | PASS |
| `IntrusivePtrTest.SwapFunctionFromInvalid` | PASS |
| `IntrusivePtrTest.SwapMethodFromInvalid` | PASS |
| `IntrusivePtrTest.SwapFunctionWithInvalid` | PASS |
| `IntrusivePtrTest.SwapMethodWithInvalid` | PASS |
| `IntrusivePtrTest.SwapFunctionInvalidWithInvalid` | PASS |
| `IntrusivePtrTest.SwapMethodInvalidWithInvalid` | PASS |
| `IntrusivePtrTest.CanBePutInContainer` | PASS |
| `IntrusivePtrTest.CanBePutInSet` | PASS |
| `IntrusivePtrTest.CanBePutInUnorderedSet` | PASS |
| `IntrusivePtrTest.CanBePutInMap` | PASS |
| `IntrusivePtrTest.CanBePutInUnorderedMap` | PASS |
| `IntrusivePtrTest.Equality_AfterCopyConstructor` | PASS |
| `IntrusivePtrTest.Equality_AfterCopyAssignment` | PASS |
| `IntrusivePtrTest.Equality_Nullptr` | PASS |
| `IntrusivePtrTest.Inequality` | PASS |
| `IntrusivePtrTest.Inequality_NullptrLeft` | PASS |
| `IntrusivePtrTest.Inequality_NullptrRight` | PASS |
| `IntrusivePtrTest.HashIsDifferent` | PASS |
| `IntrusivePtrTest.HashIsDifferent_ValidAndInvalid` | PASS |
| `IntrusivePtrTest.HashIsSame_AfterCopyConstructor` | PASS |
| `IntrusivePtrTest.HashIsSame_AfterCopyAssignment` | PASS |
| `IntrusivePtrTest.HashIsSame_BothNullptr` | PASS |
| `IntrusivePtrTest.OneIsLess` | PASS |
| `IntrusivePtrTest.NullptrIsLess1` | PASS |
| `IntrusivePtrTest.NullptrIsLess2` | PASS |
| `IntrusivePtrTest.NullptrIsNotLessThanNullptr` | PASS |
| `IntrusivePtrTest.givenPtr_whenCallingReset_thenIsInvalid` | PASS |
| `IntrusivePtrTest.givenPtr_whenCallingReset_thenHoldsNullptr` | PASS |
| `IntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject` | PASS |
| `IntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `IntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed` | PASS |
| `IntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately` | PASS |
| `IntrusivePtrTest.AllowsMoveConstructingToConst` | PASS |
| `IntrusivePtrTest.AllowsCopyConstructingToConst` | PASS |
| `IntrusivePtrTest.AllowsMoveAssigningToConst` | PASS |
| `IntrusivePtrTest.AllowsCopyAssigningToConst` | PASS |
| `IntrusivePtrTest.givenNewPtr_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenNewPtr_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenEmptyPtr_thenHasUseCount0` | PASS |
| `IntrusivePtrTest.givenEmptyPtr_thenIsNotUnique` | PASS |
| `IntrusivePtrTest.givenResetPtr_thenHasUseCount0` | PASS |
| `IntrusivePtrTest.givenResetPtr_thenIsNotUnique` | PASS |
| `IntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenMoveConstructedPtr_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0` | PASS |
| `IntrusivePtrTest.givenMoveConstructedPtr_thenOldIsNotUnique` | PASS |
| `IntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenMoveAssignedPtr_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0` | PASS |
| `IntrusivePtrTest.givenMoveAssignedPtr_thenOldIsNotUnique` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount2` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_thenIsNotUnique` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount2` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotUnique` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_whenDestructingCopy_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenCopyConstructedPtr_whenReassigningCopy_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_thenHasUseCount2` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_thenIsNotUnique` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_whenDestructingCopy_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenHasUseCount1` | PASS |
| `IntrusivePtrTest.givenCopyAssignedPtr_whenReassigningCopy_thenIsUnique` | PASS |
| `IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash` | PASS |
| `IntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd` | PASS |
| `IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenDoesntCrash` | PASS |
| `IntrusivePtrTest.givenPtr_whenNonOwningReclaimed_thenIsDestructedAtEnd` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCreatingAndDestructing_thenDoesntCrash` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenLocking_thenReturnsCorrectObject` | PASS |
| `WeakIntrusivePtrTest.expiredPtr_whenLocking_thenReturnsNullType` | PASS |
| `WeakIntrusivePtrTest.weakNullPtr_locking` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigning_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.vector_insert_weak_intrusive` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToSelf_thenStaysValid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigning_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToSelf_thenStaysInvalid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigning_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenStaysInvalid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToSelf_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromInvalidPtr_thenNewInstanceIsInvalid` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningFromWeakOnlyPtr_thenNewInstanceIsInvalid` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenMoveAssigningToBaseClass_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenMoveAssigningInvalidPtrToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenNullPtr_whenMoveAssigningToDifferentNullptr_thenHasNewNullptr` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigning_thenOldInstanceValid` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToSelf_thenStaysValid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigning_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToSelf_thenStaysInvalid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigning_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenStaysInvalid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToSelf_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenValidPtr_whenCopyAssigningToBaseClass_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssigningInvalidPtrToBaseClass_thenNewInstanceIsInvalid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenCopyAssigningToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssigningWeakOnlyPtrToBaseClass_thenNewInstanceIsValid` | PASS |
| `WeakIntrusivePtrTest.givenNullPtr_whenCopyAssigningToDifferentNullptr_thenHasNewNullptr` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructing_thenNewInstanceValid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingFromWeakOnlyPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClass_thenNewInstanceValid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenNullPtr_whenMoveConstructingToDifferentNullptr_thenHasNewNullptr` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenOldInstanceValid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructing_thenNewInstanceValid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingFromWeakOnlyPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenPointsToSameObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenOldInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClass_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromInvalidPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructingToBaseClassFromWeakOnlyPtr_thenNewInstanceInvalid` | PASS |
| `WeakIntrusivePtrTest.givenNullPtr_whenCopyConstructingToDifferentNullptr_thenHasNewNullptr` | PASS |
| `WeakIntrusivePtrTest.SwapFunction` | PASS |
| `WeakIntrusivePtrTest.SwapMethod` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionFromInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapMethodFromInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionWithInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapMethodWithInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionInvalidWithInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapMethodInvalidWithInvalid` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionFromWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.SwapMethodFromWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionWithWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.SwapMethodWithWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.SwapFunctionWeakOnlyPtrWithWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.SwapMethodWeakOnlyPtrWithWeakOnlyPtr` | PASS |
| `WeakIntrusivePtrTest.CanBePutInContainer` | PASS |
| `WeakIntrusivePtrTest.CanBePutInSet` | PASS |
| `WeakIntrusivePtrTest.CanBePutInUnorderedSet` | PASS |
| `WeakIntrusivePtrTest.CanBePutInMap` | PASS |
| `WeakIntrusivePtrTest.CanBePutInUnorderedMap` | PASS |
| `WeakIntrusivePtrTest.Equality_AfterCopyConstructor` | PASS |
| `WeakIntrusivePtrTest.Equality_AfterCopyAssignment` | PASS |
| `WeakIntrusivePtrTest.Equality_AfterCopyAssignment_WeakOnly` | PASS |
| `WeakIntrusivePtrTest.Equality_Invalid` | PASS |
| `WeakIntrusivePtrTest.Inequality` | PASS |
| `WeakIntrusivePtrTest.Inequality_InvalidLeft` | PASS |
| `WeakIntrusivePtrTest.Inequality_InvalidRight` | PASS |
| `WeakIntrusivePtrTest.Inequality_WeakOnly` | PASS |
| `WeakIntrusivePtrTest.HashIsDifferent` | PASS |
| `WeakIntrusivePtrTest.HashIsDifferent_ValidAndInvalid` | PASS |
| `WeakIntrusivePtrTest.HashIsDifferent_ValidAndWeakOnly` | PASS |
| `WeakIntrusivePtrTest.HashIsDifferent_WeakOnlyAndWeakOnly` | PASS |
| `WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor` | PASS |
| `WeakIntrusivePtrTest.HashIsSame_AfterCopyConstructor_WeakOnly` | PASS |
| `WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment` | PASS |
| `WeakIntrusivePtrTest.HashIsSame_AfterCopyAssignment_WeakOnly` | PASS |
| `WeakIntrusivePtrTest.HashIsSame_BothInvalid` | PASS |
| `WeakIntrusivePtrTest.OneIsLess` | PASS |
| `WeakIntrusivePtrTest.InvalidIsLess1` | PASS |
| `WeakIntrusivePtrTest.InvalidIsLess2` | PASS |
| `WeakIntrusivePtrTest.InvalidIsNotLessThanInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingResetOnWeakPtr_thenIsInvalid` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingResetOnStrongPtr_thenIsInvalid` | PASS |
| `WeakIntrusivePtrTest.AllowsMoveConstructingToConst` | PASS |
| `WeakIntrusivePtrTest.AllowsCopyConstructingToConst` | PASS |
| `WeakIntrusivePtrTest.AllowsMoveAssigningToConst` | PASS |
| `WeakIntrusivePtrTest.AllowsCopyAssigningToConst` | PASS |
| `WeakIntrusivePtrTest.givenNewPtr_thenHasUseCount1` | PASS |
| `WeakIntrusivePtrTest.givenNewPtr_thenIsNotExpired` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_thenHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenInvalidPtr_thenIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_thenHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_thenIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingWeakReset_thenIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingStrongReset_thenIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenMoveConstructedPtr_thenHasUseCount1` | PASS |
| `WeakIntrusivePtrTest.givenMoveConstructedPtr_thenIsNotExpired` | PASS |
| `WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenMoveConstructedPtr_thenOldIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenMoveAssignedPtr_thenHasUseCount1` | PASS |
| `WeakIntrusivePtrTest.givenMoveAssignedPtr_thenIsNotExpired` | PASS |
| `WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldHasUseCount0` | PASS |
| `WeakIntrusivePtrTest.givenMoveAssignedPtr_thenOldIsExpired` | PASS |
| `WeakIntrusivePtrTest.givenCopyConstructedPtr_thenHasUseCount1` | PASS |
| `WeakIntrusivePtrTest.givenCopyConstructedPtr_thenIsNotExpired` | PASS |
| `WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldHasUseCount1` | PASS |
| `WeakIntrusivePtrTest.givenCopyConstructedPtr_thenOldIsNotExpired` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenLastStrongPointerResets_thenReleasesResources` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenDestructedButStillHasStrongPointers_thenDoesntReleaseResources` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenDestructed_thenDestructsObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructed_thenDestructsObjectAfterSecondDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveConstructedToBaseClass_thenDestructsObjectAfterSecondDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsOldObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsOldObject` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenMoveAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenMoveAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveAssigned_thenDestructsObjectAfterSecondDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenMoveAssignedToBaseClass_thenDestructsObjectAfterSecondDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyConstructedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssignedAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClassAndOriginalDestructed_thenDestructsObjectAfterLastDestruction` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssigned_thenDestructsOldObject` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCopyAssignedToBaseClass_thenDestructsOldObject` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithBaseClassCopy_whenCopyAssigned_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenCopyAssignedToBaseClass_thenDestructsOldObjectAfterCopyIsDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenCallingReset_thenDestructs` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingReset_thenDestructsAfterCopyDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithCopy_whenCallingResetOnCopy_thenDestructsAfterOriginalDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingReset_thenDestructsAfterMovedDestructed` | PASS |
| `WeakIntrusivePtrTest.givenPtrWithMoved_whenCallingResetOnMoved_thenDestructsImmediately` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenDoesntCrash` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenDoesntCrash` | PASS |
| `WeakIntrusivePtrTest.givenPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd` | PASS |
| `WeakIntrusivePtrTest.givenWeakOnlyPtr_whenReleasedAndReclaimed_thenIsDestructedAtEnd` | PASS |
| `WeakIntrusivePtrTest.givenStackObject_whenReclaimed_thenCrashes` | PASS |
| `WeakIntrusivePtrTest.givenObjectWithWeakReferenceToSelf_whenDestroyed_thenDoesNotCrash` | PASS |

<a id="on-64"></a>

## 64. c10_irange_test · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from irangeTest
[ RUN      ] irangeTest.range_test
[       OK ] irangeTest.range_test (0 ms)
[ RUN      ] irangeTest.end_test
[       OK ] irangeTest.end_test (0 ms)
[ RUN      ] irangeTest.neg_range_test
[       OK ] irangeTest.neg_range_test (0 ms)
[----------] 3 tests from irangeTest (0 ms total)

[----------] 3 tests from irange
[ RUN      ] irange.empty_reverse_range_two_inputs
[       OK ] irange.empty_reverse_range_two_inputs (0 ms)
[ RUN      ] irange.empty_reverse_range_one_input
[       OK ] irange.empty_reverse_range_one_input (0 ms)
[ RUN      ] irange.constexpr_ok
[       OK ] irange.constexpr_ok (0 ms)
[----------] 3 tests from irange (0 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `irangeTest.range_test` | PASS |
| `irangeTest.end_test` | PASS |
| `irangeTest.neg_range_test` | PASS |
| `irange.empty_reverse_range_two_inputs` | PASS |
| `irange.empty_reverse_range_one_input` | PASS |
| `irange.constexpr_ok` | PASS |

<a id="on-65"></a>

## 65. c10_lazy_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from LazyTest
[ RUN      ] LazyTest.OptimisticLazy
[       OK ] LazyTest.OptimisticLazy (1 ms)
[ RUN      ] LazyTest.PrecomputedLazyValue
[       OK ] LazyTest.PrecomputedLazyValue (0 ms)
[ RUN      ] LazyTest.OptimisticLazyValue
[       OK ] LazyTest.OptimisticLazyValue (0 ms)
[----------] 3 tests from LazyTest (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `LazyTest.OptimisticLazy` | PASS |
| `LazyTest.PrecomputedLazyValue` | PASS |
| `LazyTest.OptimisticLazyValue` | PASS |

<a id="on-66"></a>

## 66. c10_logging_test · 11 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 11 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from LoggingDeathTest
[ RUN      ] LoggingDeathTest.TestEnforceUsingFatal
[       OK ] LoggingDeathTest.TestEnforceUsingFatal (164 ms)
[----------] 1 test from LoggingDeathTest (164 ms total)

[----------] 10 tests from LoggingTest
[ RUN      ] LoggingTest.TestEnforceTrue
[       OK ] LoggingTest.TestEnforceTrue (0 ms)
[ RUN      ] LoggingTest.TestEnforceFalse
[       OK ] LoggingTest.TestEnforceFalse (0 ms)
[ RUN      ] LoggingTest.TestEnforceEquals
[       OK ] LoggingTest.TestEnforceEquals (0 ms)
[ RUN      ] LoggingTest.TestEnforceMessageVariables
[       OK ] LoggingTest.TestEnforceMessageVariables (0 ms)
[ RUN      ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope
[       OK ] LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope (0 ms)
[ RUN      ] LoggingTest.DoesntCopyComparedObjects
[       OK ] LoggingTest.DoesntCopyComparedObjects (0 ms)
[ RUN      ] LoggingTest.EnforceShowcase
[       OK ] LoggingTest.EnforceShowcase (0 ms)
[ RUN      ] LoggingTest.Join
[       OK ] LoggingTest.Join (0 ms)
[ RUN      ] LoggingTest.TestDanglingElse
[       OK ] LoggingTest.TestDanglingElse (0 ms)
[ RUN      ] LoggingTest.LazyBacktrace
[       OK ] LoggingTest.LazyBacktrace (0 ms)
[----------] 10 tests from LoggingTest (1 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 2 test suites ran. (165 ms total)
[  PASSED  ] 11 tests.
```

</details>

| Case | Result |
|---|---|
| `LoggingDeathTest.TestEnforceUsingFatal` | PASS |
| `LoggingTest.TestEnforceTrue` | PASS |
| `LoggingTest.TestEnforceFalse` | PASS |
| `LoggingTest.TestEnforceEquals` | PASS |
| `LoggingTest.TestEnforceMessageVariables` | PASS |
| `LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope` | PASS |
| `LoggingTest.DoesntCopyComparedObjects` | PASS |
| `LoggingTest.EnforceShowcase` | PASS |
| `LoggingTest.Join` | PASS |
| `LoggingTest.TestDanglingElse` | PASS |
| `LoggingTest.LazyBacktrace` | PASS |

<a id="on-67"></a>

## 67. c10_nofatal_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from NofatalTest
[ RUN      ] NofatalTest.TorchCheckComparisons
[F1220 13:58:58.612853575 nofatal_test.cpp:26] Check failed: 1 == 2 (1 vs. 2). i am a silly message 1
[F1220 13:58:58.613042692 nofatal_test.cpp:29] Check failed: 2 != 2 (2 vs. 2). 
[F1220 13:58:58.613097107 nofatal_test.cpp:31] Check failed: 2 < 2 (2 vs. 2). 
[F1220 13:58:58.613146146 nofatal_test.cpp:33] Check failed: 3 <= 2 (3 vs. 2). 
[F1220 13:58:58.613193894 nofatal_test.cpp:35] Check failed: 2 > 2 (2 vs. 2). 
[F1220 13:58:58.613241351 nofatal_test.cpp:37] Check failed: 2 >= 3 (2 vs. 3). 
[F1220 13:58:58.613288640 nofatal_test.cpp:41] Check failed: 'p' must be non NULL. 
[       OK ] NofatalTest.TorchCheckComparisons (0 ms)
[----------] 1 test from NofatalTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `NofatalTest.TorchCheckComparisons` | PASS |

<a id="on-68"></a>

## 68. c10_optional_test · 16 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 12 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from OptionalTest/0, where TypeParam = bool
[ RUN      ] OptionalTest/0.Empty
[       OK ] OptionalTest/0.Empty (0 ms)
[ RUN      ] OptionalTest/0.Initialized
[       OK ] OptionalTest/0.Initialized (0 ms)
[----------] 2 tests from OptionalTest/0 (0 ms total)

[----------] 2 tests from OptionalTest/1, where TypeParam = unsigned long
[ RUN      ] OptionalTest/1.Empty
[       OK ] OptionalTest/1.Empty (0 ms)
[ RUN      ] OptionalTest/1.Initialized
[       OK ] OptionalTest/1.Initialized (0 ms)
[----------] 2 tests from OptionalTest/1 (0 ms total)

[----------] 2 tests from OptionalTest/2, where TypeParam = c10::ArrayRef<long>
[ RUN      ] OptionalTest/2.Empty
[       OK ] OptionalTest/2.Empty (0 ms)
[ RUN      ] OptionalTest/2.Initialized
[       OK ] OptionalTest/2.Initialized (0 ms)
[----------] 2 tests from OptionalTest/2 (0 ms total)

[----------] 2 tests from OptionalTest/3, where TypeParam = std::basic_string<char,std::char_traits<char>,std::allocator<char> >
[ RUN      ] OptionalTest/3.Empty
[       OK ] OptionalTest/3.Empty (0 ms)
[ RUN      ] OptionalTest/3.Initialized
[       OK ] OptionalTest/3.Initialized (0 ms)
[----------] 2 tests from OptionalTest/3 (0 ms total)

[----------] 1 test from OptionalTest
[ RUN      ] OptionalTest.Nullopt
[       OK ] OptionalTest.Nullopt (0 ms)
[----------] 1 test from OptionalTest (0 ms total)

[----------] 1 test from CmpTest/0, where TypeParam = std::pair<std::optional<int>,std::optional<int> >
[ RUN      ] CmpTest/0.Cmp
[       OK ] CmpTest/0.Cmp (0 ms)
[----------] 1 test from CmpTest/0 (0 ms total)

[----------] 1 test from CmpTest/1, where TypeParam = std::pair<std::optional<int>,int>
[ RUN      ] CmpTest/1.Cmp
[       OK ] CmpTest/1.Cmp (0 ms)
[----------] 1 test from CmpTest/1 (0 ms total)

[----------] 1 test from CmpTest/2, where TypeParam = std::pair<int,std::optional<int> >
[ RUN      ] CmpTest/2.Cmp
[       OK ] CmpTest/2.Cmp (0 ms)
[----------] 1 test from CmpTest/2 (0 ms total)

[----------] 1 test from CmpTest/3, where TypeParam = std::pair<std::optional<int>,long>
[ RUN      ] CmpTest/3.Cmp
[       OK ] CmpTest/3.Cmp (0 ms)
[----------] 1 test from CmpTest/3 (0 ms total)

[----------] 1 test from CmpTest/4, where TypeParam = std::pair<long,std::optional<int> >
[ RUN      ] CmpTest/4.Cmp
[       OK ] CmpTest/4.Cmp (0 ms)
[----------] 1 test from CmpTest/4 (0 ms total)

[----------] 1 test from nullopt/SelfCompareTest
[ RUN      ] nullopt/SelfCompareTest.SelfCompare/0
[       OK ] nullopt/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from nullopt/SelfCompareTest (0 ms total)

[----------] 1 test from int/SelfCompareTest
[ RUN      ] int/SelfCompareTest.SelfCompare/0
[       OK ] int/SelfCompareTest.SelfCompare/0 (0 ms)
[----------] 1 test from int/SelfCompareTest (0 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 12 test suites ran. (0 ms total)
[  PASSED  ] 16 tests.
```

</details>

| Case | Result |
|---|---|
| `OptionalTest/0.Empty` | PASS |
| `OptionalTest/0.Initialized` | PASS |
| `OptionalTest/1.Empty` | PASS |
| `OptionalTest/1.Initialized` | PASS |
| `OptionalTest/2.Empty` | PASS |
| `OptionalTest/2.Initialized` | PASS |
| `OptionalTest/3.Empty` | PASS |
| `OptionalTest/3.Initialized` | PASS |
| `OptionalTest.Nullopt` | PASS |
| `CmpTest/0.Cmp` | PASS |
| `CmpTest/1.Cmp` | PASS |
| `CmpTest/2.Cmp` | PASS |
| `CmpTest/3.Cmp` | PASS |
| `CmpTest/4.Cmp` | PASS |
| `nullopt/SelfCompareTest.SelfCompare/0` | PASS |
| `int/SelfCompareTest.SelfCompare/0` | PASS |

<a id="on-69"></a>

## 69. c10_ordered_preserving_dict_test · 19 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 19 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 19 tests from OrderedPreservingDictTest
[ RUN      ] OrderedPreservingDictTest.InsertAndDeleteBasic
[       OK ] OrderedPreservingDictTest.InsertAndDeleteBasic (0 ms)
[ RUN      ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder
[       OK ] OrderedPreservingDictTest.InsertExistingDoesntAffectOrder (0 ms)
[ RUN      ] OrderedPreservingDictTest.testRefType
[       OK ] OrderedPreservingDictTest.testRefType (0 ms)
[ RUN      ] OrderedPreservingDictTest.DictCollisions
[       OK ] OrderedPreservingDictTest.DictCollisions (200 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_insert
[       OK ] OrderedPreservingDictTest.test_range_insert (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase_all
[       OK ] OrderedPreservingDictTest.test_range_erase_all (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_range_erase
[       OK ] OrderedPreservingDictTest.test_range_erase (2 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_constructor_empty
[       OK ] OrderedPreservingDictTest.test_move_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_move_operator_empty
[       OK ] OrderedPreservingDictTest.test_move_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_constructor (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator
[       OK ] OrderedPreservingDictTest.test_reassign_moved_object_move_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_and_operator
[       OK ] OrderedPreservingDictTest.test_copy_constructor_and_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_constructor_empty
[       OK ] OrderedPreservingDictTest.test_copy_constructor_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_copy_operator_empty
[       OK ] OrderedPreservingDictTest.test_copy_operator_empty (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_at
[       OK ] OrderedPreservingDictTest.test_at (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_equal_range
[       OK ] OrderedPreservingDictTest.test_equal_range (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_access_operator
[       OK ] OrderedPreservingDictTest.test_access_operator (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap
[       OK ] OrderedPreservingDictTest.test_swap (0 ms)
[ RUN      ] OrderedPreservingDictTest.test_swap_empty
[       OK ] OrderedPreservingDictTest.test_swap_empty (0 ms)
[----------] 19 tests from OrderedPreservingDictTest (204 ms total)

[----------] Global test environment tear-down
[==========] 19 tests from 1 test suite ran. (204 ms total)
[  PASSED  ] 19 tests.
```

</details>

| Case | Result |
|---|---|
| `OrderedPreservingDictTest.InsertAndDeleteBasic` | PASS |
| `OrderedPreservingDictTest.InsertExistingDoesntAffectOrder` | PASS |
| `OrderedPreservingDictTest.testRefType` | PASS |
| `OrderedPreservingDictTest.DictCollisions` | PASS |
| `OrderedPreservingDictTest.test_range_insert` | PASS |
| `OrderedPreservingDictTest.test_range_erase_all` | PASS |
| `OrderedPreservingDictTest.test_range_erase` | PASS |
| `OrderedPreservingDictTest.test_move_constructor_empty` | PASS |
| `OrderedPreservingDictTest.test_move_operator_empty` | PASS |
| `OrderedPreservingDictTest.test_reassign_moved_object_move_constructor` | PASS |
| `OrderedPreservingDictTest.test_reassign_moved_object_move_operator` | PASS |
| `OrderedPreservingDictTest.test_copy_constructor_and_operator` | PASS |
| `OrderedPreservingDictTest.test_copy_constructor_empty` | PASS |
| `OrderedPreservingDictTest.test_copy_operator_empty` | PASS |
| `OrderedPreservingDictTest.test_at` | PASS |
| `OrderedPreservingDictTest.test_equal_range` | PASS |
| `OrderedPreservingDictTest.test_access_operator` | PASS |
| `OrderedPreservingDictTest.test_swap` | PASS |
| `OrderedPreservingDictTest.test_swap_empty` | PASS |

<a id="on-70"></a>

## 70. c10_overflows_test · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from overflowsTest
[ RUN      ] overflowsTest.FloatToWideIntBoundaryHigh
[       OK ] overflowsTest.FloatToWideIntBoundaryHigh (0 ms)
[ RUN      ] overflowsTest.FloatToInt32Boundary
[       OK ] overflowsTest.FloatToInt32Boundary (0 ms)
[ RUN      ] overflowsTest.FloatToNarrowIntBoundary
[       OK ] overflowsTest.FloatToNarrowIntBoundary (0 ms)
[ RUN      ] overflowsTest.FloatNanAndInf
[       OK ] overflowsTest.FloatNanAndInf (0 ms)
[ RUN      ] overflowsTest.InRangeFloatStaticCastIsExact
[       OK ] overflowsTest.InRangeFloatStaticCastIsExact (0 ms)
[ RUN      ] overflowsTest.NoSilentWrapSweep
[       OK ] overflowsTest.NoSilentWrapSweep (3 ms)
[----------] 6 tests from overflowsTest (3 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `overflowsTest.FloatToWideIntBoundaryHigh` | PASS |
| `overflowsTest.FloatToInt32Boundary` | PASS |
| `overflowsTest.FloatToNarrowIntBoundary` | PASS |
| `overflowsTest.FloatNanAndInf` | PASS |
| `overflowsTest.InRangeFloatStaticCastIsExact` | PASS |
| `overflowsTest.NoSilentWrapSweep` | PASS |

<a id="on-71"></a>

## 71. c10_registry_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from RegistryTest
[ RUN      ] RegistryTest.CanRunCreator
[       OK ] RegistryTest.CanRunCreator (0 ms)
[ RUN      ] RegistryTest.ReturnNullOnNonExistingCreator
[       OK ] RegistryTest.ReturnNullOnNonExistingCreator (0 ms)
[ RUN      ] RegistryTest.RegistryPriorities
Key already registered with the same priority: FooWithPriority
Higher priority item already registered, skipping registration of FooWithPriority
[       OK ] RegistryTest.RegistryPriorities (0 ms)
[----------] 3 tests from RegistryTest (0 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `RegistryTest.CanRunCreator` | PASS |
| `RegistryTest.ReturnNullOnNonExistingCreator` | PASS |
| `RegistryTest.RegistryPriorities` | PASS |

<a id="on-72"></a>

## 72. c10_safe_conv_test · 8 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 8 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 8 tests from safeConvTest
[ RUN      ] safeConvTest.InRangePassesThrough
[       OK ] safeConvTest.InRangePassesThrough (0 ms)
[ RUN      ] safeConvTest.SameTypeIsNoOp
[       OK ] safeConvTest.SameTypeIsNoOp (0 ms)
[ RUN      ] safeConvTest.OverflowHighThrows
[       OK ] safeConvTest.OverflowHighThrows (0 ms)
[ RUN      ] safeConvTest.OverflowLowThrows
[       OK ] safeConvTest.OverflowLowThrows (0 ms)
[ RUN      ] safeConvTest.NegativeToUnsignedThrows
[       OK ] safeConvTest.NegativeToUnsignedThrows (0 ms)
[ RUN      ] safeConvTest.UnsignedToUnsignedBoundary
[       OK ] safeConvTest.UnsignedToUnsignedBoundary (0 ms)
[ RUN      ] safeConvTest.UnsignedToSignedOverflowThrows
[       OK ] safeConvTest.UnsignedToSignedOverflowThrows (0 ms)
[ RUN      ] safeConvTest.UnsafeWrappingConvertPreservesWrap
[       OK ] safeConvTest.UnsafeWrappingConvertPreservesWrap (0 ms)
[----------] 8 tests from safeConvTest (0 ms total)

[----------] Global test environment tear-down
[==========] 8 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 8 tests.
```

</details>

| Case | Result |
|---|---|
| `safeConvTest.InRangePassesThrough` | PASS |
| `safeConvTest.SameTypeIsNoOp` | PASS |
| `safeConvTest.OverflowHighThrows` | PASS |
| `safeConvTest.OverflowLowThrows` | PASS |
| `safeConvTest.NegativeToUnsignedThrows` | PASS |
| `safeConvTest.UnsignedToUnsignedBoundary` | PASS |
| `safeConvTest.UnsignedToSignedOverflowThrows` | PASS |
| `safeConvTest.UnsafeWrappingConvertPreservesWrap` | PASS |

<a id="on-73"></a>

## 73. c10_small_vector_test · 221 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 221 tests from 15 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from SmallVectorTest/0, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,0u>
[ RUN      ] SmallVectorTest/0.ConstructorNonIterTest
[       OK ] SmallVectorTest/0.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.ConstructorIterTest
[       OK ] SmallVectorTest/0.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.EmptyVectorTest
[       OK ] SmallVectorTest/0.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/0.PushPopTest
[       OK ] SmallVectorTest/0.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/0.ClearTest
[       OK ] SmallVectorTest/0.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeShrinkTest
[       OK ] SmallVectorTest/0.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeGrowTest
[       OK ] SmallVectorTest/0.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeWithElementsTest
[       OK ] SmallVectorTest/0.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/0.ResizeFillTest
[       OK ] SmallVectorTest/0.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/0.OverflowTest
[       OK ] SmallVectorTest/0.OverflowTest (0 ms)
[ RUN      ] SmallVectorTest/0.IterationTest
[       OK ] SmallVectorTest/0.IterationTest (0 ms)
[ RUN      ] SmallVectorTest/0.SwapTest
[       OK ] SmallVectorTest/0.SwapTest (0 ms)
[ RUN      ] SmallVectorTest/0.AppendTest
[       OK ] SmallVectorTest/0.AppendTest (0 ms)
[ RUN      ] SmallVectorTest/0.AppendRepeatedTest
[       OK ] SmallVectorTest/0.AppendRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/0.AppendNonIterTest
[       OK ] SmallVectorTest/0.AppendNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.AppendRepeatedNonForwardIterator
[       OK ] SmallVectorTest/0.AppendRepeatedNonForwardIterator (0 ms)
[ RUN      ] SmallVectorTest/0.AppendSmallVector
[       OK ] SmallVectorTest/0.AppendSmallVector (0 ms)
[ RUN      ] SmallVectorTest/0.AssignTest
[       OK ] SmallVectorTest/0.AssignTest (0 ms)
[ RUN      ] SmallVectorTest/0.AssignRangeTest
[       OK ] SmallVectorTest/0.AssignRangeTest (0 ms)
[ RUN      ] SmallVectorTest/0.AssignNonIterTest
[       OK ] SmallVectorTest/0.AssignNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.AssignSmallVector
[       OK ] SmallVectorTest/0.AssignSmallVector (0 ms)
[ RUN      ] SmallVectorTest/0.MoveAssignTest
[       OK ] SmallVectorTest/0.MoveAssignTest (0 ms)
[ RUN      ] SmallVectorTest/0.EraseTest
[       OK ] SmallVectorTest/0.EraseTest (0 ms)
[ RUN      ] SmallVectorTest/0.EraseRangeTest
[       OK ] SmallVectorTest/0.EraseRangeTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertTest
[       OK ] SmallVectorTest/0.InsertTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertCopy
[       OK ] SmallVectorTest/0.InsertCopy (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRepeatedTest
[       OK ] SmallVectorTest/0.InsertRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRepeatedNonIterTest
[       OK ] SmallVectorTest/0.InsertRepeatedNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRepeatedAtEndTest
[       OK ] SmallVectorTest/0.InsertRepeatedAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRepeatedEmptyTest
[       OK ] SmallVectorTest/0.InsertRepeatedEmptyTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRangeTest
[       OK ] SmallVectorTest/0.InsertRangeTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertRangeAtEndTest
[       OK ] SmallVectorTest/0.InsertRangeAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/0.InsertEmptyRangeTest
[       OK ] SmallVectorTest/0.InsertEmptyRangeTest (0 ms)
[ RUN      ] SmallVectorTest/0.ComparisonTest
[       OK ] SmallVectorTest/0.ComparisonTest (0 ms)
[ RUN      ] SmallVectorTest/0.ConstVectorTest
[       OK ] SmallVectorTest/0.ConstVectorTest (0 ms)
[ RUN      ] SmallVectorTest/0.DirectVectorTest
[       OK ] SmallVectorTest/0.DirectVectorTest (0 ms)
[ RUN      ] SmallVectorTest/0.IteratorTest
[       OK ] SmallVectorTest/0.IteratorTest (0 ms)
[----------] 37 tests from SmallVectorTest/0 (0 ms total)

[----------] 37 tests from SmallVectorTest/1, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,1u>
[ RUN      ] SmallVectorTest/1.ConstructorNonIterTest
[       OK ] SmallVectorTest/1.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/1.ConstructorIterTest
[       OK ] SmallVectorTest/1.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/1.EmptyVectorTest
[       OK ] SmallVectorTest/1.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/1.PushPopTest
[       OK ] SmallVectorTest/1.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/1.ClearTest
[       OK ] SmallVectorTest/1.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/1.ResizeShrinkTest
[       OK ] SmallVectorTest/1.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/1.ResizeGrowTest
[       OK ] SmallVectorTest/1.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/1.ResizeWithElementsTest
[       OK ] SmallVectorTest/1.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/1.ResizeFillTest
[       OK ] SmallVectorTest/1.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/1.OverflowTest
[       OK ] SmallVectorTest/1.OverflowTest (0 ms)
[ RUN      ] SmallVectorTest/1.IterationTest
[       OK ] SmallVectorTest/1.IterationTest (0 ms)
[ RUN      ] SmallVectorTest/1.SwapTest
[       OK ] SmallVectorTest/1.SwapTest (0 ms)
[ RUN      ] SmallVectorTest/1.AppendTest
[       OK ] SmallVectorTest/1.AppendTest (0 ms)
[ RUN      ] SmallVectorTest/1.AppendRepeatedTest
[       OK ] SmallVectorTest/1.AppendRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/1.AppendNonIterTest
[       OK ] SmallVectorTest/1.AppendNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/1.AppendRepeatedNonForwardIterator
[       OK ] SmallVectorTest/1.AppendRepeatedNonForwardIterator (0 ms)
[ RUN      ] SmallVectorTest/1.AppendSmallVector
[       OK ] SmallVectorTest/1.AppendSmallVector (0 ms)
[ RUN      ] SmallVectorTest/1.AssignTest
[       OK ] SmallVectorTest/1.AssignTest (0 ms)
[ RUN      ] SmallVectorTest/1.AssignRangeTest
[       OK ] SmallVectorTest/1.AssignRangeTest (0 ms)
[ RUN      ] SmallVectorTest/1.AssignNonIterTest
[       OK ] SmallVectorTest/1.AssignNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/1.AssignSmallVector
[       OK ] SmallVectorTest/1.AssignSmallVector (0 ms)
[ RUN      ] SmallVectorTest/1.MoveAssignTest
[       OK ] SmallVectorTest/1.MoveAssignTest (0 ms)
[ RUN      ] SmallVectorTest/1.EraseTest
[       OK ] SmallVectorTest/1.EraseTest (0 ms)
[ RUN      ] SmallVectorTest/1.EraseRangeTest
[       OK ] SmallVectorTest/1.EraseRangeTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertTest
[       OK ] SmallVectorTest/1.InsertTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertCopy
[       OK ] SmallVectorTest/1.InsertCopy (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRepeatedTest
[       OK ] SmallVectorTest/1.InsertRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRepeatedNonIterTest
[       OK ] SmallVectorTest/1.InsertRepeatedNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRepeatedAtEndTest
[       OK ] SmallVectorTest/1.InsertRepeatedAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRepeatedEmptyTest
[       OK ] SmallVectorTest/1.InsertRepeatedEmptyTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRangeTest
[       OK ] SmallVectorTest/1.InsertRangeTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertRangeAtEndTest
[       OK ] SmallVectorTest/1.InsertRangeAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/1.InsertEmptyRangeTest
[       OK ] SmallVectorTest/1.InsertEmptyRangeTest (0 ms)
[ RUN      ] SmallVectorTest/1.ComparisonTest
[       OK ] SmallVectorTest/1.ComparisonTest (0 ms)
[ RUN      ] SmallVectorTest/1.ConstVectorTest
[       OK ] SmallVectorTest/1.ConstVectorTest (0 ms)
[ RUN      ] SmallVectorTest/1.DirectVectorTest
[       OK ] SmallVectorTest/1.DirectVectorTest (0 ms)
[ RUN      ] SmallVectorTest/1.IteratorTest
[       OK ] SmallVectorTest/1.IteratorTest (0 ms)
[----------] 37 tests from SmallVectorTest/1 (0 ms total)

[----------] 37 tests from SmallVectorTest/2, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,2u>
[ RUN      ] SmallVectorTest/2.ConstructorNonIterTest
[       OK ] SmallVectorTest/2.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/2.ConstructorIterTest
[       OK ] SmallVectorTest/2.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/2.EmptyVectorTest
[       OK ] SmallVectorTest/2.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/2.PushPopTest
[       OK ] SmallVectorTest/2.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/2.ClearTest
[       OK ] SmallVectorTest/2.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/2.ResizeShrinkTest
[       OK ] SmallVectorTest/2.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/2.ResizeGrowTest
[       OK ] SmallVectorTest/2.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/2.ResizeWithElementsTest
[       OK ] SmallVectorTest/2.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/2.ResizeFillTest
[       OK ] SmallVectorTest/2.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/2.OverflowTest
[       OK ] SmallVectorTest/2.OverflowTest (0 ms)
[ RUN      ] SmallVectorTest/2.IterationTest
[       OK ] SmallVectorTest/2.IterationTest (0 ms)
[ RUN      ] SmallVectorTest/2.SwapTest
[       OK ] SmallVectorTest/2.SwapTest (0 ms)
[ RUN      ] SmallVectorTest/2.AppendTest
[       OK ] SmallVectorTest/2.AppendTest (0 ms)
[ RUN      ] SmallVectorTest/2.AppendRepeatedTest
[       OK ] SmallVectorTest/2.AppendRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/2.AppendNonIterTest
[       OK ] SmallVectorTest/2.AppendNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/2.AppendRepeatedNonForwardIterator
[       OK ] SmallVectorTest/2.AppendRepeatedNonForwardIterator (0 ms)
[ RUN      ] SmallVectorTest/2.AppendSmallVector
[       OK ] SmallVectorTest/2.AppendSmallVector (0 ms)
[ RUN      ] SmallVectorTest/2.AssignTest
[       OK ] SmallVectorTest/2.AssignTest (0 ms)
[ RUN      ] SmallVectorTest/2.AssignRangeTest
[       OK ] SmallVectorTest/2.AssignRangeTest (0 ms)
[ RUN      ] SmallVectorTest/2.AssignNonIterTest
[       OK ] SmallVectorTest/2.AssignNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/2.AssignSmallVector
[       OK ] SmallVectorTest/2.AssignSmallVector (0 ms)
[ RUN      ] SmallVectorTest/2.MoveAssignTest
[       OK ] SmallVectorTest/2.MoveAssignTest (0 ms)
[ RUN      ] SmallVectorTest/2.EraseTest
[       OK ] SmallVectorTest/2.EraseTest (0 ms)
[ RUN      ] SmallVectorTest/2.EraseRangeTest
[       OK ] SmallVectorTest/2.EraseRangeTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertTest
[       OK ] SmallVectorTest/2.InsertTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertCopy
[       OK ] SmallVectorTest/2.InsertCopy (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRepeatedTest
[       OK ] SmallVectorTest/2.InsertRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRepeatedNonIterTest
[       OK ] SmallVectorTest/2.InsertRepeatedNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRepeatedAtEndTest
[       OK ] SmallVectorTest/2.InsertRepeatedAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRepeatedEmptyTest
[       OK ] SmallVectorTest/2.InsertRepeatedEmptyTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRangeTest
[       OK ] SmallVectorTest/2.InsertRangeTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertRangeAtEndTest
[       OK ] SmallVectorTest/2.InsertRangeAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/2.InsertEmptyRangeTest
[       OK ] SmallVectorTest/2.InsertEmptyRangeTest (0 ms)
[ RUN      ] SmallVectorTest/2.ComparisonTest
[       OK ] SmallVectorTest/2.ComparisonTest (0 ms)
[ RUN      ] SmallVectorTest/2.ConstVectorTest
[       OK ] SmallVectorTest/2.ConstVectorTest (0 ms)
[ RUN      ] SmallVectorTest/2.DirectVectorTest
[       OK ] SmallVectorTest/2.DirectVectorTest (0 ms)
[ RUN      ] SmallVectorTest/2.IteratorTest
[       OK ] SmallVectorTest/2.IteratorTest (0 ms)
[----------] 37 tests from SmallVectorTest/2 (0 ms total)

[----------] 37 tests from SmallVectorTest/3, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,4u>
[ RUN      ] SmallVectorTest/3.ConstructorNonIterTest
[       OK ] SmallVectorTest/3.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/3.ConstructorIterTest
[       OK ] SmallVectorTest/3.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/3.EmptyVectorTest
[       OK ] SmallVectorTest/3.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/3.PushPopTest
[       OK ] SmallVectorTest/3.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/3.ClearTest
[       OK ] SmallVectorTest/3.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/3.ResizeShrinkTest
[       OK ] SmallVectorTest/3.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/3.ResizeGrowTest
[       OK ] SmallVectorTest/3.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/3.ResizeWithElementsTest
[       OK ] SmallVectorTest/3.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/3.ResizeFillTest
[       OK ] SmallVectorTest/3.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/3.OverflowTest
[       OK ] SmallVectorTest/3.OverflowTest (0 ms)
[ RUN      ] SmallVectorTest/3.IterationTest
[       OK ] SmallVectorTest/3.IterationTest (0 ms)
[ RUN      ] SmallVectorTest/3.SwapTest
[       OK ] SmallVectorTest/3.SwapTest (0 ms)
[ RUN      ] SmallVectorTest/3.AppendTest
[       OK ] SmallVectorTest/3.AppendTest (0 ms)
[ RUN      ] SmallVectorTest/3.AppendRepeatedTest
[       OK ] SmallVectorTest/3.AppendRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/3.AppendNonIterTest
[       OK ] SmallVectorTest/3.AppendNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/3.AppendRepeatedNonForwardIterator
[       OK ] SmallVectorTest/3.AppendRepeatedNonForwardIterator (0 ms)
[ RUN      ] SmallVectorTest/3.AppendSmallVector
[       OK ] SmallVectorTest/3.AppendSmallVector (0 ms)
[ RUN      ] SmallVectorTest/3.AssignTest
[       OK ] SmallVectorTest/3.AssignTest (0 ms)
[ RUN      ] SmallVectorTest/3.AssignRangeTest
[       OK ] SmallVectorTest/3.AssignRangeTest (0 ms)
[ RUN      ] SmallVectorTest/3.AssignNonIterTest
[       OK ] SmallVectorTest/3.AssignNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/3.AssignSmallVector
[       OK ] SmallVectorTest/3.AssignSmallVector (0 ms)
[ RUN      ] SmallVectorTest/3.MoveAssignTest
[       OK ] SmallVectorTest/3.MoveAssignTest (0 ms)
[ RUN      ] SmallVectorTest/3.EraseTest
[       OK ] SmallVectorTest/3.EraseTest (0 ms)
[ RUN      ] SmallVectorTest/3.EraseRangeTest
[       OK ] SmallVectorTest/3.EraseRangeTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertTest
[       OK ] SmallVectorTest/3.InsertTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertCopy
[       OK ] SmallVectorTest/3.InsertCopy (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRepeatedTest
[       OK ] SmallVectorTest/3.InsertRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRepeatedNonIterTest
[       OK ] SmallVectorTest/3.InsertRepeatedNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRepeatedAtEndTest
[       OK ] SmallVectorTest/3.InsertRepeatedAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRepeatedEmptyTest
[       OK ] SmallVectorTest/3.InsertRepeatedEmptyTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRangeTest
[       OK ] SmallVectorTest/3.InsertRangeTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertRangeAtEndTest
[       OK ] SmallVectorTest/3.InsertRangeAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/3.InsertEmptyRangeTest
[       OK ] SmallVectorTest/3.InsertEmptyRangeTest (0 ms)
[ RUN      ] SmallVectorTest/3.ComparisonTest
[       OK ] SmallVectorTest/3.ComparisonTest (0 ms)
[ RUN      ] SmallVectorTest/3.ConstVectorTest
[       OK ] SmallVectorTest/3.ConstVectorTest (0 ms)
[ RUN      ] SmallVectorTest/3.DirectVectorTest
[       OK ] SmallVectorTest/3.DirectVectorTest (0 ms)
[ RUN      ] SmallVectorTest/3.IteratorTest
[       OK ] SmallVectorTest/3.IteratorTest (0 ms)
[----------] 37 tests from SmallVectorTest/3 (0 ms total)

[----------] 37 tests from SmallVectorTest/4, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,5u>
[ RUN      ] SmallVectorTest/4.ConstructorNonIterTest
[       OK ] SmallVectorTest/4.ConstructorNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/4.ConstructorIterTest
[       OK ] SmallVectorTest/4.ConstructorIterTest (0 ms)
[ RUN      ] SmallVectorTest/4.EmptyVectorTest
[       OK ] SmallVectorTest/4.EmptyVectorTest (0 ms)
[ RUN      ] SmallVectorTest/4.PushPopTest
[       OK ] SmallVectorTest/4.PushPopTest (0 ms)
[ RUN      ] SmallVectorTest/4.ClearTest
[       OK ] SmallVectorTest/4.ClearTest (0 ms)
[ RUN      ] SmallVectorTest/4.ResizeShrinkTest
[       OK ] SmallVectorTest/4.ResizeShrinkTest (0 ms)
[ RUN      ] SmallVectorTest/4.ResizeGrowTest
[       OK ] SmallVectorTest/4.ResizeGrowTest (0 ms)
[ RUN      ] SmallVectorTest/4.ResizeWithElementsTest
[       OK ] SmallVectorTest/4.ResizeWithElementsTest (0 ms)
[ RUN      ] SmallVectorTest/4.ResizeFillTest
[       OK ] SmallVectorTest/4.ResizeFillTest (0 ms)
[ RUN      ] SmallVectorTest/4.OverflowTest
[       OK ] SmallVectorTest/4.OverflowTest (0 ms)
[ RUN      ] SmallVectorTest/4.IterationTest
[       OK ] SmallVectorTest/4.IterationTest (0 ms)
[ RUN      ] SmallVectorTest/4.SwapTest
[       OK ] SmallVectorTest/4.SwapTest (0 ms)
[ RUN      ] SmallVectorTest/4.AppendTest
[       OK ] SmallVectorTest/4.AppendTest (0 ms)
[ RUN      ] SmallVectorTest/4.AppendRepeatedTest
[       OK ] SmallVectorTest/4.AppendRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/4.AppendNonIterTest
[       OK ] SmallVectorTest/4.AppendNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/4.AppendRepeatedNonForwardIterator
[       OK ] SmallVectorTest/4.AppendRepeatedNonForwardIterator (0 ms)
[ RUN      ] SmallVectorTest/4.AppendSmallVector
[       OK ] SmallVectorTest/4.AppendSmallVector (0 ms)
[ RUN      ] SmallVectorTest/4.AssignTest
[       OK ] SmallVectorTest/4.AssignTest (0 ms)
[ RUN      ] SmallVectorTest/4.AssignRangeTest
[       OK ] SmallVectorTest/4.AssignRangeTest (0 ms)
[ RUN      ] SmallVectorTest/4.AssignNonIterTest
[       OK ] SmallVectorTest/4.AssignNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/4.AssignSmallVector
[       OK ] SmallVectorTest/4.AssignSmallVector (0 ms)
[ RUN      ] SmallVectorTest/4.MoveAssignTest
[       OK ] SmallVectorTest/4.MoveAssignTest (0 ms)
[ RUN      ] SmallVectorTest/4.EraseTest
[       OK ] SmallVectorTest/4.EraseTest (0 ms)
[ RUN      ] SmallVectorTest/4.EraseRangeTest
[       OK ] SmallVectorTest/4.EraseRangeTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertTest
[       OK ] SmallVectorTest/4.InsertTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertCopy
[       OK ] SmallVectorTest/4.InsertCopy (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRepeatedTest
[       OK ] SmallVectorTest/4.InsertRepeatedTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRepeatedNonIterTest
[       OK ] SmallVectorTest/4.InsertRepeatedNonIterTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRepeatedAtEndTest
[       OK ] SmallVectorTest/4.InsertRepeatedAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRepeatedEmptyTest
[       OK ] SmallVectorTest/4.InsertRepeatedEmptyTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRangeTest
[       OK ] SmallVectorTest/4.InsertRangeTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertRangeAtEndTest
[       OK ] SmallVectorTest/4.InsertRangeAtEndTest (0 ms)
[ RUN      ] SmallVectorTest/4.InsertEmptyRangeTest
[       OK ] SmallVectorTest/4.InsertEmptyRangeTest (0 ms)
[ RUN      ] SmallVectorTest/4.ComparisonTest
[       OK ] SmallVectorTest/4.ComparisonTest (0 ms)
[ RUN      ] SmallVectorTest/4.ConstVectorTest
[       OK ] SmallVectorTest/4.ConstVectorTest (0 ms)
[ RUN      ] SmallVectorTest/4.DirectVectorTest
[       OK ] SmallVectorTest/4.DirectVectorTest (0 ms)
[ RUN      ] SmallVectorTest/4.IteratorTest
[       OK ] SmallVectorTest/4.IteratorTest (0 ms)
[----------] 37 tests from SmallVectorTest/4 (0 ms total)

[----------] 5 tests from SmallVectorTest
[ RUN      ] SmallVectorTest.ResizeForOverwrite
[       OK ] SmallVectorTest.ResizeForOverwrite (0 ms)
[ RUN      ] SmallVectorTest.MidInsert
[       OK ] SmallVectorTest.MidInsert (0 ms)
[ RUN      ] SmallVectorTest.EmplaceBack
[       OK ] SmallVectorTest.EmplaceBack (0 ms)
[ RUN      ] SmallVectorTest.DefaultInlinedElements
[       OK ] SmallVectorTest.DefaultInlinedElements (0 ms)
[ RUN      ] SmallVectorTest.InitializerList
[       OK ] SmallVectorTest.InitializerList (0 ms)
[----------] 5 tests from SmallVectorTest (0 ms total)

[----------] 1 test from DualSmallVectorsTest/0, where TypeParam = std::pair<c10::SmallVector<(anonymous namespace)::Constructable,4u>,c10::SmallVector<(anonymous namespace)::Constructable,4u> >
[ RUN      ] DualSmallVectorsTest/0.MoveAssignment
[       OK ] DualSmallVectorsTest/0.MoveAssignment (0 ms)
[----------] 1 test from DualSmallVectorsTest/0 (0 ms total)

[----------] 1 test from DualSmallVectorsTest/1, where TypeParam = std::pair<c10::SmallVector<(anonymous namespace)::Constructable,4u>,c10::SmallVector<(anonymous namespace)::Constructable,2u> >
[ RUN      ] DualSmallVectorsTest/1.MoveAssignment
[       OK ] DualSmallVectorsTest/1.MoveAssignment (0 ms)
[----------] 1 test from DualSmallVectorsTest/1 (0 ms total)

[----------] 1 test from DualSmallVectorsTest/2, where TypeParam = std::pair<c10::SmallVector<(anonymous namespace)::Constructable,2u>,c10::SmallVector<(anonymous namespace)::Constructable,4u> >
[ RUN      ] DualSmallVectorsTest/2.MoveAssignment
[       OK ] DualSmallVectorsTest/2.MoveAssignment (0 ms)
[----------] 1 test from DualSmallVectorsTest/2 (0 ms total)

[----------] 1 test from DualSmallVectorsTest/3, where TypeParam = std::pair<c10::SmallVector<(anonymous namespace)::Constructable,2u>,c10::SmallVector<(anonymous namespace)::Constructable,2u> >
[ RUN      ] DualSmallVectorsTest/3.MoveAssignment
[       OK ] DualSmallVectorsTest/3.MoveAssignment (0 ms)
[----------] 1 test from DualSmallVectorsTest/3 (0 ms total)

[----------] 1 test from SmallVectorCustomTest
[ RUN      ] SmallVectorCustomTest.NoAssignTest
[       OK ] SmallVectorCustomTest.NoAssignTest (0 ms)
[----------] 1 test from SmallVectorCustomTest (0 ms total)

[----------] 12 tests from SmallVectorReferenceInvalidationTest/0, where TypeParam = c10::SmallVector<int,3u>
[ RUN      ] SmallVectorReferenceInvalidationTest/0.PushBack
[       OK ] SmallVectorReferenceInvalidationTest/0.PushBack (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.PushBackMoved
[       OK ] SmallVectorReferenceInvalidationTest/0.PushBackMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.Resize
[       OK ] SmallVectorReferenceInvalidationTest/0.Resize (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.Append
[       OK ] SmallVectorReferenceInvalidationTest/0.Append (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.AppendRange
[       OK ] SmallVectorReferenceInvalidationTest/0.AppendRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.Assign
[       OK ] SmallVectorReferenceInvalidationTest/0.Assign (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.AssignRange
[       OK ] SmallVectorReferenceInvalidationTest/0.AssignRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.Insert
[       OK ] SmallVectorReferenceInvalidationTest/0.Insert (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertMoved
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/0.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/0 (0 ms total)

[----------] 12 tests from SmallVectorReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<(anonymous namespace)::Constructable,3u>
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBack
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBack (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.PushBackMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.PushBackMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Resize
[       OK ] SmallVectorReferenceInvalidationTest/1.Resize (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Append
[       OK ] SmallVectorReferenceInvalidationTest/1.Append (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AppendRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AppendRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Assign
[       OK ] SmallVectorReferenceInvalidationTest/1.Assign (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.AssignRange
[       OK ] SmallVectorReferenceInvalidationTest/1.AssignRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.Insert
[       OK ] SmallVectorReferenceInvalidationTest/1.Insert (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertMoved
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertMoved (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertN
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertN (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.InsertRange
[       OK ] SmallVectorReferenceInvalidationTest/1.InsertRange (0 ms)
[ RUN      ] SmallVectorReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 12 tests from SmallVectorReferenceInvalidationTest/1 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0, where TypeParam = c10::SmallVector<std::pair<int,int>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/0 (0 ms total)

[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1, where TypeParam = c10::SmallVector<std::pair<(anonymous namespace)::Constructable,(anonymous namespace)::Constructable>,3u>
[ RUN      ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack
[       OK ] SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack (0 ms)
[----------] 1 test from SmallVectorInternalReferenceInvalidationTest/1 (0 ms total)

[----------] Global test environment tear-down
[==========] 221 tests from 15 test suites ran. (2 ms total)
[  PASSED  ] 221 tests.
```

</details>

| Case | Result |
|---|---|
| `SmallVectorTest/0.ConstructorNonIterTest` | PASS |
| `SmallVectorTest/0.ConstructorIterTest` | PASS |
| `SmallVectorTest/0.EmptyVectorTest` | PASS |
| `SmallVectorTest/0.PushPopTest` | PASS |
| `SmallVectorTest/0.ClearTest` | PASS |
| `SmallVectorTest/0.ResizeShrinkTest` | PASS |
| `SmallVectorTest/0.ResizeGrowTest` | PASS |
| `SmallVectorTest/0.ResizeWithElementsTest` | PASS |
| `SmallVectorTest/0.ResizeFillTest` | PASS |
| `SmallVectorTest/0.OverflowTest` | PASS |
| `SmallVectorTest/0.IterationTest` | PASS |
| `SmallVectorTest/0.SwapTest` | PASS |
| `SmallVectorTest/0.AppendTest` | PASS |
| `SmallVectorTest/0.AppendRepeatedTest` | PASS |
| `SmallVectorTest/0.AppendNonIterTest` | PASS |
| `SmallVectorTest/0.AppendRepeatedNonForwardIterator` | PASS |
| `SmallVectorTest/0.AppendSmallVector` | PASS |
| `SmallVectorTest/0.AssignTest` | PASS |
| `SmallVectorTest/0.AssignRangeTest` | PASS |
| `SmallVectorTest/0.AssignNonIterTest` | PASS |
| `SmallVectorTest/0.AssignSmallVector` | PASS |
| `SmallVectorTest/0.MoveAssignTest` | PASS |
| `SmallVectorTest/0.EraseTest` | PASS |
| `SmallVectorTest/0.EraseRangeTest` | PASS |
| `SmallVectorTest/0.InsertTest` | PASS |
| `SmallVectorTest/0.InsertCopy` | PASS |
| `SmallVectorTest/0.InsertRepeatedTest` | PASS |
| `SmallVectorTest/0.InsertRepeatedNonIterTest` | PASS |
| `SmallVectorTest/0.InsertRepeatedAtEndTest` | PASS |
| `SmallVectorTest/0.InsertRepeatedEmptyTest` | PASS |
| `SmallVectorTest/0.InsertRangeTest` | PASS |
| `SmallVectorTest/0.InsertRangeAtEndTest` | PASS |
| `SmallVectorTest/0.InsertEmptyRangeTest` | PASS |
| `SmallVectorTest/0.ComparisonTest` | PASS |
| `SmallVectorTest/0.ConstVectorTest` | PASS |
| `SmallVectorTest/0.DirectVectorTest` | PASS |
| `SmallVectorTest/0.IteratorTest` | PASS |
| `SmallVectorTest/1.ConstructorNonIterTest` | PASS |
| `SmallVectorTest/1.ConstructorIterTest` | PASS |
| `SmallVectorTest/1.EmptyVectorTest` | PASS |
| `SmallVectorTest/1.PushPopTest` | PASS |
| `SmallVectorTest/1.ClearTest` | PASS |
| `SmallVectorTest/1.ResizeShrinkTest` | PASS |
| `SmallVectorTest/1.ResizeGrowTest` | PASS |
| `SmallVectorTest/1.ResizeWithElementsTest` | PASS |
| `SmallVectorTest/1.ResizeFillTest` | PASS |
| `SmallVectorTest/1.OverflowTest` | PASS |
| `SmallVectorTest/1.IterationTest` | PASS |
| `SmallVectorTest/1.SwapTest` | PASS |
| `SmallVectorTest/1.AppendTest` | PASS |
| `SmallVectorTest/1.AppendRepeatedTest` | PASS |
| `SmallVectorTest/1.AppendNonIterTest` | PASS |
| `SmallVectorTest/1.AppendRepeatedNonForwardIterator` | PASS |
| `SmallVectorTest/1.AppendSmallVector` | PASS |
| `SmallVectorTest/1.AssignTest` | PASS |
| `SmallVectorTest/1.AssignRangeTest` | PASS |
| `SmallVectorTest/1.AssignNonIterTest` | PASS |
| `SmallVectorTest/1.AssignSmallVector` | PASS |
| `SmallVectorTest/1.MoveAssignTest` | PASS |
| `SmallVectorTest/1.EraseTest` | PASS |
| `SmallVectorTest/1.EraseRangeTest` | PASS |
| `SmallVectorTest/1.InsertTest` | PASS |
| `SmallVectorTest/1.InsertCopy` | PASS |
| `SmallVectorTest/1.InsertRepeatedTest` | PASS |
| `SmallVectorTest/1.InsertRepeatedNonIterTest` | PASS |
| `SmallVectorTest/1.InsertRepeatedAtEndTest` | PASS |
| `SmallVectorTest/1.InsertRepeatedEmptyTest` | PASS |
| `SmallVectorTest/1.InsertRangeTest` | PASS |
| `SmallVectorTest/1.InsertRangeAtEndTest` | PASS |
| `SmallVectorTest/1.InsertEmptyRangeTest` | PASS |
| `SmallVectorTest/1.ComparisonTest` | PASS |
| `SmallVectorTest/1.ConstVectorTest` | PASS |
| `SmallVectorTest/1.DirectVectorTest` | PASS |
| `SmallVectorTest/1.IteratorTest` | PASS |
| `SmallVectorTest/2.ConstructorNonIterTest` | PASS |
| `SmallVectorTest/2.ConstructorIterTest` | PASS |
| `SmallVectorTest/2.EmptyVectorTest` | PASS |
| `SmallVectorTest/2.PushPopTest` | PASS |
| `SmallVectorTest/2.ClearTest` | PASS |
| `SmallVectorTest/2.ResizeShrinkTest` | PASS |
| `SmallVectorTest/2.ResizeGrowTest` | PASS |
| `SmallVectorTest/2.ResizeWithElementsTest` | PASS |
| `SmallVectorTest/2.ResizeFillTest` | PASS |
| `SmallVectorTest/2.OverflowTest` | PASS |
| `SmallVectorTest/2.IterationTest` | PASS |
| `SmallVectorTest/2.SwapTest` | PASS |
| `SmallVectorTest/2.AppendTest` | PASS |
| `SmallVectorTest/2.AppendRepeatedTest` | PASS |
| `SmallVectorTest/2.AppendNonIterTest` | PASS |
| `SmallVectorTest/2.AppendRepeatedNonForwardIterator` | PASS |
| `SmallVectorTest/2.AppendSmallVector` | PASS |
| `SmallVectorTest/2.AssignTest` | PASS |
| `SmallVectorTest/2.AssignRangeTest` | PASS |
| `SmallVectorTest/2.AssignNonIterTest` | PASS |
| `SmallVectorTest/2.AssignSmallVector` | PASS |
| `SmallVectorTest/2.MoveAssignTest` | PASS |
| `SmallVectorTest/2.EraseTest` | PASS |
| `SmallVectorTest/2.EraseRangeTest` | PASS |
| `SmallVectorTest/2.InsertTest` | PASS |
| `SmallVectorTest/2.InsertCopy` | PASS |
| `SmallVectorTest/2.InsertRepeatedTest` | PASS |
| `SmallVectorTest/2.InsertRepeatedNonIterTest` | PASS |
| `SmallVectorTest/2.InsertRepeatedAtEndTest` | PASS |
| `SmallVectorTest/2.InsertRepeatedEmptyTest` | PASS |
| `SmallVectorTest/2.InsertRangeTest` | PASS |
| `SmallVectorTest/2.InsertRangeAtEndTest` | PASS |
| `SmallVectorTest/2.InsertEmptyRangeTest` | PASS |
| `SmallVectorTest/2.ComparisonTest` | PASS |
| `SmallVectorTest/2.ConstVectorTest` | PASS |
| `SmallVectorTest/2.DirectVectorTest` | PASS |
| `SmallVectorTest/2.IteratorTest` | PASS |
| `SmallVectorTest/3.ConstructorNonIterTest` | PASS |
| `SmallVectorTest/3.ConstructorIterTest` | PASS |
| `SmallVectorTest/3.EmptyVectorTest` | PASS |
| `SmallVectorTest/3.PushPopTest` | PASS |
| `SmallVectorTest/3.ClearTest` | PASS |
| `SmallVectorTest/3.ResizeShrinkTest` | PASS |
| `SmallVectorTest/3.ResizeGrowTest` | PASS |
| `SmallVectorTest/3.ResizeWithElementsTest` | PASS |
| `SmallVectorTest/3.ResizeFillTest` | PASS |
| `SmallVectorTest/3.OverflowTest` | PASS |
| `SmallVectorTest/3.IterationTest` | PASS |
| `SmallVectorTest/3.SwapTest` | PASS |
| `SmallVectorTest/3.AppendTest` | PASS |
| `SmallVectorTest/3.AppendRepeatedTest` | PASS |
| `SmallVectorTest/3.AppendNonIterTest` | PASS |
| `SmallVectorTest/3.AppendRepeatedNonForwardIterator` | PASS |
| `SmallVectorTest/3.AppendSmallVector` | PASS |
| `SmallVectorTest/3.AssignTest` | PASS |
| `SmallVectorTest/3.AssignRangeTest` | PASS |
| `SmallVectorTest/3.AssignNonIterTest` | PASS |
| `SmallVectorTest/3.AssignSmallVector` | PASS |
| `SmallVectorTest/3.MoveAssignTest` | PASS |
| `SmallVectorTest/3.EraseTest` | PASS |
| `SmallVectorTest/3.EraseRangeTest` | PASS |
| `SmallVectorTest/3.InsertTest` | PASS |
| `SmallVectorTest/3.InsertCopy` | PASS |
| `SmallVectorTest/3.InsertRepeatedTest` | PASS |
| `SmallVectorTest/3.InsertRepeatedNonIterTest` | PASS |
| `SmallVectorTest/3.InsertRepeatedAtEndTest` | PASS |
| `SmallVectorTest/3.InsertRepeatedEmptyTest` | PASS |
| `SmallVectorTest/3.InsertRangeTest` | PASS |
| `SmallVectorTest/3.InsertRangeAtEndTest` | PASS |
| `SmallVectorTest/3.InsertEmptyRangeTest` | PASS |
| `SmallVectorTest/3.ComparisonTest` | PASS |
| `SmallVectorTest/3.ConstVectorTest` | PASS |
| `SmallVectorTest/3.DirectVectorTest` | PASS |
| `SmallVectorTest/3.IteratorTest` | PASS |
| `SmallVectorTest/4.ConstructorNonIterTest` | PASS |
| `SmallVectorTest/4.ConstructorIterTest` | PASS |
| `SmallVectorTest/4.EmptyVectorTest` | PASS |
| `SmallVectorTest/4.PushPopTest` | PASS |
| `SmallVectorTest/4.ClearTest` | PASS |
| `SmallVectorTest/4.ResizeShrinkTest` | PASS |
| `SmallVectorTest/4.ResizeGrowTest` | PASS |
| `SmallVectorTest/4.ResizeWithElementsTest` | PASS |
| `SmallVectorTest/4.ResizeFillTest` | PASS |
| `SmallVectorTest/4.OverflowTest` | PASS |
| `SmallVectorTest/4.IterationTest` | PASS |
| `SmallVectorTest/4.SwapTest` | PASS |
| `SmallVectorTest/4.AppendTest` | PASS |
| `SmallVectorTest/4.AppendRepeatedTest` | PASS |
| `SmallVectorTest/4.AppendNonIterTest` | PASS |
| `SmallVectorTest/4.AppendRepeatedNonForwardIterator` | PASS |
| `SmallVectorTest/4.AppendSmallVector` | PASS |
| `SmallVectorTest/4.AssignTest` | PASS |
| `SmallVectorTest/4.AssignRangeTest` | PASS |
| `SmallVectorTest/4.AssignNonIterTest` | PASS |
| `SmallVectorTest/4.AssignSmallVector` | PASS |
| `SmallVectorTest/4.MoveAssignTest` | PASS |
| `SmallVectorTest/4.EraseTest` | PASS |
| `SmallVectorTest/4.EraseRangeTest` | PASS |
| `SmallVectorTest/4.InsertTest` | PASS |
| `SmallVectorTest/4.InsertCopy` | PASS |
| `SmallVectorTest/4.InsertRepeatedTest` | PASS |
| `SmallVectorTest/4.InsertRepeatedNonIterTest` | PASS |
| `SmallVectorTest/4.InsertRepeatedAtEndTest` | PASS |
| `SmallVectorTest/4.InsertRepeatedEmptyTest` | PASS |
| `SmallVectorTest/4.InsertRangeTest` | PASS |
| `SmallVectorTest/4.InsertRangeAtEndTest` | PASS |
| `SmallVectorTest/4.InsertEmptyRangeTest` | PASS |
| `SmallVectorTest/4.ComparisonTest` | PASS |
| `SmallVectorTest/4.ConstVectorTest` | PASS |
| `SmallVectorTest/4.DirectVectorTest` | PASS |
| `SmallVectorTest/4.IteratorTest` | PASS |
| `SmallVectorTest.ResizeForOverwrite` | PASS |
| `SmallVectorTest.MidInsert` | PASS |
| `SmallVectorTest.EmplaceBack` | PASS |
| `SmallVectorTest.DefaultInlinedElements` | PASS |
| `SmallVectorTest.InitializerList` | PASS |
| `DualSmallVectorsTest/0.MoveAssignment` | PASS |
| `DualSmallVectorsTest/1.MoveAssignment` | PASS |
| `DualSmallVectorsTest/2.MoveAssignment` | PASS |
| `DualSmallVectorsTest/3.MoveAssignment` | PASS |
| `SmallVectorCustomTest.NoAssignTest` | PASS |
| `SmallVectorReferenceInvalidationTest/0.PushBack` | PASS |
| `SmallVectorReferenceInvalidationTest/0.PushBackMoved` | PASS |
| `SmallVectorReferenceInvalidationTest/0.Resize` | PASS |
| `SmallVectorReferenceInvalidationTest/0.Append` | PASS |
| `SmallVectorReferenceInvalidationTest/0.AppendRange` | PASS |
| `SmallVectorReferenceInvalidationTest/0.Assign` | PASS |
| `SmallVectorReferenceInvalidationTest/0.AssignRange` | PASS |
| `SmallVectorReferenceInvalidationTest/0.Insert` | PASS |
| `SmallVectorReferenceInvalidationTest/0.InsertMoved` | PASS |
| `SmallVectorReferenceInvalidationTest/0.InsertN` | PASS |
| `SmallVectorReferenceInvalidationTest/0.InsertRange` | PASS |
| `SmallVectorReferenceInvalidationTest/0.EmplaceBack` | PASS |
| `SmallVectorReferenceInvalidationTest/1.PushBack` | PASS |
| `SmallVectorReferenceInvalidationTest/1.PushBackMoved` | PASS |
| `SmallVectorReferenceInvalidationTest/1.Resize` | PASS |
| `SmallVectorReferenceInvalidationTest/1.Append` | PASS |
| `SmallVectorReferenceInvalidationTest/1.AppendRange` | PASS |
| `SmallVectorReferenceInvalidationTest/1.Assign` | PASS |
| `SmallVectorReferenceInvalidationTest/1.AssignRange` | PASS |
| `SmallVectorReferenceInvalidationTest/1.Insert` | PASS |
| `SmallVectorReferenceInvalidationTest/1.InsertMoved` | PASS |
| `SmallVectorReferenceInvalidationTest/1.InsertN` | PASS |
| `SmallVectorReferenceInvalidationTest/1.InsertRange` | PASS |
| `SmallVectorReferenceInvalidationTest/1.EmplaceBack` | PASS |
| `SmallVectorInternalReferenceInvalidationTest/0.EmplaceBack` | PASS |
| `SmallVectorInternalReferenceInvalidationTest/1.EmplaceBack` | PASS |

<a id="on-74"></a>

## 74. c10_ssize_test · 4 cases · 2 passed, 2 skipped

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from ssizeTest
[ RUN      ] ssizeTest.size_t
[       OK ] ssizeTest.size_t (0 ms)
[ RUN      ] ssizeTest.size_t_overflow
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:33: Skipped
Only valid if assert is enabled.


[  SKIPPED ] ssizeTest.size_t_overflow (0 ms)
[ RUN      ] ssizeTest.small_container_promotes_to_ptrdiff_t
[       OK ] ssizeTest.small_container_promotes_to_ptrdiff_t (0 ms)
[ RUN      ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/c10/test/util/ssize_test.cpp:50: Skipped
Only valid in 64-bits.


[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform (0 ms)
[----------] 4 tests from ssizeTest (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
[  SKIPPED ] 2 tests, listed below:
[  SKIPPED ] ssizeTest.size_t_overflow
[  SKIPPED ] ssizeTest.promotes_to_64_bit_on_32_bit_platform
```

</details>

| Case | Result |
|---|---|
| `ssizeTest.size_t` | PASS |
| `ssizeTest.size_t_overflow` | SKIP |
| `ssizeTest.small_container_promotes_to_ptrdiff_t` | PASS |
| `ssizeTest.promotes_to_64_bit_on_32_bit_platform` | SKIP |

<a id="on-75"></a>

## 75. c10_string_util_test · 12 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 12 tests from 3 test suites.
[----------] Global test environment set-up.
[----------] 6 tests from StringUtilTest
[ RUN      ] StringUtilTest.testStrNarrowSingle
[       OK ] StringUtilTest.testStrNarrowSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingle
[       OK ] StringUtilTest.testStrWideSingle (0 ms)
[ RUN      ] StringUtilTest.testStrWideSingleMultibyte
[       OK ] StringUtilTest.testStrWideSingleMultibyte (0 ms)
[ RUN      ] StringUtilTest.testStrWideEmpty
[       OK ] StringUtilTest.testStrWideEmpty (0 ms)
[ RUN      ] StringUtilTest.testStrMulti
[       OK ] StringUtilTest.testStrMulti (0 ms)
[ RUN      ] StringUtilTest.testStrEnum
[       OK ] StringUtilTest.testStrEnum (0 ms)
[----------] 6 tests from StringUtilTest (0 ms total)

[----------] 2 tests from tryToTest
[ RUN      ] tryToTest.Int64T
[       OK ] tryToTest.Int64T (0 ms)
[ RUN      ] tryToTest.Double
[       OK ] tryToTest.Double (0 ms)
[----------] 2 tests from tryToTest (0 ms total)

[----------] 4 tests from SplitTest
[ RUN      ] SplitTest.NormalCase
[       OK ] SplitTest.NormalCase (0 ms)
[ RUN      ] SplitTest.EmptyString
[       OK ] SplitTest.EmptyString (0 ms)
[ RUN      ] SplitTest.NoDelimiter
[       OK ] SplitTest.NoDelimiter (0 ms)
[ RUN      ] SplitTest.ConsecutiveDelimiters
[       OK ] SplitTest.ConsecutiveDelimiters (0 ms)
[----------] 4 tests from SplitTest (0 ms total)

[----------] Global test environment tear-down
[==========] 12 tests from 3 test suites ran. (0 ms total)
[  PASSED  ] 12 tests.
```

</details>

| Case | Result |
|---|---|
| `StringUtilTest.testStrNarrowSingle` | PASS |
| `StringUtilTest.testStrWideSingle` | PASS |
| `StringUtilTest.testStrWideSingleMultibyte` | PASS |
| `StringUtilTest.testStrWideEmpty` | PASS |
| `StringUtilTest.testStrMulti` | PASS |
| `StringUtilTest.testStrEnum` | PASS |
| `tryToTest.Int64T` | PASS |
| `tryToTest.Double` | PASS |
| `SplitTest.NormalCase` | PASS |
| `SplitTest.EmptyString` | PASS |
| `SplitTest.NoDelimiter` | PASS |
| `SplitTest.ConsecutiveDelimiters` | PASS |

<a id="on-76"></a>

## 76. c10_string_view_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from StringViewTest
[ RUN      ] StringViewTest.TransparentStringHash
[       OK ] StringViewTest.TransparentStringHash (0 ms)
[----------] 1 test from StringViewTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `StringViewTest.TransparentStringHash` | PASS |

<a id="on-77"></a>

## 77. c10_tempfile_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from TempFileTest
[ RUN      ] TempFileTest.MatchesExpectedPattern
[       OK ] TempFileTest.MatchesExpectedPattern (0 ms)
[----------] 1 test from TempFileTest (0 ms total)

[----------] 1 test from TempDirTest
[ RUN      ] TempDirTest.tryMakeTempdir
[       OK ] TempDirTest.tryMakeTempdir (0 ms)
[----------] 1 test from TempDirTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `TempFileTest.MatchesExpectedPattern` | PASS |
| `TempDirTest.tryMakeTempdir` | PASS |

<a id="on-78"></a>

## 78. c10_typeid_test · 5 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 5 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 5 tests from TypeMetaTest
[ RUN      ] TypeMetaTest.TypeMetaStatic
[       OK ] TypeMetaTest.TypeMetaStatic (0 ms)
[ RUN      ] TypeMetaTest.Names
[       OK ] TypeMetaTest.Names (0 ms)
[ RUN      ] TypeMetaTest.TypeMeta
[       OK ] TypeMetaTest.TypeMeta (0 ms)
[ RUN      ] TypeMetaTest.CtorDtorAndCopy
[       OK ] TypeMetaTest.CtorDtorAndCopy (0 ms)
[ RUN      ] TypeMetaTest.Float16IsNotUint16
[       OK ] TypeMetaTest.Float16IsNotUint16 (0 ms)
[----------] 5 tests from TypeMetaTest (0 ms total)

[----------] Global test environment tear-down
[==========] 5 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 5 tests.
```

</details>

| Case | Result |
|---|---|
| `TypeMetaTest.TypeMetaStatic` | PASS |
| `TypeMetaTest.Names` | PASS |
| `TypeMetaTest.TypeMeta` | PASS |
| `TypeMetaTest.CtorDtorAndCopy` | PASS |
| `TypeMetaTest.Float16IsNotUint16` | PASS |

<a id="on-79"></a>

## 79. cpu_allocator_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from AllocatorTestCPU
[ RUN      ] AllocatorTestCPU.test_clone
[       OK ] AllocatorTestCPU.test_clone (1 ms)
[----------] 1 test from AllocatorTestCPU (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (1 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `AllocatorTestCPU.test_clone` | PASS |

<a id="on-80"></a>

## 80. cpu_generator_test · 16 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 16 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 16 tests from CPUGeneratorImpl
[ RUN      ] CPUGeneratorImpl.TestGeneratorDynamicCast
[       OK ] CPUGeneratorImpl.TestGeneratorDynamicCast (0 ms)
[ RUN      ] CPUGeneratorImpl.TestDefaultGenerator
[       OK ] CPUGeneratorImpl.TestDefaultGenerator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestCloning
[       OK ] CPUGeneratorImpl.TestCloning (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator
[       OK ] CPUGeneratorImpl.TestMultithreadingGetEngineOperator (0 ms)
[ RUN      ] CPUGeneratorImpl.TestGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed
[       OK ] CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed (0 ms)
[ RUN      ] CPUGeneratorImpl.TestRNGForking
[       OK ] CPUGeneratorImpl.TestRNGForking (11 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibility
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset1
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset1 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset2
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset2 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineOffset3
[       OK ] CPUGeneratorImpl.TestPhiloxEngineOffset3 (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineIndex
[       OK ] CPUGeneratorImpl.TestPhiloxEngineIndex (0 ms)
[ RUN      ] CPUGeneratorImpl.TestMT19937EngineReproducibility
[       OK ] CPUGeneratorImpl.TestMT19937EngineReproducibility (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN
[       OK ] CPUGeneratorImpl.TestPhiloxEngineSeedRandN (0 ms)
[ RUN      ] CPUGeneratorImpl.TestPhiloxDeterministic
[       OK ] CPUGeneratorImpl.TestPhiloxDeterministic (0 ms)
[----------] 16 tests from CPUGeneratorImpl (13 ms total)

[----------] Global test environment tear-down
[==========] 16 tests from 1 test suite ran. (13 ms total)
[  PASSED  ] 16 tests.
```

</details>

| Case | Result |
|---|---|
| `CPUGeneratorImpl.TestGeneratorDynamicCast` | PASS |
| `CPUGeneratorImpl.TestDefaultGenerator` | PASS |
| `CPUGeneratorImpl.TestCloning` | PASS |
| `CPUGeneratorImpl.TestMultithreadingGetEngineOperator` | PASS |
| `CPUGeneratorImpl.TestGetSetCurrentSeed` | PASS |
| `CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed` | PASS |
| `CPUGeneratorImpl.TestRNGForking` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineReproducibility` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineOffset1` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineOffset2` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineOffset3` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineIndex` | PASS |
| `CPUGeneratorImpl.TestMT19937EngineReproducibility` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN` | PASS |
| `CPUGeneratorImpl.TestPhiloxEngineSeedRandN` | PASS |
| `CPUGeneratorImpl.TestPhiloxDeterministic` | PASS |

<a id="on-81"></a>

## 81. cpu_profiling_allocator_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test
```

<details>
<summary>Command output · exit 0</summary>

```text
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from CPUAllocationPlanTest
[ RUN      ] CPUAllocationPlanTest.with_control_flow
[       OK ] CPUAllocationPlanTest.with_control_flow (114 ms)
[ RUN      ] CPUAllocationPlanTest.with_profiling_alloc
[       OK ] CPUAllocationPlanTest.with_profiling_alloc (116 ms)
[----------] 2 tests from CPUAllocationPlanTest (230 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (230 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `CPUAllocationPlanTest.with_control_flow` | PASS |
| `CPUAllocationPlanTest.with_profiling_alloc` | PASS |

<a id="on-82"></a>

## 82. cpu_rng_test · 22 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 22 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 22 tests from RNGTest
[ RUN      ] RNGTest.RandomFromTo
[       OK ] RNGTest.RandomFromTo (49 ms)
[ RUN      ] RNGTest.Random
[       OK ] RNGTest.Random (4 ms)
[ RUN      ] RNGTest.Random64bits
[       OK ] RNGTest.Random64bits (0 ms)
[ RUN      ] RNGTest.Normal
[       OK ] RNGTest.Normal (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor_out
[       OK ] RNGTest.Normal_float_Tensor_out (2 ms)
[ RUN      ] RNGTest.Normal_Tensor_float_out
[       OK ] RNGTest.Normal_Tensor_float_out (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor_out
[       OK ] RNGTest.Normal_Tensor_Tensor_out (0 ms)
[ RUN      ] RNGTest.Normal_float_Tensor
[       OK ] RNGTest.Normal_float_Tensor (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_float
[       OK ] RNGTest.Normal_Tensor_float (0 ms)
[ RUN      ] RNGTest.Normal_Tensor_Tensor
[       OK ] RNGTest.Normal_Tensor_Tensor (0 ms)
[ RUN      ] RNGTest.Uniform
[       OK ] RNGTest.Uniform (0 ms)
[ RUN      ] RNGTest.Cauchy
[       OK ] RNGTest.Cauchy (0 ms)
[ RUN      ] RNGTest.LogNormal
[       OK ] RNGTest.LogNormal (0 ms)
[ RUN      ] RNGTest.Geometric
[       OK ] RNGTest.Geometric (0 ms)
[ RUN      ] RNGTest.Exponential
[       OK ] RNGTest.Exponential (0 ms)
[ RUN      ] RNGTest.Bernoulli_Tensor
[       OK ] RNGTest.Bernoulli_Tensor (0 ms)
[ RUN      ] RNGTest.Bernoulli_scalar
[       OK ] RNGTest.Bernoulli_scalar (0 ms)
[ RUN      ] RNGTest.Bernoulli
[       OK ] RNGTest.Bernoulli (0 ms)
[ RUN      ] RNGTest.Bernoulli_2
[       OK ] RNGTest.Bernoulli_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_p
[       OK ] RNGTest.Bernoulli_p (0 ms)
[ RUN      ] RNGTest.Bernoulli_p_2
[       OK ] RNGTest.Bernoulli_p_2 (0 ms)
[ RUN      ] RNGTest.Bernoulli_out
[       OK ] RNGTest.Bernoulli_out (0 ms)
[----------] 22 tests from RNGTest (60 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 1 test suite ran. (60 ms total)
[  PASSED  ] 22 tests.
```

</details>

| Case | Result |
|---|---|
| `RNGTest.RandomFromTo` | PASS |
| `RNGTest.Random` | PASS |
| `RNGTest.Random64bits` | PASS |
| `RNGTest.Normal` | PASS |
| `RNGTest.Normal_float_Tensor_out` | PASS |
| `RNGTest.Normal_Tensor_float_out` | PASS |
| `RNGTest.Normal_Tensor_Tensor_out` | PASS |
| `RNGTest.Normal_float_Tensor` | PASS |
| `RNGTest.Normal_Tensor_float` | PASS |
| `RNGTest.Normal_Tensor_Tensor` | PASS |
| `RNGTest.Uniform` | PASS |
| `RNGTest.Cauchy` | PASS |
| `RNGTest.LogNormal` | PASS |
| `RNGTest.Geometric` | PASS |
| `RNGTest.Exponential` | PASS |
| `RNGTest.Bernoulli_Tensor` | PASS |
| `RNGTest.Bernoulli_scalar` | PASS |
| `RNGTest.Bernoulli` | PASS |
| `RNGTest.Bernoulli_2` | PASS |
| `RNGTest.Bernoulli_p` | PASS |
| `RNGTest.Bernoulli_p_2` | PASS |
| `RNGTest.Bernoulli_out` | PASS |

<a id="on-83"></a>

## 83. dlconvertor_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 2 tests from TestDlconvertor
[ RUN      ] TestDlconvertor.TestDlconvertor
[       OK ] TestDlconvertor.TestDlconvertor (1 ms)
[ RUN      ] TestDlconvertor.TestDlconvertorNoStrides
[       OK ] TestDlconvertor.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertor (1 ms total)

[----------] 2 tests from TestDlconvertorUnversioned
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertor
[       OK ] TestDlconvertorUnversioned.TestDlconvertor (0 ms)
[ RUN      ] TestDlconvertorUnversioned.TestDlconvertorNoStrides
[       OK ] TestDlconvertorUnversioned.TestDlconvertorNoStrides (0 ms)
[----------] 2 tests from TestDlconvertorUnversioned (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 2 test suites ran. (1 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `TestDlconvertor.TestDlconvertor` | PASS |
| `TestDlconvertor.TestDlconvertorNoStrides` | PASS |
| `TestDlconvertorUnversioned.TestDlconvertor` | PASS |
| `TestDlconvertorUnversioned.TestDlconvertorNoStrides` | PASS |

<a id="on-84"></a>

## 84. extension_backend_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from BackendExtensionTest
[ RUN      ] BackendExtensionTest.TestRegisterOp
[       OK ] BackendExtensionTest.TestRegisterOp (0 ms)
[----------] 1 test from BackendExtensionTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `BackendExtensionTest.TestRegisterOp` | PASS |

<a id="on-85"></a>

## 85. functional_test · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/functional_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 9 tests from FMapTest
[ RUN      ] FMapTest.RvalueVectorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorReusesStorageForSameType (0 ms)
[ RUN      ] FMapTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FMapTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[ RUN      ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue
[       OK ] FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue (0 ms)
[ RUN      ] FMapTest.RvalueVectorSupportsConstReferenceCallable
[       OK ] FMapTest.RvalueVectorSupportsConstReferenceCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackToLvalueCallable
[       OK ] FMapTest.RvalueVectorFallsBackToLvalueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorPrefersRvalueOverload
[       OK ] FMapTest.RvalueVectorPrefersRvalueOverload (0 ms)
[ RUN      ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable
[       OK ] FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorConsumesElements
[       OK ] FMapTest.RvalueVectorConstructorConsumesElements (0 ms)
[ RUN      ] FMapTest.RvalueVectorConstructorReusesStorageForSameType
[       OK ] FMapTest.RvalueVectorConstructorReusesStorageForSameType (0 ms)
[----------] 9 tests from FMapTest (0 ms total)

[----------] 4 tests from FilterTest
[ RUN      ] FilterTest.RvalueVectorReusesStorage
[       OK ] FilterTest.RvalueVectorReusesStorage (0 ms)
[ RUN      ] FilterTest.RvalueVectorSupportsMoveOnlyElements
[       OK ] FilterTest.RvalueVectorSupportsMoveOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements
[       OK ] FilterTest.RvalueVectorFallsBackForCopyOnlyElements (0 ms)
[ RUN      ] FilterTest.RvalueBoolVectorSupportsProxyReferences
[       OK ] FilterTest.RvalueBoolVectorSupportsProxyReferences (0 ms)
[----------] 4 tests from FilterTest (0 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `FMapTest.RvalueVectorReusesStorageForSameType` | PASS |
| `FMapTest.RvalueBoolVectorSupportsProxyReferences` | PASS |
| `FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue` | PASS |
| `FMapTest.RvalueVectorSupportsConstReferenceCallable` | PASS |
| `FMapTest.RvalueVectorFallsBackToLvalueCallable` | PASS |
| `FMapTest.RvalueVectorPrefersRvalueOverload` | PASS |
| `FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable` | PASS |
| `FMapTest.RvalueVectorConstructorConsumesElements` | PASS |
| `FMapTest.RvalueVectorConstructorReusesStorageForSameType` | PASS |
| `FilterTest.RvalueVectorReusesStorage` | PASS |
| `FilterTest.RvalueVectorSupportsMoveOnlyElements` | PASS |
| `FilterTest.RvalueVectorFallsBackForCopyOnlyElements` | PASS |
| `FilterTest.RvalueBoolVectorSupportsProxyReferences` | PASS |

<a id="on-86"></a>

## 86. half_test · 9 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/half_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 8 tests from TestHalf
[ RUN      ] TestHalf.Arithmetic
[       OK ] TestHalf.Arithmetic (0 ms)
[ RUN      ] TestHalf.Comparisons
[       OK ] TestHalf.Comparisons (0 ms)
[ RUN      ] TestHalf.Cast
[       OK ] TestHalf.Cast (0 ms)
[ RUN      ] TestHalf.Construction
[       OK ] TestHalf.Construction (0 ms)
[ RUN      ] TestHalf.Half2String
[       OK ] TestHalf.Half2String (0 ms)
[ RUN      ] TestHalf.HalfNumericLimits
[       OK ] TestHalf.HalfNumericLimits (0 ms)
[ RUN      ] TestHalf.CommonMath
[       OK ] TestHalf.CommonMath (0 ms)
[ RUN      ] TestHalf.ComplexHalf
[       OK ] TestHalf.ComplexHalf (0 ms)
[----------] 8 tests from TestHalf (0 ms total)

[----------] 1 test from TestBFloat16
[ RUN      ] TestBFloat16.BFloat16NumericLimits
[       OK ] TestBFloat16.BFloat16NumericLimits (0 ms)
[----------] 1 test from TestBFloat16 (0 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 9 tests.
```

</details>

| Case | Result |
|---|---|
| `TestHalf.Arithmetic` | PASS |
| `TestHalf.Comparisons` | PASS |
| `TestHalf.Cast` | PASS |
| `TestHalf.Construction` | PASS |
| `TestHalf.Half2String` | PASS |
| `TestHalf.HalfNumericLimits` | PASS |
| `TestHalf.CommonMath` | PASS |
| `TestHalf.ComplexHalf` | PASS |
| `TestBFloat16.BFloat16NumericLimits` | PASS |

<a id="on-87"></a>

## 87. index_kernel_utils_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from IndexerTest
[ RUN      ] IndexerTest.GathersExpectedElements
[       OK ] IndexerTest.GathersExpectedElements (0 ms)
[----------] 1 test from IndexerTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `IndexerTest.GathersExpectedElements` | PASS |

<a id="on-88"></a>

## 88. inline_container_test · FAIL · 13 passed

The suite received SIGSEGV in `LoadWithMultiThreadsWithAllocator`. All 13 individual cases passed.

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test
```

<details>
<summary>Command output · exit -11</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 4 test suites.
[----------] Global test environment set-up.
[----------] 4 tests from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (14 ms)
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator (0 ms)
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
```

</details>

### PyTorchStreamWriterAndReader.SaveAndLoad · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoad
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PyTorchStreamWriterAndReader.SaveAndLoad
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoad
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoad (0 ms)
[----------] 1 test from PyTorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### PyTorchStreamWriterAndReader.LoadWithMultiThreads · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreads
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PyTorchStreamWriterAndReader.LoadWithMultiThreads
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreads
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreads (15 ms)
[----------] 1 test from PyTorchStreamWriterAndReader (15 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (15 ms total)
[  PASSED  ] 1 test.
```

</details>

### PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator
[       OK ] PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator (0 ms)
[----------] 1 test from PyTorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PyTorchStreamWriterAndReader
[ RUN      ] PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator
[       OK ] PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator (16 ms)
[----------] 1 test from PyTorchStreamWriterAndReader (16 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (16 ms total)
[  PASSED  ] 1 test.
```

</details>

### PytorchStreamWriterAndReader.GetNonexistentRecordThrows · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.GetNonexistentRecordThrows
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PytorchStreamWriterAndReader.GetNonexistentRecordThrows
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PytorchStreamWriterAndReader
[ RUN      ] PytorchStreamWriterAndReader.GetNonexistentRecordThrows
[       OK ] PytorchStreamWriterAndReader.GetNonexistentRecordThrows (13 ms)
[----------] 1 test from PytorchStreamWriterAndReader (13 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (13 ms total)
[  PASSED  ] 1 test.
```

</details>

### PytorchStreamWriterAndReader.SkipDebugRecords · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.SkipDebugRecords
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PytorchStreamWriterAndReader.SkipDebugRecords
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PytorchStreamWriterAndReader
[ RUN      ] PytorchStreamWriterAndReader.SkipDebugRecords
[       OK ] PytorchStreamWriterAndReader.SkipDebugRecords (0 ms)
[----------] 1 test from PytorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### PytorchStreamWriterAndReader.ValidSerializationId · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.ValidSerializationId
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PytorchStreamWriterAndReader.ValidSerializationId
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PytorchStreamWriterAndReader
[ RUN      ] PytorchStreamWriterAndReader.ValidSerializationId
[       OK ] PytorchStreamWriterAndReader.ValidSerializationId (0 ms)
[----------] 1 test from PytorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PytorchStreamWriterAndReader
[ RUN      ] PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords
[       OK ] PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords (0 ms)
[----------] 1 test from PytorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### PytorchStreamWriterAndReader.LogAPIUsageMetadata · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.LogAPIUsageMetadata
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = PytorchStreamWriterAndReader.LogAPIUsageMetadata
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PytorchStreamWriterAndReader
[ RUN      ] PytorchStreamWriterAndReader.LogAPIUsageMetadata
[       OK ] PytorchStreamWriterAndReader.LogAPIUsageMetadata (0 ms)
[----------] 1 test from PytorchStreamWriterAndReader (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### MemoryReadAdapterTest.ClampsReadsToBufferSize · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=MemoryReadAdapterTest.ClampsReadsToBufferSize
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = MemoryReadAdapterTest.ClampsReadsToBufferSize
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from MemoryReadAdapterTest
[ RUN      ] MemoryReadAdapterTest.ClampsReadsToBufferSize
[       OK ] MemoryReadAdapterTest.ClampsReadsToBufferSize (0 ms)
[----------] 1 test from MemoryReadAdapterTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0 · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest
[ RUN      ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0
[       OK ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0 (0 ms)
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1 · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest
[ RUN      ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1
[       OK ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1 (0 ms)
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

### ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2 · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
Note: Google Test filter = ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest
[ RUN      ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2
[       OK ] ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2 (0 ms)
[----------] 1 test from ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

<a id="on-89"></a>

## 89. ivalue_test · 41 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 41 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 37 tests from IValueTest
[ RUN      ] IValueTest.Basic
[       OK ] IValueTest.Basic (1 ms)
[ RUN      ] IValueTest.BasicStorage
[       OK ] IValueTest.BasicStorage (0 ms)
[ RUN      ] IValueTest.ComplexDict
[       OK ] IValueTest.ComplexDict (0 ms)
[ RUN      ] IValueTest.Swap
[       OK ] IValueTest.Swap (0 ms)
[ RUN      ] IValueTest.CopyConstruct
[       OK ] IValueTest.CopyConstruct (0 ms)
[ RUN      ] IValueTest.MoveConstruct
[       OK ] IValueTest.MoveConstruct (0 ms)
[ RUN      ] IValueTest.CopyAssign
[       OK ] IValueTest.CopyAssign (0 ms)
[ RUN      ] IValueTest.MoveAssign
[       OK ] IValueTest.MoveAssign (0 ms)
[ RUN      ] IValueTest.Tuple
[       OK ] IValueTest.Tuple (0 ms)
[ RUN      ] IValueTest.unsafeRemoveAttr
[       OK ] IValueTest.unsafeRemoveAttr (0 ms)
[ RUN      ] IValueTest.TuplePrint
[       OK ] IValueTest.TuplePrint (0 ms)
[ RUN      ] IValueTest.ComplexIValuePrint
[       OK ] IValueTest.ComplexIValuePrint (0 ms)
[ RUN      ] IValueTest.Complex
[       OK ] IValueTest.Complex (0 ms)
[ RUN      ] IValueTest.BasicFuture
[       OK ] IValueTest.BasicFuture (0 ms)
[ RUN      ] IValueTest.FutureCallbacks
[       OK ] IValueTest.FutureCallbacks (0 ms)
[ RUN      ] IValueTest.FutureExceptions
[       OK ] IValueTest.FutureExceptions (0 ms)
[ RUN      ] IValueTest.FutureSetError
[       OK ] IValueTest.FutureSetError (0 ms)
[ RUN      ] IValueTest.ValueEquality
[       OK ] IValueTest.ValueEquality (0 ms)
[ RUN      ] IValueTest.TensorEquality
[       OK ] IValueTest.TensorEquality (0 ms)
[ RUN      ] IValueTest.ListEquality
[       OK ] IValueTest.ListEquality (0 ms)
[ RUN      ] IValueTest.DictEquality
[       OK ] IValueTest.DictEquality (0 ms)
[ RUN      ] IValueTest.DictEqualityDifferentOrder
[       OK ] IValueTest.DictEqualityDifferentOrder (0 ms)
[ RUN      ] IValueTest.ListNestedEquality
[       OK ] IValueTest.ListNestedEquality (0 ms)
[ RUN      ] IValueTest.StreamEquality
[       OK ] IValueTest.StreamEquality (0 ms)
[ RUN      ] IValueTest.EnumEquality
[       OK ] IValueTest.EnumEquality (0 ms)
[ RUN      ] IValueTest.isPtrType
[       OK ] IValueTest.isPtrType (0 ms)
[ RUN      ] IValueTest.isAliasOf
[       OK ] IValueTest.isAliasOf (0 ms)
[ RUN      ] IValueTest.toSymIntList
[       OK ] IValueTest.toSymIntList (0 ms)
[ RUN      ] IValueTest.toSymIntListTemplate
[       OK ] IValueTest.toSymIntListTemplate (0 ms)
[ RUN      ] IValueTest.toSymIntVector
[       OK ] IValueTest.toSymIntVector (0 ms)
[ RUN      ] IValueTest.internalToPointer
[       OK ] IValueTest.internalToPointer (0 ms)
[ RUN      ] IValueTest.IdentityComparisonAndHashing
[       OK ] IValueTest.IdentityComparisonAndHashing (0 ms)
[ RUN      ] IValueTest.IdentityAndHashing_SparseCOO
[       OK ] IValueTest.IdentityAndHashing_SparseCOO (3 ms)
[ RUN      ] IValueTest.getSubValues
[       OK ] IValueTest.getSubValues (0 ms)
[ RUN      ] IValueTest.ScalarBool
[       OK ] IValueTest.ScalarBool (0 ms)
[ RUN      ] IValueTest.ToWeakAndBack
[       OK ] IValueTest.ToWeakAndBack (0 ms)
[ RUN      ] IValueTest.UseCountCornerCases
[       OK ] IValueTest.UseCountCornerCases (0 ms)
[----------] 37 tests from IValueTest (7 ms total)

[----------] 4 tests from TupleElementsTest
[ RUN      ] TupleElementsTest.Basic
[       OK ] TupleElementsTest.Basic (0 ms)
[ RUN      ] TupleElementsTest.Resize
[       OK ] TupleElementsTest.Resize (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveConstruct
[       OK ] TupleElementsTest.CopyAndMoveConstruct (0 ms)
[ RUN      ] TupleElementsTest.CopyAndMoveAssign
[       OK ] TupleElementsTest.CopyAndMoveAssign (0 ms)
[----------] 4 tests from TupleElementsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 41 tests from 2 test suites ran. (8 ms total)
[  PASSED  ] 41 tests.
```

</details>

| Case | Result |
|---|---|
| `IValueTest.Basic` | PASS |
| `IValueTest.BasicStorage` | PASS |
| `IValueTest.ComplexDict` | PASS |
| `IValueTest.Swap` | PASS |
| `IValueTest.CopyConstruct` | PASS |
| `IValueTest.MoveConstruct` | PASS |
| `IValueTest.CopyAssign` | PASS |
| `IValueTest.MoveAssign` | PASS |
| `IValueTest.Tuple` | PASS |
| `IValueTest.unsafeRemoveAttr` | PASS |
| `IValueTest.TuplePrint` | PASS |
| `IValueTest.ComplexIValuePrint` | PASS |
| `IValueTest.Complex` | PASS |
| `IValueTest.BasicFuture` | PASS |
| `IValueTest.FutureCallbacks` | PASS |
| `IValueTest.FutureExceptions` | PASS |
| `IValueTest.FutureSetError` | PASS |
| `IValueTest.ValueEquality` | PASS |
| `IValueTest.TensorEquality` | PASS |
| `IValueTest.ListEquality` | PASS |
| `IValueTest.DictEquality` | PASS |
| `IValueTest.DictEqualityDifferentOrder` | PASS |
| `IValueTest.ListNestedEquality` | PASS |
| `IValueTest.StreamEquality` | PASS |
| `IValueTest.EnumEquality` | PASS |
| `IValueTest.isPtrType` | PASS |
| `IValueTest.isAliasOf` | PASS |
| `IValueTest.toSymIntList` | PASS |
| `IValueTest.toSymIntListTemplate` | PASS |
| `IValueTest.toSymIntVector` | PASS |
| `IValueTest.internalToPointer` | PASS |
| `IValueTest.IdentityComparisonAndHashing` | PASS |
| `IValueTest.IdentityAndHashing_SparseCOO` | PASS |
| `IValueTest.getSubValues` | PASS |
| `IValueTest.ScalarBool` | PASS |
| `IValueTest.ToWeakAndBack` | PASS |
| `IValueTest.UseCountCornerCases` | PASS |
| `TupleElementsTest.Basic` | PASS |
| `TupleElementsTest.Resize` | PASS |
| `TupleElementsTest.CopyAndMoveConstruct` | PASS |
| `TupleElementsTest.CopyAndMoveAssign` | PASS |

<a id="on-90"></a>

## 90. kernel_function_legacy_test · 48 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyFunctionBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
[  PASSED  ] 48 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails` | PASS |

<a id="on-91"></a>

## 91. kernel_function_test · 37 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 37 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestFunctionBasedKernel (62 ms total)

[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel
[ RUN      ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[----------] 1 test from NewOperatorRegistrationTestFunctionBasedKernel (1 ms total)

[----------] Global test environment tear-down
[==========] 37 tests from 2 test suites ran. (64 ms total)
[  PASSED  ] 37 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails` | PASS |
| `NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore` | PASS |

<a id="on-92"></a>

## 92. kernel_lambda_legacy_test · 48 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 48 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (11 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (18 ms)
[ RUN      ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (13 ms)
[----------] 48 tests from OperatorRegistrationTestLegacyLambdaBasedKernel (77 ms total)

[----------] Global test environment tear-down
[==========] 48 tests from 1 test suite ran. (77 ms total)
[  PASSED  ] 48 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails` | PASS |

<a id="on-93"></a>

## 93. kernel_lambda_test · 36 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 36 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (9 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (5 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 36 tests from OperatorRegistrationTestLambdaBasedKernel (63 ms total)

[----------] Global test environment tear-down
[==========] 36 tests from 1 test suite ran. (63 ms total)
[  PASSED  ] 36 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails` | PASS |

<a id="on-94"></a>

## 94. kernel_stackbased_test · 9 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore (1 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed
[       OK ] OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels (27 ms)
[----------] 9 tests from OperatorRegistrationTestStackBasedKernel (34 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (34 ms total)
[  PASSED  ] 9 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel` | PASS |
| `OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels` | PASS |

<a id="on-95"></a>

## 95. lazy_tensor_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 1 test from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[----------] 1 test from XlaTensorTest (0 ms total)

[----------] 1 test from LazyTensorTest
[ RUN      ] LazyTensorTest.TestNoStorage
[       OK ] LazyTensorTest.TestNoStorage (0 ms)
[----------] 1 test from LazyTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 2 test suites ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `XlaTensorTest.TestNoStorage` | PASS |
| `LazyTensorTest.TestNoStorage` | PASS |

<a id="on-96"></a>

## 96. legacy_vmap_test · 23 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 23 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 23 tests from VmapTest
[ RUN      ] VmapTest.TestBatchedTensor
[       OK ] VmapTest.TestBatchedTensor (1 ms)
[ RUN      ] VmapTest.TestBatchedTensorMaxLevel
[       OK ] VmapTest.TestBatchedTensorMaxLevel (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorActualDim
[       OK ] VmapTest.TestBatchedTensorActualDim (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransform
[       OK ] VmapTest.TestMultiBatchVmapTransform (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDim
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDim (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalDims
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalDims (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical
[       OK ] VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSum
[       OK ] VmapTest.TestBatchedTensorSum (0 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedBatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedBatched (2 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestBroadcastingVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestBroadcastingVmapTransformMaxLevels
[       OK ] VmapTest.TestBroadcastingVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorMul
[       OK ] VmapTest.TestBatchedTensorMul (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSize
[       OK ] VmapTest.TestBatchedTensorSize (0 ms)
[ RUN      ] VmapTest.TestVmapPhysicalViewGetPhysicalShape
[       OK ] VmapTest.TestVmapPhysicalViewGetPhysicalShape (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorExpand
[       OK ] VmapTest.TestBatchedTensorExpand (1 ms)
[ RUN      ] VmapTest.TestBatchedTensorUnsqueeze
[       OK ] VmapTest.TestBatchedTensorUnsqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorSqueeze
[       OK ] VmapTest.TestBatchedTensorSqueeze (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorTranspose
[       OK ] VmapTest.TestBatchedTensorTranspose (0 ms)
[ RUN      ] VmapTest.TestBatchedTensorPermute
[       OK ] VmapTest.TestBatchedTensorPermute (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedBatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedBatched (3 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched
[       OK ] VmapTest.TestMultiBatchVmapTransformBatchedUnbatched (1 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMaxLevels
[       OK ] VmapTest.TestMultiBatchVmapTransformMaxLevels (0 ms)
[ RUN      ] VmapTest.TestMultiBatchVmapTransformMultipleTensors
[       OK ] VmapTest.TestMultiBatchVmapTransformMultipleTensors (1 ms)
[----------] 23 tests from VmapTest (22 ms total)

[----------] Global test environment tear-down
[==========] 23 tests from 1 test suite ran. (22 ms total)
[  PASSED  ] 23 tests.
```

</details>

| Case | Result |
|---|---|
| `VmapTest.TestBatchedTensor` | PASS |
| `VmapTest.TestBatchedTensorMaxLevel` | PASS |
| `VmapTest.TestBatchedTensorActualDim` | PASS |
| `VmapTest.TestMultiBatchVmapTransform` | PASS |
| `VmapTest.TestVmapPhysicalViewGetPhysicalDim` | PASS |
| `VmapTest.TestVmapPhysicalViewGetPhysicalDims` | PASS |
| `VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical` | PASS |
| `VmapTest.TestBatchedTensorSum` | PASS |
| `VmapTest.TestBroadcastingVmapTransformBatchedBatched` | PASS |
| `VmapTest.TestBroadcastingVmapTransformBatchedUnbatched` | PASS |
| `VmapTest.TestBroadcastingVmapTransformMaxLevels` | PASS |
| `VmapTest.TestBatchedTensorMul` | PASS |
| `VmapTest.TestBatchedTensorSize` | PASS |
| `VmapTest.TestVmapPhysicalViewGetPhysicalShape` | PASS |
| `VmapTest.TestBatchedTensorExpand` | PASS |
| `VmapTest.TestBatchedTensorUnsqueeze` | PASS |
| `VmapTest.TestBatchedTensorSqueeze` | PASS |
| `VmapTest.TestBatchedTensorTranspose` | PASS |
| `VmapTest.TestBatchedTensorPermute` | PASS |
| `VmapTest.TestMultiBatchVmapTransformBatchedBatched` | PASS |
| `VmapTest.TestMultiBatchVmapTransformBatchedUnbatched` | PASS |
| `VmapTest.TestMultiBatchVmapTransformMaxLevels` | PASS |
| `VmapTest.TestMultiBatchVmapTransformMultipleTensors` | PASS |

<a id="on-97"></a>

## 97. make_boxed_from_unboxed_functor_test · 39 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 39 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema (0 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails (10 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails (4 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails (17 ms)
[ RUN      ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails
[       OK ] OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails (12 ms)
[----------] 39 tests from OperatorRegistrationTestFunctorBasedKernel (62 ms total)

[----------] Global test environment tear-down
[==========] 39 tests from 1 test suite ran. (62 ms total)
[  PASSED  ] 39 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails` | PASS |
| `OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails` | PASS |

<a id="on-98"></a>

## 98. math_kernel_test · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MathKernelTest
[ RUN      ] MathKernelTest.NativeGroupNorm
[       OK ] MathKernelTest.NativeGroupNorm (7 ms)
[ RUN      ] MathKernelTest.NativeLayerNorm
[       OK ] MathKernelTest.NativeLayerNorm (4 ms)
[ RUN      ] MathKernelTest.Addr
[       OK ] MathKernelTest.Addr (1 ms)
[ RUN      ] MathKernelTest.SiluBackward
[       OK ] MathKernelTest.SiluBackward (0 ms)
[ RUN      ] MathKernelTest.MishBackward
[       OK ] MathKernelTest.MishBackward (0 ms)
[ RUN      ] MathKernelTest.Bmm
[       OK ] MathKernelTest.Bmm (1 ms)
[----------] 6 tests from MathKernelTest (15 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (15 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `MathKernelTest.NativeGroupNorm` | PASS |
| `MathKernelTest.NativeLayerNorm` | PASS |
| `MathKernelTest.Addr` | PASS |
| `MathKernelTest.SiluBackward` | PASS |
| `MathKernelTest.MishBackward` | PASS |
| `MathKernelTest.Bmm` | PASS |

<a id="on-99"></a>

## 99. memory_format_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from MemoryFormatTest
[ RUN      ] MemoryFormatTest.SetMemoryFormat
[       OK ] MemoryFormatTest.SetMemoryFormat (1 ms)
[ RUN      ] MemoryFormatTest.TransposeMemoryFormat
[       OK ] MemoryFormatTest.TransposeMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceStepTwoMemoryFormat
[       OK ] MemoryFormatTest.SliceStepTwoMemoryFormat (0 ms)
[ RUN      ] MemoryFormatTest.SliceFirstMemoryFormat
[       OK ] MemoryFormatTest.SliceFirstMemoryFormat (0 ms)
[----------] 4 tests from MemoryFormatTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `MemoryFormatTest.SetMemoryFormat` | PASS |
| `MemoryFormatTest.TransposeMemoryFormat` | PASS |
| `MemoryFormatTest.SliceStepTwoMemoryFormat` | PASS |
| `MemoryFormatTest.SliceFirstMemoryFormat` | PASS |

<a id="on-100"></a>

## 100. memory_overlapping_test · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from MemoryOverlapTest
[ RUN      ] MemoryOverlapTest.TensorExpanded
[       OK ] MemoryOverlapTest.TensorExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.ScalarExpanded
[       OK ] MemoryOverlapTest.ScalarExpanded (0 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousTensor
[       OK ] MemoryOverlapTest.NonContiguousTensor (1 ms)
[ RUN      ] MemoryOverlapTest.NonContiguousExpandedTensor
[       OK ] MemoryOverlapTest.NonContiguousExpandedTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousTensor
[       OK ] MemoryOverlapTest.ContiguousTensor (0 ms)
[ RUN      ] MemoryOverlapTest.ContiguousExpandedTensor
[       OK ] MemoryOverlapTest.ContiguousExpandedTensor (0 ms)
[----------] 6 tests from MemoryOverlapTest (1 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `MemoryOverlapTest.TensorExpanded` | PASS |
| `MemoryOverlapTest.ScalarExpanded` | PASS |
| `MemoryOverlapTest.NonContiguousTensor` | PASS |
| `MemoryOverlapTest.NonContiguousExpandedTensor` | PASS |
| `MemoryOverlapTest.ContiguousTensor` | PASS |
| `MemoryOverlapTest.ContiguousExpandedTensor` | PASS |

<a id="on-101"></a>

## 101. mobile_memory_cleanup · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

</details>

<a id="on-102"></a>

## 102. native_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/native_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from TestNative
[ RUN      ] TestNative.NativeTestCPU
[W1220 13:59:25.246940297 TensorCompare.cpp:691] Warning: where received a uint8 condition tensor. This behavior is deprecated and will be removed in a future version of PyTorch. Use a boolean condition instead. (function operator())
[       OK ] TestNative.NativeTestCPU (9 ms)
[ RUN      ] TestNative.NativeTestGPU
[       OK ] TestNative.NativeTestGPU (0 ms)
[----------] 2 tests from TestNative (9 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (9 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `TestNative.NativeTestCPU` | PASS |
| `TestNative.NativeTestGPU` | PASS |

<a id="on-103"></a>

## 103. op_allowlist_test · PASS

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
This test program does NOT link in any test case. Please make sure this is intended.
[==========] Running 0 tests from 0 test suites.
[==========] 0 tests from 0 test suites ran. (0 ms total)
[  PASSED  ] 0 tests.
```

</details>

<a id="on-104"></a>

## 104. op_registration_test · 79 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 79 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 51 tests from OperatorRegistrationTest
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails
[       OK ] OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel
[       OK ] OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema (1 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithoutSchema_thenFails
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithoutSchema_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernels_whenRunningOutOfScope_thenSchemaIsGone
[       OK ] OperatorRegistrationTest.givenOpWithoutKernels_whenRunningOutOfScope_thenSchemaIsGone (0 ms)
[ RUN      ] OperatorRegistrationTest.givenOpWithoutKernelsWithoutTensorInputs_whenRegistering_thenRegisters
[       OK ] OperatorRegistrationTest.givenOpWithoutKernelsWithoutTensorInputs_whenRegistering_thenRegisters (0 ms)
[ RUN      ] OperatorRegistrationTest.givenMultipleKernelsWithSameDispatchKey_whenRegisteringInSameOpCall_thenFails
[       OK ] OperatorRegistrationTest.givenMultipleKernelsWithSameDispatchKey_whenRegisteringInSameOpCall_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.givenMultipleCatchallKernels_whenRegisteringInSameOpCall_thenFails
[       OK ] OperatorRegistrationTest.givenMultipleCatchallKernels_whenRegisteringInSameOpCall_thenFails (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringCPUTensorType_thenCanOnlyCallUnboxedWithCPUDispatchKey
[       OK ] OperatorRegistrationTest.whenRegisteringCPUTensorType_thenCanOnlyCallUnboxedWithCPUDispatchKey (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMultipleKernelsInSameOpCallAndCalling_thenCallsCorrectKernel
[       OK ] OperatorRegistrationTest.whenRegisteringMultipleKernelsInSameOpCallAndCalling_thenCallsCorrectKernel (3 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndNoneCanInferSchema_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndNoneCanInferSchema_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndNoneCanInferSchema_thenSucceeds
[       OK ] OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndNoneCanInferSchema_thenSucceeds (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndOnlyOneCanInferSchema_thenSucceeds
[       OK ] OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndOnlyOneCanInferSchema_thenSucceeds (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndOnlyOneCanInferSchema_thenSucceeds
[       OK ] OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndOnlyOneCanInferSchema_thenSucceeds (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringMismatchingKernelsInSameOpCall_thenFails
[       OK ] OperatorRegistrationTest.whenRegisteringMismatchingKernelsInSameOpCall_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernel_thenCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernel_thenCanBeCalled (16 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelForWrongBackend_thenCannotBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelForWrongBackend_thenCannotBeCalled (18 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenRegularKernelCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenRegularKernelCanBeCalled (17 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenFallbackKernelCanBeCalled
[       OK ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenFallbackKernelCanBeCalled (16 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForSameBackend_thenCallsRegularKernel
[       OK ] OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForSameBackend_thenCallsRegularKernel (16 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringAutogradKernel_thenCanCallAutogradKernel
[       OK ] OperatorRegistrationTest.whenRegisteringAutogradKernel_thenCanCallAutogradKernel (2 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallAutogradKernel
[       OK ] OperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallAutogradKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisteringAutogradKernelWithCatchAllKernel_thenCanCallCatchallKernel
[       OK ] OperatorRegistrationTest.whenRegisteringAutogradKernelWithCatchAllKernel_thenCanCallCatchallKernel (0 ms)
[ RUN      ] OperatorRegistrationTest.AutogradBackendOverridesAutogradKernel
[       OK ] OperatorRegistrationTest.AutogradBackendOverridesAutogradKernel (2 ms)
[ RUN      ] OperatorRegistrationTest.AutogradXLAOverridesAutogradKernel
[       OK ] OperatorRegistrationTest.AutogradXLAOverridesAutogradKernel (2 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisterWithXLAKernelAndCatchAll_AutogradXLAIsNotFilled
[       OK ] OperatorRegistrationTest.whenRegisterWithXLAKernelAndCatchAll_AutogradXLAIsNotFilled (1 ms)
[ RUN      ] OperatorRegistrationTest.whenRegisterWithLazyKernelAndCatchAll_AutogradLazyIsNotFilled
[       OK ] OperatorRegistrationTest.whenRegisterWithLazyKernelAndCatchAll_AutogradLazyIsNotFilled (1 ms)
[ RUN      ] OperatorRegistrationTest.whenregisteringwithinvalidoverloadname
[       OK ] OperatorRegistrationTest.whenregisteringwithinvalidoverloadname (1 ms)
[ RUN      ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringCatchAllAndBackendWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringCatchAllAndBackendWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringBackendAndCatchAllWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenLambdaKernel_whenRegisteringBackendAndCatchAllWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenLambdaKernel_whenAccessingWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenLambdaKernel_whenAccessingWithMismatchingCppSignatures_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.givenLambdaKernel_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenLambdaKernel_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenTorchLibrary_whenRegisteringWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenTorchLibrary_whenRegisteringWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.givenTorchLibrary_whenAccessingWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenTorchLibrary_whenAccessingWithMismatchingCppSignatures_thenFails (1 ms)
[ RUN      ] OperatorRegistrationTest.givenTorchLibrary_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails
[       OK ] OperatorRegistrationTest.givenTorchLibrary_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails (2 ms)
[ RUN      ] OperatorRegistrationTest.testAvailableArgTypes
[       OK ] OperatorRegistrationTest.testAvailableArgTypes (224 ms)
[ RUN      ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_call_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_call_redispatchesToLowerPriorityKernels (0 ms)
[ RUN      ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_callBoxed_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_callBoxed_redispatchesToLowerPriorityKernels (0 ms)
[ RUN      ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_mixedCallingConventions_redispatchesToLowerPriorityKernels
[       OK ] OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_mixedCallingConventions_redispatchesToLowerPriorityKernels (0 ms)
[ RUN      ] OperatorRegistrationTest.getRegistrationsForDispatchKey
[       OK ] OperatorRegistrationTest.getRegistrationsForDispatchKey (106 ms)
[ RUN      ] OperatorRegistrationTest.TestSymNonSymCompatibility
[       OK ] OperatorRegistrationTest.TestSymNonSymCompatibility (2 ms)
[ RUN      ] OperatorRegistrationTest.TestSymSymCompatibility
[       OK ] OperatorRegistrationTest.TestSymSymCompatibility (0 ms)
[ RUN      ] OperatorRegistrationTest.TestSymSymRefCompatibility
[       OK ] OperatorRegistrationTest.TestSymSymRefCompatibility (2 ms)
[----------] 51 tests from OperatorRegistrationTest (483 ms total)

[----------] 28 tests from NewOperatorRegistrationTest
[ RUN      ] NewOperatorRegistrationTest.erroroutwithinvalidoverloadname
[       OK ] NewOperatorRegistrationTest.erroroutwithinvalidoverloadname (2 ms)
[ RUN      ] NewOperatorRegistrationTest.testBasics
[       OK ] NewOperatorRegistrationTest.testBasics (2 ms)
[ RUN      ] NewOperatorRegistrationTest.importTopLevel
[       OK ] NewOperatorRegistrationTest.importTopLevel (1 ms)
[ RUN      ] NewOperatorRegistrationTest.overload
[       OK ] NewOperatorRegistrationTest.overload (0 ms)
[ RUN      ] NewOperatorRegistrationTest.importNamespace
[       OK ] NewOperatorRegistrationTest.importNamespace (2 ms)
[ RUN      ] NewOperatorRegistrationTest.schema
[       OK ] NewOperatorRegistrationTest.schema (1 ms)
[ RUN      ] NewOperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndCatchallKernelForSameBackend_thenCallsFallbackKernel
[       OK ] NewOperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndCatchallKernelForSameBackend_thenCallsFallbackKernel (17 ms)
[ RUN      ] NewOperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallRegularKernel
[       OK ] NewOperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallRegularKernel (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel
[W1220 13:59:28.924815340 OperatorEntry.cpp:215] Warning: Warning only once for all operators,  other operators may also be overridden.
  Overriding a previously registered kernel for the same operator and the same dispatch key
  operator: test::fn(Tensor _0) -> Tensor _0
    registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
  dispatch key: (catch all)
  previous kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456
       new kernel: registered at /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/aten/src/ATen/core/op_registration/op_registration_test.cpp:1456 (function operator())
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel
[       OK ] NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel (0 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatch
[       OK ] NewOperatorRegistrationTest.dispatch (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchAutogradPrecedence
[       OK ] NewOperatorRegistrationTest.dispatchAutogradPrecedence (0 ms)
[ RUN      ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther
[       OK ] NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultipleTensors
[       OK ] NewOperatorRegistrationTest.dispatchMultipleTensors (13 ms)
[ RUN      ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite
[       OK ] NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite (1 ms)
[ RUN      ] NewOperatorRegistrationTest.dispatchMultiple
[       OK ] NewOperatorRegistrationTest.dispatchMultiple (0 ms)
[ RUN      ] NewOperatorRegistrationTest.fallback
[       OK ] NewOperatorRegistrationTest.fallback (16 ms)
[ RUN      ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU
[       OK ] NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU (1 ms)
[ RUN      ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError
[       OK ] NewOperatorRegistrationTest.TorchLibraryTwiceIsError (1 ms)
[ RUN      ] NewOperatorRegistrationTest.CppFunction
[       OK ] NewOperatorRegistrationTest.CppFunction (3 ms)
[ RUN      ] NewOperatorRegistrationTest.testDelayedListener
[       OK ] NewOperatorRegistrationTest.testDelayedListener (1 ms)
[ RUN      ] NewOperatorRegistrationTest.testImplNoDefGetsCaught
[       OK ] NewOperatorRegistrationTest.testImplNoDefGetsCaught (0 ms)
[----------] 28 tests from NewOperatorRegistrationTest (79 ms total)

[----------] Global test environment tear-down
[==========] 79 tests from 2 test suites ran. (562 ms total)
[  PASSED  ] 79 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails` | PASS |
| `OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails` | PASS |
| `OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel` | PASS |
| `OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel` | PASS |
| `OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel` | PASS |
| `OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema` | PASS |
| `OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithoutSchema_thenFails` | PASS |
| `OperatorRegistrationTest.givenOpWithoutKernels_whenRunningOutOfScope_thenSchemaIsGone` | PASS |
| `OperatorRegistrationTest.givenOpWithoutKernelsWithoutTensorInputs_whenRegistering_thenRegisters` | PASS |
| `OperatorRegistrationTest.givenMultipleKernelsWithSameDispatchKey_whenRegisteringInSameOpCall_thenFails` | PASS |
| `OperatorRegistrationTest.givenMultipleCatchallKernels_whenRegisteringInSameOpCall_thenFails` | PASS |
| `OperatorRegistrationTest.whenRegisteringCPUTensorType_thenCanOnlyCallUnboxedWithCPUDispatchKey` | PASS |
| `OperatorRegistrationTest.whenRegisteringMultipleKernelsInSameOpCallAndCalling_thenCallsCorrectKernel` | PASS |
| `OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndNoneCanInferSchema_thenFails` | PASS |
| `OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndNoneCanInferSchema_thenSucceeds` | PASS |
| `OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndOnlyOneCanInferSchema_thenSucceeds` | PASS |
| `OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndOnlyOneCanInferSchema_thenSucceeds` | PASS |
| `OperatorRegistrationTest.whenRegisteringMismatchingKernelsInSameOpCall_thenFails` | PASS |
| `OperatorRegistrationTest.whenRegisteringBackendFallbackKernel_thenCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringBackendFallbackKernelForWrongBackend_thenCannotBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenRegularKernelCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenFallbackKernelCanBeCalled` | PASS |
| `OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForSameBackend_thenCallsRegularKernel` | PASS |
| `OperatorRegistrationTest.whenRegisteringAutogradKernel_thenCanCallAutogradKernel` | PASS |
| `OperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallAutogradKernel` | PASS |
| `OperatorRegistrationTest.whenRegisteringAutogradKernelWithCatchAllKernel_thenCanCallCatchallKernel` | PASS |
| `OperatorRegistrationTest.AutogradBackendOverridesAutogradKernel` | PASS |
| `OperatorRegistrationTest.AutogradXLAOverridesAutogradKernel` | PASS |
| `OperatorRegistrationTest.whenRegisterWithXLAKernelAndCatchAll_AutogradXLAIsNotFilled` | PASS |
| `OperatorRegistrationTest.whenRegisterWithLazyKernelAndCatchAll_AutogradLazyIsNotFilled` | PASS |
| `OperatorRegistrationTest.whenregisteringwithinvalidoverloadname` | PASS |
| `OperatorRegistrationTest.givenLambdaKernel_whenRegisteringWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenLambdaKernel_whenRegisteringCatchAllAndBackendWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenLambdaKernel_whenRegisteringBackendAndCatchAllWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenLambdaKernel_whenAccessingWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenLambdaKernel_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenTorchLibrary_whenRegisteringWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenTorchLibrary_whenAccessingWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.givenTorchLibrary_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails` | PASS |
| `OperatorRegistrationTest.testAvailableArgTypes` | PASS |
| `OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_call_redispatchesToLowerPriorityKernels` | PASS |
| `OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_callBoxed_redispatchesToLowerPriorityKernels` | PASS |
| `OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_mixedCallingConventions_redispatchesToLowerPriorityKernels` | PASS |
| `OperatorRegistrationTest.getRegistrationsForDispatchKey` | PASS |
| `OperatorRegistrationTest.TestSymNonSymCompatibility` | PASS |
| `OperatorRegistrationTest.TestSymSymCompatibility` | PASS |
| `OperatorRegistrationTest.TestSymSymRefCompatibility` | PASS |
| `NewOperatorRegistrationTest.erroroutwithinvalidoverloadname` | PASS |
| `NewOperatorRegistrationTest.testBasics` | PASS |
| `NewOperatorRegistrationTest.importTopLevel` | PASS |
| `NewOperatorRegistrationTest.overload` | PASS |
| `NewOperatorRegistrationTest.importNamespace` | PASS |
| `NewOperatorRegistrationTest.schema` | PASS |
| `NewOperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndCatchallKernelForSameBackend_thenCallsFallbackKernel` | PASS |
| `NewOperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallRegularKernel` | PASS |
| `NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel` | PASS |
| `NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel` | PASS |
| `NewOperatorRegistrationTest.dispatch` | PASS |
| `NewOperatorRegistrationTest.dispatchAutogradPrecedence` | PASS |
| `NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther` | PASS |
| `NewOperatorRegistrationTest.dispatchMultipleTensors` | PASS |
| `NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite` | PASS |
| `NewOperatorRegistrationTest.dispatchMultiple` | PASS |
| `NewOperatorRegistrationTest.fallback` | PASS |
| `NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU` | PASS |
| `NewOperatorRegistrationTest.TorchLibraryTwiceIsError` | PASS |
| `NewOperatorRegistrationTest.CppFunction` | PASS |
| `NewOperatorRegistrationTest.testDelayedListener` | PASS |
| `NewOperatorRegistrationTest.testImplNoDefGetsCaught` | PASS |

<a id="on-105"></a>

## 105. operator_name_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from OperatorNameTest
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace (0 ms)
[ RUN      ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace
[       OK ] OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace (0 ms)
[----------] 2 tests from OperatorNameTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace` | PASS |
| `OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace` | PASS |

<a id="on-106"></a>

## 106. operators_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/operators_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from OperatorsTest
[ RUN      ] OperatorsTest.TestFunctionDecltype
[       OK ] OperatorsTest.TestFunctionDecltype (1 ms)
[ RUN      ] OperatorsTest.TestMethodOnlyDecltype
[       OK ] OperatorsTest.TestMethodOnlyDecltype (0 ms)
[ RUN      ] OperatorsTest.Test_ATEN_FN
[       OK ] OperatorsTest.Test_ATEN_FN (0 ms)
[ RUN      ] OperatorsTest.TestOutVariantIsFaithful
[       OK ] OperatorsTest.TestOutVariantIsFaithful (0 ms)
[----------] 4 tests from OperatorsTest (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (2 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `OperatorsTest.TestFunctionDecltype` | PASS |
| `OperatorsTest.TestMethodOnlyDecltype` | PASS |
| `OperatorsTest.Test_ATEN_FN` | PASS |
| `OperatorsTest.TestOutVariantIsFaithful` | PASS |

<a id="on-107"></a>

## 107. packedtensoraccessor_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from PackedtensoraccessorTest
[ RUN      ] PackedtensoraccessorTest.TransposeTest
[       OK ] PackedtensoraccessorTest.TransposeTest (1 ms)
[----------] 1 test from PackedtensoraccessorTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `PackedtensoraccessorTest.TransposeTest` | PASS |

<a id="on-108"></a>

## 108. pow_test · 13 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/pow_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 13 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 13 tests from PowTest
[ RUN      ] PowTest.IntTensorPowAllScalars
[       OK ] PowTest.IntTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.LongTensorPowAllScalars
[       OK ] PowTest.LongTensorPowAllScalars (39 ms)
[ RUN      ] PowTest.FloatTensorPowAllScalars
[       OK ] PowTest.FloatTensorPowAllScalars (51 ms)
[ RUN      ] PowTest.DoubleTensorPowAllScalars
[       OK ] PowTest.DoubleTensorPowAllScalars (28 ms)
[ RUN      ] PowTest.IntScalarPowAllTensors
[       OK ] PowTest.IntScalarPowAllTensors (10 ms)
[ RUN      ] PowTest.LongScalarPowAllTensors
[       OK ] PowTest.LongScalarPowAllTensors (7 ms)
[ RUN      ] PowTest.FloatScalarPowAllTensors
[       OK ] PowTest.FloatScalarPowAllTensors (5 ms)
[ RUN      ] PowTest.DoubleScalarPowAllTensors
[       OK ] PowTest.DoubleScalarPowAllTensors (2 ms)
[ RUN      ] PowTest.IntTensorPowIntTensor
[       OK ] PowTest.IntTensorPowIntTensor (3 ms)
[ RUN      ] PowTest.LongTensorPowLongTensor
[       OK ] PowTest.LongTensorPowLongTensor (3 ms)
[ RUN      ] PowTest.FloatTensorPowFloatTensor
[       OK ] PowTest.FloatTensorPowFloatTensor (3 ms)
[ RUN      ] PowTest.DoubleTensorPowDoubleTensor
[       OK ] PowTest.DoubleTensorPowDoubleTensor (3 ms)
[ RUN      ] PowTest.TestIntegralPow
[       OK ] PowTest.TestIntegralPow (0 ms)
[----------] 13 tests from PowTest (198 ms total)

[----------] Global test environment tear-down
[==========] 13 tests from 1 test suite ran. (199 ms total)
[  PASSED  ] 13 tests.
```

</details>

| Case | Result |
|---|---|
| `PowTest.IntTensorPowAllScalars` | PASS |
| `PowTest.LongTensorPowAllScalars` | PASS |
| `PowTest.FloatTensorPowAllScalars` | PASS |
| `PowTest.DoubleTensorPowAllScalars` | PASS |
| `PowTest.IntScalarPowAllTensors` | PASS |
| `PowTest.LongScalarPowAllTensors` | PASS |
| `PowTest.FloatScalarPowAllTensors` | PASS |
| `PowTest.DoubleScalarPowAllTensors` | PASS |
| `PowTest.IntTensorPowIntTensor` | PASS |
| `PowTest.LongTensorPowLongTensor` | PASS |
| `PowTest.FloatTensorPowFloatTensor` | PASS |
| `PowTest.DoubleTensorPowDoubleTensor` | PASS |
| `PowTest.TestIntegralPow` | PASS |

<a id="on-109"></a>

## 109. quantized_test · 9 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/quantized_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 9 tests from TestQTensor
[ RUN      ] TestQTensor.QuantDequantAPIs
[W1220 13:59:34.518972786 Quantizer.cpp:116] Warning: torch.quantize_per_tensor, torch.quantize_per_channel and other quantized tensor creation functions that produce tensors with dtype torch.quint8, torch.qint8, and torch.qint32 are deprecated and will be removed in a future PyTorch release. Please see https://github.com/pytorch/pytorch/issues/184982 for more information. (function operator())
[       OK ] TestQTensor.QuantDequantAPIs (1 ms)
[ RUN      ] TestQTensor.RoundingMode
[       OK ] TestQTensor.RoundingMode (0 ms)
[ RUN      ] TestQTensor.Item
[       OK ] TestQTensor.Item (0 ms)
[ RUN      ] TestQTensor.EmptyQuantized
[       OK ] TestQTensor.EmptyQuantized (0 ms)
[ RUN      ] TestQTensor.EmptyPerchannelQuantized
[       OK ] TestQTensor.EmptyPerchannelQuantized (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4d
[       OK ] TestQTensor.QuantizePerChannel4d (0 ms)
[ RUN      ] TestQTensor.QuantizePerChannel4dChannelsLast
[       OK ] TestQTensor.QuantizePerChannel4dChannelsLast (42 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerTensor
[       OK ] TestQTensor.FromBlobQuantizedPerTensor (0 ms)
[ RUN      ] TestQTensor.FromBlobQuantizedPerChannel
[       OK ] TestQTensor.FromBlobQuantizedPerChannel (0 ms)
[----------] 9 tests from TestQTensor (46 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 1 test suite ran. (46 ms total)
[  PASSED  ] 9 tests.
```

</details>

| Case | Result |
|---|---|
| `TestQTensor.QuantDequantAPIs` | PASS |
| `TestQTensor.RoundingMode` | PASS |
| `TestQTensor.Item` | PASS |
| `TestQTensor.EmptyQuantized` | PASS |
| `TestQTensor.EmptyPerchannelQuantized` | PASS |
| `TestQTensor.QuantizePerChannel4d` | PASS |
| `TestQTensor.QuantizePerChannel4dChannelsLast` | PASS |
| `TestQTensor.FromBlobQuantizedPerTensor` | PASS |
| `TestQTensor.FromBlobQuantizedPerChannel` | PASS |

<a id="on-110"></a>

## 110. reduce_ops_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ReduceOpsTest
[ RUN      ] ReduceOpsTest.MaxValuesAndMinValues
[       OK ] ReduceOpsTest.MaxValuesAndMinValues (0 ms)
[----------] 1 test from ReduceOpsTest (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `ReduceOpsTest.MaxValuesAndMinValues` | PASS |

<a id="on-111"></a>

## 111. reportMemoryUsage_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from DefaultCPUAllocator
[ RUN      ] DefaultCPUAllocator.check_reporter
[       OK ] DefaultCPUAllocator.check_reporter (0 ms)
[----------] 1 test from DefaultCPUAllocator (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `DefaultCPUAllocator.check_reporter` | PASS |

<a id="on-112"></a>

## 112. scalar_tensor_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestScalarTensor
[ RUN      ] TestScalarTensor.TestScalarTensorCPU
[       OK ] TestScalarTensor.TestScalarTensorCPU (16 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorCUDA
[       OK ] TestScalarTensor.TestScalarTensorCUDA (0 ms)
[ RUN      ] TestScalarTensor.TestScalarTensorMPS
[       OK ] TestScalarTensor.TestScalarTensorMPS (0 ms)
[----------] 3 tests from TestScalarTensor (17 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (17 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `TestScalarTensor.TestScalarTensorCPU` | PASS |
| `TestScalarTensor.TestScalarTensorCUDA` | PASS |
| `TestScalarTensor.TestScalarTensorMPS` | PASS |

<a id="on-113"></a>

## 113. scalar_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from TestScalar
[ RUN      ] TestScalar.TestScalar
H2: 3 257 3 1
[       OK ] TestScalar.TestScalar (2 ms)
[ RUN      ] TestScalar.TestConj
[       OK ] TestScalar.TestConj (0 ms)
[ RUN      ] TestScalar.TestEqual
[       OK ] TestScalar.TestEqual (0 ms)
[ RUN      ] TestScalar.TestFormatting
[       OK ] TestScalar.TestFormatting (0 ms)
[----------] 4 tests from TestScalar (2 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (3 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `TestScalar.TestScalar` | PASS |
| `TestScalar.TestConj` | PASS |
| `TestScalar.TestEqual` | PASS |
| `TestScalar.TestFormatting` | PASS |

<a id="on-114"></a>

## 114. stride_properties_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from StridePropertiesTest
[ RUN      ] StridePropertiesTest.StrideIndicesTest
[       OK ] StridePropertiesTest.StrideIndicesTest (1 ms)
[ RUN      ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest
[       OK ] StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest (0 ms)
[ RUN      ] StridePropertiesTest.ExpandedStrideIndicesTest
[       OK ] StridePropertiesTest.ExpandedStrideIndicesTest (0 ms)
[ RUN      ] StridePropertiesTest.SlicedStrideIndicesTest
[       OK ] StridePropertiesTest.SlicedStrideIndicesTest (0 ms)
[----------] 4 tests from StridePropertiesTest (1 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `StridePropertiesTest.StrideIndicesTest` | PASS |
| `StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest` | PASS |
| `StridePropertiesTest.ExpandedStrideIndicesTest` | PASS |
| `StridePropertiesTest.SlicedStrideIndicesTest` | PASS |

<a id="on-115"></a>

## 115. tensor_iterator_test · 67 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 67 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 67 tests from TensorIteratorTest
[ RUN      ] TensorIteratorTest.CPUScalar
[       OK ] TensorIteratorTest.CPUScalar (0 ms)
[ RUN      ] TensorIteratorTest.CPUScalarInputs
[       OK ] TensorIteratorTest.CPUScalarInputs (0 ms)
[ RUN      ] TensorIteratorTest.MixedDevices
[       OK ] TensorIteratorTest.MixedDevices (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Byte
[       OK ] TensorIteratorTest.SerialLoopUnary_Byte (1 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Char
[       OK ] TensorIteratorTest.SerialLoopUnary_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Short
[       OK ] TensorIteratorTest.SerialLoopUnary_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Int
[       OK ] TensorIteratorTest.SerialLoopUnary_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Long
[       OK ] TensorIteratorTest.SerialLoopUnary_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Float
[       OK ] TensorIteratorTest.SerialLoopUnary_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnary_Double
[       OK ] TensorIteratorTest.SerialLoopUnary_Double (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Byte
[       OK ] TensorIteratorTest.SerialLoopBinary_Byte (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Char
[       OK ] TensorIteratorTest.SerialLoopBinary_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Short
[       OK ] TensorIteratorTest.SerialLoopBinary_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Int
[       OK ] TensorIteratorTest.SerialLoopBinary_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Long
[       OK ] TensorIteratorTest.SerialLoopBinary_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Float
[       OK ] TensorIteratorTest.SerialLoopBinary_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinary_Double
[       OK ] TensorIteratorTest.SerialLoopBinary_Double (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Byte
[       OK ] TensorIteratorTest.SerialLoopPointwise_Byte (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Char
[       OK ] TensorIteratorTest.SerialLoopPointwise_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Short
[       OK ] TensorIteratorTest.SerialLoopPointwise_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Int
[       OK ] TensorIteratorTest.SerialLoopPointwise_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Long
[       OK ] TensorIteratorTest.SerialLoopPointwise_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Float
[       OK ] TensorIteratorTest.SerialLoopPointwise_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPointwise_Double
[       OK ] TensorIteratorTest.SerialLoopPointwise_Double (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Byte
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Byte (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Char
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Short
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Int
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Long
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Float
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopUnaryNoOutput_Double
[       OK ] TensorIteratorTest.SerialLoopUnaryNoOutput_Double (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Byte
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Byte (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Char
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Short
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Int
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Long
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Float
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopBinaryNoOutput_Double
[       OK ] TensorIteratorTest.SerialLoopBinaryNoOutput_Double (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Byte
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Byte (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Char
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Char (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Short
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Short (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Int
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Int (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Long
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Long (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Float
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Float (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Double
[       OK ] TensorIteratorTest.SerialLoopPoinwiseNoOutput_Double (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Byte
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Byte (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Char
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Char (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Short
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Short (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Int
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Int (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Long
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Long (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Float
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Float (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Double
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Double (0 ms)
[ RUN      ] TensorIteratorTest.ComparisonLoopBinary_Bool
[       OK ] TensorIteratorTest.ComparisonLoopBinary_Bool (0 ms)
[ RUN      ] TensorIteratorTest.SerialLoopSingleThread
[       OK ] TensorIteratorTest.SerialLoopSingleThread (3 ms)
[ RUN      ] TensorIteratorTest.InputDType
[       OK ] TensorIteratorTest.InputDType (0 ms)
[ RUN      ] TensorIteratorTest.ComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.ComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly
[       OK ] TensorIteratorTest.DoNotComputeCommonDTypeInputOnly (0 ms)
[ RUN      ] TensorIteratorTest.FailNonPromotingBinaryOp
[       OK ] TensorIteratorTest.FailNonPromotingBinaryOp (0 ms)
[ RUN      ] TensorIteratorTest.ForEachConstInput
[       OK ] TensorIteratorTest.ForEachConstInput (0 ms)
[ RUN      ] TensorIteratorTest.FastSetupChannelsLast
[       OK ] TensorIteratorTest.FastSetupChannelsLast (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Byte (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Char
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Char (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Short
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Short (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Int
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Int (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Long
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Long (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Float
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Float (0 ms)
[ RUN      ] TensorIteratorTest.CpuKernelMultipleOutputs_Double
[       OK ] TensorIteratorTest.CpuKernelMultipleOutputs_Double (0 ms)
[----------] 67 tests from TensorIteratorTest (10 ms total)

[----------] Global test environment tear-down
[==========] 67 tests from 1 test suite ran. (10 ms total)
[  PASSED  ] 67 tests.
```

</details>

| Case | Result |
|---|---|
| `TensorIteratorTest.CPUScalar` | PASS |
| `TensorIteratorTest.CPUScalarInputs` | PASS |
| `TensorIteratorTest.MixedDevices` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Byte` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Char` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Short` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Int` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Long` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Float` | PASS |
| `TensorIteratorTest.SerialLoopUnary_Double` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Byte` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Char` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Short` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Int` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Long` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Float` | PASS |
| `TensorIteratorTest.SerialLoopBinary_Double` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Byte` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Char` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Short` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Int` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Long` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Float` | PASS |
| `TensorIteratorTest.SerialLoopPointwise_Double` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Byte` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Char` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Short` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Int` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Long` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Float` | PASS |
| `TensorIteratorTest.SerialLoopUnaryNoOutput_Double` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Byte` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Char` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Short` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Int` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Long` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Float` | PASS |
| `TensorIteratorTest.SerialLoopBinaryNoOutput_Double` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Byte` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Char` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Short` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Int` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Long` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Float` | PASS |
| `TensorIteratorTest.SerialLoopPoinwiseNoOutput_Double` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Byte` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Char` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Short` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Int` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Long` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Float` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Double` | PASS |
| `TensorIteratorTest.ComparisonLoopBinary_Bool` | PASS |
| `TensorIteratorTest.SerialLoopSingleThread` | PASS |
| `TensorIteratorTest.InputDType` | PASS |
| `TensorIteratorTest.ComputeCommonDTypeInputOnly` | PASS |
| `TensorIteratorTest.DoNotComputeCommonDTypeInputOnly` | PASS |
| `TensorIteratorTest.FailNonPromotingBinaryOp` | PASS |
| `TensorIteratorTest.ForEachConstInput` | PASS |
| `TensorIteratorTest.FastSetupChannelsLast` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Byte` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Char` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Short` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Int` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Long` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Float` | PASS |
| `TensorIteratorTest.CpuKernelMultipleOutputs_Double` | PASS |

<a id="on-116"></a>

## 116. test_parallel · 6 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/test_parallel
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 6 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 6 tests from TestParallel
[ RUN      ] TestParallel.TestParallel
[       OK ] TestParallel.TestParallel (4 ms)
[ RUN      ] TestParallel.NestedParallel
[       OK ] TestParallel.NestedParallel (3 ms)
[ RUN      ] TestParallel.NestedParallelThreadId
[       OK ] TestParallel.NestedParallelThreadId (0 ms)
[ RUN      ] TestParallel.Exceptions
[       OK ] TestParallel.Exceptions (0 ms)
[ RUN      ] TestParallel.InvokeParallelNoUseAfterFree
[       OK ] TestParallel.InvokeParallelNoUseAfterFree (51 ms)
[ RUN      ] TestParallel.IntraOpLaunchFuture
[       OK ] TestParallel.IntraOpLaunchFuture (0 ms)
[----------] 6 tests from TestParallel (59 ms total)

[----------] Global test environment tear-down
[==========] 6 tests from 1 test suite ran. (59 ms total)
[  PASSED  ] 6 tests.
```

</details>

| Case | Result |
|---|---|
| `TestParallel.TestParallel` | PASS |
| `TestParallel.NestedParallel` | PASS |
| `TestParallel.NestedParallelThreadId` | PASS |
| `TestParallel.Exceptions` | PASS |
| `TestParallel.InvokeParallelNoUseAfterFree` | PASS |
| `TestParallel.IntraOpLaunchFuture` | PASS |

<a id="on-117"></a>

## 117. thread_init_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from ThreadInitTest
[ RUN      ] ThreadInitTest.ThreadInit
[       OK ] ThreadInitTest.ThreadInit (523 ms)
[----------] 1 test from ThreadInitTest (523 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (523 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `ThreadInitTest.ThreadInit` | PASS |

<a id="on-118"></a>

## 118. type_ptr_test · 4 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 4 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 4 tests from SingletonOrSharedTypePtr
[ RUN      ] SingletonOrSharedTypePtr.Empty
[       OK ] SingletonOrSharedTypePtr.Empty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.NonEmpty
[       OK ] SingletonOrSharedTypePtr.NonEmpty (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.Comparison
[       OK ] SingletonOrSharedTypePtr.Comparison (0 ms)
[ RUN      ] SingletonOrSharedTypePtr.SingletonComparison
[       OK ] SingletonOrSharedTypePtr.SingletonComparison (0 ms)
[----------] 4 tests from SingletonOrSharedTypePtr (0 ms total)

[----------] Global test environment tear-down
[==========] 4 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 4 tests.
```

</details>

| Case | Result |
|---|---|
| `SingletonOrSharedTypePtr.Empty` | PASS |
| `SingletonOrSharedTypePtr.NonEmpty` | PASS |
| `SingletonOrSharedTypePtr.Comparison` | PASS |
| `SingletonOrSharedTypePtr.SingletonComparison` | PASS |

<a id="on-119"></a>

## 119. type_test · 9 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 9 tests from 2 test suites.
[----------] Global test environment set-up.
[----------] 3 tests from TypeCustomPrinter
[ RUN      ] TypeCustomPrinter.Basic
[       OK ] TypeCustomPrinter.Basic (1 ms)
[ RUN      ] TypeCustomPrinter.ContainedTypes
[       OK ] TypeCustomPrinter.ContainedTypes (0 ms)
[ RUN      ] TypeCustomPrinter.NamedTuples
[       OK ] TypeCustomPrinter.NamedTuples (0 ms)
[----------] 3 tests from TypeCustomPrinter (1 ms total)

[----------] 6 tests from TypeEquality
[ RUN      ] TypeEquality.ClassBasic
[       OK ] TypeEquality.ClassBasic (18 ms)
[ RUN      ] TypeEquality.ClassInequality
[       OK ] TypeEquality.ClassInequality (0 ms)
[ RUN      ] TypeEquality.InterfaceEquality
[       OK ] TypeEquality.InterfaceEquality (0 ms)
[ RUN      ] TypeEquality.InterfaceInequality
[       OK ] TypeEquality.InterfaceInequality (0 ms)
[ RUN      ] TypeEquality.TupleEquality
[       OK ] TypeEquality.TupleEquality (0 ms)
[ RUN      ] TypeEquality.NamedTupleEquality
[       OK ] TypeEquality.NamedTupleEquality (0 ms)
[----------] 6 tests from TypeEquality (19 ms total)

[----------] Global test environment tear-down
[==========] 9 tests from 2 test suites ran. (21 ms total)
[  PASSED  ] 9 tests.
```

</details>

| Case | Result |
|---|---|
| `TypeCustomPrinter.Basic` | PASS |
| `TypeCustomPrinter.ContainedTypes` | PASS |
| `TypeCustomPrinter.NamedTuples` | PASS |
| `TypeEquality.ClassBasic` | PASS |
| `TypeEquality.ClassInequality` | PASS |
| `TypeEquality.InterfaceEquality` | PASS |
| `TypeEquality.InterfaceInequality` | PASS |
| `TypeEquality.TupleEquality` | PASS |
| `TypeEquality.NamedTupleEquality` | PASS |

<a id="on-120"></a>

## 120. undefined_tensor_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestUndefined
[ RUN      ] TestUndefined.UndefinedTest
[       OK ] TestUndefined.UndefinedTest (2 ms)
[----------] 1 test from TestUndefined (2 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `TestUndefined.UndefinedTest` | PASS |

<a id="on-121"></a>

## 121. verify_api_visibility · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from VerifyApiVisibility
[ RUN      ] VerifyApiVisibility.Test
[       OK ] VerifyApiVisibility.Test (0 ms)
[----------] 1 test from VerifyApiVisibility (0 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (0 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `VerifyApiVisibility.Test` | PASS |

<a id="on-122"></a>

## 122. weakref_test · 3 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/weakref_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 3 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 3 tests from TestWeakPointer
[ RUN      ] TestWeakPointer.WeakPointerGetsInvalidated
[       OK ] TestWeakPointer.WeakPointerGetsInvalidated (1 ms)
[ RUN      ] TestWeakPointer.WeakPointerLock
[       OK ] TestWeakPointer.WeakPointerLock (0 ms)
[ RUN      ] TestWeakPointer.WeakUpdatesRefcountsTest
[       OK ] TestWeakPointer.WeakUpdatesRefcountsTest (0 ms)
[----------] 3 tests from TestWeakPointer (1 ms total)

[----------] Global test environment tear-down
[==========] 3 tests from 1 test suite ran. (1 ms total)
[  PASSED  ] 3 tests.
```

</details>

| Case | Result |
|---|---|
| `TestWeakPointer.WeakPointerGetsInvalidated` | PASS |
| `TestWeakPointer.WeakPointerLock` | PASS |
| `TestWeakPointer.WeakUpdatesRefcountsTest` | PASS |

<a id="on-123"></a>

## 123. wrapdim_test · 1 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 1 test from 1 test suite.
[----------] Global test environment set-up.
[----------] 1 test from TestWrapdim
[ RUN      ] TestWrapdim.TestWrapdim
[       OK ] TestWrapdim.TestWrapdim (1 ms)
[----------] 1 test from TestWrapdim (1 ms total)

[----------] Global test environment tear-down
[==========] 1 test from 1 test suite ran. (2 ms total)
[  PASSED  ] 1 test.
```

</details>

| Case | Result |
|---|---|
| `TestWrapdim.TestWrapdim` | PASS |

<a id="on-124"></a>

## 124. xla_tensor_test · 2 passed

```sh
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```

<details>
<summary>Command output · exit 0</summary>

```text
Running main() from /home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/third_party/googletest/googletest/src/gtest_main.cc
[==========] Running 2 tests from 1 test suite.
[----------] Global test environment set-up.
[----------] 2 tests from XlaTensorTest
[ RUN      ] XlaTensorTest.TestNoStorage
[       OK ] XlaTensorTest.TestNoStorage (0 ms)
[ RUN      ] XlaTensorTest.test_allocator_clone
[       OK ] XlaTensorTest.test_allocator_clone (0 ms)
[----------] 2 tests from XlaTensorTest (0 ms total)

[----------] Global test environment tear-down
[==========] 2 tests from 1 test suite ran. (0 ms total)
[  PASSED  ] 2 tests.
```

</details>

| Case | Result |
|---|---|
| `XlaTensorTest.TestNoStorage` | PASS |
| `XlaTensorTest.test_allocator_clone` | PASS |

<a id="case-isolated-validation"></a>
