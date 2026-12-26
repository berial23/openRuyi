# python-torch-ruyiai 2.15.0~a0+git20260921.6d667e1 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/python-torch-ruyiai)

Exercise tensor operators, runtime components, execution backends and serialization.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/python-torch-ruyiai/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/python-torch-ruyiai/_log?nostream=1) | PASS | present | PASS | 124 entries (122 passed, 2 failed) · 4,157 cases (4,151 passed, 6 skipped) |

On x86_64, test_lazy crashes and inline_container_test times out. Both combined invocations also fail on riscv64, where separate processes passed 620 cases and skipped 3.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-torch-ruyiai/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off.riscv64.rpm'
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-torch-ruyiai/appendix.md)

### Installed tests · ON

124 of 124 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>FileStoreTest</code>](#on-1) | PASS | 4 | 4 passed |
| [<code>HashStoreTest</code>](#on-2) | PASS | 4 | 4 passed |
| [<code>TCPStoreTest</code>](#on-3) | PASS | 13 | 13 passed |
| [<code>test_aoti_abi_check</code>](#on-4) | PASS | 104 | 104 passed |
| [<code>test_api</code>](#on-5) | PASS | 1024 | 1,024 passed |
| [<code>test_cpp_rpc</code>](#on-6) | PASS | 8 | 8 passed |
| [<code>test_dist_autograd</code>](#on-7) | PASS | 3 | 3 passed |
| [<code>test_jit</code>](#on-8) | PASS | 588 | 587 passed, 1 skipped |
| [<code>test_lazy</code>](#on-9) | FAIL | 610 | 607 passed, 3 skipped |
| [<code>test_shim</code>](#on-10) | PASS | 4 | 4 passed |
| [<code>CppSignature_test</code>](#on-11) | PASS | 5 | 5 passed |
| [<code>Dict_test</code>](#on-12) | PASS | 47 | 47 passed |
| [<code>IListRef_test</code>](#on-13) | PASS | 21 | 21 passed |
| [<code>KernelFunction_test</code>](#on-14) | PASS | 28 | 28 passed |
| [<code>List_test</code>](#on-15) | PASS | 142 | 142 passed |
| [<code>MaybeOwned_test</code>](#on-16) | PASS | 30 | 30 passed |
| [<code>StorageUtils_test</code>](#on-17) | PASS | 1 | 1 passed |
| [<code>accelerator_graph_test</code>](#on-18) | PASS | 1 | 1 passed |
| [<code>apply_utils_test</code>](#on-19) | PASS | 6 | 6 passed |
| [<code>atest</code>](#on-20) | PASS | 16 | 16 passed |
| [<code>backend_fallback_test</code>](#on-21) | PASS | 3 | 3 passed |
| [<code>basic</code>](#on-22) | PASS | 8 | 8 passed |
| [<code>broadcast_test</code>](#on-23) | PASS | 1 | 1 passed |
| [<code>c10_AllocatorConfig_test</code>](#on-24) | PASS | 1 | 1 passed |
| [<code>c10_ArrayRef_test</code>](#on-25) | PASS | 1 | 1 passed |
| [<code>c10_Bitset_test</code>](#on-26) | PASS | 12 | 12 passed |
| [<code>c10_CPUCachingAllocator_test</code>](#on-27) | PASS | 1 | 1 passed |
| [<code>c10_CompileTimeFunctionPointer_test</code>](#on-28) | PASS | 2 | 2 passed |
| [<code>c10_ConstexprCrc_test</code>](#on-29) | PASS | — | — |
| [<code>c10_DeadlockDetection_test</code>](#on-30) | PASS | 2 | 2 passed |
| [<code>c10_DeviceGuard_test</code>](#on-31) | PASS | 3 | 3 passed |
| [<code>c10_Device_test</code>](#on-32) | PASS | 3 | 3 passed |
| [<code>c10_DispatchKeySet_test</code>](#on-33) | PASS | 17 | 17 passed |
| [<code>c10_Enumerate_test</code>](#on-34) | PASS | 18 | 18 passed |
| [<code>c10_Half_test</code>](#on-35) | PASS | 3 | 3 passed |
| [<code>c10_InlineDeviceGuard_test</code>](#on-36) | PASS | 9 | 9 passed |
| [<code>c10_InlineStreamGuard_test</code>](#on-37) | PASS | 8 | 8 passed |
| [<code>c10_IntrusiveList_test</code>](#on-38) | PASS | 7 | 7 passed |
| [<code>c10_LeftRight_test</code>](#on-39) | PASS | 12 | 12 passed |
| [<code>c10_NetworkFlow_test</code>](#on-40) | PASS | 7 | 7 passed |
| [<code>c10_Scalar_test</code>](#on-41) | PASS | 3 | 3 passed |
| [<code>c10_Semaphore_test</code>](#on-42) | PASS | 1 | 1 passed |
| [<code>c10_SizesAndStrides_test</code>](#on-43) | PASS | 18 | 18 passed |
| [<code>c10_StreamGuard_test</code>](#on-44) | PASS | — | — |
| [<code>c10_SymInt_test</code>](#on-45) | PASS | 11 | 11 passed |
| [<code>c10_Synchronized_test</code>](#on-46) | PASS | 2 | 2 passed |
| [<code>c10_ThreadLocalDebugInfo_test</code>](#on-47) | PASS | 8 | 8 passed |
| [<code>c10_ThreadLocal_test</code>](#on-48) | PASS | 12 | 12 passed |
| [<code>c10_TypeIndex_test</code>](#on-49) | PASS | 7 | 7 passed |
| [<code>c10_TypeSafeSignMath_test</code>](#on-50) | PASS | 3 | 3 passed |
| [<code>c10_WaitCounter_test</code>](#on-51) | PASS | 13 | 13 passed |
| [<code>c10_accumulate_test</code>](#on-52) | PASS | 4 | 4 passed |
| [<code>c10_bfloat16_test</code>](#on-53) | PASS | 13 | 13 passed |
| [<code>c10_bit_cast_test</code>](#on-54) | PASS | 1 | 1 passed |
| [<code>c10_complex_math_test</code>](#on-55) | PASS | 17 | 17 passed |
| [<code>c10_complex_test</code>](#on-56) | PASS | 5 | 5 passed |
| [<code>c10_cow_test</code>](#on-57) | PASS | 13 | 13 passed |
| [<code>c10_error_test</code>](#on-58) | PASS | 1 | 1 passed |
| [<code>c10_exception_test</code>](#on-59) | PASS | 5 | 5 passed |
| [<code>c10_flags_test</code>](#on-60) | PASS | 1 | 1 passed |
| [<code>c10_generic_math_test</code>](#on-61) | PASS | 1 | 1 passed |
| [<code>c10_intrusive_ptr_benchmark</code>](#on-62) | PASS | — | — |
| [<code>c10_intrusive_ptr_test</code>](#on-63) | PASS | 324 | 324 passed |
| [<code>c10_irange_test</code>](#on-64) | PASS | 6 | 6 passed |
| [<code>c10_lazy_test</code>](#on-65) | PASS | 3 | 3 passed |
| [<code>c10_logging_test</code>](#on-66) | PASS | 11 | 11 passed |
| [<code>c10_nofatal_test</code>](#on-67) | PASS | 1 | 1 passed |
| [<code>c10_optional_test</code>](#on-68) | PASS | 16 | 16 passed |
| [<code>c10_ordered_preserving_dict_test</code>](#on-69) | PASS | 19 | 19 passed |
| [<code>c10_overflows_test</code>](#on-70) | PASS | 6 | 6 passed |
| [<code>c10_registry_test</code>](#on-71) | PASS | 3 | 3 passed |
| [<code>c10_safe_conv_test</code>](#on-72) | PASS | 8 | 8 passed |
| [<code>c10_small_vector_test</code>](#on-73) | PASS | 221 | 221 passed |
| [<code>c10_ssize_test</code>](#on-74) | PASS | 4 | 2 passed, 2 skipped |
| [<code>c10_string_util_test</code>](#on-75) | PASS | 12 | 12 passed |
| [<code>c10_string_view_test</code>](#on-76) | PASS | 1 | 1 passed |
| [<code>c10_tempfile_test</code>](#on-77) | PASS | 2 | 2 passed |
| [<code>c10_typeid_test</code>](#on-78) | PASS | 5 | 5 passed |
| [<code>cpu_allocator_test</code>](#on-79) | PASS | 1 | 1 passed |
| [<code>cpu_generator_test</code>](#on-80) | PASS | 16 | 16 passed |
| [<code>cpu_profiling_allocator_test</code>](#on-81) | PASS | 2 | 2 passed |
| [<code>cpu_rng_test</code>](#on-82) | PASS | 22 | 22 passed |
| [<code>dlconvertor_test</code>](#on-83) | PASS | 4 | 4 passed |
| [<code>extension_backend_test</code>](#on-84) | PASS | 1 | 1 passed |
| [<code>functional_test</code>](#on-85) | PASS | 13 | 13 passed |
| [<code>half_test</code>](#on-86) | PASS | 9 | 9 passed |
| [<code>index_kernel_utils_test</code>](#on-87) | PASS | 1 | 1 passed |
| [<code>inline_container_test</code>](#on-88) | FAIL | 13 | 13 passed |
| [<code>ivalue_test</code>](#on-89) | PASS | 41 | 41 passed |
| [<code>kernel_function_legacy_test</code>](#on-90) | PASS | 48 | 48 passed |
| [<code>kernel_function_test</code>](#on-91) | PASS | 37 | 37 passed |
| [<code>kernel_lambda_legacy_test</code>](#on-92) | PASS | 48 | 48 passed |
| [<code>kernel_lambda_test</code>](#on-93) | PASS | 36 | 36 passed |
| [<code>kernel_stackbased_test</code>](#on-94) | PASS | 9 | 9 passed |
| [<code>lazy_tensor_test</code>](#on-95) | PASS | 2 | 2 passed |
| [<code>legacy_vmap_test</code>](#on-96) | PASS | 23 | 23 passed |
| [<code>make_boxed_from_unboxed_functor_test</code>](#on-97) | PASS | 39 | 39 passed |
| [<code>math_kernel_test</code>](#on-98) | PASS | 6 | 6 passed |
| [<code>memory_format_test</code>](#on-99) | PASS | 4 | 4 passed |
| [<code>memory_overlapping_test</code>](#on-100) | PASS | 6 | 6 passed |
| [<code>mobile_memory_cleanup</code>](#on-101) | PASS | — | — |
| [<code>native_test</code>](#on-102) | PASS | 2 | 2 passed |
| [<code>op_allowlist_test</code>](#on-103) | PASS | — | — |
| [<code>op_registration_test</code>](#on-104) | PASS | 79 | 79 passed |
| [<code>operator_name_test</code>](#on-105) | PASS | 2 | 2 passed |
| [<code>operators_test</code>](#on-106) | PASS | 4 | 4 passed |
| [<code>packedtensoraccessor_test</code>](#on-107) | PASS | 1 | 1 passed |
| [<code>pow_test</code>](#on-108) | PASS | 13 | 13 passed |
| [<code>quantized_test</code>](#on-109) | PASS | 9 | 9 passed |
| [<code>reduce_ops_test</code>](#on-110) | PASS | 1 | 1 passed |
| [<code>reportMemoryUsage_test</code>](#on-111) | PASS | 1 | 1 passed |
| [<code>scalar_tensor_test</code>](#on-112) | PASS | 3 | 3 passed |
| [<code>scalar_test</code>](#on-113) | PASS | 4 | 4 passed |
| [<code>stride_properties_test</code>](#on-114) | PASS | 4 | 4 passed |
| [<code>tensor_iterator_test</code>](#on-115) | PASS | 67 | 67 passed |
| [<code>test_parallel</code>](#on-116) | PASS | 6 | 6 passed |
| [<code>thread_init_test</code>](#on-117) | PASS | 1 | 1 passed |
| [<code>type_ptr_test</code>](#on-118) | PASS | 4 | 4 passed |
| [<code>type_test</code>](#on-119) | PASS | 9 | 9 passed |
| [<code>undefined_tensor_test</code>](#on-120) | PASS | 1 | 1 passed |
| [<code>verify_api_visibility</code>](#on-121) | PASS | 1 | 1 passed |
| [<code>weakref_test</code>](#on-122) | PASS | 3 | 3 passed |
| [<code>wrapdim_test</code>](#on-123) | PASS | 1 | 1 passed |
| [<code>xla_tensor_test</code>](#on-124) | PASS | 2 | 2 passed |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "LD_LIBRARY_PATH": "/usr/lib64/python3.15/site-packages/torch/lib"
}
```

</details>

<a id="on-1"></a>

### 1. FileStoreTest

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest
```


| Case | Result |
|---|---|
| <code>FileStoreTest.testGetAndSet</code> | PASS |
| <code>FileStoreTest.testGetAndSetWithPrefix</code> | PASS |
| <code>FileStoreTest.testStressStore</code> | PASS |
| <code>FileStoreTest.testStressStoreWithPrefix</code> | PASS |

<a id="on-2"></a>

### 2. HashStoreTest

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest
```


| Case | Result |
|---|---|
| <code>HashStoreTest.testGetAndSet</code> | PASS |
| <code>HashStoreTest.testGetAndSetWithPrefix</code> | PASS |
| <code>HashStoreTest.testStressStore</code> | PASS |
| <code>HashStoreTest.testStressStoreWithPrefix</code> | PASS |

<a id="on-3"></a>

### 3. TCPStoreTest

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest
```


| Case | Result |
|---|---|
| <code>TCPStoreTest.testHelper</code> | PASS |
| <code>TCPStoreTest.testHelperUV</code> | PASS |
| <code>TCPStoreTest.testHelperPrefix</code> | PASS |
| <code>TCPStoreTest.testHelperPrefixUV</code> | PASS |
| <code>TCPStoreTest.testCleanShutdown</code> | PASS |
| <code>TCPStoreTest.testLibUVPartialRead</code> | PASS |
| <code>TCPStoreTest.testLibUVSetAndWait</code> | PASS |
| <code>TCPStoreTest.testMultiTenantStores</code> | PASS |
| <code>TCPStoreTest.testMultiTenantStoresUV</code> | PASS |
| <code>TCPStoreTest.testBarrier</code> | PASS |
| <code>TCPStoreTest.testBarrierUV</code> | PASS |
| <code>TCPStoreTest.testBarrierTimeout</code> | PASS |
| <code>TCPStoreTest.testBarrierTimeoutUV</code> | PASS |

<a id="on-4"></a>

### 4. test_aoti_abi_check

**PASS** · exit 0 · 104 GoogleTest results · 104 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check
```


Case results · [1–104](cases/riscv64-on-4-1.md)

<a id="on-5"></a>

### 5. test_api

**PASS** · exit 0 · 1024 GoogleTest results · 1,024 passed · E1 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_api
```


Case results · [1–950](cases/riscv64-on-5-1.md) · [951–1024](cases/riscv64-on-5-2.md)

<a id="on-6"></a>

### 6. test_cpp_rpc

**PASS** · exit 0 · 8 GoogleTest results · 8 passed · E1 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc
```


| Case | Result |
|---|---|
| <code>WireSerialize.Base</code> | PASS |
| <code>WireSerialize.RecopySparseTensors</code> | PASS |
| <code>WireSerialize.CloneSparseTensors</code> | PASS |
| <code>WireSerialize.Errors</code> | PASS |
| <code>TestE2ETensorPipe.TestTrainingLoop</code> | PASS |
| <code>TensorpipeSerialize.Base</code> | PASS |
| <code>TensorpipeSerialize.RecopySparseTensors</code> | PASS |
| <code>TensorpipeSerialize.NoDeleterTensors</code> | PASS |

<a id="on-7"></a>

### 7. test_dist_autograd

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd
```


| Case | Result |
|---|---|
| <code>DistAutogradTest.TestSendFunctionInvalidInputs</code> | PASS |
| <code>DistAutogradTest.TestInitializedContextCleanup</code> | PASS |
| <code>DistAutogradTest.TestInitializedContextCleanupSendFunction</code> | PASS |

<a id="on-8"></a>

### 8. test_jit

**PASS** · exit 0 · 588 GoogleTest results · 587 passed, 1 skipped · E1 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_jit
```

The runner completed with skips. The skipped paths remain unverified.


Case results · [1–588](cases/riscv64-on-8-1.md)

<a id="on-9"></a>

### 9. test_lazy

**FAIL** · exit -11 · 610 isolated GoogleTest results · 607 passed, 3 skipped · E1 · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy
```

The single-process suite failed. Separate runs are listed below.

The runner announced 610 tests and logged 55 starts.

The combined invocation failed. The following per-case runs are separate executions and replace the partial case list.


Each filter below ran in a separate process. The exit status belongs to that invocation.


Case results · [1–610](cases/riscv64-on-9-1.md)

<a id="on-10"></a>

### 10. test_shim

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_shim
```


| Case | Result |
|---|---|
| <code>TorchStableIValue.TestStableIValueUse</code> | PASS |
| <code>TorchStableIValue.TestStableIValueLargeAmount</code> | PASS |
| <code>TorchStableIValue.TestStringRoundtrip</code> | PASS |
| <code>TorchPyObjectConversion.NoopErrorsWithoutLibtorchPython</code> | PASS |

<a id="on-11"></a>

### 11. CppSignature_test

**PASS** · exit 0 · 5 GoogleTest results · 5 passed · E1 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test
```


| Case | Result |
|---|---|
| <code>CppSignatureTest.given_equalSignature_then_areEqual</code> | PASS |
| <code>CppSignatureTest.given_differentSignature_then_areDifferent</code> | PASS |
| <code>CppSignatureTest.given_equalFunctorAndFunction_then_areEqual</code> | PASS |
| <code>CppSignatureTest.given_differentFunctorAndFunction_then_areDifferent</code> | PASS |
| <code>CppSignatureTest.given_cppSignature_then_canQueryNameWithoutCrashing</code> | PASS |

<a id="on-12"></a>

### 12. Dict_test

**PASS** · exit 0 · 47 GoogleTest results · 47 passed · E1 · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/Dict_test
```


| Case | Result |
|---|---|
| <code>DictTest.givenEmptyDict_whenCallingEmpty_thenReturnsTrue</code> | PASS |
| <code>DictTest.givenNonemptyDict_whenCallingEmpty_thenReturnsFalse</code> | PASS |
| <code>DictTest.givenEmptyDict_whenCallingSize_thenReturnsZero</code> | PASS |
| <code>DictTest.givenNonemptyDict_whenCallingSize_thenReturnsNumberOfElements</code> | PASS |
| <code>DictTest.givenNonemptyDict_whenCallingClear_thenIsEmpty</code> | PASS |
| <code>DictTest.whenInsertingNewKey_thenReturnsTrueAndIteratorToNewElement</code> | PASS |
| <code>DictTest.whenInsertingExistingKey_thenReturnsFalseAndIteratorToExistingElement</code> | PASS |
| <code>DictTest.whenInsertingExistingKey_thenDoesNotModifyDict</code> | PASS |
| <code>DictTest.whenInsertOrAssigningNewKey_thenReturnsTrueAndIteratorToNewElement</code> | PASS |
| <code>DictTest.whenInsertOrAssigningExistingKey_thenReturnsFalseAndIteratorToChangedElement</code> | PASS |
| <code>DictTest.whenInsertOrAssigningExistingKey_thenDoesModifyDict</code> | PASS |
| <code>DictTest.givenEmptyDict_whenIterating_thenBeginIsEnd</code> | PASS |
| <code>DictTest.givenMutableDict_whenIterating_thenFindsElements</code> | PASS |
| <code>DictTest.givenMutableDict_whenIteratingWithForeach_thenFindsElements</code> | PASS |
| <code>DictTest.givenConstDict_whenIterating_thenFindsElements</code> | PASS |
| <code>DictTest.givenConstDict_whenIteratingWithForeach_thenFindsElements</code> | PASS |
| <code>DictTest.givenIterator_thenCanModifyValue</code> | PASS |
| <code>DictTest.givenOneElementDict_whenErasingByIterator_thenDictIsEmpty</code> | PASS |
| <code>DictTest.givenOneElementDict_whenErasingByKey_thenReturnsOneAndDictIsEmpty</code> | PASS |
| <code>DictTest.givenOneElementDict_whenErasingByNonexistingKey_thenReturnsZeroAndDictIsUnchanged</code> | PASS |
| <code>DictTest.whenCallingAtWithExistingKey_thenReturnsCorrectElement</code> | PASS |
| <code>DictTest.whenCallingAtWithNonExistingKey_thenReturnsCorrectElement</code> | PASS |
| <code>DictTest.givenMutableDict_whenCallingFindOnExistingKey_thenFindsCorrectElement</code> | PASS |
| <code>DictTest.givenMutableDict_whenCallingFindOnNonExistingKey_thenReturnsEnd</code> | PASS |
| <code>DictTest.givenConstDict_whenCallingFindOnExistingKey_thenFindsCorrectElement</code> | PASS |
| <code>DictTest.givenConstDict_whenCallingFindOnNonExistingKey_thenReturnsEnd</code> | PASS |
| <code>DictTest.whenCallingContainsWithExistingKey_thenReturnsTrue</code> | PASS |
| <code>DictTest.whenCallingContainsWithNonExistingKey_thenReturnsFalse</code> | PASS |
| <code>DictTest.whenCallingReserve_thenDoesntCrash</code> | PASS |
| <code>DictTest.whenCopyConstructingDict_thenAreEqual</code> | PASS |
| <code>DictTest.whenCopyAssigningDict_thenAreEqual</code> | PASS |
| <code>DictTest.whenCopyingDict_thenAreEqual</code> | PASS |
| <code>DictTest.whenMoveConstructingDict_thenNewIsCorrect</code> | PASS |
| <code>DictTest.whenMoveAssigningDict_thenNewIsCorrect</code> | PASS |
| <code>DictTest.whenMoveConstructingDict_thenOldIsUnchanged</code> | PASS |
| <code>DictTest.whenMoveAssigningDict_thenOldIsUnchanged</code> | PASS |
| <code>DictTest.givenIterator_whenPostfixIncrementing_thenMovesToNextAndReturnsOldPosition</code> | PASS |
| <code>DictTest.givenIterator_whenPrefixIncrementing_thenMovesToNextAndReturnsNewPosition</code> | PASS |
| <code>DictTest.givenEqualIterators_thenAreEqual</code> | PASS |
| <code>DictTest.givenDifferentIterators_thenAreNotEqual</code> | PASS |
| <code>DictTest.givenIterator_whenDereferencing_thenPointsToCorrectElement</code> | PASS |
| <code>DictTest.givenIterator_whenWritingToValue_thenChangesValue</code> | PASS |
| <code>DictTest.isReferenceType</code> | PASS |
| <code>DictTest.copyHasSeparateStorage</code> | PASS |
| <code>DictTest.dictTensorAsKey</code> | PASS |
| <code>DictTest.dictEquality</code> | PASS |
| <code>ListTestIValueBasedList.givenIterator_whenWritingToValueFromIterator_thenChangesValue</code> | PASS |

<a id="on-13"></a>

### 13. IListRef_test

**PASS** · exit 0 · 21 GoogleTest results · 21 passed · E1 · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test
```


| Case | Result |
|---|---|
| <code>ITensorListRefTest.CtorEmpty_IsNone_Throws</code> | PASS |
| <code>ITensorListRefTest.CtorBoxed_IsBoxed</code> | PASS |
| <code>ITensorListRefTest.CtorUnboxed_IsUnboxed</code> | PASS |
| <code>ITensorListRefTest.CtorUnboxedIndirect_IsUnboxed</code> | PASS |
| <code>ITensorListRefTest.CtorTemp_IsUnboxed</code> | PASS |
| <code>ITensorListRefTest.Boxed_GetConstRefTensor</code> | PASS |
| <code>ITensorListRefTest.Unboxed_GetConstRefTensor</code> | PASS |
| <code>ITensorListRefTest.Boxed_Equal</code> | PASS |
| <code>ITensorListRefTest.Unboxed_Equal</code> | PASS |
| <code>ITensorListRefTest.UnboxedIndirect_Equal</code> | PASS |
| <code>ITensorListRefTest.BoxedMaterialize_Equal</code> | PASS |
| <code>ITensorListRefTest.UnboxedMaterialize_Equal</code> | PASS |
| <code>ITensorListRefIteratorTest.CtorEmpty_ThrowsError</code> | PASS |
| <code>ITensorListRefIteratorTest.Boxed_GetFirstElement</code> | PASS |
| <code>ITensorListRefIteratorTest.Unboxed_GetFirstElement</code> | PASS |
| <code>ITensorListRefIteratorTest.Boxed_Equality</code> | PASS |
| <code>ITensorListRefIteratorTest.Unboxed_Equality</code> | PASS |
| <code>ITensorListRefIteratorTest.Boxed_Iterate</code> | PASS |
| <code>ITensorListRefIteratorTest.Unboxed_Iterate</code> | PASS |
| <code>IOptTensorListRefTest.Boxed_Iterate</code> | PASS |
| <code>IOptTensorListRefTest.Unboxed_Iterate</code> | PASS |

<a id="on-14"></a>

### 14. KernelFunction_test

**PASS** · exit 0 · 28 GoogleTest results · 28 passed · E1 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test
```


| Case | Result |
|---|---|
| <code>KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withoutReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withMultiReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withInPlaceSignature_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withOutOfPlaceSignature_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenBoxedFunction_withOutOfPlaceMultiSignature_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunctor_withReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunctor_withoutReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunction_withReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedFunction_withoutReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedRuntimeFunction_withReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedRuntimeFunction_withoutReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingBoxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedLambda_withReturn_whenCallingUnboxed_thenWorks</code> | PASS |
| <code>KernelFunctionTest.givenUnboxedLambda_withoutReturn_whenCallingUnboxed_thenWorks</code> | PASS |

<a id="on-15"></a>

### 15. List_test

**PASS** · exit 0 · 142 GoogleTest results · 142 passed · E1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/List_test
```


Case results · [1–142](cases/riscv64-on-15-1.md)

<a id="on-16"></a>

### 16. MaybeOwned_test

**PASS** · exit 0 · 30 GoogleTest results · 30 passed · E1 · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test
```


| Case | Result |
|---|---|
| <code>MaybeOwnedTest/0.SimpleDereferencingString</code> | PASS |
| <code>MaybeOwnedTest/0.DefaultCtor</code> | PASS |
| <code>MaybeOwnedTest/0.CopyConstructor</code> | PASS |
| <code>MaybeOwnedTest/0.MoveDereferencing</code> | PASS |
| <code>MaybeOwnedTest/0.MoveConstructor</code> | PASS |
| <code>MaybeOwnedTest/0.CopyAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/0.CopyAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/0.MoveAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/0.MoveAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/0.SelfAssignment</code> | PASS |
| <code>MaybeOwnedTest/1.SimpleDereferencingString</code> | PASS |
| <code>MaybeOwnedTest/1.DefaultCtor</code> | PASS |
| <code>MaybeOwnedTest/1.CopyConstructor</code> | PASS |
| <code>MaybeOwnedTest/1.MoveDereferencing</code> | PASS |
| <code>MaybeOwnedTest/1.MoveConstructor</code> | PASS |
| <code>MaybeOwnedTest/1.CopyAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/1.CopyAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/1.MoveAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/1.MoveAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/1.SelfAssignment</code> | PASS |
| <code>MaybeOwnedTest/2.SimpleDereferencingString</code> | PASS |
| <code>MaybeOwnedTest/2.DefaultCtor</code> | PASS |
| <code>MaybeOwnedTest/2.CopyConstructor</code> | PASS |
| <code>MaybeOwnedTest/2.MoveDereferencing</code> | PASS |
| <code>MaybeOwnedTest/2.MoveConstructor</code> | PASS |
| <code>MaybeOwnedTest/2.CopyAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/2.CopyAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/2.MoveAssignmentIntoOwned</code> | PASS |
| <code>MaybeOwnedTest/2.MoveAssignmentIntoBorrowed</code> | PASS |
| <code>MaybeOwnedTest/2.SelfAssignment</code> | PASS |

<a id="on-17"></a>

### 17. StorageUtils_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00016.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test
```


| Case | Result |
|---|---|
| <code>StorageUtilsTest.shm_storage_refcount</code> | PASS |

<a id="on-18"></a>

### 18. accelerator_graph_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test
```


| Case | Result |
|---|---|
| <code>AcceleratorGraphTest.graphRegistrationAndCapture</code> | PASS |

<a id="on-19"></a>

### 19. apply_utils_test

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test
```


| Case | Result |
|---|---|
| <code>ApplyUtilsTest.Contiguous2D</code> | PASS |
| <code>ApplyUtilsTest.Small2D</code> | PASS |
| <code>ApplyUtilsTest._2D</code> | PASS |
| <code>ApplyUtilsTest._3D</code> | PASS |
| <code>ApplyUtilsTest.Medium3D</code> | PASS |
| <code>ApplyUtilsTest._10D</code> | PASS |

<a id="on-20"></a>

### 20. atest

**PASS** · exit 0 · 16 GoogleTest results · 16 passed · E1 · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/atest
```


| Case | Result |
|---|---|
| <code>atest.operators</code> | PASS |
| <code>atest.logical_and_operators</code> | PASS |
| <code>atest.logical_or_operators</code> | PASS |
| <code>atest.logical_xor_operators</code> | PASS |
| <code>atest.lt_operators</code> | PASS |
| <code>atest.le_operators</code> | PASS |
| <code>atest.gt_operators</code> | PASS |
| <code>atest.ge_operators</code> | PASS |
| <code>atest.eq_operators</code> | PASS |
| <code>atest.ne_operators</code> | PASS |
| <code>atest.add_operators</code> | PASS |
| <code>atest.max_operators</code> | PASS |
| <code>atest.min_operators</code> | PASS |
| <code>atest.sigmoid_backward_operator</code> | PASS |
| <code>atest.fmod_tensor_operators</code> | PASS |
| <code>atest.atest</code> | PASS |

<a id="on-21"></a>

### 21. backend_fallback_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test
```


| Case | Result |
|---|---|
| <code>BackendFallbackTest.TestBackendFallbackWithMode</code> | PASS |
| <code>BackendFallbackTest.TestBackendFallbackWithWrapper</code> | PASS |
| <code>BackendFallbackTest.TestFallthroughBackendFallback</code> | PASS |

<a id="on-22"></a>

### 22. basic

**PASS** · exit 0 · 8 GoogleTest results · 8 passed · E1 · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/basic
```


| Case | Result |
|---|---|
| <code>BasicTest.BasicTestCPU</code> | PASS |
| <code>BasicTest.BasicTestHalfCPU</code> | PASS |
| <code>BasicTest.BasicTestCUDA</code> | PASS |
| <code>BasicTest.FactoryMethodsTest</code> | PASS |
| <code>BasicTest.BasicStdTestCPU</code> | PASS |
| <code>BasicTest.TestForBlobResizeCPU</code> | PASS |
| <code>BasicTest.TestForBlobStridesResizeCPU</code> | PASS |
| <code>BasicTest.TestForBlobStridesOverflow</code> | PASS |

<a id="on-23"></a>

### 23. broadcast_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test
```


| Case | Result |
|---|---|
| <code>BroadcastTest.Broadcast</code> | PASS |

<a id="on-24"></a>

### 24. c10_AllocatorConfig_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test
```


| Case | Result |
|---|---|
| <code>AllocatorConfigTest.allocator_config_test</code> | PASS |

<a id="on-25"></a>

### 25. c10_ArrayRef_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00024.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test
```


| Case | Result |
|---|---|
| <code>ArrayRefTest.ctor_from_container_test</code> | PASS |

<a id="on-26"></a>

### 26. c10_Bitset_test

**PASS** · exit 0 · 12 GoogleTest results · 12 passed · E1 · UID 2000 · <code>entry-00025.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test
```


| Case | Result |
|---|---|
| <code>BitsetTest.givenEmptyBitset_whenGettingBit_thenIsZero</code> | PASS |
| <code>BitsetTest.givenEmptyBitset_whenUnsettingBit_thenIsZero</code> | PASS |
| <code>BitsetTest.givenEmptyBitset_whenSettingAndUnsettingBit_thenIsZero</code> | PASS |
| <code>BitsetTest.givenEmptyBitset_whenSettingBit_thenIsSet</code> | PASS |
| <code>BitsetTest.givenEmptyBitset_whenSettingBit_thenOthersStayUnset</code> | PASS |
| <code>BitsetTest.givenNonemptyBitset_whenSettingBit_thenIsSet</code> | PASS |
| <code>BitsetTest.givenNonemptyBitset_whenSettingBit_thenOthersStayAtOldValue</code> | PASS |
| <code>BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenIsUnset</code> | PASS |
| <code>BitsetTest.givenNonemptyBitset_whenUnsettingBit_thenOthersStayAtOldValue</code> | PASS |
| <code>BitsetTest.givenEmptyBitset_whenCallingForEachBit_thenDoesntCall</code> | PASS |
| <code>BitsetTest.givenBitsetWithOneBitSet_whenCallingForEachBit_thenCallsForEachBit</code> | PASS |
| <code>BitsetTest.givenBitsetWithMultipleBitsSet_whenCallingForEachBit_thenCallsForEachBit</code> | PASS |

<a id="on-27"></a>

### 27. c10_CPUCachingAllocator_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00026.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test
```


| Case | Result |
|---|---|
| <code>CPUCachingAllocatorTest.LiveAllocationSurvivesAllocatorDestruction</code> | PASS |

<a id="on-28"></a>

### 28. c10_CompileTimeFunctionPointer_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00027.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test
```


| Case | Result |
|---|---|
| <code>CompileTimeFunctionPointerTest.runFunctionThroughType</code> | PASS |
| <code>CompileTimeFunctionPointerTest.runFunctionThroughValue</code> | PASS |

<a id="on-29"></a>

### 29. c10_ConstexprCrc_test

**PASS** · exit 0 · E1 · UID 2000 · <code>entry-00028.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test
```

<a id="on-30"></a>

### 30. c10_DeadlockDetection_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00029.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test
```


| Case | Result |
|---|---|
| <code>DeadlockDetection.basic</code> | PASS |
| <code>DeadlockDetection.disable</code> | PASS |

<a id="on-31"></a>

### 31. c10_DeviceGuard_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00030.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test
```


| Case | Result |
|---|---|
| <code>DeviceGuard.ResetDeviceDifferentDeviceType</code> | PASS |
| <code>OptionalDeviceGuard.ResetDeviceDifferentDeviceType</code> | PASS |
| <code>EnsureCUDADeviceGuard.NoUseAfterFreeWhenThreadsExit</code> | PASS |

<a id="on-32"></a>

### 32. c10_Device_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00031.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test
```


| Case | Result |
|---|---|
| <code>DeviceTest.BasicConstruction</code> | PASS |
| <code>DeviceTypeTest.PrivateUseOneDeviceType</code> | PASS |
| <code>DeviceTypeTest.PrivateUseOneRegister</code> | PASS |

<a id="on-33"></a>

### 33. c10_DispatchKeySet_test

**PASS** · exit 0 · 17 GoogleTest results · 17 passed · E1 · UID 2000 · <code>entry-00032.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test
```


| Case | Result |
|---|---|
| <code>DispatchKeySet.ShowSemantics</code> | PASS |
| <code>DispatchKeySet.Empty</code> | PASS |
| <code>DispatchKeySet.SingletonBackendComponent</code> | PASS |
| <code>DispatchKeySet.SingletonFunctionalityKeys</code> | PASS |
| <code>DispatchKeySet.SingletonPerBackendFunctionalityKeys</code> | PASS |
| <code>DispatchKeySet.DoubletonPerBackend</code> | PASS |
| <code>DispatchKeySet.Full</code> | PASS |
| <code>DispatchKeySet.IteratorBasicOps</code> | PASS |
| <code>DispatchKeySet.getHighestPriorityBackendTypeId</code> | PASS |
| <code>DispatchKeySet.IteratorEmpty</code> | PASS |
| <code>DispatchKeySet.IteratorCrossProduct</code> | PASS |
| <code>DispatchKeySet.IteratorFull</code> | PASS |
| <code>DispatchKeySet.FailAtEndIterator</code> | PASS |
| <code>DispatchKeySet.TestBackendComponentToString</code> | PASS |
| <code>DispatchKeySet.TestEndOfRuntimeBackendKeysAccurate</code> | PASS |
| <code>DispatchKeySet.TestFunctionalityDispatchKeyToString</code> | PASS |
| <code>DispatchKeySet.TestGetRuntimeDispatchKeySet</code> | PASS |

<a id="on-34"></a>

### 34. c10_Enumerate_test

**PASS** · exit 0 · 18 GoogleTest results · 18 passed · E1 · UID 2000 · <code>entry-00033.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test
```


| Case | Result |
|---|---|
| <code>Enumerate.Basic</code> | PASS |
| <code>Enumerate.BasicRRef</code> | PASS |
| <code>Enumerate.BasicConst</code> | PASS |
| <code>Enumerate.BasicConstRef</code> | PASS |
| <code>Enumerate.BasicConstRRef</code> | PASS |
| <code>Enumerate.BasicVecBool</code> | PASS |
| <code>Enumerate.BasicVecBoolRRef</code> | PASS |
| <code>Enumerate.Temporary</code> | PASS |
| <code>Enumerate.BasicConstArg</code> | PASS |
| <code>Enumerate.TemporaryConstEnumerate</code> | PASS |
| <code>Enumerate.EmptyRange</code> | PASS |
| <code>Enumerate.Cpp17Support</code> | PASS |
| <code>Enumerate.Cpp17StructuredBindingConstRef</code> | PASS |
| <code>Enumerate.Cpp17StructuredBindingConstRRef</code> | PASS |
| <code>Enumerate.Cpp17StructuredBindingConstVector</code> | PASS |
| <code>Enumerate.Cpp17StructuredBindingModify</code> | PASS |
| <code>Enumerate.BasicConstexpr</code> | PASS |
| <code>Enumerate.Cpp17StructuredBindingConstexpr</code> | PASS |

<a id="on-35"></a>

### 35. c10_Half_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00034.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test
```


| Case | Result |
|---|---|
| <code>HalfConversionTest.TestPorableConversion</code> | PASS |
| <code>HalfConversion.TestNativeConversionToFloat</code> | PASS |
| <code>HalfConversion.TestNativeConversionToHalf</code> | PASS |

<a id="on-36"></a>

### 36. c10_InlineDeviceGuard_test

**PASS** · exit 0 · 9 GoogleTest results · 9 passed · E1 · UID 2000 · <code>entry-00035.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test
```


| Case | Result |
|---|---|
| <code>InlineDeviceGuard.Constructor</code> | PASS |
| <code>InlineDeviceGuard.ConstructorError</code> | PASS |
| <code>InlineDeviceGuard.SetDevice</code> | PASS |
| <code>InlineDeviceGuard.ResetDevice</code> | PASS |
| <code>InlineDeviceGuard.SetIndex</code> | PASS |
| <code>InlineOptionalDeviceGuard.Constructor</code> | PASS |
| <code>InlineOptionalDeviceGuard.NullaryConstructor</code> | PASS |
| <code>InlineOptionalDeviceGuard.SetDevice</code> | PASS |
| <code>InlineOptionalDeviceGuard.SetIndex</code> | PASS |

<a id="on-37"></a>

### 37. c10_InlineStreamGuard_test

**PASS** · exit 0 · 8 GoogleTest results · 8 passed · E1 · UID 2000 · <code>entry-00036.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test
```


| Case | Result |
|---|---|
| <code>InlineStreamGuard.Constructor</code> | PASS |
| <code>InlineStreamGuard.ResetStreamSameSameDevice</code> | PASS |
| <code>InlineStreamGuard.ResetStreamDifferentSameDevice</code> | PASS |
| <code>InlineStreamGuard.ResetStreamDifferentDevice</code> | PASS |
| <code>InlineOptionalStreamGuard.Constructor</code> | PASS |
| <code>InlineOptionalStreamGuard.ResetStreamSameDevice</code> | PASS |
| <code>InlineOptionalStreamGuard.ResetStreamDifferentDevice</code> | PASS |
| <code>InlineMultiStreamGuard.Constructor</code> | PASS |

<a id="on-38"></a>

### 38. c10_IntrusiveList_test

**PASS** · exit 0 · 7 GoogleTest results · 7 passed · E1 · UID 2000 · <code>entry-00037.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test
```


| Case | Result |
|---|---|
| <code>IntrusiveList.TestInsert</code> | PASS |
| <code>IntrusiveList.TestUnlink</code> | PASS |
| <code>IntrusiveList.TestMoveElement</code> | PASS |
| <code>IntrusiveList.TestEmpty</code> | PASS |
| <code>IntrusiveList.TestUnlinkUnlinked</code> | PASS |
| <code>IntrusiveList.TestInitializerListCtro</code> | PASS |
| <code>IntrusiveList.TestNullListIterator</code> | PASS |

<a id="on-39"></a>

### 39. c10_LeftRight_test

**PASS** · exit 0 · 12 GoogleTest results · 12 passed · E1 · UID 2000 · <code>entry-00038.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test
```


| Case | Result |
|---|---|
| <code>LeftRightTest.givenInt_whenWritingAndReading_thenChangesArePresent</code> | PASS |
| <code>LeftRightTest.givenVector_whenWritingAndReading_thenChangesArePresent</code> | PASS |
| <code>LeftRightTest.givenVector_whenWritingReturnsValue_thenValueIsReturned</code> | PASS |
| <code>LeftRightTest.readsCanBeConcurrent</code> | PASS |
| <code>LeftRightTest.writesCanBeConcurrentWithReads_readThenWrite</code> | PASS |
| <code>LeftRightTest.writesCanBeConcurrentWithReads_writeThenRead</code> | PASS |
| <code>LeftRightTest.writesCannotBeConcurrentWithWrites</code> | PASS |
| <code>LeftRightTest.whenReadThrowsException_thenThrowsThrough</code> | PASS |
| <code>LeftRightTest.whenWriteThrowsException_thenThrowsThrough</code> | PASS |
| <code>LeftRightTest.givenInt_whenWriteThrowsExceptionOnFirstCall_thenResetsToOldState</code> | PASS |
| <code>LeftRightTest.givenInt_whenWriteThrowsExceptionOnSecondCall_thenKeepsNewState</code> | PASS |
| <code>LeftRightTest.givenVector_whenWriteThrowsException_thenResetsToOldState</code> | PASS |

<a id="on-40"></a>

### 40. c10_NetworkFlow_test

**PASS** · exit 0 · 7 GoogleTest results · 7 passed · E1 · UID 2000 · <code>entry-00039.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test
```


| Case | Result |
|---|---|
| <code>NetworkFlowTest.basic</code> | PASS |
| <code>NetworkFlowTest.loop</code> | PASS |
| <code>NetworkFlowTest.disconnected_vertices</code> | PASS |
| <code>NetworkFlowTest.invalid_endpoints</code> | PASS |
| <code>NetworkFlowTest.unbounded</code> | PASS |
| <code>NetworkFlowTest.overflow</code> | PASS |
| <code>NetworkFlowTest.reverse_edge</code> | PASS |

<a id="on-41"></a>

### 41. c10_Scalar_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00040.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test
```


| Case | Result |
|---|---|
| <code>ScalarTest.UnsignedConstructor</code> | PASS |
| <code>ScalarTest.Equality</code> | PASS |
| <code>ScalarTest.LongsAndLongLongs</code> | PASS |

<a id="on-42"></a>

### 42. c10_Semaphore_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00041.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test
```


| Case | Result |
|---|---|
| <code>SemaphoreTest.TestConcurrency</code> | PASS |

<a id="on-43"></a>

### 43. c10_SizesAndStrides_test

**PASS** · exit 0 · 18 GoogleTest results · 18 passed · E1 · UID 2000 · <code>entry-00042.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test
```


| Case | Result |
|---|---|
| <code>SizesAndStridesTest.DefaultConstructor</code> | PASS |
| <code>SizesAndStridesTest.SetSizes</code> | PASS |
| <code>SizesAndStridesTest.Resize</code> | PASS |
| <code>SizesAndStridesTest.SetAtIndex</code> | PASS |
| <code>SizesAndStridesTest.SetAtIterator</code> | PASS |
| <code>SizesAndStridesTest.SetViaData</code> | PASS |
| <code>SizesAndStridesTest.MoveConstructor</code> | PASS |
| <code>SizesAndStridesTest.CopyConstructor</code> | PASS |
| <code>SizesAndStridesTest.CopyAssignmentSmallToSmall</code> | PASS |
| <code>SizesAndStridesTest.MoveAssignmentSmallToSmall</code> | PASS |
| <code>SizesAndStridesTest.CopyAssignmentSmallToBig</code> | PASS |
| <code>SizesAndStridesTest.MoveAssignmentSmallToBig</code> | PASS |
| <code>SizesAndStridesTest.CopyAssignmentBigToBig</code> | PASS |
| <code>SizesAndStridesTest.MoveAssignmentBigToBig</code> | PASS |
| <code>SizesAndStridesTest.CopyAssignmentBigToSmall</code> | PASS |
| <code>SizesAndStridesTest.MoveAssignmentBigToSmall</code> | PASS |
| <code>SizesAndStridesTest.CopyAssignmentSelf</code> | PASS |
| <code>SizesAndStridesTest.MoveAssignmentSelf</code> | PASS |

<a id="on-44"></a>

### 44. c10_StreamGuard_test

**PASS** · exit 0 · E1 · UID 2000 · <code>entry-00043.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test
```

<a id="on-45"></a>

### 45. c10_SymInt_test

**PASS** · exit 0 · 11 GoogleTest results · 11 passed · E1 · UID 2000 · <code>entry-00044.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test
```


| Case | Result |
|---|---|
| <code>SymIntTest.ConcreteInts</code> | PASS |
| <code>SymIntTest.CheckRange</code> | PASS |
| <code>SymIntTest.Overflows</code> | PASS |
| <code>SymIntTest.BinaryPlus</code> | PASS |
| <code>SymIntTest.BinaryMinus</code> | PASS |
| <code>SymIntTest.BinaryMultiplies</code> | PASS |
| <code>SymIntTest.BinaryDivides</code> | PASS |
| <code>SymIntTest.BinaryModulus</code> | PASS |
| <code>SymIntTest.BinaryComparisonOperators</code> | PASS |
| <code>SymIntTest.MinMax</code> | PASS |
| <code>SymIntTest.MaterializedShapeSurvivesTensorImplCopy</code> | PASS |

<a id="on-46"></a>

### 46. c10_Synchronized_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00045.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test
```


| Case | Result |
|---|---|
| <code>Synchronized.TestSingleThreadExecution</code> | PASS |
| <code>Synchronized.TestMultiThreadedExecution</code> | PASS |

<a id="on-47"></a>

### 47. c10_ThreadLocalDebugInfo_test

**PASS** · exit 0 · 8 GoogleTest results · 8 passed · E1 · UID 2000 · <code>entry-00046.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test
```


| Case | Result |
|---|---|
| <code>ThreadLocalDebugInfo.GetCustomKind</code> | PASS |
| <code>ThreadLocalDebugInfo.PeekCustomKind</code> | PASS |
| <code>ThreadLocalDebugInfo.PopCustomKind</code> | PASS |
| <code>ThreadLocalDebugInfo.PopThrowsOnMismatch</code> | PASS |
| <code>ThreadLocalDebugInfo.PeekThrowsOnMismatch</code> | PASS |
| <code>DebugInfoKind.CtorThrowsOnNull</code> | PASS |
| <code>DebugInfoKind.DifferentPointersWithSameStringAreDifferentKinds</code> | PASS |
| <code>DebugInfoKind.CanBePutInSet</code> | PASS |

<a id="on-48"></a>

### 48. c10_ThreadLocal_test

**PASS** · exit 0 · 12 GoogleTest results · 12 passed · E1 · UID 2000 · <code>entry-00047.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test
```


| Case | Result |
|---|---|
| <code>ThreadLocal.TestNoOpScopeWithOneVar</code> | PASS |
| <code>ThreadLocalTest.TestNoOpScopeWithTwoVars</code> | PASS |
| <code>ThreadLocalTest.TestScopeWithOneVar</code> | PASS |
| <code>ThreadLocalTest.TestScopeWithTwoVars</code> | PASS |
| <code>ThreadLocalTest.TestInnerScopeWithTwoVars</code> | PASS |
| <code>ThreadLocalTest.TestClassScope</code> | PASS |
| <code>ThreadLocalTest.TestTwoGlobalScopeVars</code> | PASS |
| <code>ThreadLocalTest.TestGlobalWithLocalScopeVars</code> | PASS |
| <code>ThreadLocalTest.TestThreadWithLocalScopeVar</code> | PASS |
| <code>ThreadLocalTest.TestThreadWithGlobalScopeVar</code> | PASS |
| <code>ThreadLocalTest.TestObjectsAreReleased</code> | PASS |
| <code>ThreadLocalTest.TestObjectsAreReleasedByNonstaticThreadLocal</code> | PASS |

<a id="on-49"></a>

### 49. c10_TypeIndex_test

**PASS** · exit 0 · 7 GoogleTest results · 7 passed · E1 · UID 2000 · <code>entry-00048.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test
```


| Case | Result |
|---|---|
| <code>TypeIndex.TopLevelName</code> | PASS |
| <code>TypeIndex.NestedName</code> | PASS |
| <code>TypeIndex.TypeTemplateParameter</code> | PASS |
| <code>TypeIndex.NonTypeTemplateParameter</code> | PASS |
| <code>TypeIndex.TypeComputationsAreResolved</code> | PASS |
| <code>TypeIndex.FunctionTypeComputationsAreResolved</code> | PASS |
| <code>TypeIndex.FunctionArgumentsAndReturns</code> | PASS |

<a id="on-50"></a>

### 50. c10_TypeSafeSignMath_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00049.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test
```


| Case | Result |
|---|---|
| <code>TypeSafeSignMathTest.ExhaustiveEightAndSixteenBitSources</code> | PASS |
| <code>TypeSafeSignMathTest.BoundarySeedsWideSources</code> | PASS |
| <code>TypeSafeSignMathTest.CriticalRows</code> | PASS |

<a id="on-51"></a>

### 51. c10_WaitCounter_test

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00050.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test
```


| Case | Result |
|---|---|
| <code>WaitCounter.BackendRegistration</code> | PASS |
| <code>WaitCounter.WaitGuardStartStop</code> | PASS |
| <code>WaitCounter.WaitGuardExplicitStop</code> | PASS |
| <code>WaitCounter.WaitGuardMoveConstruction</code> | PASS |
| <code>WaitCounter.StaticWaitCounterMacro</code> | PASS |
| <code>WaitCounter.StaticScopedWaitCounterMacro</code> | PASS |
| <code>WaitCounter.WithWaitCounterMacroAssign</code> | PASS |
| <code>WaitCounter.WithWaitCounterMacroReturn</code> | PASS |
| <code>WaitCounter.SameHandleMultipleTimes</code> | PASS |
| <code>WaitCounter.ConcurrentUsage</code> | PASS |
| <code>WaitCounter.StaticHandlePerCallSite</code> | PASS |
| <code>WaitCounter.FactoryReturnsNullptr</code> | PASS |
| <code>WaitCounter.TimeMeasurement</code> | PASS |

<a id="on-52"></a>

### 52. c10_accumulate_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00051.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test
```


| Case | Result |
|---|---|
| <code>accumulateTest.vector_test</code> | PASS |
| <code>accumulateTest.list_test</code> | PASS |
| <code>accumulateTest.base_cases</code> | PASS |
| <code>accumulateTest.errors</code> | PASS |

<a id="on-53"></a>

### 53. c10_bfloat16_test

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00052.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test
```


| Case | Result |
|---|---|
| <code>BFloat16Conversion.FloatToBFloat16AndBack</code> | PASS |
| <code>BFloat16Conversion.FloatToBFloat16RNEAndBack</code> | PASS |
| <code>BFloat16Conversion.NaN</code> | PASS |
| <code>BFloat16Conversion.Inf</code> | PASS |
| <code>BFloat16Conversion.SmallestDenormal</code> | PASS |
| <code>BFloat16Math.Addition</code> | PASS |
| <code>BFloat16Math.Subtraction</code> | PASS |
| <code>BFloat16Math.NextAfterZero</code> | PASS |
| <code>BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/0</code> | PASS |
| <code>BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/1</code> | PASS |
| <code>BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/2</code> | PASS |
| <code>BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/3</code> | PASS |
| <code>BFloat16TestInstantiation/BFloat16Test.BFloat16RNETest/4</code> | PASS |

<a id="on-54"></a>

### 54. c10_bit_cast_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00053.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test
```


| Case | Result |
|---|---|
| <code>bitCastTest.basic</code> | PASS |

<a id="on-55"></a>

### 55. c10_complex_math_test

**PASS** · exit 0 · 17 GoogleTest results · 17 passed · E1 · UID 2000 · <code>entry-00054.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test
```


| Case | Result |
|---|---|
| <code>TestExponential.IPi</code> | PASS |
| <code>TestExponential.EulerFormula</code> | PASS |
| <code>TestExpm1.Normal</code> | PASS |
| <code>TestExpm1.Small</code> | PASS |
| <code>TestLog.Definition</code> | PASS |
| <code>TestLog10.Rev</code> | PASS |
| <code>TestLog2.Rev</code> | PASS |
| <code>TestLog1p.Normal</code> | PASS |
| <code>TestLog1p.Small</code> | PASS |
| <code>TestLog1p.Extreme</code> | PASS |
| <code>TestPowSqrt.Equal</code> | PASS |
| <code>TestPow.Square</code> | PASS |
| <code>TestSinCosSinhCosh.Identity</code> | PASS |
| <code>TestTan.Identity</code> | PASS |
| <code>TestTanh.Identity</code> | PASS |
| <code>TestRevTrigonometric.Rev</code> | PASS |
| <code>TestRevHyperbolic.Rev</code> | PASS |

<a id="on-56"></a>

### 56. c10_complex_test

**PASS** · exit 0 · 5 GoogleTest results · 5 passed · E1 · UID 2000 · <code>entry-00055.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test
```


| Case | Result |
|---|---|
| <code>TestMemory.ReinterpretCast</code> | PASS |
| <code>TestConstructors.UnorderedMap</code> | PASS |
| <code>TestArithmeticIntScalar.All</code> | PASS |
| <code>TestIO.All</code> | PASS |
| <code>TestStd.BasicFunctions</code> | PASS |

<a id="on-57"></a>

### 57. c10_cow_test

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00056.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test
```


| Case | Result |
|---|---|
| <code>ContextTest.Basic</code> | PASS |
| <code>ContextTest.cow_deleter</code> | PASS |
| <code>lazy_clone_storage_test.no_context</code> | PASS |
| <code>lazy_clone_storage_test.different_context</code> | PASS |
| <code>lazy_clone_storage_test.already_copy_on_write</code> | PASS |
| <code>lazy_clone_storage_test.sets_materializer</code> | PASS |
| <code>materialize_test.not_copy_on_write_context</code> | PASS |
| <code>materialize_test.copy_on_write_single_reference</code> | PASS |
| <code>materialize_test.copy_on_write</code> | PASS |
| <code>materialize_test.one_shot_materializer</code> | PASS |
| <code>materialize_test.read_does_not_materialize_cow</code> | PASS |
| <code>materialize_test.set_data_ptr_materializes</code> | PASS |
| <code>materialize_test.swap_data_ptr_materializes_both</code> | PASS |

<a id="on-58"></a>

### 58. c10_error_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00057.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test
```


| Case | Result |
|---|---|
| <code>StrErrorTest.cmp_test</code> | PASS |

<a id="on-59"></a>

### 59. c10_exception_test

**PASS** · exit 0 · 5 GoogleTest results · 5 passed · E1 · UID 2000 · <code>entry-00058.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test
```


| Case | Result |
|---|---|
| <code>ExceptionTest.TORCH_INTERNAL_ASSERT_DEBUG_ONLY</code> | PASS |
| <code>ExceptionTest.CUDA_KERNEL_ASSERT</code> | PASS |
| <code>ExceptionTest.ErrorFormatting</code> | PASS |
| <code>ExceptionTest.DontCallArgumentFunctionsTwiceOnFailure</code> | PASS |
| <code>WarningTest.JustPrintWarning</code> | PASS |

<a id="on-60"></a>

### 60. c10_flags_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00059.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test
```


| Case | Result |
|---|---|
| <code>FlagsTest.TestGflagsCorrectness</code> | PASS |

<a id="on-61"></a>

### 61. c10_generic_math_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00060.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test
```


| Case | Result |
|---|---|
| <code>GenericMathTest.div_floor_test</code> | PASS |

<a id="on-62"></a>

### 62. c10_intrusive_ptr_benchmark

**PASS** · exit 0 · E1 · UID 2000 · <code>entry-00061.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark
```

<a id="on-63"></a>

### 63. c10_intrusive_ptr_test

**PASS** · exit 0 · 324 GoogleTest results · 324 passed · E1 · UID 2000 · <code>entry-00062.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test
```


Case results · [1–324](cases/riscv64-on-63-1.md)

<a id="on-64"></a>

### 64. c10_irange_test

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00063.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test
```


| Case | Result |
|---|---|
| <code>irangeTest.range_test</code> | PASS |
| <code>irangeTest.end_test</code> | PASS |
| <code>irangeTest.neg_range_test</code> | PASS |
| <code>irange.empty_reverse_range_two_inputs</code> | PASS |
| <code>irange.empty_reverse_range_one_input</code> | PASS |
| <code>irange.constexpr_ok</code> | PASS |

<a id="on-65"></a>

### 65. c10_lazy_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00064.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test
```


| Case | Result |
|---|---|
| <code>LazyTest.OptimisticLazy</code> | PASS |
| <code>LazyTest.PrecomputedLazyValue</code> | PASS |
| <code>LazyTest.OptimisticLazyValue</code> | PASS |

<a id="on-66"></a>

### 66. c10_logging_test

**PASS** · exit 0 · 11 GoogleTest results · 11 passed · E1 · UID 2000 · <code>entry-00065.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test
```


| Case | Result |
|---|---|
| <code>LoggingDeathTest.TestEnforceUsingFatal</code> | PASS |
| <code>LoggingTest.TestEnforceTrue</code> | PASS |
| <code>LoggingTest.TestEnforceFalse</code> | PASS |
| <code>LoggingTest.TestEnforceEquals</code> | PASS |
| <code>LoggingTest.TestEnforceMessageVariables</code> | PASS |
| <code>LoggingTest.EnforceEqualsObjectWithReferenceToTemporaryWithoutUseOutOfScope</code> | PASS |
| <code>LoggingTest.DoesntCopyComparedObjects</code> | PASS |
| <code>LoggingTest.EnforceShowcase</code> | PASS |
| <code>LoggingTest.Join</code> | PASS |
| <code>LoggingTest.TestDanglingElse</code> | PASS |
| <code>LoggingTest.LazyBacktrace</code> | PASS |

<a id="on-67"></a>

### 67. c10_nofatal_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00066.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test
```


| Case | Result |
|---|---|
| <code>NofatalTest.TorchCheckComparisons</code> | PASS |

<a id="on-68"></a>

### 68. c10_optional_test

**PASS** · exit 0 · 16 GoogleTest results · 16 passed · E1 · UID 2000 · <code>entry-00067.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test
```


| Case | Result |
|---|---|
| <code>OptionalTest/0.Empty</code> | PASS |
| <code>OptionalTest/0.Initialized</code> | PASS |
| <code>OptionalTest/1.Empty</code> | PASS |
| <code>OptionalTest/1.Initialized</code> | PASS |
| <code>OptionalTest/2.Empty</code> | PASS |
| <code>OptionalTest/2.Initialized</code> | PASS |
| <code>OptionalTest/3.Empty</code> | PASS |
| <code>OptionalTest/3.Initialized</code> | PASS |
| <code>OptionalTest.Nullopt</code> | PASS |
| <code>CmpTest/0.Cmp</code> | PASS |
| <code>CmpTest/1.Cmp</code> | PASS |
| <code>CmpTest/2.Cmp</code> | PASS |
| <code>CmpTest/3.Cmp</code> | PASS |
| <code>CmpTest/4.Cmp</code> | PASS |
| <code>nullopt/SelfCompareTest.SelfCompare/0</code> | PASS |
| <code>int/SelfCompareTest.SelfCompare/0</code> | PASS |

<a id="on-69"></a>

### 69. c10_ordered_preserving_dict_test

**PASS** · exit 0 · 19 GoogleTest results · 19 passed · E1 · UID 2000 · <code>entry-00068.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test
```


| Case | Result |
|---|---|
| <code>OrderedPreservingDictTest.InsertAndDeleteBasic</code> | PASS |
| <code>OrderedPreservingDictTest.InsertExistingDoesntAffectOrder</code> | PASS |
| <code>OrderedPreservingDictTest.testRefType</code> | PASS |
| <code>OrderedPreservingDictTest.DictCollisions</code> | PASS |
| <code>OrderedPreservingDictTest.test_range_insert</code> | PASS |
| <code>OrderedPreservingDictTest.test_range_erase_all</code> | PASS |
| <code>OrderedPreservingDictTest.test_range_erase</code> | PASS |
| <code>OrderedPreservingDictTest.test_move_constructor_empty</code> | PASS |
| <code>OrderedPreservingDictTest.test_move_operator_empty</code> | PASS |
| <code>OrderedPreservingDictTest.test_reassign_moved_object_move_constructor</code> | PASS |
| <code>OrderedPreservingDictTest.test_reassign_moved_object_move_operator</code> | PASS |
| <code>OrderedPreservingDictTest.test_copy_constructor_and_operator</code> | PASS |
| <code>OrderedPreservingDictTest.test_copy_constructor_empty</code> | PASS |
| <code>OrderedPreservingDictTest.test_copy_operator_empty</code> | PASS |
| <code>OrderedPreservingDictTest.test_at</code> | PASS |
| <code>OrderedPreservingDictTest.test_equal_range</code> | PASS |
| <code>OrderedPreservingDictTest.test_access_operator</code> | PASS |
| <code>OrderedPreservingDictTest.test_swap</code> | PASS |
| <code>OrderedPreservingDictTest.test_swap_empty</code> | PASS |

<a id="on-70"></a>

### 70. c10_overflows_test

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00069.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test
```


| Case | Result |
|---|---|
| <code>overflowsTest.FloatToWideIntBoundaryHigh</code> | PASS |
| <code>overflowsTest.FloatToInt32Boundary</code> | PASS |
| <code>overflowsTest.FloatToNarrowIntBoundary</code> | PASS |
| <code>overflowsTest.FloatNanAndInf</code> | PASS |
| <code>overflowsTest.InRangeFloatStaticCastIsExact</code> | PASS |
| <code>overflowsTest.NoSilentWrapSweep</code> | PASS |

<a id="on-71"></a>

### 71. c10_registry_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00070.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test
```


| Case | Result |
|---|---|
| <code>RegistryTest.CanRunCreator</code> | PASS |
| <code>RegistryTest.ReturnNullOnNonExistingCreator</code> | PASS |
| <code>RegistryTest.RegistryPriorities</code> | PASS |

<a id="on-72"></a>

### 72. c10_safe_conv_test

**PASS** · exit 0 · 8 GoogleTest results · 8 passed · E1 · UID 2000 · <code>entry-00071.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test
```


| Case | Result |
|---|---|
| <code>safeConvTest.InRangePassesThrough</code> | PASS |
| <code>safeConvTest.SameTypeIsNoOp</code> | PASS |
| <code>safeConvTest.OverflowHighThrows</code> | PASS |
| <code>safeConvTest.OverflowLowThrows</code> | PASS |
| <code>safeConvTest.NegativeToUnsignedThrows</code> | PASS |
| <code>safeConvTest.UnsignedToUnsignedBoundary</code> | PASS |
| <code>safeConvTest.UnsignedToSignedOverflowThrows</code> | PASS |
| <code>safeConvTest.UnsafeWrappingConvertPreservesWrap</code> | PASS |

<a id="on-73"></a>

### 73. c10_small_vector_test

**PASS** · exit 0 · 221 GoogleTest results · 221 passed · E1 · UID 2000 · <code>entry-00072.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test
```


Case results · [1–221](cases/riscv64-on-73-1.md)

<a id="on-74"></a>

### 74. c10_ssize_test

**PASS** · exit 0 · 4 GoogleTest results · 2 passed, 2 skipped · E1 · UID 2000 · <code>entry-00073.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>ssizeTest.size_t</code> | PASS |
| <code>ssizeTest.size_t_overflow</code> | SKIP |
| <code>ssizeTest.small_container_promotes_to_ptrdiff_t</code> | PASS |
| <code>ssizeTest.promotes_to_64_bit_on_32_bit_platform</code> | SKIP |

<a id="on-75"></a>

### 75. c10_string_util_test

**PASS** · exit 0 · 12 GoogleTest results · 12 passed · E1 · UID 2000 · <code>entry-00074.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test
```


| Case | Result |
|---|---|
| <code>StringUtilTest.testStrNarrowSingle</code> | PASS |
| <code>StringUtilTest.testStrWideSingle</code> | PASS |
| <code>StringUtilTest.testStrWideSingleMultibyte</code> | PASS |
| <code>StringUtilTest.testStrWideEmpty</code> | PASS |
| <code>StringUtilTest.testStrMulti</code> | PASS |
| <code>StringUtilTest.testStrEnum</code> | PASS |
| <code>tryToTest.Int64T</code> | PASS |
| <code>tryToTest.Double</code> | PASS |
| <code>SplitTest.NormalCase</code> | PASS |
| <code>SplitTest.EmptyString</code> | PASS |
| <code>SplitTest.NoDelimiter</code> | PASS |
| <code>SplitTest.ConsecutiveDelimiters</code> | PASS |

<a id="on-76"></a>

### 76. c10_string_view_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00075.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test
```


| Case | Result |
|---|---|
| <code>StringViewTest.TransparentStringHash</code> | PASS |

<a id="on-77"></a>

### 77. c10_tempfile_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00076.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test
```


| Case | Result |
|---|---|
| <code>TempFileTest.MatchesExpectedPattern</code> | PASS |
| <code>TempDirTest.tryMakeTempdir</code> | PASS |

<a id="on-78"></a>

### 78. c10_typeid_test

**PASS** · exit 0 · 5 GoogleTest results · 5 passed · E1 · UID 2000 · <code>entry-00077.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test
```


| Case | Result |
|---|---|
| <code>TypeMetaTest.TypeMetaStatic</code> | PASS |
| <code>TypeMetaTest.Names</code> | PASS |
| <code>TypeMetaTest.TypeMeta</code> | PASS |
| <code>TypeMetaTest.CtorDtorAndCopy</code> | PASS |
| <code>TypeMetaTest.Float16IsNotUint16</code> | PASS |

<a id="on-79"></a>

### 79. cpu_allocator_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00078.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test
```


| Case | Result |
|---|---|
| <code>AllocatorTestCPU.test_clone</code> | PASS |

<a id="on-80"></a>

### 80. cpu_generator_test

**PASS** · exit 0 · 16 GoogleTest results · 16 passed · E1 · UID 2000 · <code>entry-00079.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test
```


| Case | Result |
|---|---|
| <code>CPUGeneratorImpl.TestGeneratorDynamicCast</code> | PASS |
| <code>CPUGeneratorImpl.TestDefaultGenerator</code> | PASS |
| <code>CPUGeneratorImpl.TestCloning</code> | PASS |
| <code>CPUGeneratorImpl.TestMultithreadingGetEngineOperator</code> | PASS |
| <code>CPUGeneratorImpl.TestGetSetCurrentSeed</code> | PASS |
| <code>CPUGeneratorImpl.TestMultithreadingGetSetCurrentSeed</code> | PASS |
| <code>CPUGeneratorImpl.TestRNGForking</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineReproducibility</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineOffset1</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineOffset2</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineOffset3</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineIndex</code> | PASS |
| <code>CPUGeneratorImpl.TestMT19937EngineReproducibility</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineReproducibilityRandN</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxEngineSeedRandN</code> | PASS |
| <code>CPUGeneratorImpl.TestPhiloxDeterministic</code> | PASS |

<a id="on-81"></a>

### 81. cpu_profiling_allocator_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00080.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test
```


| Case | Result |
|---|---|
| <code>CPUAllocationPlanTest.with_control_flow</code> | PASS |
| <code>CPUAllocationPlanTest.with_profiling_alloc</code> | PASS |

<a id="on-82"></a>

### 82. cpu_rng_test

**PASS** · exit 0 · 22 GoogleTest results · 22 passed · E1 · UID 2000 · <code>entry-00081.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test
```


| Case | Result |
|---|---|
| <code>RNGTest.RandomFromTo</code> | PASS |
| <code>RNGTest.Random</code> | PASS |
| <code>RNGTest.Random64bits</code> | PASS |
| <code>RNGTest.Normal</code> | PASS |
| <code>RNGTest.Normal_float_Tensor_out</code> | PASS |
| <code>RNGTest.Normal_Tensor_float_out</code> | PASS |
| <code>RNGTest.Normal_Tensor_Tensor_out</code> | PASS |
| <code>RNGTest.Normal_float_Tensor</code> | PASS |
| <code>RNGTest.Normal_Tensor_float</code> | PASS |
| <code>RNGTest.Normal_Tensor_Tensor</code> | PASS |
| <code>RNGTest.Uniform</code> | PASS |
| <code>RNGTest.Cauchy</code> | PASS |
| <code>RNGTest.LogNormal</code> | PASS |
| <code>RNGTest.Geometric</code> | PASS |
| <code>RNGTest.Exponential</code> | PASS |
| <code>RNGTest.Bernoulli_Tensor</code> | PASS |
| <code>RNGTest.Bernoulli_scalar</code> | PASS |
| <code>RNGTest.Bernoulli</code> | PASS |
| <code>RNGTest.Bernoulli_2</code> | PASS |
| <code>RNGTest.Bernoulli_p</code> | PASS |
| <code>RNGTest.Bernoulli_p_2</code> | PASS |
| <code>RNGTest.Bernoulli_out</code> | PASS |

<a id="on-83"></a>

### 83. dlconvertor_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00082.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test
```


| Case | Result |
|---|---|
| <code>TestDlconvertor.TestDlconvertor</code> | PASS |
| <code>TestDlconvertor.TestDlconvertorNoStrides</code> | PASS |
| <code>TestDlconvertorUnversioned.TestDlconvertor</code> | PASS |
| <code>TestDlconvertorUnversioned.TestDlconvertorNoStrides</code> | PASS |

<a id="on-84"></a>

### 84. extension_backend_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00083.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test
```


| Case | Result |
|---|---|
| <code>BackendExtensionTest.TestRegisterOp</code> | PASS |

<a id="on-85"></a>

### 85. functional_test

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00084.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/functional_test
```


| Case | Result |
|---|---|
| <code>FMapTest.RvalueVectorReusesStorageForSameType</code> | PASS |
| <code>FMapTest.RvalueBoolVectorSupportsProxyReferences</code> | PASS |
| <code>FMapTest.RvalueVectorConsumesElementsWhenCallableAcceptsValue</code> | PASS |
| <code>FMapTest.RvalueVectorSupportsConstReferenceCallable</code> | PASS |
| <code>FMapTest.RvalueVectorFallsBackToLvalueCallable</code> | PASS |
| <code>FMapTest.RvalueVectorPrefersRvalueOverload</code> | PASS |
| <code>FMapTest.RvalueVectorFallsBackForCopyOnlyByValueCallable</code> | PASS |
| <code>FMapTest.RvalueVectorConstructorConsumesElements</code> | PASS |
| <code>FMapTest.RvalueVectorConstructorReusesStorageForSameType</code> | PASS |
| <code>FilterTest.RvalueVectorReusesStorage</code> | PASS |
| <code>FilterTest.RvalueVectorSupportsMoveOnlyElements</code> | PASS |
| <code>FilterTest.RvalueVectorFallsBackForCopyOnlyElements</code> | PASS |
| <code>FilterTest.RvalueBoolVectorSupportsProxyReferences</code> | PASS |

<a id="on-86"></a>

### 86. half_test

**PASS** · exit 0 · 9 GoogleTest results · 9 passed · E1 · UID 2000 · <code>entry-00085.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/half_test
```


| Case | Result |
|---|---|
| <code>TestHalf.Arithmetic</code> | PASS |
| <code>TestHalf.Comparisons</code> | PASS |
| <code>TestHalf.Cast</code> | PASS |
| <code>TestHalf.Construction</code> | PASS |
| <code>TestHalf.Half2String</code> | PASS |
| <code>TestHalf.HalfNumericLimits</code> | PASS |
| <code>TestHalf.CommonMath</code> | PASS |
| <code>TestHalf.ComplexHalf</code> | PASS |
| <code>TestBFloat16.BFloat16NumericLimits</code> | PASS |

<a id="on-87"></a>

### 87. index_kernel_utils_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00086.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test
```


| Case | Result |
|---|---|
| <code>IndexerTest.GathersExpectedElements</code> | PASS |

<a id="on-88"></a>

### 88. inline_container_test

**FAIL** · exit -11 · 13 isolated GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00087.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test
```

The single-process suite failed. Separate runs are listed below.

The runner announced 13 tests and logged 4 starts.

The combined invocation failed. The following per-case runs are separate executions and replace the partial case list.


Each filter below ran in a separate process. The exit status belongs to that invocation.


| Case | Result | Command | Exit |
|---|---|---|---|
| <code>PyTorchStreamWriterAndReader.SaveAndLoad</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoad</code> | 0 |
| <code>PyTorchStreamWriterAndReader.LoadWithMultiThreads</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreads</code> | 0 |
| <code>PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.SaveAndLoadWithAllocator</code> | 0 |
| <code>PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PyTorchStreamWriterAndReader.LoadWithMultiThreadsWithAllocator</code> | 0 |
| <code>PytorchStreamWriterAndReader.GetNonexistentRecordThrows</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.GetNonexistentRecordThrows</code> | 0 |
| <code>PytorchStreamWriterAndReader.SkipDebugRecords</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.SkipDebugRecords</code> | 0 |
| <code>PytorchStreamWriterAndReader.ValidSerializationId</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.ValidSerializationId</code> | 0 |
| <code>PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.SkipDuplicateSerializationIdRecords</code> | 0 |
| <code>PytorchStreamWriterAndReader.LogAPIUsageMetadata</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=PytorchStreamWriterAndReader.LogAPIUsageMetadata</code> | 0 |
| <code>MemoryReadAdapterTest.ClampsReadsToBufferSize</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=MemoryReadAdapterTest.ClampsReadsToBufferSize</code> | 0 |
| <code>ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/0</code> | 0 |
| <code>ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/1</code> | 0 |
| <code>ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2</code> | PASS | <code>/usr/lib64/python3.15/site-packages/torch/test/inline_container_test --gtest_filter=ChunkRecordIteratorTestGroup/ChunkRecordIteratorTest.ChunkRead/2</code> | 0 |

<a id="on-89"></a>

### 89. ivalue_test

**PASS** · exit 0 · 41 GoogleTest results · 41 passed · E1 · UID 2000 · <code>entry-00088.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test
```


| Case | Result |
|---|---|
| <code>IValueTest.Basic</code> | PASS |
| <code>IValueTest.BasicStorage</code> | PASS |
| <code>IValueTest.ComplexDict</code> | PASS |
| <code>IValueTest.Swap</code> | PASS |
| <code>IValueTest.CopyConstruct</code> | PASS |
| <code>IValueTest.MoveConstruct</code> | PASS |
| <code>IValueTest.CopyAssign</code> | PASS |
| <code>IValueTest.MoveAssign</code> | PASS |
| <code>IValueTest.Tuple</code> | PASS |
| <code>IValueTest.unsafeRemoveAttr</code> | PASS |
| <code>IValueTest.TuplePrint</code> | PASS |
| <code>IValueTest.ComplexIValuePrint</code> | PASS |
| <code>IValueTest.Complex</code> | PASS |
| <code>IValueTest.BasicFuture</code> | PASS |
| <code>IValueTest.FutureCallbacks</code> | PASS |
| <code>IValueTest.FutureExceptions</code> | PASS |
| <code>IValueTest.FutureSetError</code> | PASS |
| <code>IValueTest.ValueEquality</code> | PASS |
| <code>IValueTest.TensorEquality</code> | PASS |
| <code>IValueTest.ListEquality</code> | PASS |
| <code>IValueTest.DictEquality</code> | PASS |
| <code>IValueTest.DictEqualityDifferentOrder</code> | PASS |
| <code>IValueTest.ListNestedEquality</code> | PASS |
| <code>IValueTest.StreamEquality</code> | PASS |
| <code>IValueTest.EnumEquality</code> | PASS |
| <code>IValueTest.isPtrType</code> | PASS |
| <code>IValueTest.isAliasOf</code> | PASS |
| <code>IValueTest.toSymIntList</code> | PASS |
| <code>IValueTest.toSymIntListTemplate</code> | PASS |
| <code>IValueTest.toSymIntVector</code> | PASS |
| <code>IValueTest.internalToPointer</code> | PASS |
| <code>IValueTest.IdentityComparisonAndHashing</code> | PASS |
| <code>IValueTest.IdentityAndHashing_SparseCOO</code> | PASS |
| <code>IValueTest.getSubValues</code> | PASS |
| <code>IValueTest.ScalarBool</code> | PASS |
| <code>IValueTest.ToWeakAndBack</code> | PASS |
| <code>IValueTest.UseCountCornerCases</code> | PASS |
| <code>TupleElementsTest.Basic</code> | PASS |
| <code>TupleElementsTest.Resize</code> | PASS |
| <code>TupleElementsTest.CopyAndMoveConstruct</code> | PASS |
| <code>TupleElementsTest.CopyAndMoveAssign</code> | PASS |

<a id="on-90"></a>

### 90. kernel_function_legacy_test

**PASS** · exit 0 · 48 GoogleTest results · 48 passed · E1 · UID 2000 · <code>entry-00089.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails</code> | PASS |

<a id="on-91"></a>

### 91. kernel_function_test

**PASS** · exit 0 · 37 GoogleTest results · 37 passed · E1 · UID 2000 · <code>entry-00090.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenCatchAllKernel_whenRegisteredWithTorchLibraryAndTorchFn_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctionBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails</code> | PASS |
| <code>NewOperatorRegistrationTestFunctionBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore</code> | PASS |

<a id="on-92"></a>

### 92. kernel_lambda_legacy_test

**PASS** · exit 0 · 48 GoogleTest results · 48 passed · E1 · UID 2000 · <code>entry-00091.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredInConstructor_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorVectorInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithLegacyTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithStringListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithUnorderedMapOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfList_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithMapOfListOfMap_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMap_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithListOfMapOfIntList_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLegacyLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails</code> | PASS |

<a id="on-93"></a>

### 93. kernel_lambda_test

**PASS** · exit 0 · 36 GoogleTest results · 36 passed · E1 · UID 2000 · <code>entry-00092.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenOutOfLineKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestLambdaBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails</code> | PASS |

<a id="on-94"></a>

### 94. kernel_stackbased_test

**PASS** · exit 0 · 9 GoogleTest results · 9 passed · E1 · UID 2000 · <code>entry-00093.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistrationRunsOutOfScope_thenCannotBeCalledAnymore</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenFailsBecauseItCannotInferFromStackBasedKernel</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.givenKernel_whenRegistered_thenCanAlsoBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestStackBasedKernel.callKernelsWithDispatchKeySetConvention_redispatchesToLowerPriorityKernels</code> | PASS |

<a id="on-95"></a>

### 95. lazy_tensor_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00094.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test
```


| Case | Result |
|---|---|
| <code>XlaTensorTest.TestNoStorage</code> | PASS |
| <code>LazyTensorTest.TestNoStorage</code> | PASS |

<a id="on-96"></a>

### 96. legacy_vmap_test

**PASS** · exit 0 · 23 GoogleTest results · 23 passed · E1 · UID 2000 · <code>entry-00095.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test
```


| Case | Result |
|---|---|
| <code>VmapTest.TestBatchedTensor</code> | PASS |
| <code>VmapTest.TestBatchedTensorMaxLevel</code> | PASS |
| <code>VmapTest.TestBatchedTensorActualDim</code> | PASS |
| <code>VmapTest.TestMultiBatchVmapTransform</code> | PASS |
| <code>VmapTest.TestVmapPhysicalViewGetPhysicalDim</code> | PASS |
| <code>VmapTest.TestVmapPhysicalViewGetPhysicalDims</code> | PASS |
| <code>VmapTest.TestVmapPhysicalViewNewLogicalFromPhysical</code> | PASS |
| <code>VmapTest.TestBatchedTensorSum</code> | PASS |
| <code>VmapTest.TestBroadcastingVmapTransformBatchedBatched</code> | PASS |
| <code>VmapTest.TestBroadcastingVmapTransformBatchedUnbatched</code> | PASS |
| <code>VmapTest.TestBroadcastingVmapTransformMaxLevels</code> | PASS |
| <code>VmapTest.TestBatchedTensorMul</code> | PASS |
| <code>VmapTest.TestBatchedTensorSize</code> | PASS |
| <code>VmapTest.TestVmapPhysicalViewGetPhysicalShape</code> | PASS |
| <code>VmapTest.TestBatchedTensorExpand</code> | PASS |
| <code>VmapTest.TestBatchedTensorUnsqueeze</code> | PASS |
| <code>VmapTest.TestBatchedTensorSqueeze</code> | PASS |
| <code>VmapTest.TestBatchedTensorTranspose</code> | PASS |
| <code>VmapTest.TestBatchedTensorPermute</code> | PASS |
| <code>VmapTest.TestMultiBatchVmapTransformBatchedBatched</code> | PASS |
| <code>VmapTest.TestMultiBatchVmapTransformBatchedUnbatched</code> | PASS |
| <code>VmapTest.TestMultiBatchVmapTransformMaxLevels</code> | PASS |
| <code>VmapTest.TestMultiBatchVmapTransformMultipleTensors</code> | PASS |

<a id="on-97"></a>

### 97. make_boxed_from_unboxed_functor_test

**PASS** · exit 0 · 39 GoogleTest results · 39 passed · E1 · UID 2000 · <code>entry-00096.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test
```


| Case | Result |
|---|---|
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInOneRegistrar_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMultipleOperatorsAndKernels_whenRegisteredInMultipleRegistrars_thenCallsRightKernel</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithZeroOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByReference_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorInputByValue_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithIntListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTensorListInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithDictOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithTupleInput_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithCache_thenCacheIsKeptCorrectly</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithConstructorArg_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithMultipleConstructorArgs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutAnyArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenFallbackKernelWithoutTensorArguments_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withoutOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withOutput_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernelWithOptionalInputs_withMultipleOutputs_whenRegistered_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegistered_thenCanBeCalledUnboxed</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenKernel_whenRegisteredCatchAllWithoutSpecifyingSchema_thenInfersSchema</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumArguments_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentArgumentType_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentNumReturns_whenRegistering_thenFails</code> | PASS |
| <code>OperatorRegistrationTestFunctorBasedKernel.givenMismatchedKernel_withDifferentReturnTypes_whenRegistering_thenFails</code> | PASS |

<a id="on-98"></a>

### 98. math_kernel_test

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00097.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test
```


| Case | Result |
|---|---|
| <code>MathKernelTest.NativeGroupNorm</code> | PASS |
| <code>MathKernelTest.NativeLayerNorm</code> | PASS |
| <code>MathKernelTest.Addr</code> | PASS |
| <code>MathKernelTest.SiluBackward</code> | PASS |
| <code>MathKernelTest.MishBackward</code> | PASS |
| <code>MathKernelTest.Bmm</code> | PASS |

<a id="on-99"></a>

### 99. memory_format_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00098.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test
```


| Case | Result |
|---|---|
| <code>MemoryFormatTest.SetMemoryFormat</code> | PASS |
| <code>MemoryFormatTest.TransposeMemoryFormat</code> | PASS |
| <code>MemoryFormatTest.SliceStepTwoMemoryFormat</code> | PASS |
| <code>MemoryFormatTest.SliceFirstMemoryFormat</code> | PASS |

<a id="on-100"></a>

### 100. memory_overlapping_test

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00099.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test
```


| Case | Result |
|---|---|
| <code>MemoryOverlapTest.TensorExpanded</code> | PASS |
| <code>MemoryOverlapTest.ScalarExpanded</code> | PASS |
| <code>MemoryOverlapTest.NonContiguousTensor</code> | PASS |
| <code>MemoryOverlapTest.NonContiguousExpandedTensor</code> | PASS |
| <code>MemoryOverlapTest.ContiguousTensor</code> | PASS |
| <code>MemoryOverlapTest.ContiguousExpandedTensor</code> | PASS |

<a id="on-101"></a>

### 101. mobile_memory_cleanup

**PASS** · exit 0 · E1 · UID 2000 · <code>entry-00100.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup
```

<a id="on-102"></a>

### 102. native_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00101.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/native_test
```


| Case | Result |
|---|---|
| <code>TestNative.NativeTestCPU</code> | PASS |
| <code>TestNative.NativeTestGPU</code> | PASS |

<a id="on-103"></a>

### 103. op_allowlist_test

**PASS** · exit 0 · E1 · UID 2000 · <code>entry-00102.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test
```

<a id="on-104"></a>

### 104. op_registration_test

**PASS** · exit 0 · 79 GoogleTest results · 79 passed · E1 · UID 2000 · <code>entry-00103.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test
```


Case results · [1–79](cases/riscv64-on-104-1.md)

<a id="on-105"></a>

### 105. operator_name_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00104.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test
```


| Case | Result |
|---|---|
| <code>OperatorNameTest.SetNamespaceIfNotSetWithoutExistingNamespace</code> | PASS |
| <code>OperatorNameTest.SetNamespaceIfNotSetWithExistingNamespace</code> | PASS |

<a id="on-106"></a>

### 106. operators_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00105.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/operators_test
```


| Case | Result |
|---|---|
| <code>OperatorsTest.TestFunctionDecltype</code> | PASS |
| <code>OperatorsTest.TestMethodOnlyDecltype</code> | PASS |
| <code>OperatorsTest.Test_ATEN_FN</code> | PASS |
| <code>OperatorsTest.TestOutVariantIsFaithful</code> | PASS |

<a id="on-107"></a>

### 107. packedtensoraccessor_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00106.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test
```


| Case | Result |
|---|---|
| <code>PackedtensoraccessorTest.TransposeTest</code> | PASS |

<a id="on-108"></a>

### 108. pow_test

**PASS** · exit 0 · 13 GoogleTest results · 13 passed · E1 · UID 2000 · <code>entry-00107.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/pow_test
```


| Case | Result |
|---|---|
| <code>PowTest.IntTensorPowAllScalars</code> | PASS |
| <code>PowTest.LongTensorPowAllScalars</code> | PASS |
| <code>PowTest.FloatTensorPowAllScalars</code> | PASS |
| <code>PowTest.DoubleTensorPowAllScalars</code> | PASS |
| <code>PowTest.IntScalarPowAllTensors</code> | PASS |
| <code>PowTest.LongScalarPowAllTensors</code> | PASS |
| <code>PowTest.FloatScalarPowAllTensors</code> | PASS |
| <code>PowTest.DoubleScalarPowAllTensors</code> | PASS |
| <code>PowTest.IntTensorPowIntTensor</code> | PASS |
| <code>PowTest.LongTensorPowLongTensor</code> | PASS |
| <code>PowTest.FloatTensorPowFloatTensor</code> | PASS |
| <code>PowTest.DoubleTensorPowDoubleTensor</code> | PASS |
| <code>PowTest.TestIntegralPow</code> | PASS |

<a id="on-109"></a>

### 109. quantized_test

**PASS** · exit 0 · 9 GoogleTest results · 9 passed · E1 · UID 2000 · <code>entry-00108.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/quantized_test
```


| Case | Result |
|---|---|
| <code>TestQTensor.QuantDequantAPIs</code> | PASS |
| <code>TestQTensor.RoundingMode</code> | PASS |
| <code>TestQTensor.Item</code> | PASS |
| <code>TestQTensor.EmptyQuantized</code> | PASS |
| <code>TestQTensor.EmptyPerchannelQuantized</code> | PASS |
| <code>TestQTensor.QuantizePerChannel4d</code> | PASS |
| <code>TestQTensor.QuantizePerChannel4dChannelsLast</code> | PASS |
| <code>TestQTensor.FromBlobQuantizedPerTensor</code> | PASS |
| <code>TestQTensor.FromBlobQuantizedPerChannel</code> | PASS |

<a id="on-110"></a>

### 110. reduce_ops_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00109.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test
```


| Case | Result |
|---|---|
| <code>ReduceOpsTest.MaxValuesAndMinValues</code> | PASS |

<a id="on-111"></a>

### 111. reportMemoryUsage_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00110.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test
```


| Case | Result |
|---|---|
| <code>DefaultCPUAllocator.check_reporter</code> | PASS |

<a id="on-112"></a>

### 112. scalar_tensor_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00111.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test
```


| Case | Result |
|---|---|
| <code>TestScalarTensor.TestScalarTensorCPU</code> | PASS |
| <code>TestScalarTensor.TestScalarTensorCUDA</code> | PASS |
| <code>TestScalarTensor.TestScalarTensorMPS</code> | PASS |

<a id="on-113"></a>

### 113. scalar_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00112.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/scalar_test
```


| Case | Result |
|---|---|
| <code>TestScalar.TestScalar</code> | PASS |
| <code>TestScalar.TestConj</code> | PASS |
| <code>TestScalar.TestEqual</code> | PASS |
| <code>TestScalar.TestFormatting</code> | PASS |

<a id="on-114"></a>

### 114. stride_properties_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00113.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test
```


| Case | Result |
|---|---|
| <code>StridePropertiesTest.StrideIndicesTest</code> | PASS |
| <code>StridePropertiesTest.ZeroStrideIndicesEagerConsistencyTest</code> | PASS |
| <code>StridePropertiesTest.ExpandedStrideIndicesTest</code> | PASS |
| <code>StridePropertiesTest.SlicedStrideIndicesTest</code> | PASS |

<a id="on-115"></a>

### 115. tensor_iterator_test

**PASS** · exit 0 · 67 GoogleTest results · 67 passed · E1 · UID 2000 · <code>entry-00114.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test
```


Case results · [1–67](cases/riscv64-on-115-1.md)

<a id="on-116"></a>

### 116. test_parallel

**PASS** · exit 0 · 6 GoogleTest results · 6 passed · E1 · UID 2000 · <code>entry-00115.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/test_parallel
```


| Case | Result |
|---|---|
| <code>TestParallel.TestParallel</code> | PASS |
| <code>TestParallel.NestedParallel</code> | PASS |
| <code>TestParallel.NestedParallelThreadId</code> | PASS |
| <code>TestParallel.Exceptions</code> | PASS |
| <code>TestParallel.InvokeParallelNoUseAfterFree</code> | PASS |
| <code>TestParallel.IntraOpLaunchFuture</code> | PASS |

<a id="on-117"></a>

### 117. thread_init_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00116.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test
```


| Case | Result |
|---|---|
| <code>ThreadInitTest.ThreadInit</code> | PASS |

<a id="on-118"></a>

### 118. type_ptr_test

**PASS** · exit 0 · 4 GoogleTest results · 4 passed · E1 · UID 2000 · <code>entry-00117.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test
```


| Case | Result |
|---|---|
| <code>SingletonOrSharedTypePtr.Empty</code> | PASS |
| <code>SingletonOrSharedTypePtr.NonEmpty</code> | PASS |
| <code>SingletonOrSharedTypePtr.Comparison</code> | PASS |
| <code>SingletonOrSharedTypePtr.SingletonComparison</code> | PASS |

<a id="on-119"></a>

### 119. type_test

**PASS** · exit 0 · 9 GoogleTest results · 9 passed · E1 · UID 2000 · <code>entry-00118.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/type_test
```


| Case | Result |
|---|---|
| <code>TypeCustomPrinter.Basic</code> | PASS |
| <code>TypeCustomPrinter.ContainedTypes</code> | PASS |
| <code>TypeCustomPrinter.NamedTuples</code> | PASS |
| <code>TypeEquality.ClassBasic</code> | PASS |
| <code>TypeEquality.ClassInequality</code> | PASS |
| <code>TypeEquality.InterfaceEquality</code> | PASS |
| <code>TypeEquality.InterfaceInequality</code> | PASS |
| <code>TypeEquality.TupleEquality</code> | PASS |
| <code>TypeEquality.NamedTupleEquality</code> | PASS |

<a id="on-120"></a>

### 120. undefined_tensor_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00119.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test
```


| Case | Result |
|---|---|
| <code>TestUndefined.UndefinedTest</code> | PASS |

<a id="on-121"></a>

### 121. verify_api_visibility

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00120.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility
```


| Case | Result |
|---|---|
| <code>VerifyApiVisibility.Test</code> | PASS |

<a id="on-122"></a>

### 122. weakref_test

**PASS** · exit 0 · 3 GoogleTest results · 3 passed · E1 · UID 2000 · <code>entry-00121.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/weakref_test
```


| Case | Result |
|---|---|
| <code>TestWeakPointer.WeakPointerGetsInvalidated</code> | PASS |
| <code>TestWeakPointer.WeakPointerLock</code> | PASS |
| <code>TestWeakPointer.WeakUpdatesRefcountsTest</code> | PASS |

<a id="on-123"></a>

### 123. wrapdim_test

**PASS** · exit 0 · 1 GoogleTest results · 1 passed · E1 · UID 2000 · <code>entry-00122.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test
```


| Case | Result |
|---|---|
| <code>TestWrapdim.TestWrapdim</code> | PASS |

<a id="on-124"></a>

### 124. xla_tensor_test

**PASS** · exit 0 · 2 GoogleTest results · 2 passed · E1 · UID 2000 · <code>entry-00123.log</code>

```sh
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test
```


| Case | Result |
|---|---|
| <code>XlaTensorTest.TestNoStorage</code> | PASS |
| <code>XlaTensorTest.test_allocator_clone</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64.rpm'
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V python-torch-ruyiai
```

**smoke-0** · exit 0

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

</details>


<a id="case-isolated-validation"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/python-torch-ruyiai/riscv64-commands-and-output.md). These historical records are excluded from the current counts.
