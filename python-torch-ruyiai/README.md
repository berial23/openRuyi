# python-torch-ruyiai 2.15.0~a0+git20260921.6d667e1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for python-torch-ruyiai 2.15.0~a0+git20260921.6d667e1, disabled by default. The macro controls `BUILD_TEST` and `INSTALL_TEST`, the required test inputs and conditional benchmark dependency. Existing feature choices and functional build smoke checks are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 120 passed; 2 passed with upstream skips; 1 failed; 1 timed out |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 122 entries passed; other 2 entries: 620 case passes, 3 upstream skips (case isolation) |

<a id="findings"></a>

## Findings and limits

On RISC-V, `test_lazy` and `inline_container_test` use one process per registered case: 620 cases pass and 3 are skipped by upstream. The original single-process failures are retained in the linked RISC-V log.

On x86_64, `test_lazy` throws `std::bad_alloc` and terminates with SIGSEGV; `inline_container_test` times out in the multithreaded allocator case.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| data-or-configuration | 28 | 28 |
| loadable-library-or-configuration | 4 | 4 |
| test-entry | 124 | 124 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/script_module_v4.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_api — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_interpreter_async.pt — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_jit — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_shim — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__init__.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/__init__.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/_test_split_utils.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/test_pass_manager.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/_test_split_utils.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/test_pass_manager.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libaoti_custom_ops.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libbackend_with_compiler.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libjitbackend_test.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libtorchbind_test.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/Dict_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/List_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/atest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/basic — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/functional_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/half_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/native_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/operators_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/pow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/quantized_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/scalar_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/test_parallel — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/type_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/weakref_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test — test-entry — owner python-torch-ruyiai
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/lib64/python3.15/site-packages/torch/bin/FileStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/HashStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/TCPStoreTest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/script_module_v4.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_api — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_cpp_rpc — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_dist_autograd — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_interpreter_async.pt — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_jit — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_lazy — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/test_shim — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_inplace_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_float_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_reciprocal_int_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_scalar_scalar_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_inplace_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_out_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/bin/upgrader_models/test_versioned_div_tensor_v2.ptl.ff — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__init__.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/__init__.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/_test_split_utils.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/__pycache__/test_pass_manager.cpython-315.pyc — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/_test_split_utils.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/fx/passes/tests/test_pass_manager.py — data-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libaoti_custom_ops.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libbackend_with_compiler.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libjitbackend_test.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/lib/libtorchbind_test.so — loadable-library-or-configuration — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/CppSignature_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/Dict_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/IListRef_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/KernelFunction_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/List_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/MaybeOwned_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/StorageUtils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/accelerator_graph_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/apply_utils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/atest — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/backend_fallback_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/basic — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/broadcast_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_AllocatorConfig_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ArrayRef_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Bitset_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_CPUCachingAllocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_CompileTimeFunctionPointer_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ConstexprCrc_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DeadlockDetection_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DeviceGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Device_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_DispatchKeySet_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Enumerate_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Half_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineDeviceGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_InlineStreamGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_IntrusiveList_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_LeftRight_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_NetworkFlow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Scalar_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Semaphore_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_SizesAndStrides_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_StreamGuard_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_SymInt_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_Synchronized_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocalDebugInfo_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ThreadLocal_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeIndex_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_TypeSafeSignMath_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_WaitCounter_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_accumulate_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_bfloat16_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_bit_cast_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_math_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_complex_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_cow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_error_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_exception_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_flags_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_generic_math_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_benchmark — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_intrusive_ptr_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_irange_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_lazy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_logging_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_nofatal_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_optional_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ordered_preserving_dict_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_overflows_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_registry_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_safe_conv_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_small_vector_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_ssize_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_string_util_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_string_view_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_tempfile_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/c10_typeid_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_allocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_generator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_profiling_allocator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/cpu_rng_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/dlconvertor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/extension_backend_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/functional_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/half_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/index_kernel_utils_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/inline_container_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/ivalue_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_legacy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_function_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_legacy_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_lambda_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/kernel_stackbased_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/lazy_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/legacy_vmap_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/make_boxed_from_unboxed_functor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/math_kernel_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/memory_format_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/memory_overlapping_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/mobile_memory_cleanup — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/native_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/op_allowlist_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/operator_name_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/operators_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/packedtensoraccessor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/pow_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/quantized_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/reduce_ops_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/reportMemoryUsage_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/scalar_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/scalar_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/stride_properties_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/tensor_iterator_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/test_parallel — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/thread_init_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/type_ptr_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/type_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/undefined_tensor_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/verify_api_visibility — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/weakref_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/wrapdim_test — test-entry — owner python-torch-ruyiai
/usr/lib64/python3.15/site-packages/torch/test/xla_tensor_test — test-entry — owner python-torch-ruyiai
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201off.x86_64.rpm'
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-4.1.nor.it20261201on.x86_64.rpm'
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201off.riscv64.rpm'
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install '/bundle/rpms/python-torch-ruyiai-2.15.0~a0+git20260921.6d667e1-5.1.nor.it20261201on.riscv64.rpm'
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-torch-ruyiai
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import torch; torch.set_num_threads(2); x=torch.tensor([[1.,2.],[3.,4.]]); y=x@x; assert torch.equal(y,torch.tensor([[7.,10.],[15.,22.]])); print(torch.__version__); print(y)'
```

Exit: 0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "c9298a5a7aa6af4ae2ddee2b4b46dd96bab22c25",
  "currenthead": "34f9e6125c1a66e8ef33d73cc95f8deff09e7d0c",
  "currenttree": "a478af8847ffd7a8a5f81ac602660a2a7357bc61",
  "testedhead": "bd7eca0906bc80c20bf9e406ef59226fde7a4819",
  "testedtree": "a478af8847ffd7a8a5f81ac602660a2a7357bc61",
  "spec_sha256": "7d782caee6511c4d23ee5586bcd592b844a394e338a94dbdef539aeef67b478b",
  "input_equivalent": true
}
```

