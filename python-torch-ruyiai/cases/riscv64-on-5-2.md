# test_api · 951–1024

[Back to the test item](../riscv64-commands-and-output.md#on-5)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_api
```

74 passed.

| Case | Result |
|---|---|
| <code>TensorIndexingTest.TestSetitemScalars</code> | PASS |
| <code>TensorIndexingTest.TestBasicAdvancedCombined</code> | PASS |
| <code>TensorIndexingTest.TestIntAssignment</code> | PASS |
| <code>TensorIndexingTest.TestByteTensorAssignment</code> | PASS |
| <code>TensorIndexingTest.TestVariableSlicing</code> | PASS |
| <code>TensorIndexingTest.TestEllipsisTensor</code> | PASS |
| <code>TensorIndexingTest.TestOutOfBoundIndex</code> | PASS |
| <code>TensorIndexingTest.TestZeroDimIndex</code> | PASS |
| <code>NumpyTests.TestNoneIndex</code> | PASS |
| <code>NumpyTests.TestEmptyFancyIndex</code> | PASS |
| <code>NumpyTests.TestEllipsisIndex</code> | PASS |
| <code>NumpyTests.TestSingleIntIndex</code> | PASS |
| <code>NumpyTests.TestSingleBoolIndex</code> | PASS |
| <code>NumpyTests.TestBooleanShapeMismatch</code> | PASS |
| <code>NumpyTests.TestBooleanIndexingOnedim</code> | PASS |
| <code>NumpyTests.TestBooleanAssignmentValueMismatch</code> | PASS |
| <code>NumpyTests.TestBooleanIndexingTwodim</code> | PASS |
| <code>NumpyTests.TestBooleanIndexingWeirdness</code> | PASS |
| <code>NumpyTests.TestBooleanIndexingWeirdnessTensors</code> | PASS |
| <code>NumpyTests.TestBooleanIndexingAlldims</code> | PASS |
| <code>NumpyTests.TestBooleanListIndexing</code> | PASS |
| <code>NumpyTests.TestEverythingReturnsViews</code> | PASS |
| <code>NumpyTests.TestBroaderrorsIndexing</code> | PASS |
| <code>NumpyTests.TestTrivialFancyOutOfBounds</code> | PASS |
| <code>NumpyTests.TestIndexIsLarger</code> | PASS |
| <code>NumpyTests.TestBroadcastSubspace</code> | PASS |
| <code>TensorOptionsTest.DefaultsToTheRightValues</code> | PASS |
| <code>TensorOptionsTest.UtilityFunctionsReturnTheRightTensorOptions</code> | PASS |
| <code>TensorOptionsTest.ConstructsWellFromCPUTypes</code> | PASS |
| <code>TensorOptionsTest.ConstructsWellFromCPUTensors</code> | PASS |
| <code>TensorOptionsTest.ConstructsWellFromVariables</code> | PASS |
| <code>TensorOptionsTest.MkldnnDeviceAllocationFailsCleanly</code> | PASS |
| <code>DeviceTest.ParsesCorrectlyFromString</code> | PASS |
| <code>DefaultDtypeTest.CanSetAndGetDefaultDtype</code> | PASS |
| <code>DefaultDtypeTest.NewTensorOptionsHasCorrectDefault</code> | PASS |
| <code>DefaultDtypeTest.NewTensorsHaveCorrectDefaultDtype</code> | PASS |
| <code>TorchIncludeTest.GetSetNumThreads</code> | PASS |
| <code>InferenceModeTest.TestTLSState</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorCreation</code> | PASS |
| <code>InferenceModeTest.TestExistingAutogradSession</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInInferenceModeFunctionalOp</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInInferenceModeInplaceOp</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInInferenceModeViewOp</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInNormalModeFunctionalOp</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInNormalModeInplaceOp</code> | PASS |
| <code>InferenceModeTest.TestInferenceTensorInNormalModeViewOp</code> | PASS |
| <code>InferenceModeTest.TestNormalTensorInplaceOutputInInferenceMode</code> | PASS |
| <code>InferenceModeTest.TestNormalTensorInplaceOutputInNormalMode</code> | PASS |
| <code>InferenceModeTest.TestNormalTensorViewOutputInInferenceMode</code> | PASS |
| <code>InferenceModeTest.TestNormalTensorViewOutputInNormalMode</code> | PASS |
| <code>InferenceModeTest.TestMixInferenceAndNormalTensorFunctionalOp</code> | PASS |
| <code>InferenceModeTest.TestMixInferenceAndNormalTensorInplaceOp</code> | PASS |
| <code>InferenceModeTest.TestMixInferenceAndNormalTensorViewOp</code> | PASS |
| <code>InferenceModeTest.TestHandleDirectViewOnRebase</code> | PASS |
| <code>InferenceModeTest.TestHandleInDirectViewOnRebase</code> | PASS |
| <code>InferenceModeTest.TestCreationMetaPropagation</code> | PASS |
| <code>InferenceModeTest.TestCreationMetaPropagationInput</code> | PASS |
| <code>InferenceModeTest.TestInplaceCopyOnInferenceTensor</code> | PASS |
| <code>InferenceModeTest.TestSetRequiresGradInNormalMode</code> | PASS |
| <code>InferenceModeTest.TestAccessVersionCounter</code> | PASS |
| <code>InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor</code> | PASS |
| <code>InferenceModeTest.TestComplexViewInInferenceMode</code> | PASS |
| <code>InferenceModeTest.TestComplexViewInNormalMode</code> | PASS |
| <code>InferenceModeTest.TestCustomFunction</code> | PASS |
| <code>InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning</code> | PASS |
| <code>GradModeTest.TestRequiresGradFunctionalOp</code> | PASS |
| <code>GradModeTest.TestRequiresGradInplaceOp</code> | PASS |
| <code>GradModeTest.TestRequiresGradViewOp</code> | PASS |
| <code>GradModeTest.TestRequiresGradViewOpExiting</code> | PASS |
| <code>OperationTest.Lerp</code> | PASS |
| <code>OperationTest.Cross</code> | PASS |
| <code>OperationTest.Linear_out</code> | PASS |
| <code>NestedIntTest.Comparisons</code> | PASS |
| <code>NestedIntTest.WithFactor</code> | PASS |
