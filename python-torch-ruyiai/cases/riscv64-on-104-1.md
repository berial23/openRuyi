# op_registration_test · 1–79

[Back to the test item](../riscv64-commands-and-output.md#on-104)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/lib64/python3.15/site-packages/torch/test/op_registration_test
```

79 passed.

| Case | Result |
|---|---|
| <code>OperatorRegistrationTest.whenRegisteringWithSchemaBeforeKernelInOptionsObject_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringWithSchemaAfterKernelInOptionsObject_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringWithNameBeforeKernelInOptionsObject_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringWithNameAfterKernelInOptionsObject_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringWithoutSchema_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.whenCallingOpWithWrongDispatchKey_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithCatchallKernel_whenCallingOp_thenCallsCatchallKernel</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithDispatchedKernelOutOfScope_whenRegisteringCatchallKernelAndCallingOp_thenCallsCatchallKernel</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithCatchallKernelOutOfScope_whenRegisteringDispatchedKernelAndCallingOp_thenCallsCatchallKernel</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithSchema_thenOnlyRegistersSchema</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithoutKernels_whenRegisteringWithoutSchema_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithoutKernels_whenRunningOutOfScope_thenSchemaIsGone</code> | PASS |
| <code>OperatorRegistrationTest.givenOpWithoutKernelsWithoutTensorInputs_whenRegistering_thenRegisters</code> | PASS |
| <code>OperatorRegistrationTest.givenMultipleKernelsWithSameDispatchKey_whenRegisteringInSameOpCall_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenMultipleCatchallKernels_whenRegisteringInSameOpCall_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringCPUTensorType_thenCanOnlyCallUnboxedWithCPUDispatchKey</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMultipleKernelsInSameOpCallAndCalling_thenCallsCorrectKernel</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndNoneCanInferSchema_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndNoneCanInferSchema_thenSucceeds</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMultipleKernelsByNameAndOnlyOneCanInferSchema_thenSucceeds</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMultipleKernelsBySchemaAndOnlyOneCanInferSchema_thenSucceeds</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringMismatchingKernelsInSameOpCall_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringBackendFallbackKernel_thenCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringBackendFallbackKernelForWrongBackend_thenCannotBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenRegularKernelCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForDifferentBackend_thenFallbackKernelCanBeCalled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndRegularKernelForSameBackend_thenCallsRegularKernel</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringAutogradKernel_thenCanCallAutogradKernel</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallAutogradKernel</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisteringAutogradKernelWithCatchAllKernel_thenCanCallCatchallKernel</code> | PASS |
| <code>OperatorRegistrationTest.AutogradBackendOverridesAutogradKernel</code> | PASS |
| <code>OperatorRegistrationTest.AutogradXLAOverridesAutogradKernel</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisterWithXLAKernelAndCatchAll_AutogradXLAIsNotFilled</code> | PASS |
| <code>OperatorRegistrationTest.whenRegisterWithLazyKernelAndCatchAll_AutogradLazyIsNotFilled</code> | PASS |
| <code>OperatorRegistrationTest.whenregisteringwithinvalidoverloadname</code> | PASS |
| <code>OperatorRegistrationTest.givenLambdaKernel_whenRegisteringWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenLambdaKernel_whenRegisteringCatchAllAndBackendWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenLambdaKernel_whenRegisteringBackendAndCatchAllWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenLambdaKernel_whenAccessingWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenLambdaKernel_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenTorchLibrary_whenRegisteringWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenTorchLibrary_whenAccessingWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.givenTorchLibrary_whenAccessingCatchAllWithMismatchingCppSignatures_thenFails</code> | PASS |
| <code>OperatorRegistrationTest.testAvailableArgTypes</code> | PASS |
| <code>OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_call_redispatchesToLowerPriorityKernels</code> | PASS |
| <code>OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_callBoxed_redispatchesToLowerPriorityKernels</code> | PASS |
| <code>OperatorRegistrationTest.callKernelsWithDispatchKeySetConvention_mixedCallingConventions_redispatchesToLowerPriorityKernels</code> | PASS |
| <code>OperatorRegistrationTest.getRegistrationsForDispatchKey</code> | PASS |
| <code>OperatorRegistrationTest.TestSymNonSymCompatibility</code> | PASS |
| <code>OperatorRegistrationTest.TestSymSymCompatibility</code> | PASS |
| <code>OperatorRegistrationTest.TestSymSymRefCompatibility</code> | PASS |
| <code>NewOperatorRegistrationTest.erroroutwithinvalidoverloadname</code> | PASS |
| <code>NewOperatorRegistrationTest.testBasics</code> | PASS |
| <code>NewOperatorRegistrationTest.importTopLevel</code> | PASS |
| <code>NewOperatorRegistrationTest.overload</code> | PASS |
| <code>NewOperatorRegistrationTest.importNamespace</code> | PASS |
| <code>NewOperatorRegistrationTest.schema</code> | PASS |
| <code>NewOperatorRegistrationTest.whenRegisteringBackendFallbackKernelAndCatchallKernelForSameBackend_thenCallsFallbackKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.whenRegisteringAutogradKernelWithRegularKernel_thenCanCallRegularKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchWithCompositeImplicitAutogradAndCatchAllKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.AutogradBackendOverridesCompositeImplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.BackendOverridesCompositeImplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchWithCompositeExplicitAutogradAndCompositeImplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.BackendOverridesCompositeExplicitAutogradKernel</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatch</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchAutogradPrecedence</code> | PASS |
| <code>NewOperatorRegistrationTest.throwsWhenRegisterToBackendMapsToAutogradOther</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchMultipleTensors</code> | PASS |
| <code>NewOperatorRegistrationTest.registerCompositeImplicitAutogradWithCPUKernel_andCallAutogradOtherKernel_callsComposite</code> | PASS |
| <code>NewOperatorRegistrationTest.dispatchMultiple</code> | PASS |
| <code>NewOperatorRegistrationTest.fallback</code> | PASS |
| <code>NewOperatorRegistrationTest.BackendSelectRedispatchesToCPU</code> | PASS |
| <code>NewOperatorRegistrationTest.TorchLibraryTwiceIsError</code> | PASS |
| <code>NewOperatorRegistrationTest.CppFunction</code> | PASS |
| <code>NewOperatorRegistrationTest.testDelayedListener</code> | PASS |
| <code>NewOperatorRegistrationTest.testImplNoDefGetsCaught</code> | PASS |
