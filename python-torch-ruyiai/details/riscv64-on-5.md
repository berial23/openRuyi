# python-torch-ruyiai · riscv64 · ON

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

<a id="on-5"></a>

## 5. test_api · 1,024 passed

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_api
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 1024 tests from 51 test suites.
[----------] Global test environment set-up.
[----------] 11 tests from AutogradAPITests
[ RUN      ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor (1 ms)
[ RUN      ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor
[       OK ] AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor (0 ms)
[ RUN      ] AutogradAPITests.BackwardSimpleTest
[       OK ] AutogradAPITests.BackwardSimpleTest (1 ms)
[ RUN      ] AutogradAPITests.BackwardTest
[W1220 13:54:35.702821205 engine.cpp:1450] Warning: Using backward() with create_graph=True will create a reference cycle between the parameter and its gradient which can cause a memory leak. We recommend using autograd.grad when creating the graph to avoid this. If you have to use this function, make sure to reset the .grad fields of your parameters to None after use to break the cycle and avoid the leak. (function operator())
[       OK ] AutogradAPITests.BackwardTest (0 ms)
[ RUN      ] AutogradAPITests.GradSimpleTest
[       OK ] AutogradAPITests.GradSimpleTest (0 ms)
[ RUN      ] AutogradAPITests.GradTest
[       OK ] AutogradAPITests.GradTest (0 ms)
[ RUN      ] AutogradAPITests.GradNonLeafTest
[W1220 13:54:35.705731008 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706047162 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706367650 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[W1220 13:54:35.706677096 TensorBody.h:493] Warning: The .grad attribute of a Tensor that is not a leaf Tensor is being accessed. Its .grad attribute won't be populated during autograd.backward(). If you indeed want the .grad field to be populated for a non-leaf Tensor, use .retain_grad() on the non-leaf Tensor. If you access the non-leaf Tensor by mistake, make sure you access the leaf Tensor instead. See github.com/pytorch/pytorch/pull/30531 for more information. (function grad)
[       OK ] AutogradAPITests.GradNonLeafTest (2 ms)
[ RUN      ] AutogradAPITests.GradUnreachableTest
[       OK ] AutogradAPITests.GradUnreachableTest (1 ms)
[ RUN      ] AutogradAPITests.EmptyInput
[       OK ] AutogradAPITests.EmptyInput (0 ms)
[ RUN      ] AutogradAPITests.RetainGrad
[       OK ] AutogradAPITests.RetainGrad (0 ms)
[ RUN      ] AutogradAPITests.AnomalyMode
[W1220 13:54:35.709631273 anomaly_mode.cpp:26] Warning: This mode should be enabled only for debugging as the different tests will slow down your program execution. (function operator())
[       OK ] AutogradAPITests.AnomalyMode (121 ms)
[----------] 11 tests from AutogradAPITests (131 ms total)

[----------] 35 tests from CustomAutogradTest
[ RUN      ] CustomAutogradTest.GradUnreachableDiscoveryTest
[       OK ] CustomAutogradTest.GradUnreachableDiscoveryTest (0 ms)
[ RUN      ] CustomAutogradTest.CustomFunctionReturnInputAsIsAndSavesIt
[       OK ] CustomAutogradTest.CustomFunctionReturnInputAsIsAndSavesIt (0 ms)
[ RUN      ] CustomAutogradTest.CppNodeReleaseResourcesBreaksRefCycle
[       OK ] CustomAutogradTest.CppNodeReleaseResourcesBreaksRefCycle (0 ms)
[ RUN      ] CustomAutogradTest.CustomFunction
[       OK ] CustomAutogradTest.CustomFunction (0 ms)
[ RUN      ] CustomAutogradTest.CustomFunctionWithTensorList
[       OK ] CustomAutogradTest.CustomFunctionWithTensorList (0 ms)
[ RUN      ] CustomAutogradTest.GraphTaskTrimEdges
[       OK ] CustomAutogradTest.GraphTaskTrimEdges (0 ms)
[ RUN      ] CustomAutogradTest.FunctionReturnsInput
[       OK ] CustomAutogradTest.FunctionReturnsInput (0 ms)
[ RUN      ] CustomAutogradTest.FunctionReturnsUndefined
[       OK ] CustomAutogradTest.FunctionReturnsUndefined (0 ms)
[ RUN      ] CustomAutogradTest.MaterializeGrads
[       OK ] CustomAutogradTest.MaterializeGrads (0 ms)
[ RUN      ] CustomAutogradTest.DontMaterializeGrads
[       OK ] CustomAutogradTest.DontMaterializeGrads (0 ms)
[ RUN      ] CustomAutogradTest.NoGradCustomFunction
[       OK ] CustomAutogradTest.NoGradCustomFunction (0 ms)
[ RUN      ] CustomAutogradTest.MarkDirty
[       OK ] CustomAutogradTest.MarkDirty (0 ms)
[ RUN      ] CustomAutogradTest.MarkNonDifferentiable
[       OK ] CustomAutogradTest.MarkNonDifferentiable (0 ms)
[ RUN      ] CustomAutogradTest.MarkNonDifferentiableMixed
[       OK ] CustomAutogradTest.MarkNonDifferentiableMixed (0 ms)
[ RUN      ] CustomAutogradTest.MarkNonDifferentiableNone
[       OK ] CustomAutogradTest.MarkNonDifferentiableNone (0 ms)
[ RUN      ] CustomAutogradTest.ReturnLeafInplace
[       OK ] CustomAutogradTest.ReturnLeafInplace (0 ms)
[ RUN      ] CustomAutogradTest.ReturnDuplicateInplace
[       OK ] CustomAutogradTest.ReturnDuplicateInplace (0 ms)
[ RUN      ] CustomAutogradTest.ReturnDuplicate
[       OK ] CustomAutogradTest.ReturnDuplicate (0 ms)
[ RUN      ] CustomAutogradTest.SaveEmptyForBackward
[       OK ] CustomAutogradTest.SaveEmptyForBackward (0 ms)
[ RUN      ] CustomAutogradTest.InvalidGradients
[       OK ] CustomAutogradTest.InvalidGradients (0 ms)
[ RUN      ] CustomAutogradTest.NoGradInput
[       OK ] CustomAutogradTest.NoGradInput (0 ms)
[ RUN      ] CustomAutogradTest.TooManyGrads
[       OK ] CustomAutogradTest.TooManyGrads (0 ms)
[ RUN      ] CustomAutogradTest.DepNoGrad
[       OK ] CustomAutogradTest.DepNoGrad (0 ms)
[ RUN      ] CustomAutogradTest.Reentrant
[       OK ] CustomAutogradTest.Reentrant (0 ms)
[ RUN      ] CustomAutogradTest.DeepReentrant
[       OK ] CustomAutogradTest.DeepReentrant (2309 ms)
[ RUN      ] CustomAutogradTest.ReentrantPriority
[       OK ] CustomAutogradTest.ReentrantPriority (2 ms)
[ RUN      ] CustomAutogradTest.Hooks
[       OK ] CustomAutogradTest.Hooks (2 ms)
[ RUN      ] CustomAutogradTest.HooksInplace
[       OK ] CustomAutogradTest.HooksInplace (0 ms)
[ RUN      ] CustomAutogradTest.HooksInplaceWithRetainsGrad
[       OK ] CustomAutogradTest.HooksInplaceWithRetainsGrad (0 ms)
[ RUN      ] CustomAutogradTest.HooksInplaceTwiceWithRetainsGrad
[       OK ] CustomAutogradTest.HooksInplaceTwiceWithRetainsGrad (0 ms)
[ RUN      ] CustomAutogradTest.HookNone
[       OK ] CustomAutogradTest.HookNone (0 ms)
[ RUN      ] CustomAutogradTest.BackwardWithInputs
[       OK ] CustomAutogradTest.BackwardWithInputs (0 ms)
[ RUN      ] CustomAutogradTest.BackwardWithEmptyInputs
[       OK ] CustomAutogradTest.BackwardWithEmptyInputs (0 ms)
[ RUN      ] CustomAutogradTest.BackwardWithNonLeafInputs
[       OK ] CustomAutogradTest.BackwardWithNonLeafInputs (0 ms)
[ RUN      ] CustomAutogradTest.BackwardWithCreateGraphWarns
[       OK ] CustomAutogradTest.BackwardWithCreateGraphWarns (0 ms)
[----------] 35 tests from CustomAutogradTest (2325 ms total)

[----------] 12 tests from TestAutogradNotImplementedFallback
[ RUN      ] TestAutogradNotImplementedFallback.RetSingleNonTensor
[       OK ] TestAutogradNotImplementedFallback.RetSingleNonTensor (1 ms)
[ RUN      ] TestAutogradNotImplementedFallback.InplaceOp
[       OK ] TestAutogradNotImplementedFallback.InplaceOp (1 ms)
[ RUN      ] TestAutogradNotImplementedFallback.DoubleInplaceOp
[       OK ] TestAutogradNotImplementedFallback.DoubleInplaceOp (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.OptOp
[       OK ] TestAutogradNotImplementedFallback.OptOp (1 ms)
[ RUN      ] TestAutogradNotImplementedFallback.OutOfPlaceAddition
[       OK ] TestAutogradNotImplementedFallback.OutOfPlaceAddition (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.RetTupleNonTensor
[       OK ] TestAutogradNotImplementedFallback.RetTupleNonTensor (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.ViewOp
[       OK ] TestAutogradNotImplementedFallback.ViewOp (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.RetTensorVectorView
[       OK ] TestAutogradNotImplementedFallback.RetTensorVectorView (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.DoubleViewOP
[       OK ] TestAutogradNotImplementedFallback.DoubleViewOP (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.NonFirstViewOP
[       OK ] TestAutogradNotImplementedFallback.NonFirstViewOP (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.RetTensorVector
[       OK ] TestAutogradNotImplementedFallback.RetTensorVector (0 ms)
[ RUN      ] TestAutogradNotImplementedFallback.TensorlistOp
[       OK ] TestAutogradNotImplementedFallback.TensorlistOp (1 ms)
[----------] 12 tests from TestAutogradNotImplementedFallback (12 ms total)

[----------] 2 tests from TestAutogradUtils
[ RUN      ] TestAutogradUtils.ValidateOutputsReduce
[       OK ] TestAutogradUtils.ValidateOutputsReduce (0 ms)
[ RUN      ] TestAutogradUtils.ValidateOutputsBasic
[       OK ] TestAutogradUtils.ValidateOutputsBasic (0 ms)
[----------] 2 tests from TestAutogradUtils (0 ms total)

[----------] 18 tests from AnyModuleTest
[ RUN      ] AnyModuleTest.SimpleReturnType
[       OK ] AnyModuleTest.SimpleReturnType (0 ms)
[ RUN      ] AnyModuleTest.SimpleReturnTypeAndSingleArgument
[       OK ] AnyModuleTest.SimpleReturnTypeAndSingleArgument (0 ms)
[ RUN      ] AnyModuleTest.StringLiteralReturnTypeAndArgument
[       OK ] AnyModuleTest.StringLiteralReturnTypeAndArgument (0 ms)
[ RUN      ] AnyModuleTest.StringReturnTypeWithConstArgument
[       OK ] AnyModuleTest.StringReturnTypeWithConstArgument (0 ms)
[ RUN      ] AnyModuleTest.TensorReturnTypeAndStringArgumentsWithFunkyQualifications
[       OK ] AnyModuleTest.TensorReturnTypeAndStringArgumentsWithFunkyQualifications (0 ms)
[ RUN      ] AnyModuleTest.WrongArgumentType
[       OK ] AnyModuleTest.WrongArgumentType (0 ms)
[ RUN      ] AnyModuleTest.WrongNumberOfArguments
[       OK ] AnyModuleTest.WrongNumberOfArguments (0 ms)
[ RUN      ] AnyModuleTest.PassingArgumentsToModuleWithDefaultArgumentsInForwardMethod
[       OK ] AnyModuleTest.PassingArgumentsToModuleWithDefaultArgumentsInForwardMethod (0 ms)
[ RUN      ] AnyModuleTest.GetWithCorrectTypeSucceeds
[       OK ] AnyModuleTest.GetWithCorrectTypeSucceeds (0 ms)
[ RUN      ] AnyModuleTest.GetWithIncorrectTypeThrows
[       OK ] AnyModuleTest.GetWithIncorrectTypeThrows (0 ms)
[ RUN      ] AnyModuleTest.PtrWithBaseClassSucceeds
[       OK ] AnyModuleTest.PtrWithBaseClassSucceeds (0 ms)
[ RUN      ] AnyModuleTest.PtrWithGoodDowncastSuccceeds
[       OK ] AnyModuleTest.PtrWithGoodDowncastSuccceeds (0 ms)
[ RUN      ] AnyModuleTest.PtrWithBadDowncastThrows
[       OK ] AnyModuleTest.PtrWithBadDowncastThrows (0 ms)
[ RUN      ] AnyModuleTest.DefaultStateIsEmpty
[       OK ] AnyModuleTest.DefaultStateIsEmpty (0 ms)
[ RUN      ] AnyModuleTest.AllMethodsThrowForEmptyAnyModule
[       OK ] AnyModuleTest.AllMethodsThrowForEmptyAnyModule (0 ms)
[ RUN      ] AnyModuleTest.CanMoveAssignDifferentModules
[       OK ] AnyModuleTest.CanMoveAssignDifferentModules (0 ms)
[ RUN      ] AnyModuleTest.ConstructsFromModuleHolder
[       OK ] AnyModuleTest.ConstructsFromModuleHolder (0 ms)
[ RUN      ] AnyModuleTest.ConvertsVariableToTensorCorrectly
[       OK ] AnyModuleTest.ConvertsVariableToTensorCorrectly (0 ms)
[----------] 18 tests from AnyModuleTest (1 ms total)

[----------] 12 tests from AnyValueTest
[ RUN      ] AnyValueTest.CorrectlyAccessesIntWhenCorrectType
[       OK ] AnyValueTest.CorrectlyAccessesIntWhenCorrectType (0 ms)
[ RUN      ] AnyValueTest.CorrectlyAccessesStringLiteralWhenCorrectType
[       OK ] AnyValueTest.CorrectlyAccessesStringLiteralWhenCorrectType (0 ms)
[ RUN      ] AnyValueTest.CorrectlyAccessesStringWhenCorrectType
[       OK ] AnyValueTest.CorrectlyAccessesStringWhenCorrectType (0 ms)
[ RUN      ] AnyValueTest.CorrectlyAccessesPointersWhenCorrectType
[       OK ] AnyValueTest.CorrectlyAccessesPointersWhenCorrectType (0 ms)
[ RUN      ] AnyValueTest.CorrectlyAccessesReferencesWhenCorrectType
[       OK ] AnyValueTest.CorrectlyAccessesReferencesWhenCorrectType (0 ms)
[ RUN      ] AnyValueTest.TryGetReturnsNullptrForTheWrongType
[       OK ] AnyValueTest.TryGetReturnsNullptrForTheWrongType (0 ms)
[ RUN      ] AnyValueTest.GetThrowsForTheWrongType
[       OK ] AnyValueTest.GetThrowsForTheWrongType (0 ms)
[ RUN      ] AnyValueTest.MoveConstructionIsAllowed
[       OK ] AnyValueTest.MoveConstructionIsAllowed (0 ms)
[ RUN      ] AnyValueTest.MoveAssignmentIsAllowed
[       OK ] AnyValueTest.MoveAssignmentIsAllowed (0 ms)
[ RUN      ] AnyValueTest.TypeInfoIsCorrectForInt
[       OK ] AnyValueTest.TypeInfoIsCorrectForInt (0 ms)
[ RUN      ] AnyValueTest.TypeInfoIsCorrectForStringLiteral
[       OK ] AnyValueTest.TypeInfoIsCorrectForStringLiteral (0 ms)
[ RUN      ] AnyValueTest.TypeInfoIsCorrectForString
[       OK ] AnyValueTest.TypeInfoIsCorrectForString (0 ms)
[----------] 12 tests from AnyValueTest (0 ms total)

[----------] 50 tests from DataTest
[ RUN      ] DataTest.DatasetCallsGetCorrectly
[       OK ] DataTest.DatasetCallsGetCorrectly (0 ms)
[ RUN      ] DataTest.TransformCallsGetApplyCorrectly
[       OK ] DataTest.TransformCallsGetApplyCorrectly (0 ms)
[ RUN      ] DataTest.ChunkDataSetWithInvalidInitParameter
[       OK ] DataTest.ChunkDataSetWithInvalidInitParameter (0 ms)
[ RUN      ] DataTest.InfiniteStreamDataset
[       OK ] DataTest.InfiniteStreamDataset (0 ms)
[ RUN      ] DataTest.NoSequencerIsIdentity
[       OK ] DataTest.NoSequencerIsIdentity (0 ms)
[ RUN      ] DataTest.OrderedSequencerIsSetUpWell
[       OK ] DataTest.OrderedSequencerIsSetUpWell (0 ms)
[ RUN      ] DataTest.OrderedSequencerReOrdersValues
[       OK ] DataTest.OrderedSequencerReOrdersValues (0 ms)
[ RUN      ] DataTest.BatchLambdaAppliesFunctionToBatch
[       OK ] DataTest.BatchLambdaAppliesFunctionToBatch (0 ms)
[ RUN      ] DataTest.LambdaAppliesFunctionToExample
[       OK ] DataTest.LambdaAppliesFunctionToExample (0 ms)
[ RUN      ] DataTest.CollateReducesBatch
[       OK ] DataTest.CollateReducesBatch (0 ms)
[ RUN      ] DataTest.CollationReducesBatch
[       OK ] DataTest.CollationReducesBatch (0 ms)
[ RUN      ] DataTest.SequentialSamplerReturnsIndicesInOrder
[       OK ] DataTest.SequentialSamplerReturnsIndicesInOrder (0 ms)
[ RUN      ] DataTest.SequentialSamplerReturnsLessValuesForLastBatch
[       OK ] DataTest.SequentialSamplerReturnsLessValuesForLastBatch (0 ms)
[ RUN      ] DataTest.SequentialSamplerResetsWell
[       OK ] DataTest.SequentialSamplerResetsWell (0 ms)
[ RUN      ] DataTest.SequentialSamplerResetsWithNewSizeWell
[       OK ] DataTest.SequentialSamplerResetsWithNewSizeWell (0 ms)
[ RUN      ] DataTest.CanSaveAndLoadSequentialSampler
[       OK ] DataTest.CanSaveAndLoadSequentialSampler (40 ms)
[ RUN      ] DataTest.RandomSamplerReturnsIndicesInCorrectRange
[       OK ] DataTest.RandomSamplerReturnsIndicesInCorrectRange (0 ms)
[ RUN      ] DataTest.RandomSamplerReturnsLessValuesForLastBatch
[       OK ] DataTest.RandomSamplerReturnsLessValuesForLastBatch (0 ms)
[ RUN      ] DataTest.RandomSamplerResetsWell
[       OK ] DataTest.RandomSamplerResetsWell (0 ms)
[ RUN      ] DataTest.RandomSamplerResetsWithNewSizeWell
[       OK ] DataTest.RandomSamplerResetsWithNewSizeWell (0 ms)
[ RUN      ] DataTest.SavingAndLoadingRandomSamplerYieldsSameSequence
[       OK ] DataTest.SavingAndLoadingRandomSamplerYieldsSameSequence (0 ms)
[ RUN      ] DataTest.StreamSamplerReturnsTheBatchSizeAndThenRemainder
[       OK ] DataTest.StreamSamplerReturnsTheBatchSizeAndThenRemainder (0 ms)
[ RUN      ] DataTest.StreamSamplerResetsWell
[       OK ] DataTest.StreamSamplerResetsWell (0 ms)
[ RUN      ] DataTest.StreamSamplerResetsWithNewSizeWell
[       OK ] DataTest.StreamSamplerResetsWithNewSizeWell (0 ms)
[ RUN      ] DataTest.TensorDatasetConstructsFromSingleTensor
[       OK ] DataTest.TensorDatasetConstructsFromSingleTensor (0 ms)
[ RUN      ] DataTest.TensorDatasetConstructsFromInitializerListOfTensors
[       OK ] DataTest.TensorDatasetConstructsFromInitializerListOfTensors (0 ms)
[ RUN      ] DataTest.StackTransformWorksForExample
[       OK ] DataTest.StackTransformWorksForExample (0 ms)
[ RUN      ] DataTest.StackTransformWorksForTensorExample
[       OK ] DataTest.StackTransformWorksForTensorExample (0 ms)
[ RUN      ] DataTest.TensorTransformWorksForAnyTargetType
[       OK ] DataTest.TensorTransformWorksForAnyTargetType (0 ms)
[ RUN      ] DataTest.TensorLambdaWorksforAnyTargetType
[       OK ] DataTest.TensorLambdaWorksforAnyTargetType (0 ms)
[ RUN      ] DataTest.NormalizeTransform
[       OK ] DataTest.NormalizeTransform (1 ms)
[ RUN      ] DataTest.MapDoesNotCopy
[       OK ] DataTest.MapDoesNotCopy (0 ms)
[ RUN      ] DataTest.QueuePushAndPopFromSameThread
[       OK ] DataTest.QueuePushAndPopFromSameThread (0 ms)
[ RUN      ] DataTest.QueuePopWithTimeoutThrowsUponTimeout
[       OK ] DataTest.QueuePopWithTimeoutThrowsUponTimeout (10 ms)
[ RUN      ] DataTest.QueuePushAndPopFromDifferentThreads
[       OK ] DataTest.QueuePushAndPopFromDifferentThreads (20 ms)
[ RUN      ] DataTest.QueueClearEmptiesTheQueue
[       OK ] DataTest.QueueClearEmptiesTheQueue (1 ms)
[ RUN      ] DataTest.DataShuttleCanPushAndPopJob
[       OK ] DataTest.DataShuttleCanPushAndPopJob (0 ms)
[ RUN      ] DataTest.DataShuttleCanPushAndPopResult
[       OK ] DataTest.DataShuttleCanPushAndPopResult (0 ms)
[ RUN      ] DataTest.DataShuttlePopResultReturnsNulloptWhenNoJobsInFlight
[       OK ] DataTest.DataShuttlePopResultReturnsNulloptWhenNoJobsInFlight (0 ms)
[ RUN      ] DataTest.DataShuttleDrainMeansPopResultReturnsNullopt
[       OK ] DataTest.DataShuttleDrainMeansPopResultReturnsNullopt (0 ms)
[ RUN      ] DataTest.DataShuttlePopResultTimesOut
[       OK ] DataTest.DataShuttlePopResultTimesOut (10 ms)
[ RUN      ] DataTest.SharedBatchDatasetReallyIsShared
[       OK ] DataTest.SharedBatchDatasetReallyIsShared (1 ms)
[ RUN      ] DataTest.SharedBatchDatasetDoesNotIncurCopyWhenPassedDatasetObject
[       OK ] DataTest.SharedBatchDatasetDoesNotIncurCopyWhenPassedDatasetObject (0 ms)
[ RUN      ] DataTest.CanUseCustomTypeAsIndexType
[       OK ] DataTest.CanUseCustomTypeAsIndexType (0 ms)
[ RUN      ] DataTest.DistributedRandomSamplerSingleReplicaProduceCorrectSamples
[       OK ] DataTest.DistributedRandomSamplerSingleReplicaProduceCorrectSamples (0 ms)
[ RUN      ] DataTest.DistributedRandomSamplerMultiReplicaProduceCorrectSamples
[       OK ] DataTest.DistributedRandomSamplerMultiReplicaProduceCorrectSamples (0 ms)
[ RUN      ] DataTest.CanSaveAndLoadDistributedRandomSampler
[       OK ] DataTest.CanSaveAndLoadDistributedRandomSampler (1 ms)
[ RUN      ] DataTest.DistributedSequentialSamplerSingleReplicaProduceCorrectSamples
[       OK ] DataTest.DistributedSequentialSamplerSingleReplicaProduceCorrectSamples (0 ms)
[ RUN      ] DataTest.DistributedSequentialSamplerMultiReplicaProduceCorrectSamples
[       OK ] DataTest.DistributedSequentialSamplerMultiReplicaProduceCorrectSamples (0 ms)
[ RUN      ] DataTest.CanSaveAndLoadDistributedSequentialSampler
[       OK ] DataTest.CanSaveAndLoadDistributedSequentialSampler (0 ms)
[----------] 50 tests from DataTest (92 ms total)

[----------] 37 tests from DataLoaderTest
[ RUN      ] DataLoaderTest.DataLoaderOptionsDefaultAsExpected
[       OK ] DataLoaderTest.DataLoaderOptionsDefaultAsExpected (0 ms)
[ RUN      ] DataLoaderTest.DataLoaderOptionsCoalesceOptionalValues
[       OK ] DataLoaderTest.DataLoaderOptionsCoalesceOptionalValues (0 ms)
[ RUN      ] DataLoaderTest.MakeDataLoaderDefaultsAsExpected
[       OK ] DataLoaderTest.MakeDataLoaderDefaultsAsExpected (0 ms)
[ RUN      ] DataLoaderTest.MakeDataLoaderThrowsWhenConstructingSamplerWithUnsizedDataset
[       OK ] DataLoaderTest.MakeDataLoaderThrowsWhenConstructingSamplerWithUnsizedDataset (0 ms)
[ RUN      ] DataLoaderTest.IteratorsCompareEqualToThemselves
[       OK ] DataLoaderTest.IteratorsCompareEqualToThemselves (0 ms)
[ RUN      ] DataLoaderTest.ValidIteratorsCompareUnequalToEachOther
[       OK ] DataLoaderTest.ValidIteratorsCompareUnequalToEachOther (0 ms)
[ RUN      ] DataLoaderTest.SentinelIteratorsCompareEqualToEachOther
[       OK ] DataLoaderTest.SentinelIteratorsCompareEqualToEachOther (0 ms)
[ RUN      ] DataLoaderTest.IteratorsCompareEqualToSentinelWhenExhausted
[       OK ] DataLoaderTest.IteratorsCompareEqualToSentinelWhenExhausted (0 ms)
[ RUN      ] DataLoaderTest.IteratorsShareState
[       OK ] DataLoaderTest.IteratorsShareState (0 ms)
[ RUN      ] DataLoaderTest.CanDereferenceIteratorMultipleTimes
[       OK ] DataLoaderTest.CanDereferenceIteratorMultipleTimes (0 ms)
[ RUN      ] DataLoaderTest.CanUseIteratorAlgorithms
[       OK ] DataLoaderTest.CanUseIteratorAlgorithms (0 ms)
[ RUN      ] DataLoaderTest.CallingBeginWhileOtherIteratorIsInFlightThrows
[       OK ] DataLoaderTest.CallingBeginWhileOtherIteratorIsInFlightThrows (0 ms)
[ RUN      ] DataLoaderTest.IncrementingExhaustedValidIteratorThrows
[       OK ] DataLoaderTest.IncrementingExhaustedValidIteratorThrows (0 ms)
[ RUN      ] DataLoaderTest.DereferencingExhaustedValidIteratorThrows
[       OK ] DataLoaderTest.DereferencingExhaustedValidIteratorThrows (0 ms)
[ RUN      ] DataLoaderTest.IncrementingSentinelIteratorThrows
[       OK ] DataLoaderTest.IncrementingSentinelIteratorThrows (0 ms)
[ RUN      ] DataLoaderTest.DereferencingSentinelIteratorThrows
[       OK ] DataLoaderTest.DereferencingSentinelIteratorThrows (0 ms)
[ RUN      ] DataLoaderTest.YieldsCorrectBatchSize
[       OK ] DataLoaderTest.YieldsCorrectBatchSize (0 ms)
[ RUN      ] DataLoaderTest.ReturnsLastBatchWhenSmallerThanBatchSizeWhenDropLastIsFalse
[       OK ] DataLoaderTest.ReturnsLastBatchWhenSmallerThanBatchSizeWhenDropLastIsFalse (0 ms)
[ RUN      ] DataLoaderTest.DoesNotReturnLastBatchWhenSmallerThanBatchSizeWhenDropLastIsTrue
[       OK ] DataLoaderTest.DoesNotReturnLastBatchWhenSmallerThanBatchSizeWhenDropLastIsTrue (0 ms)
[ RUN      ] DataLoaderTest.RespectsTimeout
[       OK ] DataLoaderTest.RespectsTimeout (10 ms)
[ RUN      ] DataLoaderTest.EnforcesOrderingAmongThreadsWhenConfigured
[       OK ] DataLoaderTest.EnforcesOrderingAmongThreadsWhenConfigured (1 ms)
[ RUN      ] DataLoaderTest.Reset
[       OK ] DataLoaderTest.Reset (0 ms)
[ RUN      ] DataLoaderTest.TestExceptionsArePropagatedFromWorkers
[       OK ] DataLoaderTest.TestExceptionsArePropagatedFromWorkers (0 ms)
[ RUN      ] DataLoaderTest.StatefulDatasetWithNoWorkers
[       OK ] DataLoaderTest.StatefulDatasetWithNoWorkers (0 ms)
[ RUN      ] DataLoaderTest.StatefulDatasetWithManyWorkers
[       OK ] DataLoaderTest.StatefulDatasetWithManyWorkers (1 ms)
[ RUN      ] DataLoaderTest.StatefulDatasetWithMap
[       OK ] DataLoaderTest.StatefulDatasetWithMap (0 ms)
[ RUN      ] DataLoaderTest.StatefulDatasetWithCollate
[       OK ] DataLoaderTest.StatefulDatasetWithCollate (0 ms)
[ RUN      ] DataLoaderTest.ChunkDataSetGetBatch
[       OK ] DataLoaderTest.ChunkDataSetGetBatch (7 ms)
[ RUN      ] DataLoaderTest.ChunkDataSetWithBatchSizeMismatch
[       OK ] DataLoaderTest.ChunkDataSetWithBatchSizeMismatch (0 ms)
[ RUN      ] DataLoaderTest.ChunkDataSetWithEmptyBatch
[       OK ] DataLoaderTest.ChunkDataSetWithEmptyBatch (0 ms)
[ RUN      ] DataLoaderTest.ChunkDataSetGetBatchWithUnevenBatchSize
[       OK ] DataLoaderTest.ChunkDataSetGetBatchWithUnevenBatchSize (0 ms)
[ RUN      ] DataLoaderTest.CanAccessChunkSamplerWithChunkDataSet
[       OK ] DataLoaderTest.CanAccessChunkSamplerWithChunkDataSet (0 ms)
[ RUN      ] DataLoaderTest.ChunkDatasetDoesNotHang
[       OK ] DataLoaderTest.ChunkDatasetDoesNotHang (0 ms)
[ RUN      ] DataLoaderTest.ChunkDatasetSave
[       OK ] DataLoaderTest.ChunkDatasetSave (28 ms)
[ RUN      ] DataLoaderTest.ChunkDatasetLoad
[       OK ] DataLoaderTest.ChunkDatasetLoad (1 ms)
[ RUN      ] DataLoaderTest.ChunkDatasetCrossChunkShuffle
[       OK ] DataLoaderTest.ChunkDatasetCrossChunkShuffle (0 ms)
[ RUN      ] DataLoaderTest.CustomPreprocessPolicy
[       OK ] DataLoaderTest.CustomPreprocessPolicy (0 ms)
[----------] 37 tests from DataLoaderTest (57 ms total)

[----------] 1 test from EnumTest
[ RUN      ] EnumTest.AllEnums
[       OK ] EnumTest.AllEnums (0 ms)
[----------] 1 test from EnumTest (0 ms total)

[----------] 6 tests from ExpandingArrayTest
[ RUN      ] ExpandingArrayTest.CanConstructFromInitializerList
[       OK ] ExpandingArrayTest.CanConstructFromInitializerList (0 ms)
[ RUN      ] ExpandingArrayTest.CanConstructFromVector
[       OK ] ExpandingArrayTest.CanConstructFromVector (0 ms)
[ RUN      ] ExpandingArrayTest.CanConstructFromArray
[       OK ] ExpandingArrayTest.CanConstructFromArray (0 ms)
[ RUN      ] ExpandingArrayTest.CanConstructFromSingleValue
[       OK ] ExpandingArrayTest.CanConstructFromSingleValue (0 ms)
[ RUN      ] ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInInitializerList
[       OK ] ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInInitializerList (0 ms)
[ RUN      ] ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInVector
[       OK ] ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInVector (0 ms)
[----------] 6 tests from ExpandingArrayTest (0 ms total)

[----------] 10 tests from FFTTest
[ RUN      ] FFTTest.fft
[       OK ] FFTTest.fft (0 ms)
[ RUN      ] FFTTest.fft_real
[       OK ] FFTTest.fft_real (0 ms)
[ RUN      ] FFTTest.fft_pad
[       OK ] FFTTest.fft_pad (0 ms)
[ RUN      ] FFTTest.fft_norm
[       OK ] FFTTest.fft_norm (0 ms)
[ RUN      ] FFTTest.ifft
[       OK ] FFTTest.ifft (0 ms)
[ RUN      ] FFTTest.fft_ifft
[       OK ] FFTTest.fft_ifft (0 ms)
[ RUN      ] FFTTest.rfft
[       OK ] FFTTest.rfft (0 ms)
[ RUN      ] FFTTest.rfft_irfft
[       OK ] FFTTest.rfft_irfft (0 ms)
[ RUN      ] FFTTest.ihfft
[       OK ] FFTTest.ihfft (0 ms)
[ RUN      ] FFTTest.hfft_ihfft
[       OK ] FFTTest.hfft_ihfft (0 ms)
[----------] 10 tests from FFTTest (3 ms total)

[----------] 134 tests from FunctionalTest
[ RUN      ] FunctionalTest.Conv1d
[       OK ] FunctionalTest.Conv1d (2 ms)
[ RUN      ] FunctionalTest.Conv2dEven
[       OK ] FunctionalTest.Conv2dEven (0 ms)
[ RUN      ] FunctionalTest.Conv2dUneven
[       OK ] FunctionalTest.Conv2dUneven (0 ms)
[ RUN      ] FunctionalTest.Conv3d
[       OK ] FunctionalTest.Conv3d (0 ms)
[ RUN      ] FunctionalTest.MaxPool1d
[       OK ] FunctionalTest.MaxPool1d (0 ms)
[ RUN      ] FunctionalTest.MaxPool2d
[       OK ] FunctionalTest.MaxPool2d (0 ms)
[ RUN      ] FunctionalTest.MaxPool2dBackward
[       OK ] FunctionalTest.MaxPool2dBackward (0 ms)
[ RUN      ] FunctionalTest.MaxPool3d
[       OK ] FunctionalTest.MaxPool3d (0 ms)
[ RUN      ] FunctionalTest.AvgPool1d
[       OK ] FunctionalTest.AvgPool1d (0 ms)
[ RUN      ] FunctionalTest.AvgPool2d
[       OK ] FunctionalTest.AvgPool2d (0 ms)
[ RUN      ] FunctionalTest.AvgPool3d
[       OK ] FunctionalTest.AvgPool3d (0 ms)
[ RUN      ] FunctionalTest.FractionalMaxPool2d
[       OK ] FunctionalTest.FractionalMaxPool2d (0 ms)
[ RUN      ] FunctionalTest.FractionalMaxPool3d
[       OK ] FunctionalTest.FractionalMaxPool3d (0 ms)
[ RUN      ] FunctionalTest.LPPool1d
[       OK ] FunctionalTest.LPPool1d (0 ms)
[ RUN      ] FunctionalTest.LPPool2d
[       OK ] FunctionalTest.LPPool2d (0 ms)
[ RUN      ] FunctionalTest.LPPool3d
[       OK ] FunctionalTest.LPPool3d (0 ms)
[ RUN      ] FunctionalTest.CosineSimilarity
[       OK ] FunctionalTest.CosineSimilarity (0 ms)
[ RUN      ] FunctionalTest.SmoothL1LossDefaultOptions
[       OK ] FunctionalTest.SmoothL1LossDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.SmoothL1LossBeta
[       OK ] FunctionalTest.SmoothL1LossBeta (0 ms)
[ RUN      ] FunctionalTest.SmoothL1LossBetaOptions
[       OK ] FunctionalTest.SmoothL1LossBetaOptions (0 ms)
[ RUN      ] FunctionalTest.SmoothL1LossNoReduction
[       OK ] FunctionalTest.SmoothL1LossNoReduction (0 ms)
[ RUN      ] FunctionalTest.HuberLossDefaultOptions
[       OK ] FunctionalTest.HuberLossDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.HuberLossDelta
[       OK ] FunctionalTest.HuberLossDelta (0 ms)
[ RUN      ] FunctionalTest.HuberLossNoReduction
[       OK ] FunctionalTest.HuberLossNoReduction (0 ms)
[ RUN      ] FunctionalTest.SoftMarginLossDefaultOptions
[       OK ] FunctionalTest.SoftMarginLossDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.MultiLabelSoftMarginLossDefaultOptions
[       OK ] FunctionalTest.MultiLabelSoftMarginLossDefaultOptions (1 ms)
[ RUN      ] FunctionalTest.SoftMarginLossNoReduction
[       OK ] FunctionalTest.SoftMarginLossNoReduction (0 ms)
[ RUN      ] FunctionalTest.MultiLabelSoftMarginLossWeightedNoReduction
[       OK ] FunctionalTest.MultiLabelSoftMarginLossWeightedNoReduction (0 ms)
[ RUN      ] FunctionalTest.PairwiseDistance
[       OK ] FunctionalTest.PairwiseDistance (0 ms)
[ RUN      ] FunctionalTest.PDist
[       OK ] FunctionalTest.PDist (0 ms)
[ RUN      ] FunctionalTest.AdaptiveMaxPool1d
[       OK ] FunctionalTest.AdaptiveMaxPool1d (0 ms)
[ RUN      ] FunctionalTest.AdaptiveMaxPool2d
[       OK ] FunctionalTest.AdaptiveMaxPool2d (0 ms)
[ RUN      ] FunctionalTest.AdaptiveMaxPool3d
[       OK ] FunctionalTest.AdaptiveMaxPool3d (0 ms)
[ RUN      ] FunctionalTest.AdaptiveAvgPool1d
[       OK ] FunctionalTest.AdaptiveAvgPool1d (0 ms)
[ RUN      ] FunctionalTest.AdaptiveAvgPool2d
[       OK ] FunctionalTest.AdaptiveAvgPool2d (0 ms)
[ RUN      ] FunctionalTest.AdaptiveAvgPool3d
[       OK ] FunctionalTest.AdaptiveAvgPool3d (0 ms)
[ RUN      ] FunctionalTest.L1Loss
[       OK ] FunctionalTest.L1Loss (0 ms)
[ RUN      ] FunctionalTest.MSELoss
[       OK ] FunctionalTest.MSELoss (0 ms)
[ RUN      ] FunctionalTest.BCELoss
[       OK ] FunctionalTest.BCELoss (0 ms)
[ RUN      ] FunctionalTest.KLDivLoss
[W1220 13:54:37.343032678 loss.h:54] Warning: reduction: 'mean' divides the total loss by both the batch size and the support size.'batchmean' divides only by the batch size, and aligns with the KL div math definition.'mean' will be changed to behave the same as 'batchmean' in the next major release. (function kl_div)
[       OK ] FunctionalTest.KLDivLoss (0 ms)
[ RUN      ] FunctionalTest.HingeEmbeddingLoss
[       OK ] FunctionalTest.HingeEmbeddingLoss (0 ms)
[ RUN      ] FunctionalTest.GridSample
[W1220 13:54:37.344528703 vision.h:84] Warning: Default grid_sample and affine_grid behavior has changed to align_corners=False since 1.3.0. Please specify align_corners=True if the old behavior is desired. See the documentation of grid_sample for details. (function grid_sample)
[       OK ] FunctionalTest.GridSample (1 ms)
[ RUN      ] FunctionalTest.AffineGrid
[       OK ] FunctionalTest.AffineGrid (2 ms)
[ RUN      ] FunctionalTest.MultiMarginLoss
[       OK ] FunctionalTest.MultiMarginLoss (0 ms)
[ RUN      ] FunctionalTest.CosineEmbeddingLoss
[       OK ] FunctionalTest.CosineEmbeddingLoss (0 ms)
[ RUN      ] FunctionalTest.MultiLabelMarginLossDefaultOptions
[       OK ] FunctionalTest.MultiLabelMarginLossDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.MultiLabelMarginLossNoReduction
[       OK ] FunctionalTest.MultiLabelMarginLossNoReduction (0 ms)
[ RUN      ] FunctionalTest.TripletMarginLoss
[       OK ] FunctionalTest.TripletMarginLoss (0 ms)
[ RUN      ] FunctionalTest.TripletMarginWithDistanceLossDefaultParity
[       OK ] FunctionalTest.TripletMarginWithDistanceLossDefaultParity (96 ms)
[ RUN      ] FunctionalTest.NLLLoss
[       OK ] FunctionalTest.NLLLoss (0 ms)
[ RUN      ] FunctionalTest.CrossEntropy
[       OK ] FunctionalTest.CrossEntropy (0 ms)
[ RUN      ] FunctionalTest.MaxUnpool1d
[       OK ] FunctionalTest.MaxUnpool1d (1 ms)
[ RUN      ] FunctionalTest.MaxUnpool2d
[       OK ] FunctionalTest.MaxUnpool2d (1 ms)
[ RUN      ] FunctionalTest.MaxUnpool3d
[       OK ] FunctionalTest.MaxUnpool3d (0 ms)
[ RUN      ] FunctionalTest.ELU
[       OK ] FunctionalTest.ELU (3 ms)
[ RUN      ] FunctionalTest.SELU
[       OK ] FunctionalTest.SELU (0 ms)
[ RUN      ] FunctionalTest.GLU
[       OK ] FunctionalTest.GLU (0 ms)
[ RUN      ] FunctionalTest.GELU
[       OK ] FunctionalTest.GELU (0 ms)
[ RUN      ] FunctionalTest.TanhGELU
[       OK ] FunctionalTest.TanhGELU (0 ms)
[ RUN      ] FunctionalTest.Hardshrink
[       OK ] FunctionalTest.Hardshrink (2 ms)
[ RUN      ] FunctionalTest.OneHot
[       OK ] FunctionalTest.OneHot (0 ms)
[ RUN      ] FunctionalTest.Hardtanh
[       OK ] FunctionalTest.Hardtanh (8 ms)
[ RUN      ] FunctionalTest.LeakyReLU
[       OK ] FunctionalTest.LeakyReLU (2 ms)
[ RUN      ] FunctionalTest.LogSigmoid
[       OK ] FunctionalTest.LogSigmoid (0 ms)
[ RUN      ] FunctionalTest.GumbelSoftmax
[       OK ] FunctionalTest.GumbelSoftmax (8 ms)
[ RUN      ] FunctionalTest.Softmax
[       OK ] FunctionalTest.Softmax (0 ms)
[ RUN      ] FunctionalTest.Softmin
[       OK ] FunctionalTest.Softmin (0 ms)
[ RUN      ] FunctionalTest.LogSoftmax
[       OK ] FunctionalTest.LogSoftmax (0 ms)
[ RUN      ] FunctionalTest.PReLU
[       OK ] FunctionalTest.PReLU (0 ms)
[ RUN      ] FunctionalTest.LayerNorm
[       OK ] FunctionalTest.LayerNorm (0 ms)
[ RUN      ] FunctionalTest.GroupNorm
[       OK ] FunctionalTest.GroupNorm (0 ms)
[ RUN      ] FunctionalTest.LocalResponseNorm
[       OK ] FunctionalTest.LocalResponseNorm (0 ms)
[ RUN      ] FunctionalTest.Linear
[       OK ] FunctionalTest.Linear (0 ms)
[ RUN      ] FunctionalTest.Embedding
[       OK ] FunctionalTest.Embedding (0 ms)
[ RUN      ] FunctionalTest.EmbeddingBag
[       OK ] FunctionalTest.EmbeddingBag (0 ms)
[ RUN      ] FunctionalTest.Bilinear
[       OK ] FunctionalTest.Bilinear (0 ms)
[ RUN      ] FunctionalTest.Normalize
[       OK ] FunctionalTest.Normalize (1 ms)
[ RUN      ] FunctionalTest.ReLU
[       OK ] FunctionalTest.ReLU (0 ms)
[ RUN      ] FunctionalTest.ReLUDefaultOptions
[       OK ] FunctionalTest.ReLUDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.ReLU6
[       OK ] FunctionalTest.ReLU6 (0 ms)
[ RUN      ] FunctionalTest.ReLU6DefaultOptions
[       OK ] FunctionalTest.ReLU6DefaultOptions (0 ms)
[ RUN      ] FunctionalTest.RReLU
[       OK ] FunctionalTest.RReLU (11 ms)
[ RUN      ] FunctionalTest.RReLUDefaultOptions
[       OK ] FunctionalTest.RReLUDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.CELU
[       OK ] FunctionalTest.CELU (3 ms)
[ RUN      ] FunctionalTest.CELUDefaultOptions
[       OK ] FunctionalTest.CELUDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.PixelShuffle
[       OK ] FunctionalTest.PixelShuffle (0 ms)
[ RUN      ] FunctionalTest.PixelUnshuffle
[       OK ] FunctionalTest.PixelUnshuffle (0 ms)
[ RUN      ] FunctionalTest.Softplus
[       OK ] FunctionalTest.Softplus (2 ms)
[ RUN      ] FunctionalTest.SoftplusDefaultOptions
[       OK ] FunctionalTest.SoftplusDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.Fold
[       OK ] FunctionalTest.Fold (0 ms)
[ RUN      ] FunctionalTest.Unfold
[       OK ] FunctionalTest.Unfold (0 ms)
[ RUN      ] FunctionalTest.Softshrink
[       OK ] FunctionalTest.Softshrink (1 ms)
[ RUN      ] FunctionalTest.SoftshrinkDefaultOptions
[       OK ] FunctionalTest.SoftshrinkDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.Softsign
[       OK ] FunctionalTest.Softsign (0 ms)
[ RUN      ] FunctionalTest.Mish
[       OK ] FunctionalTest.Mish (0 ms)
[ RUN      ] FunctionalTest.Tanhshrink
[       OK ] FunctionalTest.Tanhshrink (0 ms)
[ RUN      ] FunctionalTest.Threshold
[       OK ] FunctionalTest.Threshold (3 ms)
[ RUN      ] FunctionalTest.BatchNorm1d
[       OK ] FunctionalTest.BatchNorm1d (0 ms)
[ RUN      ] FunctionalTest.BatchNorm1dDefaultOptions
[       OK ] FunctionalTest.BatchNorm1dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.BatchNorm2d
[       OK ] FunctionalTest.BatchNorm2d (0 ms)
[ RUN      ] FunctionalTest.BatchNorm2dDefaultOptions
[       OK ] FunctionalTest.BatchNorm2dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.BatchNorm3d
[       OK ] FunctionalTest.BatchNorm3d (0 ms)
[ RUN      ] FunctionalTest.BatchNorm3dDefaultOptions
[       OK ] FunctionalTest.BatchNorm3dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.InstanceNorm1d
[       OK ] FunctionalTest.InstanceNorm1d (0 ms)
[ RUN      ] FunctionalTest.InstanceNorm1dDefaultOptions
[       OK ] FunctionalTest.InstanceNorm1dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.InstanceNorm2d
[       OK ] FunctionalTest.InstanceNorm2d (0 ms)
[ RUN      ] FunctionalTest.InstanceNorm2dDefaultOptions
[       OK ] FunctionalTest.InstanceNorm2dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.InstanceNorm3d
[       OK ] FunctionalTest.InstanceNorm3d (1 ms)
[ RUN      ] FunctionalTest.InstanceNorm3dDefaultOptions
[       OK ] FunctionalTest.InstanceNorm3dDefaultOptions (0 ms)
[ RUN      ] FunctionalTest.Interpolate
[W1220 13:54:38.521868501 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.522094450 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.522359773 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.522499976 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.522761924 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.522965250 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.523327319 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:54:38.523511103 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[       OK ] FunctionalTest.Interpolate (4 ms)
[ RUN      ] FunctionalTest.Pad1
[       OK ] FunctionalTest.Pad1 (0 ms)
[ RUN      ] FunctionalTest.Pad2
[       OK ] FunctionalTest.Pad2 (0 ms)
[ RUN      ] FunctionalTest.Pad3
[       OK ] FunctionalTest.Pad3 (1 ms)
[ RUN      ] FunctionalTest.Pad4
[       OK ] FunctionalTest.Pad4 (0 ms)
[ RUN      ] FunctionalTest.Pad5
[       OK ] FunctionalTest.Pad5 (0 ms)
[ RUN      ] FunctionalTest.Pad6
[       OK ] FunctionalTest.Pad6 (0 ms)
[ RUN      ] FunctionalTest.Pad7
[       OK ] FunctionalTest.Pad7 (0 ms)
[ RUN      ] FunctionalTest.Pad8
[       OK ] FunctionalTest.Pad8 (0 ms)
[ RUN      ] FunctionalTest.CTCLoss
[       OK ] FunctionalTest.CTCLoss (2 ms)
[ RUN      ] FunctionalTest.PoissonNLLLoss
[       OK ] FunctionalTest.PoissonNLLLoss (0 ms)
[ RUN      ] FunctionalTest.MarginRankingLoss
[       OK ] FunctionalTest.MarginRankingLoss (0 ms)
[ RUN      ] FunctionalTest.ConvTranspose1d
[       OK ] FunctionalTest.ConvTranspose1d (0 ms)
[ RUN      ] FunctionalTest.ConvTranspose2dEven
[       OK ] FunctionalTest.ConvTranspose2dEven (1 ms)
[ RUN      ] FunctionalTest.ConvTranspose2dUneven
[       OK ] FunctionalTest.ConvTranspose2dUneven (0 ms)
[ RUN      ] FunctionalTest.ConvTranspose3d
[       OK ] FunctionalTest.ConvTranspose3d (0 ms)
[ RUN      ] FunctionalTest.AlphaDropout
[       OK ] FunctionalTest.AlphaDropout (2 ms)
[ RUN      ] FunctionalTest.FeatureAlphaDropout
[       OK ] FunctionalTest.FeatureAlphaDropout (2 ms)
[ RUN      ] FunctionalTest.Dropout
[       OK ] FunctionalTest.Dropout (2 ms)
[ RUN      ] FunctionalTest.Dropout2d
[       OK ] FunctionalTest.Dropout2d (3 ms)
[ RUN      ] FunctionalTest.Dropout3d
[       OK ] FunctionalTest.Dropout3d (3 ms)
[ RUN      ] FunctionalTest.isfinite
[       OK ] FunctionalTest.isfinite (1 ms)
[ RUN      ] FunctionalTest.isinf
[       OK ] FunctionalTest.isinf (1 ms)
[ RUN      ] FunctionalTest.AllClose
[       OK ] FunctionalTest.AllClose (24 ms)
[ RUN      ] FunctionalTest.BCEWithLogitsLoss
[       OK ] FunctionalTest.BCEWithLogitsLoss (3 ms)
[----------] 134 tests from FunctionalTest (260 ms total)

[----------] 9 tests from InitTest
[ RUN      ] InitTest.ProducesPyTorchValues_XavierUniform
[       OK ] InitTest.ProducesPyTorchValues_XavierUniform (4 ms)
[ RUN      ] InitTest.ProducesPyTorchValues_XavierNormal
[       OK ] InitTest.ProducesPyTorchValues_XavierNormal (4 ms)
[ RUN      ] InitTest.ProducesPyTorchValues_KaimingNormal
[       OK ] InitTest.ProducesPyTorchValues_KaimingNormal (4 ms)
[ RUN      ] InitTest.ProducesPyTorchValues_KaimingUniform
[       OK ] InitTest.ProducesPyTorchValues_KaimingUniform (4 ms)
[ RUN      ] InitTest.CanInitializeTensorThatRequiresGrad
[       OK ] InitTest.CanInitializeTensorThatRequiresGrad (0 ms)
[ RUN      ] InitTest.CalculateGainWithTanh
[       OK ] InitTest.CalculateGainWithTanh (0 ms)
[ RUN      ] InitTest.CalculateGainWithRelu
[       OK ] InitTest.CalculateGainWithRelu (0 ms)
[ RUN      ] InitTest.CalculateGainWithLeakyRelu
[       OK ] InitTest.CalculateGainWithLeakyRelu (0 ms)
[ RUN      ] InitTest.CanInitializeCnnWithOrthogonal
[       OK ] InitTest.CanInitializeCnnWithOrthogonal (0 ms)
[----------] 9 tests from InitTest (19 ms total)

[----------] 1 test from IntegrationTest
[ RUN      ] IntegrationTest.CartPole
[       OK ] IntegrationTest.CartPole (54286 ms)
[----------] 1 test from IntegrationTest (54286 ms total)

[----------] 1 test from IValueTest
[ RUN      ] IValueTest.DeepcopyTensors
[       OK ] IValueTest.DeepcopyTensors (0 ms)
[----------] 1 test from IValueTest (0 ms total)

[----------] 6 tests from TorchScriptTest
[ RUN      ] TorchScriptTest.CanCompileMultipleFunctions
[       OK ] TorchScriptTest.CanCompileMultipleFunctions (125 ms)
[ RUN      ] TorchScriptTest.TestNestedIValueModuleArgMatching
[       OK ] TorchScriptTest.TestNestedIValueModuleArgMatching (2 ms)
[ RUN      ] TorchScriptTest.TestDictArgMatching
[       OK ] TorchScriptTest.TestDictArgMatching (0 ms)
[ RUN      ] TorchScriptTest.TestTupleArgMatching
[       OK ] TorchScriptTest.TestTupleArgMatching (0 ms)
[ RUN      ] TorchScriptTest.TestOptionalArgMatching
[       OK ] TorchScriptTest.TestOptionalArgMatching (1 ms)
[ RUN      ] TorchScriptTest.TestPickle
[       OK ] TorchScriptTest.TestPickle (0 ms)
[----------] 6 tests from TorchScriptTest (130 ms total)

[----------] 3 tests from MakeUniqueTest
[ RUN      ] MakeUniqueTest.ForwardRvaluesCorrectly
[       OK ] MakeUniqueTest.ForwardRvaluesCorrectly (0 ms)
[ RUN      ] MakeUniqueTest.ForwardLvaluesCorrectly
[       OK ] MakeUniqueTest.ForwardLvaluesCorrectly (0 ms)
[ RUN      ] MakeUniqueTest.CanConstructUniquePtrOfArray
[       OK ] MakeUniqueTest.CanConstructUniquePtrOfArray (0 ms)
[----------] 3 tests from MakeUniqueTest (0 ms total)

[----------] 2 tests from MetaTensorTest
[ RUN      ] MetaTensorTest.MetaDeviceApi
[       OK ] MetaTensorTest.MetaDeviceApi (0 ms)
[ RUN      ] MetaTensorTest.MetaNamespaceApi
[       OK ] MetaTensorTest.MetaNamespaceApi (0 ms)
[----------] 2 tests from MetaTensorTest (0 ms total)

[----------] 2 tests from UtilsTest
[ RUN      ] UtilsTest.WarnOnce
[       OK ] UtilsTest.WarnOnce (0 ms)
[ RUN      ] UtilsTest.AmbiguousOperatorDefaults
[       OK ] UtilsTest.AmbiguousOperatorDefaults (0 ms)
[----------] 2 tests from UtilsTest (0 ms total)

[----------] 1 test from NoGradTest
[ RUN      ] NoGradTest.SetsGradModeCorrectly
[       OK ] NoGradTest.SetsGradModeCorrectly (0 ms)
[----------] 1 test from NoGradTest (0 ms total)

[----------] 3 tests from AutogradTest
[ RUN      ] AutogradTest.CanTakeDerivatives
[       OK ] AutogradTest.CanTakeDerivatives (0 ms)
[ RUN      ] AutogradTest.CanTakeDerivativesOfZeroDimTensors
[       OK ] AutogradTest.CanTakeDerivativesOfZeroDimTensors (0 ms)
[ RUN      ] AutogradTest.CanPassCustomGradientInputs
[       OK ] AutogradTest.CanPassCustomGradientInputs (0 ms)
[----------] 3 tests from AutogradTest (0 ms total)

[----------] 1 test from OptionalArrayRefTest
[ RUN      ] OptionalArrayRefTest.DanglingPointerFix
[       OK ] OptionalArrayRefTest.DanglingPointerFix (0 ms)
[----------] 1 test from OptionalArrayRefTest (0 ms total)

[----------] 52 tests from ModuleTest
[ RUN      ] ModuleTest.CanEnableAndDisableTrainingMode
[       OK ] ModuleTest.CanEnableAndDisableTrainingMode (0 ms)
[ RUN      ] ModuleTest.ZeroGrad
[       OK ] ModuleTest.ZeroGrad (0 ms)
[ RUN      ] ModuleTest.ZeroGradWithUndefined
[       OK ] ModuleTest.ZeroGradWithUndefined (0 ms)
[ RUN      ] ModuleTest.RegisterModuleThrowsForEmptyOrDottedName
[       OK ] ModuleTest.RegisterModuleThrowsForEmptyOrDottedName (0 ms)
[ RUN      ] ModuleTest.RegisterModuleThrowsForDuplicateModuleName
[       OK ] ModuleTest.RegisterModuleThrowsForDuplicateModuleName (0 ms)
[ RUN      ] ModuleTest.ReplaceModuleThrowsForUnknownModuleName
[       OK ] ModuleTest.ReplaceModuleThrowsForUnknownModuleName (0 ms)
[ RUN      ] ModuleTest.ReplaceModule
[       OK ] ModuleTest.ReplaceModule (0 ms)
[ RUN      ] ModuleTest.UnregisterModule
[       OK ] ModuleTest.UnregisterModule (0 ms)
[ RUN      ] ModuleTest.RegisterParameterThrowsForEmptyOrDottedName
[       OK ] ModuleTest.RegisterParameterThrowsForEmptyOrDottedName (0 ms)
[ RUN      ] ModuleTest.RegisterParameterThrowsForDuplicateModuleName
[       OK ] ModuleTest.RegisterParameterThrowsForDuplicateModuleName (0 ms)
[ RUN      ] ModuleTest.RegisterParameterUndefinedTensor
[       OK ] ModuleTest.RegisterParameterUndefinedTensor (0 ms)
[ RUN      ] ModuleTest.RegisterBufferThrowsForEmptyOrDottedName
[       OK ] ModuleTest.RegisterBufferThrowsForEmptyOrDottedName (0 ms)
[ RUN      ] ModuleTest.RegisterBufferThrowsForDuplicateModuleName
[       OK ] ModuleTest.RegisterBufferThrowsForDuplicateModuleName (0 ms)
[ RUN      ] ModuleTest.CanGetName
[       OK ] ModuleTest.CanGetName (0 ms)
[ RUN      ] ModuleTest.AsCastsModulesCorrectly
[       OK ] ModuleTest.AsCastsModulesCorrectly (0 ms)
[ RUN      ] ModuleTest.DeviceOrDtypeConversionSkipsUndefinedTensor
[       OK ] ModuleTest.DeviceOrDtypeConversionSkipsUndefinedTensor (0 ms)
[ RUN      ] ModuleTest.ParametersAndBuffersAccessorSkipsUndefinedTensor
[       OK ] ModuleTest.ParametersAndBuffersAccessorSkipsUndefinedTensor (0 ms)
[ RUN      ] ModuleTest.CallingCloneOnModuleThatDoesNotOverrideCloneThrows
[       OK ] ModuleTest.CallingCloneOnModuleThatDoesNotOverrideCloneThrows (0 ms)
[ RUN      ] ModuleTest.CallingCloneOnModuleThatDoesOverrideCloneDoesNotThrow
[       OK ] ModuleTest.CallingCloneOnModuleThatDoesOverrideCloneDoesNotThrow (0 ms)
[ RUN      ] ModuleTest.CloneCreatesDistinctParameters
[       OK ] ModuleTest.CloneCreatesDistinctParameters (1 ms)
[ RUN      ] ModuleTest.ClonePreservesExternalReferences
[       OK ] ModuleTest.ClonePreservesExternalReferences (0 ms)
[ RUN      ] ModuleTest.CloneCopiesTheValuesOfVariablesOfSubmodules
[       OK ] ModuleTest.CloneCopiesTheValuesOfVariablesOfSubmodules (0 ms)
[ RUN      ] ModuleTest.HasCorrectNumberOfParameters
[       OK ] ModuleTest.HasCorrectNumberOfParameters (0 ms)
[ RUN      ] ModuleTest.ContainsParametersWithTheCorrectName
[       OK ] ModuleTest.ContainsParametersWithTheCorrectName (0 ms)
[ RUN      ] ModuleTest.HasCorrectNumberOfBuffers
[       OK ] ModuleTest.HasCorrectNumberOfBuffers (0 ms)
[ RUN      ] ModuleTest.ContainsBuffersWithTheCorrectName
[       OK ] ModuleTest.ContainsBuffersWithTheCorrectName (0 ms)
[ RUN      ] ModuleTest.DefaultConstructorOfModuleHolderCallsDefaultConstructorOfImpl
[       OK ] ModuleTest.DefaultConstructorOfModuleHolderCallsDefaultConstructorOfImpl (0 ms)
[ RUN      ] ModuleTest.ValueConstructorOfModuleHolderCallsCorrectConstructorInImpl
[       OK ] ModuleTest.ValueConstructorOfModuleHolderCallsCorrectConstructorInImpl (0 ms)
[ RUN      ] ModuleTest.NullptrConstructorLeavesTheModuleHolderInEmptyState
[       OK ] ModuleTest.NullptrConstructorLeavesTheModuleHolderInEmptyState (0 ms)
[ RUN      ] ModuleTest.ModulesReturnsExpectedSubmodulesForFlatModel
[       OK ] ModuleTest.ModulesReturnsExpectedSubmodulesForFlatModel (0 ms)
[ RUN      ] ModuleTest.ModulesExcludesSelfWhenIncludeSelfSetToFalse
[       OK ] ModuleTest.ModulesExcludesSelfWhenIncludeSelfSetToFalse (0 ms)
[ RUN      ] ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForFlatModel
[       OK ] ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForFlatModel (0 ms)
[ RUN      ] ModuleTest.NamedModulesExcludesSelfWhenIncludeSelfSetToFalse
[       OK ] ModuleTest.NamedModulesExcludesSelfWhenIncludeSelfSetToFalse (0 ms)
[ RUN      ] ModuleTest.ChildrenReturnsExpectedSubmodulesForFlatModel
[       OK ] ModuleTest.ChildrenReturnsExpectedSubmodulesForFlatModel (0 ms)
[ RUN      ] ModuleTest.NamedChildrenReturnsExpectedNamedSubmodulesForFlatModel
[       OK ] ModuleTest.NamedChildrenReturnsExpectedNamedSubmodulesForFlatModel (0 ms)
[ RUN      ] ModuleTest.ParametersReturnsExpectedTensorsForFlatModel
[       OK ] ModuleTest.ParametersReturnsExpectedTensorsForFlatModel (0 ms)
[ RUN      ] ModuleTest.NamedParametersReturnsExpectedTensorsForFlatModel
[       OK ] ModuleTest.NamedParametersReturnsExpectedTensorsForFlatModel (0 ms)
[ RUN      ] ModuleTest.BuffersReturnsExpectedTensorsForFlatModel
[       OK ] ModuleTest.BuffersReturnsExpectedTensorsForFlatModel (0 ms)
[ RUN      ] ModuleTest.NamedBuffersReturnsExpectedTensorsForFlatModel
[       OK ] ModuleTest.NamedBuffersReturnsExpectedTensorsForFlatModel (0 ms)
[ RUN      ] ModuleTest.ModulesReturnsExpectedSubmodulesForDeepModel
[       OK ] ModuleTest.ModulesReturnsExpectedSubmodulesForDeepModel (0 ms)
[ RUN      ] ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForDeepModel
[       OK ] ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForDeepModel (0 ms)
[ RUN      ] ModuleTest.ChildrensReturnsExpectedSubmodulesForDeepModel
[       OK ] ModuleTest.ChildrensReturnsExpectedSubmodulesForDeepModel (0 ms)
[ RUN      ] ModuleTest.NamedChildrensReturnsExpectedNamedSubmodulesForDeepModel
[       OK ] ModuleTest.NamedChildrensReturnsExpectedNamedSubmodulesForDeepModel (0 ms)
[ RUN      ] ModuleTest.ModuleApplyIteratesCorreclty
[       OK ] ModuleTest.ModuleApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.ConstModuleApplyIteratesCorreclty
[       OK ] ModuleTest.ConstModuleApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.NamedModuleApplyIteratesCorreclty
[       OK ] ModuleTest.NamedModuleApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.ConstNamedModuleApplyIteratesCorreclty
[       OK ] ModuleTest.ConstNamedModuleApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.ModulePointerApplyIteratesCorreclty
[       OK ] ModuleTest.ModulePointerApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.NamedModulePointerApplyIteratesCorreclty
[       OK ] ModuleTest.NamedModulePointerApplyIteratesCorreclty (0 ms)
[ RUN      ] ModuleTest.ThrowsWhenAttemptingtoGetTopLevelModuleAsSharedPtr
[       OK ] ModuleTest.ThrowsWhenAttemptingtoGetTopLevelModuleAsSharedPtr (0 ms)
[ RUN      ] ModuleTest.PrettyPrint
[       OK ] ModuleTest.PrettyPrint (0 ms)
[ RUN      ] ModuleTest.CanCallForwardOnNonTensorForwardThroughPimpl
[       OK ] ModuleTest.CanCallForwardOnNonTensorForwardThroughPimpl (0 ms)
[----------] 52 tests from ModuleTest (7 ms total)

[----------] 12 tests from ModuleDictTest
[ RUN      ] ModuleDictTest.ConstructsFromList
[       OK ] ModuleDictTest.ConstructsFromList (0 ms)
[ RUN      ] ModuleDictTest.ConstructsFromordereddict
[       OK ] ModuleDictTest.ConstructsFromordereddict (0 ms)
[ RUN      ] ModuleDictTest.UpdatePopClearContains
[       OK ] ModuleDictTest.UpdatePopClearContains (0 ms)
[ RUN      ] ModuleDictTest.UpdateExist
[       OK ] ModuleDictTest.UpdateExist (0 ms)
[ RUN      ] ModuleDictTest.Keys
[       OK ] ModuleDictTest.Keys (0 ms)
[ RUN      ] ModuleDictTest.Values
[       OK ] ModuleDictTest.Values (0 ms)
[ RUN      ] ModuleDictTest.SanityCheckForHoldingStandardModules
[       OK ] ModuleDictTest.SanityCheckForHoldingStandardModules (0 ms)
[ RUN      ] ModuleDictTest.HasReferenceSemantics
[       OK ] ModuleDictTest.HasReferenceSemantics (0 ms)
[ RUN      ] ModuleDictTest.IsCloneable
[       OK ] ModuleDictTest.IsCloneable (1 ms)
[ RUN      ] ModuleDictTest.RegistersElementsAsSubmodules
[       OK ] ModuleDictTest.RegistersElementsAsSubmodules (0 ms)
[ RUN      ] ModuleDictTest.PrettyPrintModuleDict
[       OK ] ModuleDictTest.PrettyPrintModuleDict (0 ms)
[ RUN      ] ModuleDictTest.InvalidAt
[       OK ] ModuleDictTest.InvalidAt (0 ms)
[----------] 12 tests from ModuleDictTest (2 ms total)

[----------] 16 tests from ModuleListTest
[ RUN      ] ModuleListTest.ConstructsFromSharedPointer
[       OK ] ModuleListTest.ConstructsFromSharedPointer (0 ms)
[ RUN      ] ModuleListTest.ConstructsFromConcreteType
[       OK ] ModuleListTest.ConstructsFromConcreteType (0 ms)
[ RUN      ] ModuleListTest.ConstructsFromModuleHolder
[       OK ] ModuleListTest.ConstructsFromModuleHolder (0 ms)
[ RUN      ] ModuleListTest.PushBackAddsAnElement
[       OK ] ModuleListTest.PushBackAddsAnElement (0 ms)
[ RUN      ] ModuleListTest.Insertion
[       OK ] ModuleListTest.Insertion (0 ms)
[ RUN      ] ModuleListTest.AccessWithAt
[       OK ] ModuleListTest.AccessWithAt (0 ms)
[ RUN      ] ModuleListTest.AccessWithPtr
[       OK ] ModuleListTest.AccessWithPtr (0 ms)
[ RUN      ] ModuleListTest.SanityCheckForHoldingStandardModules
[       OK ] ModuleListTest.SanityCheckForHoldingStandardModules (0 ms)
[ RUN      ] ModuleListTest.ExtendPushesModulesFromOtherModuleList
[       OK ] ModuleListTest.ExtendPushesModulesFromOtherModuleList (0 ms)
[ RUN      ] ModuleListTest.HasReferenceSemantics
[       OK ] ModuleListTest.HasReferenceSemantics (0 ms)
[ RUN      ] ModuleListTest.IsCloneable
[       OK ] ModuleListTest.IsCloneable (1 ms)
[ RUN      ] ModuleListTest.RegistersElementsAsSubmodules
[       OK ] ModuleListTest.RegistersElementsAsSubmodules (0 ms)
[ RUN      ] ModuleListTest.NestingIsPossible
[       OK ] ModuleListTest.NestingIsPossible (0 ms)
[ RUN      ] ModuleListTest.PrettyPrintModuleList
[       OK ] ModuleListTest.PrettyPrintModuleList (0 ms)
[ RUN      ] ModuleListTest.RangeBasedForLoop
[       OK ] ModuleListTest.RangeBasedForLoop (0 ms)
[ RUN      ] ModuleListTest.InvalidAt
[       OK ] ModuleListTest.InvalidAt (0 ms)
[----------] 16 tests from ModuleListTest (2 ms total)

[----------] 262 tests from ModulesTest
[ RUN      ] ModulesTest.Conv1d
[       OK ] ModulesTest.Conv1d (0 ms)
[ RUN      ] ModulesTest.Conv1dSameStrided
[       OK ] ModulesTest.Conv1dSameStrided (0 ms)
[ RUN      ] ModulesTest.Conv1dIvalidArg
[       OK ] ModulesTest.Conv1dIvalidArg (0 ms)
[ RUN      ] ModulesTest.Conv2dEven
[       OK ] ModulesTest.Conv2dEven (0 ms)
[ RUN      ] ModulesTest.Conv2dUneven
[       OK ] ModulesTest.Conv2dUneven (0 ms)
[ RUN      ] ModulesTest.Conv2dSameStrided
[       OK ] ModulesTest.Conv2dSameStrided (0 ms)
[ RUN      ] ModulesTest.Conv3d
[       OK ] ModulesTest.Conv3d (0 ms)
[ RUN      ] ModulesTest.Conv3dSameStrided
[       OK ] ModulesTest.Conv3dSameStrided (0 ms)
[ RUN      ] ModulesTest.ConvTranspose1d
[       OK ] ModulesTest.ConvTranspose1d (0 ms)
[ RUN      ] ModulesTest.ConvTranspose2dEven
[       OK ] ModulesTest.ConvTranspose2dEven (1 ms)
[ RUN      ] ModulesTest.ConvTranspose2dUneven
[       OK ] ModulesTest.ConvTranspose2dUneven (0 ms)
[ RUN      ] ModulesTest.ConvTranspose3d
[       OK ] ModulesTest.ConvTranspose3d (0 ms)
[ RUN      ] ModulesTest.MaxPool1d
[       OK ] ModulesTest.MaxPool1d (0 ms)
[ RUN      ] ModulesTest.MaxPool1dReturnIndices
[       OK ] ModulesTest.MaxPool1dReturnIndices (0 ms)
[ RUN      ] ModulesTest.MaxPool2dEven
[       OK ] ModulesTest.MaxPool2dEven (0 ms)
[ RUN      ] ModulesTest.MaxPool2dUneven
[       OK ] ModulesTest.MaxPool2dUneven (0 ms)
[ RUN      ] ModulesTest.MaxPool2dReturnIndices
[       OK ] ModulesTest.MaxPool2dReturnIndices (0 ms)
[ RUN      ] ModulesTest.MaxPool3d
[       OK ] ModulesTest.MaxPool3d (0 ms)
[ RUN      ] ModulesTest.MaxPool3dReturnIndices
[       OK ] ModulesTest.MaxPool3dReturnIndices (0 ms)
[ RUN      ] ModulesTest.AvgPool1d
[       OK ] ModulesTest.AvgPool1d (0 ms)
[ RUN      ] ModulesTest.AvgPool2dEven
[       OK ] ModulesTest.AvgPool2dEven (0 ms)
[ RUN      ] ModulesTest.AvgPool2dUneven
[       OK ] ModulesTest.AvgPool2dUneven (0 ms)
[ RUN      ] ModulesTest.AvgPool3d
[       OK ] ModulesTest.AvgPool3d (0 ms)
[ RUN      ] ModulesTest.FractionalMaxPool2d
[       OK ] ModulesTest.FractionalMaxPool2d (0 ms)
[ RUN      ] ModulesTest.FractionalMaxPool2dReturnIndices
[       OK ] ModulesTest.FractionalMaxPool2dReturnIndices (0 ms)
[ RUN      ] ModulesTest.FractionalMaxPool3d
[       OK ] ModulesTest.FractionalMaxPool3d (0 ms)
[ RUN      ] ModulesTest.FractionalMaxPool3dReturnIndices
[       OK ] ModulesTest.FractionalMaxPool3dReturnIndices (0 ms)
[ RUN      ] ModulesTest.LPPool1d
[       OK ] ModulesTest.LPPool1d (0 ms)
[ RUN      ] ModulesTest.LPPool2d
[       OK ] ModulesTest.LPPool2d (0 ms)
[ RUN      ] ModulesTest.LPPool3d
[       OK ] ModulesTest.LPPool3d (0 ms)
[ RUN      ] ModulesTest.Identity
[       OK ] ModulesTest.Identity (0 ms)
[ RUN      ] ModulesTest.Flatten
[       OK ] ModulesTest.Flatten (0 ms)
[ RUN      ] ModulesTest.Unflatten
[       OK ] ModulesTest.Unflatten (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool1d
[       OK ] ModulesTest.AdaptiveMaxPool1d (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool1dReturnIndices
[       OK ] ModulesTest.AdaptiveMaxPool1dReturnIndices (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool2dEven
[       OK ] ModulesTest.AdaptiveMaxPool2dEven (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool2dUneven
[       OK ] ModulesTest.AdaptiveMaxPool2dUneven (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool2dReturnIndicesEven
[       OK ] ModulesTest.AdaptiveMaxPool2dReturnIndicesEven (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool2dReturnIndicesUneven
[       OK ] ModulesTest.AdaptiveMaxPool2dReturnIndicesUneven (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool3d
[       OK ] ModulesTest.AdaptiveMaxPool3d (0 ms)
[ RUN      ] ModulesTest.AdaptiveMaxPool3dReturnIndices
[       OK ] ModulesTest.AdaptiveMaxPool3dReturnIndices (0 ms)
[ RUN      ] ModulesTest.AdaptiveAvgPool1d
[       OK ] ModulesTest.AdaptiveAvgPool1d (0 ms)
[ RUN      ] ModulesTest.AdaptiveAvgPool2dEven
[       OK ] ModulesTest.AdaptiveAvgPool2dEven (0 ms)
[ RUN      ] ModulesTest.AdaptiveAvgPool2dUneven
[       OK ] ModulesTest.AdaptiveAvgPool2dUneven (0 ms)
[ RUN      ] ModulesTest.AdaptiveAvgPool3d
[       OK ] ModulesTest.AdaptiveAvgPool3d (0 ms)
[ RUN      ] ModulesTest.MaxUnpool1d
[       OK ] ModulesTest.MaxUnpool1d (0 ms)
[ RUN      ] ModulesTest.MaxPool1d_MaxUnpool1d
[       OK ] ModulesTest.MaxPool1d_MaxUnpool1d (0 ms)
[ RUN      ] ModulesTest.MaxUnpool2d
[       OK ] ModulesTest.MaxUnpool2d (0 ms)
[ RUN      ] ModulesTest.MaxPool2d_MaxUnpool2d
[       OK ] ModulesTest.MaxPool2d_MaxUnpool2d (0 ms)
[ RUN      ] ModulesTest.MaxUnpool3d
[       OK ] ModulesTest.MaxUnpool3d (0 ms)
[ RUN      ] ModulesTest.MaxUnpool3dOutputSize
[       OK ] ModulesTest.MaxUnpool3dOutputSize (0 ms)
[ RUN      ] ModulesTest.MaxPool3d_MaxUnpool3d
[       OK ] ModulesTest.MaxPool3d_MaxUnpool3d (916 ms)
[ RUN      ] ModulesTest.Linear
[       OK ] ModulesTest.Linear (1 ms)
[ RUN      ] ModulesTest.LocalResponseNorm
[       OK ] ModulesTest.LocalResponseNorm (1 ms)
[ RUN      ] ModulesTest.LayerNorm
[       OK ] ModulesTest.LayerNorm (0 ms)
[ RUN      ] ModulesTest.GroupNorm
[       OK ] ModulesTest.GroupNorm (0 ms)
[ RUN      ] ModulesTest.Bilinear
[       OK ] ModulesTest.Bilinear (0 ms)
[ RUN      ] ModulesTest.Fold
[       OK ] ModulesTest.Fold (0 ms)
[ RUN      ] ModulesTest.Unfold
[       OK ] ModulesTest.Unfold (0 ms)
[ RUN      ] ModulesTest.SimpleContainer
[       OK ] ModulesTest.SimpleContainer (4 ms)
[ RUN      ] ModulesTest.EmbeddingBasic
[       OK ] ModulesTest.EmbeddingBasic (0 ms)
[ RUN      ] ModulesTest.EmbeddingList
[       OK ] ModulesTest.EmbeddingList (0 ms)
[ RUN      ] ModulesTest.EmbeddingFromPretrained
[       OK ] ModulesTest.EmbeddingFromPretrained (0 ms)
[ RUN      ] ModulesTest.EmbeddingBagFromPretrained
[       OK ] ModulesTest.EmbeddingBagFromPretrained (0 ms)
[ RUN      ] ModulesTest.AlphaDropout
[       OK ] ModulesTest.AlphaDropout (0 ms)
[ RUN      ] ModulesTest.FeatureAlphaDropout
[       OK ] ModulesTest.FeatureAlphaDropout (0 ms)
[ RUN      ] ModulesTest.Dropout
[       OK ] ModulesTest.Dropout (0 ms)
[ RUN      ] ModulesTest.Dropout2d
[       OK ] ModulesTest.Dropout2d (1 ms)
[ RUN      ] ModulesTest.Dropout3d
[       OK ] ModulesTest.Dropout3d (1 ms)
[ RUN      ] ModulesTest.Parameters
[       OK ] ModulesTest.Parameters (0 ms)
[ RUN      ] ModulesTest.FunctionalCallsSuppliedFunction
[       OK ] ModulesTest.FunctionalCallsSuppliedFunction (0 ms)
[ RUN      ] ModulesTest.FunctionalWithTorchFunction
[       OK ] ModulesTest.FunctionalWithTorchFunction (0 ms)
[ RUN      ] ModulesTest.FunctionalArgumentBinding
[       OK ] ModulesTest.FunctionalArgumentBinding (0 ms)
[ RUN      ] ModulesTest.BatchNorm1dStateful
[       OK ] ModulesTest.BatchNorm1dStateful (0 ms)
[ RUN      ] ModulesTest.BatchNorm1dStateless
[       OK ] ModulesTest.BatchNorm1dStateless (0 ms)
[ RUN      ] ModulesTest.BatchNorm1d
[       OK ] ModulesTest.BatchNorm1d (0 ms)
[ RUN      ] ModulesTest.BatchNorm2dStateful
[       OK ] ModulesTest.BatchNorm2dStateful (0 ms)
[ RUN      ] ModulesTest.BatchNorm2dStateless
[       OK ] ModulesTest.BatchNorm2dStateless (0 ms)
[ RUN      ] ModulesTest.BatchNorm2d
[       OK ] ModulesTest.BatchNorm2d (0 ms)
[ RUN      ] ModulesTest.BatchNorm3dStateful
[       OK ] ModulesTest.BatchNorm3dStateful (0 ms)
[ RUN      ] ModulesTest.BatchNorm3dStateless
[       OK ] ModulesTest.BatchNorm3dStateless (0 ms)
[ RUN      ] ModulesTest.BatchNorm3d
[       OK ] ModulesTest.BatchNorm3d (1 ms)
[ RUN      ] ModulesTest.InstanceNorm1dStateful
[       OK ] ModulesTest.InstanceNorm1dStateful (0 ms)
[ RUN      ] ModulesTest.InstanceNorm1dStateless
[       OK ] ModulesTest.InstanceNorm1dStateless (0 ms)
[ RUN      ] ModulesTest.InstanceNorm1d
[       OK ] ModulesTest.InstanceNorm1d (0 ms)
[ RUN      ] ModulesTest.InstanceNorm2dStateful
[       OK ] ModulesTest.InstanceNorm2dStateful (0 ms)
[ RUN      ] ModulesTest.InstanceNorm2dStateless
[       OK ] ModulesTest.InstanceNorm2dStateless (0 ms)
[ RUN      ] ModulesTest.InstanceNorm2d
[       OK ] ModulesTest.InstanceNorm2d (0 ms)
[ RUN      ] ModulesTest.InstanceNorm3dStateful
[       OK ] ModulesTest.InstanceNorm3dStateful (0 ms)
[ RUN      ] ModulesTest.InstanceNorm3dStateless
[       OK ] ModulesTest.InstanceNorm3dStateless (0 ms)
[ RUN      ] ModulesTest.InstanceNorm3d
[       OK ] ModulesTest.InstanceNorm3d (1 ms)
[ RUN      ] ModulesTest.L1Loss
[       OK ] ModulesTest.L1Loss (0 ms)
[ RUN      ] ModulesTest.MSELoss
[       OK ] ModulesTest.MSELoss (0 ms)
[ RUN      ] ModulesTest.BCELoss
[       OK ] ModulesTest.BCELoss (0 ms)
[ RUN      ] ModulesTest.KLDivLoss
[W1220 13:55:33.000818291 loss.h:54] Warning: reduction: 'mean' divides the total loss by both the batch size and the support size.'batchmean' divides only by the batch size, and aligns with the KL div math definition.'mean' will be changed to behave the same as 'batchmean' in the next major release. (function kl_div)
[       OK ] ModulesTest.KLDivLoss (0 ms)
[ RUN      ] ModulesTest.HingeEmbeddingLoss
[       OK ] ModulesTest.HingeEmbeddingLoss (0 ms)
[ RUN      ] ModulesTest.MultiMarginLoss
[       OK ] ModulesTest.MultiMarginLoss (0 ms)
[ RUN      ] ModulesTest.CosineEmbeddingLoss
[       OK ] ModulesTest.CosineEmbeddingLoss (1 ms)
[ RUN      ] ModulesTest.SmoothL1LossDefaultOptions
[       OK ] ModulesTest.SmoothL1LossDefaultOptions (0 ms)
[ RUN      ] ModulesTest.HuberLossDefaultOptions
[       OK ] ModulesTest.HuberLossDefaultOptions (0 ms)
[ RUN      ] ModulesTest.MultiLabelMarginLossDefaultOptions
[       OK ] ModulesTest.MultiLabelMarginLossDefaultOptions (0 ms)
[ RUN      ] ModulesTest.SmoothL1LossNoReduction
[       OK ] ModulesTest.SmoothL1LossNoReduction (0 ms)
[ RUN      ] ModulesTest.HuberLossNoReduction
[       OK ] ModulesTest.HuberLossNoReduction (0 ms)
[ RUN      ] ModulesTest.MultiLabelMarginLossNoReduction
[       OK ] ModulesTest.MultiLabelMarginLossNoReduction (0 ms)
[ RUN      ] ModulesTest.SmoothL1LossBeta
[       OK ] ModulesTest.SmoothL1LossBeta (0 ms)
[ RUN      ] ModulesTest.HuberLossDelta
[       OK ] ModulesTest.HuberLossDelta (0 ms)
[ RUN      ] ModulesTest.TripletMarginLoss
[       OK ] ModulesTest.TripletMarginLoss (0 ms)
[ RUN      ] ModulesTest.TripletMarginWithDistanceLossDefaultParity
[       OK ] ModulesTest.TripletMarginWithDistanceLossDefaultParity (109 ms)
[ RUN      ] ModulesTest.TripletMarginWithDistanceLossFunctionalParity
[       OK ] ModulesTest.TripletMarginWithDistanceLossFunctionalParity (201 ms)
[ RUN      ] ModulesTest.NLLLoss
[       OK ] ModulesTest.NLLLoss (0 ms)
[ RUN      ] ModulesTest.CrossEntropyLoss
[       OK ] ModulesTest.CrossEntropyLoss (1 ms)
[ RUN      ] ModulesTest.CosineSimilarity
[       OK ] ModulesTest.CosineSimilarity (0 ms)
[ RUN      ] ModulesTest.SoftMarginLossDefaultOptions
[       OK ] ModulesTest.SoftMarginLossDefaultOptions (0 ms)
[ RUN      ] ModulesTest.MultiLabelSoftMarginLossDefaultOptions
[       OK ] ModulesTest.MultiLabelSoftMarginLossDefaultOptions (0 ms)
[ RUN      ] ModulesTest.SoftMarginLossNoReduction
[       OK ] ModulesTest.SoftMarginLossNoReduction (0 ms)
[ RUN      ] ModulesTest.MultiLabelSoftMarginLossWeightedNoReduction
[       OK ] ModulesTest.MultiLabelSoftMarginLossWeightedNoReduction (0 ms)
[ RUN      ] ModulesTest.PairwiseDistance
[       OK ] ModulesTest.PairwiseDistance (0 ms)
[ RUN      ] ModulesTest.ELU
[       OK ] ModulesTest.ELU (3 ms)
[ RUN      ] ModulesTest.SELU
[       OK ] ModulesTest.SELU (0 ms)
[ RUN      ] ModulesTest.Hardshrink
[       OK ] ModulesTest.Hardshrink (2 ms)
[ RUN      ] ModulesTest.Hardtanh
[       OK ] ModulesTest.Hardtanh (8 ms)
[ RUN      ] ModulesTest.HardtanhMinValGEMaxVal
[       OK ] ModulesTest.HardtanhMinValGEMaxVal (0 ms)
[ RUN      ] ModulesTest.LeakyReLU
[       OK ] ModulesTest.LeakyReLU (3 ms)
[ RUN      ] ModulesTest.LogSigmoid
[       OK ] ModulesTest.LogSigmoid (0 ms)
[ RUN      ] ModulesTest.Softmax
[       OK ] ModulesTest.Softmax (0 ms)
[ RUN      ] ModulesTest.Softmin
[       OK ] ModulesTest.Softmin (0 ms)
[ RUN      ] ModulesTest.LogSoftmax
[       OK ] ModulesTest.LogSoftmax (0 ms)
[ RUN      ] ModulesTest.AdaptiveLogSoftmaxWithLoss
[       OK ] ModulesTest.AdaptiveLogSoftmaxWithLoss (7 ms)
[ RUN      ] ModulesTest.Softmax2d
[       OK ] ModulesTest.Softmax2d (3 ms)
[ RUN      ] ModulesTest.PReLU
[       OK ] ModulesTest.PReLU (0 ms)
[ RUN      ] ModulesTest.ReLU
[       OK ] ModulesTest.ReLU (0 ms)
[ RUN      ] ModulesTest.ReLU6
[       OK ] ModulesTest.ReLU6 (0 ms)
[ RUN      ] ModulesTest.RReLU
[       OK ] ModulesTest.RReLU (13 ms)
[ RUN      ] ModulesTest.CELU
[       OK ] ModulesTest.CELU (2 ms)
[ RUN      ] ModulesTest.GLU
[       OK ] ModulesTest.GLU (0 ms)
[ RUN      ] ModulesTest.GELU
[       OK ] ModulesTest.GELU (0 ms)
[ RUN      ] ModulesTest.TanhGELU
[       OK ] ModulesTest.TanhGELU (0 ms)
[ RUN      ] ModulesTest.Mish
[       OK ] ModulesTest.Mish (0 ms)
[ RUN      ] ModulesTest.Sigmoid
[       OK ] ModulesTest.Sigmoid (0 ms)
[ RUN      ] ModulesTest.PixelShuffle
[       OK ] ModulesTest.PixelShuffle (0 ms)
[ RUN      ] ModulesTest.PixelUnshuffle
[       OK ] ModulesTest.PixelUnshuffle (0 ms)
[ RUN      ] ModulesTest.Softplus
[       OK ] ModulesTest.Softplus (1 ms)
[ RUN      ] ModulesTest.Softshrink
[       OK ] ModulesTest.Softshrink (1 ms)
[ RUN      ] ModulesTest.Softsign
[       OK ] ModulesTest.Softsign (0 ms)
[ RUN      ] ModulesTest.Tanh
[       OK ] ModulesTest.Tanh (0 ms)
[ RUN      ] ModulesTest.Tanhshrink
[       OK ] ModulesTest.Tanhshrink (0 ms)
[ RUN      ] ModulesTest.Threshold
[       OK ] ModulesTest.Threshold (3 ms)
[ RUN      ] ModulesTest.Upsampling1D
[W1220 13:55:33.384994735 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.385387136 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.385967196 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.386245893 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[       OK ] ModulesTest.Upsampling1D (2 ms)
[ RUN      ] ModulesTest.Upsampling2D
[W1220 13:55:33.387349349 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.387639213 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.388238439 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.388512553 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.389047531 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.389392768 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.390058241 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.390377603 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[       OK ] ModulesTest.Upsampling2D (4 ms)
[ RUN      ] ModulesTest.Upsampling3D
[W1220 13:55:33.391395896 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.391728299 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.392390939 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[W1220 13:55:33.392727134 upsampling.h:61] Warning: The default behavior for interpolate/upsample with float scale_factor changed in 1.6.0 to align with other frameworks/libraries, and uses scale_factor directly, instead of relying on the computed output size. If you wish to keep the old behavior, please set recompute_scale_factor=True. See the documentation of nn.Upsample for details.  (function _interp_output_size)
[       OK ] ModulesTest.Upsampling3D (2 ms)
[ RUN      ] ModulesTest.CTCLoss
[       OK ] ModulesTest.CTCLoss (0 ms)
[ RUN      ] ModulesTest.PoissonNLLLoss
[       OK ] ModulesTest.PoissonNLLLoss (0 ms)
[ RUN      ] ModulesTest.MultiheadAttentionZeroNumHeads
[       OK ] ModulesTest.MultiheadAttentionZeroNumHeads (0 ms)
[ RUN      ] ModulesTest.MarginRankingLoss
[       OK ] ModulesTest.MarginRankingLoss (0 ms)
[ RUN      ] ModulesTest.BCEWithLogitsLoss
[       OK ] ModulesTest.BCEWithLogitsLoss (3 ms)
[ RUN      ] ModulesTest.MultiheadAttention
[       OK ] ModulesTest.MultiheadAttention (32414 ms)
[ RUN      ] ModulesTest.PrettyPrintIdentity
[       OK ] ModulesTest.PrettyPrintIdentity (0 ms)
[ RUN      ] ModulesTest.PrettyPrintFlatten
[       OK ] ModulesTest.PrettyPrintFlatten (0 ms)
[ RUN      ] ModulesTest.PrettyPrintUnflatten
[       OK ] ModulesTest.PrettyPrintUnflatten (0 ms)
[ RUN      ] ModulesTest.ReflectionPad1d
[       OK ] ModulesTest.ReflectionPad1d (0 ms)
[ RUN      ] ModulesTest.ReflectionPad2d
[       OK ] ModulesTest.ReflectionPad2d (0 ms)
[ RUN      ] ModulesTest.ReflectionPad3d
[       OK ] ModulesTest.ReflectionPad3d (1 ms)
[ RUN      ] ModulesTest.ReplicationPad1d
[       OK ] ModulesTest.ReplicationPad1d (0 ms)
[ RUN      ] ModulesTest.ReplicationPad2d
[       OK ] ModulesTest.ReplicationPad2d (0 ms)
[ RUN      ] ModulesTest.ReplicationPad3d
[       OK ] ModulesTest.ReplicationPad3d (1 ms)
[ RUN      ] ModulesTest.ZeroPad1d
[       OK ] ModulesTest.ZeroPad1d (0 ms)
[ RUN      ] ModulesTest.ZeroPad2d
[       OK ] ModulesTest.ZeroPad2d (0 ms)
[ RUN      ] ModulesTest.ZeroPad3d
[       OK ] ModulesTest.ZeroPad3d (1 ms)
[ RUN      ] ModulesTest.ConstantPad1d
[       OK ] ModulesTest.ConstantPad1d (0 ms)
[ RUN      ] ModulesTest.ConstantPad2d
[       OK ] ModulesTest.ConstantPad2d (0 ms)
[ RUN      ] ModulesTest.ConstantPad3d
[       OK ] ModulesTest.ConstantPad3d (1 ms)
[ RUN      ] ModulesTest.CrossMapLRN2d
[       OK ] ModulesTest.CrossMapLRN2d (1 ms)
[ RUN      ] ModulesTest.RNNCell
[       OK ] ModulesTest.RNNCell (1 ms)
[ RUN      ] ModulesTest.LSTMCell
[       OK ] ModulesTest.LSTMCell (2 ms)
[ RUN      ] ModulesTest.GRUCell
[       OK ] ModulesTest.GRUCell (1 ms)
[ RUN      ] ModulesTest.PrettyPrintLinear
[       OK ] ModulesTest.PrettyPrintLinear (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBilinear
[       OK ] ModulesTest.PrettyPrintBilinear (0 ms)
[ RUN      ] ModulesTest.PrettyPrintConv
[       OK ] ModulesTest.PrettyPrintConv (1 ms)
[ RUN      ] ModulesTest.PrettyPrintConvTranspose
[       OK ] ModulesTest.PrettyPrintConvTranspose (0 ms)
[ RUN      ] ModulesTest.PrettyPrintUpsample
[       OK ] ModulesTest.PrettyPrintUpsample (0 ms)
[ RUN      ] ModulesTest.PrettyPrintFold
[       OK ] ModulesTest.PrettyPrintFold (0 ms)
[ RUN      ] ModulesTest.PrettyPrintUnfold
[       OK ] ModulesTest.PrettyPrintUnfold (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMaxPool
[       OK ] ModulesTest.PrettyPrintMaxPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintAvgPool
[       OK ] ModulesTest.PrettyPrintAvgPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrinFractionalMaxPool
[       OK ] ModulesTest.PrettyPrinFractionalMaxPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLPPool
[       OK ] ModulesTest.PrettyPrintLPPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintAdaptiveMaxPool
[       OK ] ModulesTest.PrettyPrintAdaptiveMaxPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintAdaptiveAvgPool
[       OK ] ModulesTest.PrettyPrintAdaptiveAvgPool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMaxUnpool
[       OK ] ModulesTest.PrettyPrintMaxUnpool (0 ms)
[ RUN      ] ModulesTest.PrettyPrintDropout
[       OK ] ModulesTest.PrettyPrintDropout (0 ms)
[ RUN      ] ModulesTest.PrettyPrintDropout2d
[       OK ] ModulesTest.PrettyPrintDropout2d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintDropout3d
[       OK ] ModulesTest.PrettyPrintDropout3d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintFunctional
[       OK ] ModulesTest.PrettyPrintFunctional (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBatchNorm1d
[       OK ] ModulesTest.PrettyPrintBatchNorm1d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBatchNorm2d
[       OK ] ModulesTest.PrettyPrintBatchNorm2d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBatchNorm3d
[       OK ] ModulesTest.PrettyPrintBatchNorm3d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintInstanceNorm1d
[       OK ] ModulesTest.PrettyPrintInstanceNorm1d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintInstanceNorm2d
[       OK ] ModulesTest.PrettyPrintInstanceNorm2d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintInstanceNorm3d
[       OK ] ModulesTest.PrettyPrintInstanceNorm3d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLayerNorm
[       OK ] ModulesTest.PrettyPrintLayerNorm (0 ms)
[ RUN      ] ModulesTest.PrettyPrintGroupNorm
[       OK ] ModulesTest.PrettyPrintGroupNorm (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLocalResponseNorm
[       OK ] ModulesTest.PrettyPrintLocalResponseNorm (0 ms)
[ RUN      ] ModulesTest.PrettyPrintEmbedding
[       OK ] ModulesTest.PrettyPrintEmbedding (0 ms)
[ RUN      ] ModulesTest.PrettyPrintEmbeddingBag
[       OK ] ModulesTest.PrettyPrintEmbeddingBag (0 ms)
[ RUN      ] ModulesTest.PrettyPrintL1Loss
[       OK ] ModulesTest.PrettyPrintL1Loss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintKLDivLoss
[       OK ] ModulesTest.PrettyPrintKLDivLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMSELoss
[       OK ] ModulesTest.PrettyPrintMSELoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBCELoss
[       OK ] ModulesTest.PrettyPrintBCELoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintHingeEmbeddingLoss
[       OK ] ModulesTest.PrettyPrintHingeEmbeddingLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintCosineEmbeddingLoss
[       OK ] ModulesTest.PrettyPrintCosineEmbeddingLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintTripletMarginLoss
[       OK ] ModulesTest.PrettyPrintTripletMarginLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintTripletMarginWithDistanceLoss
[       OK ] ModulesTest.PrettyPrintTripletMarginWithDistanceLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintNLLLoss
[       OK ] ModulesTest.PrettyPrintNLLLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrinCrossEntropyLoss
[       OK ] ModulesTest.PrettyPrinCrossEntropyLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMultiLabelMarginLoss
[       OK ] ModulesTest.PrettyPrintMultiLabelMarginLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMultiLabelSoftMarginLoss
[       OK ] ModulesTest.PrettyPrintMultiLabelSoftMarginLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftMarginLoss
[       OK ] ModulesTest.PrettyPrintSoftMarginLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintCosineSimilarity
[       OK ] ModulesTest.PrettyPrintCosineSimilarity (0 ms)
[ RUN      ] ModulesTest.PrettyPrintPairwiseDistance
[       OK ] ModulesTest.PrettyPrintPairwiseDistance (0 ms)
[ RUN      ] ModulesTest.PrettyPrintReflectionPad
[       OK ] ModulesTest.PrettyPrintReflectionPad (0 ms)
[ RUN      ] ModulesTest.PrettyPrintReplicationPad
[       OK ] ModulesTest.PrettyPrintReplicationPad (0 ms)
[ RUN      ] ModulesTest.PrettyPrintZeroPad
[       OK ] ModulesTest.PrettyPrintZeroPad (0 ms)
[ RUN      ] ModulesTest.PrettyPrintConstantPad
[       OK ] ModulesTest.PrettyPrintConstantPad (0 ms)
[ RUN      ] ModulesTest.PrettyPrintNestedModel
[       OK ] ModulesTest.PrettyPrintNestedModel (0 ms)
[ RUN      ] ModulesTest.PrettyPrintELU
[       OK ] ModulesTest.PrettyPrintELU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSELU
[       OK ] ModulesTest.PrettyPrintSELU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintGLU
[       OK ] ModulesTest.PrettyPrintGLU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintHardshrink
[       OK ] ModulesTest.PrettyPrintHardshrink (0 ms)
[ RUN      ] ModulesTest.PrettyPrintHardtanh
[       OK ] ModulesTest.PrettyPrintHardtanh (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLeakyReLU
[       OK ] ModulesTest.PrettyPrintLeakyReLU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLogSigmoid
[       OK ] ModulesTest.PrettyPrintLogSigmoid (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftmax
[       OK ] ModulesTest.PrettyPrintSoftmax (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftmin
[       OK ] ModulesTest.PrettyPrintSoftmin (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLogSoftmax
[       OK ] ModulesTest.PrettyPrintLogSoftmax (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftmax2d
[       OK ] ModulesTest.PrettyPrintSoftmax2d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintPReLU
[       OK ] ModulesTest.PrettyPrintPReLU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintReLU
[       OK ] ModulesTest.PrettyPrintReLU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintReLU6
[       OK ] ModulesTest.PrettyPrintReLU6 (0 ms)
[ RUN      ] ModulesTest.PrettyPrintRReLU
[       OK ] ModulesTest.PrettyPrintRReLU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintCELU
[       OK ] ModulesTest.PrettyPrintCELU (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSigmoid
[       OK ] ModulesTest.PrettyPrintSigmoid (0 ms)
[ RUN      ] ModulesTest.PrettyPrintPixelShuffle
[       OK ] ModulesTest.PrettyPrintPixelShuffle (0 ms)
[ RUN      ] ModulesTest.PrettyPrintPixelUnshuffle
[       OK ] ModulesTest.PrettyPrintPixelUnshuffle (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftplus
[       OK ] ModulesTest.PrettyPrintSoftplus (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftshrink
[       OK ] ModulesTest.PrettyPrintSoftshrink (0 ms)
[ RUN      ] ModulesTest.PrettyPrintSoftsign
[       OK ] ModulesTest.PrettyPrintSoftsign (0 ms)
[ RUN      ] ModulesTest.PrettyPrintTanh
[       OK ] ModulesTest.PrettyPrintTanh (0 ms)
[ RUN      ] ModulesTest.PrettyPrintTanhshrink
[       OK ] ModulesTest.PrettyPrintTanhshrink (0 ms)
[ RUN      ] ModulesTest.PrettyPrintThreshold
[       OK ] ModulesTest.PrettyPrintThreshold (0 ms)
[ RUN      ] ModulesTest.PrettyPrintCTCLoss
[       OK ] ModulesTest.PrettyPrintCTCLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintPoissonNLLLoss
[       OK ] ModulesTest.PrettyPrintPoissonNLLLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMarginRankingLoss
[       OK ] ModulesTest.PrettyPrintMarginRankingLoss (0 ms)
[ RUN      ] ModulesTest.PrettyPrintCrossMapLRN2d
[       OK ] ModulesTest.PrettyPrintCrossMapLRN2d (0 ms)
[ RUN      ] ModulesTest.PrettyPrintAlphaDropout
[       OK ] ModulesTest.PrettyPrintAlphaDropout (0 ms)
[ RUN      ] ModulesTest.PrettyPrintFeatureAlphaDropout
[       OK ] ModulesTest.PrettyPrintFeatureAlphaDropout (0 ms)
[ RUN      ] ModulesTest.PrettyPrintBCEWithLogitsLoss
[       OK ] ModulesTest.PrettyPrintBCEWithLogitsLoss (0 ms)
[ RUN      ] ModulesTest.MultiheadAttentionRejectsZeroNumHeads
[       OK ] ModulesTest.MultiheadAttentionRejectsZeroNumHeads (0 ms)
[ RUN      ] ModulesTest.PrettyPrintMultiheadAttention
[       OK ] ModulesTest.PrettyPrintMultiheadAttention (0 ms)
[ RUN      ] ModulesTest.PrettyPrintRNNCell
[       OK ] ModulesTest.PrettyPrintRNNCell (0 ms)
[ RUN      ] ModulesTest.PrettyPrintLSTMCell
[       OK ] ModulesTest.PrettyPrintLSTMCell (0 ms)
[ RUN      ] ModulesTest.PrettyPrintGRUCell
[       OK ] ModulesTest.PrettyPrintGRUCell (0 ms)
[ RUN      ] ModulesTest.PrettyPrintAdaptiveLogSoftmaxWithLoss
[       OK ] ModulesTest.PrettyPrintAdaptiveLogSoftmaxWithLoss (0 ms)
[----------] 262 tests from ModulesTest (33798 ms total)

[----------] 1 test from NestedTest
[ RUN      ] NestedTest.Nested
[W1220 13:56:06.836992104 NestedTensorImpl.cpp:181] Warning: The PyTorch API of nested tensors is in prototype stage and will change in the near future. We recommend specifying layout=torch.jagged when constructing a nested tensor, as this layout receives active development, has better operator coverage, and works with torch.compile. (function operator())
[       OK ] NestedTest.Nested (0 ms)
[----------] 1 test from NestedTest (0 ms total)

[----------] 10 tests from ParameterDictTest
[ RUN      ] ParameterDictTest.ConstructFromTensor
[       OK ] ParameterDictTest.ConstructFromTensor (0 ms)
[ RUN      ] ParameterDictTest.ConstructFromOrderedDict
[       OK ] ParameterDictTest.ConstructFromOrderedDict (0 ms)
[ RUN      ] ParameterDictTest.InsertAndContains
[       OK ] ParameterDictTest.InsertAndContains (0 ms)
[ RUN      ] ParameterDictTest.InsertAndClear
[       OK ] ParameterDictTest.InsertAndClear (0 ms)
[ RUN      ] ParameterDictTest.InsertAndPop
[       OK ] ParameterDictTest.InsertAndPop (0 ms)
[ RUN      ] ParameterDictTest.SimpleUpdate
[       OK ] ParameterDictTest.SimpleUpdate (0 ms)
[ RUN      ] ParameterDictTest.Keys
[       OK ] ParameterDictTest.Keys (0 ms)
[ RUN      ] ParameterDictTest.Values
[       OK ] ParameterDictTest.Values (0 ms)
[ RUN      ] ParameterDictTest.Get
[       OK ] ParameterDictTest.Get (0 ms)
[ RUN      ] ParameterDictTest.PrettyPrintParameterDict
[       OK ] ParameterDictTest.PrettyPrintParameterDict (0 ms)
[----------] 10 tests from ParameterDictTest (0 ms total)

[----------] 8 tests from ParameterListTest
[ RUN      ] ParameterListTest.ConstructsFromSharedPointer
[       OK ] ParameterListTest.ConstructsFromSharedPointer (0 ms)
[ RUN      ] ParameterListTest.isEmpty
[       OK ] ParameterListTest.isEmpty (0 ms)
[ RUN      ] ParameterListTest.PushBackAddsAnElement
[       OK ] ParameterListTest.PushBackAddsAnElement (0 ms)
[ RUN      ] ParameterListTest.ForEachLoop
[       OK ] ParameterListTest.ForEachLoop (0 ms)
[ RUN      ] ParameterListTest.AccessWithAt
[       OK ] ParameterListTest.AccessWithAt (0 ms)
[ RUN      ] ParameterListTest.ExtendPushesParametersFromOtherParameterList
[       OK ] ParameterListTest.ExtendPushesParametersFromOtherParameterList (0 ms)
[ RUN      ] ParameterListTest.PrettyPrintParameterList
[       OK ] ParameterListTest.PrettyPrintParameterList (0 ms)
[ RUN      ] ParameterListTest.IncrementAdd
[       OK ] ParameterListTest.IncrementAdd (0 ms)
[----------] 8 tests from ParameterListTest (1 ms total)

[----------] 1 test from NamespaceTests
[ RUN      ] NamespaceTests.NotLeakingSymbolsFromTorchAutogradNamespace
[       OK ] NamespaceTests.NotLeakingSymbolsFromTorchAutogradNamespace (0 ms)
[----------] 1 test from NamespaceTests (0 ms total)

[----------] 7 tests from NNUtilsTest
[ RUN      ] NNUtilsTest.ClipGradNorm
[       OK ] NNUtilsTest.ClipGradNorm (4 ms)
[ RUN      ] NNUtilsTest.ClipGradNormErrorIfNonfinite
[       OK ] NNUtilsTest.ClipGradNormErrorIfNonfinite (176 ms)
[ RUN      ] NNUtilsTest.ClipGradValue
[       OK ] NNUtilsTest.ClipGradValue (0 ms)
[ RUN      ] NNUtilsTest.ConvertParameters
[       OK ] NNUtilsTest.ConvertParameters (0 ms)
[ RUN      ] NNUtilsTest.PackSequence
[       OK ] NNUtilsTest.PackSequence (76 ms)
[ RUN      ] NNUtilsTest.PackPaddedSequence
[       OK ] NNUtilsTest.PackPaddedSequence (28 ms)
[ RUN      ] NNUtilsTest.PadSequence
[       OK ] NNUtilsTest.PadSequence (25 ms)
[----------] 7 tests from NNUtilsTest (313 ms total)

[----------] 3 tests from PackedSequenceTest
[ RUN      ] PackedSequenceTest.WrongOrder
[       OK ] PackedSequenceTest.WrongOrder (0 ms)
[ RUN      ] PackedSequenceTest.TotalLength
[       OK ] PackedSequenceTest.TotalLength (2 ms)
[ RUN      ] PackedSequenceTest.To
[       OK ] PackedSequenceTest.To (0 ms)
[----------] 3 tests from PackedSequenceTest (3 ms total)

[----------] 44 tests from OptimTest
[ RUN      ] OptimTest.OptimizerAccessors
[       OK ] OptimTest.OptimizerAccessors (0 ms)
[ RUN      ] OptimTest.OldInterface
[       OK ] OptimTest.OldInterface (0 ms)
[ RUN      ] OptimTest.XORConvergence_SGD
[       OK ] OptimTest.XORConvergence_SGD (4494 ms)
[ RUN      ] OptimTest.XORConvergence_LBFGS
[       OK ] OptimTest.XORConvergence_LBFGS (3140 ms)
[ RUN      ] OptimTest.XORConvergence_Adagrad
[       OK ] OptimTest.XORConvergence_Adagrad (1779 ms)
[ RUN      ] OptimTest.XORConvergence_RMSprop
[       OK ] OptimTest.XORConvergence_RMSprop (1759 ms)
[ RUN      ] OptimTest.XORConvergence_RMSpropWithMomentum
[       OK ] OptimTest.XORConvergence_RMSpropWithMomentum (5613 ms)
[ RUN      ] OptimTest.XORConvergence_Adam
[       OK ] OptimTest.XORConvergence_Adam (1834 ms)
[ RUN      ] OptimTest.XORConvergence_AdamWithAmsgrad
[       OK ] OptimTest.XORConvergence_AdamWithAmsgrad (1840 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_Adam
[       OK ] OptimTest.ProducesPyTorchValues_Adam (646 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdamWithWeightDecay
[       OK ] OptimTest.ProducesPyTorchValues_AdamWithWeightDecay (663 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdamWithWeightDecayAndAMSGrad
[       OK ] OptimTest.ProducesPyTorchValues_AdamWithWeightDecayAndAMSGrad (675 ms)
[ RUN      ] OptimTest.XORConvergence_AdamW
[       OK ] OptimTest.XORConvergence_AdamW (1848 ms)
[ RUN      ] OptimTest.XORConvergence_AdamWWithAmsgrad
[       OK ] OptimTest.XORConvergence_AdamWWithAmsgrad (1847 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdamW
[       OK ] OptimTest.ProducesPyTorchValues_AdamW (656 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdamWWithoutWeightDecay
[       OK ] OptimTest.ProducesPyTorchValues_AdamWWithoutWeightDecay (633 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdamWWithAMSGrad
[       OK ] OptimTest.ProducesPyTorchValues_AdamWWithAMSGrad (672 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_Adagrad
[       OK ] OptimTest.ProducesPyTorchValues_Adagrad (544 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdagradWithWeightDecay
[       OK ] OptimTest.ProducesPyTorchValues_AdagradWithWeightDecay (562 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_AdagradWithWeightDecayAndLRDecay
[       OK ] OptimTest.ProducesPyTorchValues_AdagradWithWeightDecayAndLRDecay (563 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_RMSprop
[       OK ] OptimTest.ProducesPyTorchValues_RMSprop (570 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecay
[       OK ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecay (591 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCentered
[       OK ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCentered (638 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCenteredAndMomentum
[       OK ] OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCenteredAndMomentum (673 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_SGD
[       OK ] OptimTest.ProducesPyTorchValues_SGD (484 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecay
[       OK ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecay (505 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndMomentum
[       OK ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndMomentum (543 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndNesterovMomentum
[       OK ] OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndNesterovMomentum (558 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_LBFGS
[       OK ] OptimTest.ProducesPyTorchValues_LBFGS (509 ms)
[ RUN      ] OptimTest.ProducesPyTorchValues_LBFGS_with_line_search
[       OK ] OptimTest.ProducesPyTorchValues_LBFGS_with_line_search (2204 ms)
[ RUN      ] OptimTest.ZeroGrad
[       OK ] OptimTest.ZeroGrad (0 ms)
[ RUN      ] OptimTest.ExternalVectorOfParameters
[       OK ] OptimTest.ExternalVectorOfParameters (0 ms)
[ RUN      ] OptimTest.AddParameter_LBFGS
[       OK ] OptimTest.AddParameter_LBFGS (0 ms)
[ RUN      ] OptimTest.CheckLRChange_StepLR_Adam
[       OK ] OptimTest.CheckLRChange_StepLR_Adam (0 ms)
[ RUN      ] OptimTest.CheckLRChange_ReduceLROnPlateau_Adam
[       OK ] OptimTest.CheckLRChange_ReduceLROnPlateau_Adam (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_Adam
[       OK ] OptimTest.MergeWithDefaultOptions_Adam (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_SGD
[       OK ] OptimTest.MergeWithDefaultOptions_SGD (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_AdamW
[       OK ] OptimTest.MergeWithDefaultOptions_AdamW (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_Adagrad
[       OK ] OptimTest.MergeWithDefaultOptions_Adagrad (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_RMSprop
[       OK ] OptimTest.MergeWithDefaultOptions_RMSprop (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_LBFGS
[       OK ] OptimTest.MergeWithDefaultOptions_LBFGS (0 ms)
[ RUN      ] OptimTest.MergeWithDefaultOptions_NoOptionsInheritance
[       OK ] OptimTest.MergeWithDefaultOptions_NoOptionsInheritance (0 ms)
[ RUN      ] OptimTest.SerializationPreservesFieldTracking_Adam
[       OK ] OptimTest.SerializationPreservesFieldTracking_Adam (1 ms)
[ RUN      ] OptimTest.SerializationPreservesFieldTracking_SGD
[       OK ] OptimTest.SerializationPreservesFieldTracking_SGD (0 ms)
[----------] 44 tests from OptimTest (37061 ms total)

[----------] 29 tests from OrderedDictTest
[ RUN      ] OrderedDictTest.IsEmptyAfterDefaultConstruction
[       OK ] OrderedDictTest.IsEmptyAfterDefaultConstruction (0 ms)
[ RUN      ] OrderedDictTest.InsertAddsElementsWhenTheyAreYetNotPresent
[       OK ] OrderedDictTest.InsertAddsElementsWhenTheyAreYetNotPresent (0 ms)
[ RUN      ] OrderedDictTest.GetReturnsValuesWhenTheyArePresent
[       OK ] OrderedDictTest.GetReturnsValuesWhenTheyArePresent (0 ms)
[ RUN      ] OrderedDictTest.GetThrowsWhenPassedKeysThatAreNotPresent
[       OK ] OrderedDictTest.GetThrowsWhenPassedKeysThatAreNotPresent (0 ms)
[ RUN      ] OrderedDictTest.CanInitializeFromList
[       OK ] OrderedDictTest.CanInitializeFromList (0 ms)
[ RUN      ] OrderedDictTest.InsertThrowsWhenPassedElementsThatArePresent
[       OK ] OrderedDictTest.InsertThrowsWhenPassedElementsThatArePresent (0 ms)
[ RUN      ] OrderedDictTest.FrontReturnsTheFirstItem
[       OK ] OrderedDictTest.FrontReturnsTheFirstItem (0 ms)
[ RUN      ] OrderedDictTest.FrontThrowsWhenEmpty
[       OK ] OrderedDictTest.FrontThrowsWhenEmpty (0 ms)
[ RUN      ] OrderedDictTest.BackReturnsTheLastItem
[       OK ] OrderedDictTest.BackReturnsTheLastItem (0 ms)
[ RUN      ] OrderedDictTest.BackThrowsWhenEmpty
[       OK ] OrderedDictTest.BackThrowsWhenEmpty (0 ms)
[ RUN      ] OrderedDictTest.FindReturnsPointersToValuesWhenPresent
[       OK ] OrderedDictTest.FindReturnsPointersToValuesWhenPresent (0 ms)
[ RUN      ] OrderedDictTest.FindReturnsNullPointersWhenPasesdKeysThatAreNotPresent
[       OK ] OrderedDictTest.FindReturnsNullPointersWhenPasesdKeysThatAreNotPresent (0 ms)
[ RUN      ] OrderedDictTest.SubscriptOperatorThrowsWhenPassedKeysThatAreNotPresent
[       OK ] OrderedDictTest.SubscriptOperatorThrowsWhenPassedKeysThatAreNotPresent (0 ms)
[ RUN      ] OrderedDictTest.SubscriptOperatorReturnsItemsPositionallyWhenPassedIntegers
[       OK ] OrderedDictTest.SubscriptOperatorReturnsItemsPositionallyWhenPassedIntegers (0 ms)
[ RUN      ] OrderedDictTest.SubscriptOperatorsThrowswhenPassedKeysThatAreNotPresent
[       OK ] OrderedDictTest.SubscriptOperatorsThrowswhenPassedKeysThatAreNotPresent (0 ms)
[ RUN      ] OrderedDictTest.UpdateInsertsAllItemsFromAnotherOrderedDict
[       OK ] OrderedDictTest.UpdateInsertsAllItemsFromAnotherOrderedDict (0 ms)
[ RUN      ] OrderedDictTest.UpdateAlsoChecksForDuplicates
[       OK ] OrderedDictTest.UpdateAlsoChecksForDuplicates (0 ms)
[ RUN      ] OrderedDictTest.CanIterateItems
[       OK ] OrderedDictTest.CanIterateItems (0 ms)
[ RUN      ] OrderedDictTest.EraseWorks
[       OK ] OrderedDictTest.EraseWorks (0 ms)
[ RUN      ] OrderedDictTest.ClearMakesTheDictEmpty
[       OK ] OrderedDictTest.ClearMakesTheDictEmpty (0 ms)
[ RUN      ] OrderedDictTest.CanCopyConstruct
[       OK ] OrderedDictTest.CanCopyConstruct (0 ms)
[ RUN      ] OrderedDictTest.CanCopyAssign
[       OK ] OrderedDictTest.CanCopyAssign (0 ms)
[ RUN      ] OrderedDictTest.CanMoveConstruct
[       OK ] OrderedDictTest.CanMoveConstruct (0 ms)
[ RUN      ] OrderedDictTest.CanMoveAssign
[       OK ] OrderedDictTest.CanMoveAssign (0 ms)
[ RUN      ] OrderedDictTest.CanInsertWithBraces
[       OK ] OrderedDictTest.CanInsertWithBraces (0 ms)
[ RUN      ] OrderedDictTest.ErrorMessagesIncludeTheKeyDescription
[       OK ] OrderedDictTest.ErrorMessagesIncludeTheKeyDescription (0 ms)
[ RUN      ] OrderedDictTest.KeysReturnsAllKeys
[       OK ] OrderedDictTest.KeysReturnsAllKeys (0 ms)
[ RUN      ] OrderedDictTest.ValuesReturnsAllValues
[       OK ] OrderedDictTest.ValuesReturnsAllValues (0 ms)
[ RUN      ] OrderedDictTest.ItemsReturnsAllItems
[       OK ] OrderedDictTest.ItemsReturnsAllItems (0 ms)
[----------] 29 tests from OrderedDictTest (0 ms total)

[----------] 14 tests from RNNTest
[ RUN      ] RNNTest.CheckOutputSizes
[       OK ] RNNTest.CheckOutputSizes (40 ms)
[ RUN      ] RNNTest.CheckOutputSizesProj
[       OK ] RNNTest.CheckOutputSizesProj (38 ms)
[ RUN      ] RNNTest.CheckOutputValuesMatchPyTorch
[       OK ] RNNTest.CheckOutputValuesMatchPyTorch (1 ms)
[ RUN      ] RNNTest.EndToEndLSTM
[       OK ] RNNTest.EndToEndLSTM (6312 ms)
[ RUN      ] RNNTest.EndToEndLSTMProj
[       OK ] RNNTest.EndToEndLSTMProj (6102 ms)
[ RUN      ] RNNTest.EndToEndGRU
[       OK ] RNNTest.EndToEndGRU (5366 ms)
[ RUN      ] RNNTest.EndToEndRNNRelu
[       OK ] RNNTest.EndToEndRNNRelu (2592 ms)
[ RUN      ] RNNTest.EndToEndRNNTanh
[       OK ] RNNTest.EndToEndRNNTanh (3048 ms)
[ RUN      ] RNNTest.PrettyPrintRNNs
[       OK ] RNNTest.PrettyPrintRNNs (13 ms)
[ RUN      ] RNNTest.BidirectionalFlattenParameters
[       OK ] RNNTest.BidirectionalFlattenParameters (62 ms)
[ RUN      ] RNNTest.BidirectionalGRUReverseForward
[       OK ] RNNTest.BidirectionalGRUReverseForward (4 ms)
[ RUN      ] RNNTest.BidirectionalLSTMReverseForward
[       OK ] RNNTest.BidirectionalLSTMReverseForward (3 ms)
[ RUN      ] RNNTest.UsePackedSequenceAsInput
[       OK ] RNNTest.UsePackedSequenceAsInput (4 ms)
[ RUN      ] RNNTest.CheckErrorInfos
[       OK ] RNNTest.CheckErrorInfos (0 ms)
[----------] 14 tests from RNNTest (23594 ms total)

[----------] 20 tests from SequentialTest
[ RUN      ] SequentialTest.CanContainThings
[       OK ] SequentialTest.CanContainThings (0 ms)
[ RUN      ] SequentialTest.ConstructsFromSharedPointer
[       OK ] SequentialTest.ConstructsFromSharedPointer (0 ms)
[ RUN      ] SequentialTest.ConstructsFromConcreteType
[       OK ] SequentialTest.ConstructsFromConcreteType (0 ms)
[ RUN      ] SequentialTest.ConstructsFromModuleHolder
[       OK ] SequentialTest.ConstructsFromModuleHolder (0 ms)
[ RUN      ] SequentialTest.PushBackAddsAnElement
[       OK ] SequentialTest.PushBackAddsAnElement (0 ms)
[ RUN      ] SequentialTest.AccessWithAt
[       OK ] SequentialTest.AccessWithAt (0 ms)
[ RUN      ] SequentialTest.AccessWithPtr
[       OK ] SequentialTest.AccessWithPtr (0 ms)
[ RUN      ] SequentialTest.CallingForwardOnEmptySequentialIsDisallowed
[       OK ] SequentialTest.CallingForwardOnEmptySequentialIsDisallowed (0 ms)
[ RUN      ] SequentialTest.CallingForwardChainsCorrectly
[       OK ] SequentialTest.CallingForwardChainsCorrectly (0 ms)
[ RUN      ] SequentialTest.CallingForwardWithTheWrongReturnTypeThrows
[       OK ] SequentialTest.CallingForwardWithTheWrongReturnTypeThrows (0 ms)
[ RUN      ] SequentialTest.TheReturnTypeOfForwardDefaultsToTensor
[       OK ] SequentialTest.TheReturnTypeOfForwardDefaultsToTensor (0 ms)
[ RUN      ] SequentialTest.ForwardReturnsTheLastValue
[       OK ] SequentialTest.ForwardReturnsTheLastValue (1 ms)
[ RUN      ] SequentialTest.SanityCheckForHoldingStandardModules
[       OK ] SequentialTest.SanityCheckForHoldingStandardModules (0 ms)
[ RUN      ] SequentialTest.ExtendPushesModulesFromOtherSequential
[       OK ] SequentialTest.ExtendPushesModulesFromOtherSequential (0 ms)
[ RUN      ] SequentialTest.HasReferenceSemantics
[       OK ] SequentialTest.HasReferenceSemantics (0 ms)
[ RUN      ] SequentialTest.IsCloneable
[       OK ] SequentialTest.IsCloneable (1 ms)
[ RUN      ] SequentialTest.ClonePreservesSubmoduleNames
[       OK ] SequentialTest.ClonePreservesSubmoduleNames (0 ms)
[ RUN      ] SequentialTest.RegistersElementsAsSubmodules
[       OK ] SequentialTest.RegistersElementsAsSubmodules (0 ms)
[ RUN      ] SequentialTest.PrettyPrintSequential
[       OK ] SequentialTest.PrettyPrintSequential (0 ms)
[ RUN      ] SequentialTest.ModuleForwardMethodOptionalArg
[       OK ] SequentialTest.ModuleForwardMethodOptionalArg (8 ms)
[----------] 20 tests from SequentialTest (14 ms total)

[----------] 11 tests from TransformerTest
[ RUN      ] TransformerTest.TransformerEncoderLayer
[       OK ] TransformerTest.TransformerEncoderLayer (19 ms)
[ RUN      ] TransformerTest.TransformerDecoderLayer
[       OK ] TransformerTest.TransformerDecoderLayer (21 ms)
[ RUN      ] TransformerTest.TransformerDecoderLayer_gelu
[       OK ] TransformerTest.TransformerDecoderLayer_gelu (11 ms)
[ RUN      ] TransformerTest.TransformerEncoder
[       OK ] TransformerTest.TransformerEncoder (44 ms)
[ RUN      ] TransformerTest.PrettyPrintTransformerEncoderLayer
[       OK ] TransformerTest.PrettyPrintTransformerEncoderLayer (0 ms)
[ RUN      ] TransformerTest.PrettyPrintTransformerEncoder
[       OK ] TransformerTest.PrettyPrintTransformerEncoder (4 ms)
[ RUN      ] TransformerTest.PrettyPrintTransformerDecoderLayer
[       OK ] TransformerTest.PrettyPrintTransformerDecoderLayer (0 ms)
[ RUN      ] TransformerTest.TransformerDecoder
[       OK ] TransformerTest.TransformerDecoder (125 ms)
[ RUN      ] TransformerTest.PrettyPrintTransformerDecoder
[       OK ] TransformerTest.PrettyPrintTransformerDecoder (4 ms)
[ RUN      ] TransformerTest.Transformer
[       OK ] TransformerTest.Transformer (46 ms)
[ RUN      ] TransformerTest.TransformerArgsCorrectness
[       OK ] TransformerTest.TransformerArgsCorrectness (2 ms)
[----------] 11 tests from TransformerTest (281 ms total)

[----------] 23 tests from SerializeTest
[ RUN      ] SerializeTest.KeysFunc
[       OK ] SerializeTest.KeysFunc (1 ms)
[ RUN      ] SerializeTest.TryReadFunc
[       OK ] SerializeTest.TryReadFunc (0 ms)
[ RUN      ] SerializeTest.Basic
[       OK ] SerializeTest.Basic (0 ms)
[ RUN      ] SerializeTest.MathBits
[       OK ] SerializeTest.MathBits (2 ms)
[ RUN      ] SerializeTest.BasicToFile
[       OK ] SerializeTest.BasicToFile (1 ms)
[ RUN      ] SerializeTest.BasicViaFunc
[       OK ] SerializeTest.BasicViaFunc (0 ms)
[ RUN      ] SerializeTest.Resized
[       OK ] SerializeTest.Resized (0 ms)
[ RUN      ] SerializeTest.Sliced
[       OK ] SerializeTest.Sliced (0 ms)
[ RUN      ] SerializeTest.NonContiguous
[       OK ] SerializeTest.NonContiguous (0 ms)
[ RUN      ] SerializeTest.ErrorOnMissingKey
[       OK ] SerializeTest.ErrorOnMissingKey (1 ms)
[ RUN      ] SerializeTest.XOR
[       OK ] SerializeTest.XOR (581 ms)
[ RUN      ] SerializeTest.Optim
[       OK ] SerializeTest.Optim (6 ms)
[ RUN      ] SerializeTest.Optim_Adagrad
[       OK ] SerializeTest.Optim_Adagrad (9 ms)
[ RUN      ] SerializeTest.Optim_SGD
[       OK ] SerializeTest.Optim_SGD (8 ms)
[ RUN      ] SerializeTest.Optim_Adam
[       OK ] SerializeTest.Optim_Adam (10 ms)
[ RUN      ] SerializeTest.Optim_AdamW
[       OK ] SerializeTest.Optim_AdamW (10 ms)
[ RUN      ] SerializeTest.Optim_RMSprop
[       OK ] SerializeTest.Optim_RMSprop (10 ms)
[ RUN      ] SerializeTest.Optim_LBFGS
[       OK ] SerializeTest.Optim_LBFGS (10 ms)
[ RUN      ] SerializeTest.CanSerializeModulesWithIntermediateModulesWithoutParametersOrBuffers
[       OK ] SerializeTest.CanSerializeModulesWithIntermediateModulesWithoutParametersOrBuffers (1 ms)
[ RUN      ] SerializeTest.VectorOfTensors
[       OK ] SerializeTest.VectorOfTensors (0 ms)
[ RUN      ] SerializeTest.IValue
[       OK ] SerializeTest.IValue (0 ms)
[ RUN      ] SerializeTest.UnserializableSubmoduleIsSkippedWhenSavingModule
[       OK ] SerializeTest.UnserializableSubmoduleIsSkippedWhenSavingModule (0 ms)
[ RUN      ] SerializeTest.UnserializableSubmoduleIsIgnoredWhenLoadingModule
[       OK ] SerializeTest.UnserializableSubmoduleIsIgnoredWhenLoadingModule (1 ms)
[----------] 23 tests from SerializeTest (662 ms total)

[----------] 1 test from SpecialTest
[ RUN      ] SpecialTest.special
[       OK ] SpecialTest.special (0 ms)
[----------] 1 test from SpecialTest (0 ms total)

[----------] 3 tests from TestStatic
[ RUN      ] TestStatic.EnableIfModule
[       OK ] TestStatic.EnableIfModule (0 ms)
[ RUN      ] TestStatic.ReturnTypeOfForward
[       OK ] TestStatic.ReturnTypeOfForward (0 ms)
[ RUN      ] TestStatic.Apply
[       OK ] TestStatic.Apply (0 ms)
[----------] 3 tests from TestStatic (0 ms total)

[----------] 48 tests from TensorTest
[ RUN      ] TensorTest.ToDtype
[       OK ] TensorTest.ToDtype (0 ms)
[ RUN      ] TensorTest.ToTensorAndTensorAttributes
[       OK ] TensorTest.ToTensorAndTensorAttributes (0 ms)
[ RUN      ] TensorTest.TensorAttributes
[       OK ] TensorTest.TensorAttributes (0 ms)
[ RUN      ] TensorTest.ToOptionsWithRequiresGrad
[       OK ] TensorTest.ToOptionsWithRequiresGrad (0 ms)
[ RUN      ] TensorTest.ToDoesNotCopyWhenOptionsAreAllTheSame
[       OK ] TensorTest.ToDoesNotCopyWhenOptionsAreAllTheSame (0 ms)
[ RUN      ] TensorTest.AtTensorCtorScalar
[       OK ] TensorTest.AtTensorCtorScalar (0 ms)
[ RUN      ] TensorTest.AtTensorCtorSingleDim
[       OK ] TensorTest.AtTensorCtorSingleDim (0 ms)
[ RUN      ] TensorTest.AtTensorCastRealToComplex
[       OK ] TensorTest.AtTensorCastRealToComplex (0 ms)
[ RUN      ] TensorTest.AtTensorCastComplexToRealErrorChecks
[       OK ] TensorTest.AtTensorCastComplexToRealErrorChecks (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorScalarIntegralType
[       OK ] TensorTest.TorchTensorCtorScalarIntegralType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorScalarFloatingType
[       OK ] TensorTest.TorchTensorCtorScalarFloatingType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorScalarBoolType
[       OK ] TensorTest.TorchTensorCtorScalarBoolType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorSingleDimIntegralType
[       OK ] TensorTest.TorchTensorCtorSingleDimIntegralType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorSingleDimFloatingType
[       OK ] TensorTest.TorchTensorCtorSingleDimFloatingType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorSingleDimBoolType
[       OK ] TensorTest.TorchTensorCtorSingleDimBoolType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorMultiDimIntegralType
[       OK ] TensorTest.TorchTensorCtorMultiDimIntegralType (1 ms)
[ RUN      ] TensorTest.TorchTensorCtorMultiDimFloatingType
[       OK ] TensorTest.TorchTensorCtorMultiDimFloatingType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorMultiDimBoolType
[       OK ] TensorTest.TorchTensorCtorMultiDimBoolType (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorMultiDimWithOptions
[       OK ] TensorTest.TorchTensorCtorMultiDimWithOptions (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorMultiDimErrorChecks
[       OK ] TensorTest.TorchTensorCtorMultiDimErrorChecks (0 ms)
[ RUN      ] TensorTest.TorchTensorCastRealToComplex
[       OK ] TensorTest.TorchTensorCastRealToComplex (0 ms)
[ RUN      ] TensorTest.TorchTensorCastComplexToRealErrorChecks
[W1220 13:57:08.776622567 Copy.cpp:308] Warning: Casting complex values to real discards the imaginary part (function operator())
[       OK ] TensorTest.TorchTensorCastComplexToRealErrorChecks (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorZeroSizedDim
[       OK ] TensorTest.TorchTensorCtorZeroSizedDim (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorWithoutSpecifyingDtype
[       OK ] TensorTest.TorchTensorCtorWithoutSpecifyingDtype (0 ms)
[ RUN      ] TensorTest.TorchTensorCtorWithNonDtypeOptions
[       OK ] TensorTest.TorchTensorCtorWithNonDtypeOptions (0 ms)
[ RUN      ] TensorTest.Arange
[       OK ] TensorTest.Arange (0 ms)
[ RUN      ] TensorTest.PrettyPrintTensorDataContainer
[       OK ] TensorTest.PrettyPrintTensorDataContainer (0 ms)
[ RUN      ] TensorTest.TensorDataContainerCallingAccessorOfWrongType
[       OK ] TensorTest.TensorDataContainerCallingAccessorOfWrongType (0 ms)
[ RUN      ] TensorTest.FromBlob
[       OK ] TensorTest.FromBlob (0 ms)
[ RUN      ] TensorTest.FromBlobUsesDeleter
[       OK ] TensorTest.FromBlobUsesDeleter (0 ms)
[ RUN      ] TensorTest.FromBlobWithStrides
[       OK ] TensorTest.FromBlobWithStrides (0 ms)
[ RUN      ] TensorTest.Item
[       OK ] TensorTest.Item (0 ms)
[ RUN      ] TensorTest.DataPtr
[       OK ] TensorTest.DataPtr (0 ms)
[ RUN      ] TensorTest.Data
[       OK ] TensorTest.Data (0 ms)
[ RUN      ] TensorTest.BackwardAndGrad
[       OK ] TensorTest.BackwardAndGrad (0 ms)
[ RUN      ] TensorTest.BackwardCreatesOnesGrad
[       OK ] TensorTest.BackwardCreatesOnesGrad (0 ms)
[ RUN      ] TensorTest.BackwardNonScalarOutputs
[       OK ] TensorTest.BackwardNonScalarOutputs (0 ms)
[ RUN      ] TensorTest.BackwardComplexScalarOutput
[       OK ] TensorTest.BackwardComplexScalarOutput (0 ms)
[ RUN      ] TensorTest.IsLeaf
[       OK ] TensorTest.IsLeaf (0 ms)
[ RUN      ] TensorTest.OutputNr
[       OK ] TensorTest.OutputNr (0 ms)
[ RUN      ] TensorTest.Version
[       OK ] TensorTest.Version (0 ms)
[ RUN      ] TensorTest.Detach
[       OK ] TensorTest.Detach (0 ms)
[ RUN      ] TensorTest.DetachInplace
[       OK ] TensorTest.DetachInplace (0 ms)
[ RUN      ] TensorTest.SetData
[       OK ] TensorTest.SetData (0 ms)
[ RUN      ] TensorTest.RequiresGradInplace
[       OK ] TensorTest.RequiresGradInplace (0 ms)
[ RUN      ] TensorTest.StdDimension
[       OK ] TensorTest.StdDimension (0 ms)
[ RUN      ] TensorTest.ReshapeAlias
[       OK ] TensorTest.ReshapeAlias (0 ms)
[ RUN      ] TensorTest.BackendMetadata
[       OK ] TensorTest.BackendMetadata (0 ms)
[----------] 48 tests from TensorTest (8 ms total)

[----------] 36 tests from TensorIndexingTest
[ RUN      ] TensorIndexingTest.Slice
[       OK ] TensorIndexingTest.Slice (0 ms)
[ RUN      ] TensorIndexingTest.TensorIndex
[       OK ] TensorIndexingTest.TensorIndex (0 ms)
[ RUN      ] TensorIndexingTest.TestNoIndices
[       OK ] TensorIndexingTest.TestNoIndices (0 ms)
[ RUN      ] TensorIndexingTest.TestAdvancedIndexingWithListOfTensor
[       OK ] TensorIndexingTest.TestAdvancedIndexingWithListOfTensor (0 ms)
[ RUN      ] TensorIndexingTest.TestSingleInt
[       OK ] TensorIndexingTest.TestSingleInt (0 ms)
[ RUN      ] TensorIndexingTest.TestMultipleInt
[       OK ] TensorIndexingTest.TestMultipleInt (0 ms)
[ RUN      ] TensorIndexingTest.TestNone
[       OK ] TensorIndexingTest.TestNone (0 ms)
[ RUN      ] TensorIndexingTest.TestStep
[       OK ] TensorIndexingTest.TestStep (0 ms)
[ RUN      ] TensorIndexingTest.TestStepAssignment
[       OK ] TensorIndexingTest.TestStepAssignment (0 ms)
[ RUN      ] TensorIndexingTest.TestBoolIndices
[       OK ] TensorIndexingTest.TestBoolIndices (0 ms)
[ RUN      ] TensorIndexingTest.TestBoolIndicesAccumulate
[       OK ] TensorIndexingTest.TestBoolIndicesAccumulate (0 ms)
[ RUN      ] TensorIndexingTest.TestMultipleBoolIndices
[       OK ] TensorIndexingTest.TestMultipleBoolIndices (0 ms)
[ RUN      ] TensorIndexingTest.TestByteMask
[       OK ] TensorIndexingTest.TestByteMask (0 ms)
[ RUN      ] TensorIndexingTest.TestByteMaskAccumulate
[       OK ] TensorIndexingTest.TestByteMaskAccumulate (0 ms)
[ RUN      ] TensorIndexingTest.TestMultipleByteMask
[       OK ] TensorIndexingTest.TestMultipleByteMask (0 ms)
[ RUN      ] TensorIndexingTest.TestByteMask2d
[       OK ] TensorIndexingTest.TestByteMask2d (0 ms)
[ RUN      ] TensorIndexingTest.TestIntIndices
[       OK ] TensorIndexingTest.TestIntIndices (0 ms)
[ RUN      ] TensorIndexingTest.TestIntIndices2d
[       OK ] TensorIndexingTest.TestIntIndices2d (0 ms)
[ RUN      ] TensorIndexingTest.TestIntIndicesBroadcast
[       OK ] TensorIndexingTest.TestIntIndicesBroadcast (0 ms)
[ RUN      ] TensorIndexingTest.TestEmptyIndex
[       OK ] TensorIndexingTest.TestEmptyIndex (0 ms)
[ RUN      ] TensorIndexingTest.TestEmptyNdimIndex
[       OK ] TensorIndexingTest.TestEmptyNdimIndex (0 ms)
[ RUN      ] TensorIndexingTest.TestEmptyNdimIndexBool
[       OK ] TensorIndexingTest.TestEmptyNdimIndexBool (0 ms)
[ RUN      ] TensorIndexingTest.TestEmptySlice
[       OK ] TensorIndexingTest.TestEmptySlice (0 ms)
[ RUN      ] TensorIndexingTest.TestIndexGetitemCopyBoolsSlices
[       OK ] TensorIndexingTest.TestIndexGetitemCopyBoolsSlices (0 ms)
[ RUN      ] TensorIndexingTest.TestIndexSetitemBoolsSlices
[       OK ] TensorIndexingTest.TestIndexSetitemBoolsSlices (1 ms)
[ RUN      ] TensorIndexingTest.TestIndexScalarWithBoolMask
[       OK ] TensorIndexingTest.TestIndexScalarWithBoolMask (0 ms)
[ RUN      ] TensorIndexingTest.TestSetitemExpansionError
[       OK ] TensorIndexingTest.TestSetitemExpansionError (0 ms)
[ RUN      ] TensorIndexingTest.TestGetitemScalars
[       OK ] TensorIndexingTest.TestGetitemScalars (0 ms)
[ RUN      ] TensorIndexingTest.TestSetitemScalars
[       OK ] TensorIndexingTest.TestSetitemScalars (0 ms)
[ RUN      ] TensorIndexingTest.TestBasicAdvancedCombined
[       OK ] TensorIndexingTest.TestBasicAdvancedCombined (0 ms)
[ RUN      ] TensorIndexingTest.TestIntAssignment
[       OK ] TensorIndexingTest.TestIntAssignment (0 ms)
[ RUN      ] TensorIndexingTest.TestByteTensorAssignment
[       OK ] TensorIndexingTest.TestByteTensorAssignment (0 ms)
[ RUN      ] TensorIndexingTest.TestVariableSlicing
[       OK ] TensorIndexingTest.TestVariableSlicing (0 ms)
[ RUN      ] TensorIndexingTest.TestEllipsisTensor
[       OK ] TensorIndexingTest.TestEllipsisTensor (0 ms)
[ RUN      ] TensorIndexingTest.TestOutOfBoundIndex
[       OK ] TensorIndexingTest.TestOutOfBoundIndex (0 ms)
[ RUN      ] TensorIndexingTest.TestZeroDimIndex
[       OK ] TensorIndexingTest.TestZeroDimIndex (0 ms)
[----------] 36 tests from TensorIndexingTest (9 ms total)

[----------] 18 tests from NumpyTests
[ RUN      ] NumpyTests.TestNoneIndex
[       OK ] NumpyTests.TestNoneIndex (0 ms)
[ RUN      ] NumpyTests.TestEmptyFancyIndex
[       OK ] NumpyTests.TestEmptyFancyIndex (0 ms)
[ RUN      ] NumpyTests.TestEllipsisIndex
[       OK ] NumpyTests.TestEllipsisIndex (0 ms)
[ RUN      ] NumpyTests.TestSingleIntIndex
[       OK ] NumpyTests.TestSingleIntIndex (0 ms)
[ RUN      ] NumpyTests.TestSingleBoolIndex
[       OK ] NumpyTests.TestSingleBoolIndex (0 ms)
[ RUN      ] NumpyTests.TestBooleanShapeMismatch
[       OK ] NumpyTests.TestBooleanShapeMismatch (0 ms)
[ RUN      ] NumpyTests.TestBooleanIndexingOnedim
[       OK ] NumpyTests.TestBooleanIndexingOnedim (0 ms)
[ RUN      ] NumpyTests.TestBooleanAssignmentValueMismatch
[       OK ] NumpyTests.TestBooleanAssignmentValueMismatch (0 ms)
[ RUN      ] NumpyTests.TestBooleanIndexingTwodim
[       OK ] NumpyTests.TestBooleanIndexingTwodim (0 ms)
[ RUN      ] NumpyTests.TestBooleanIndexingWeirdness
[       OK ] NumpyTests.TestBooleanIndexingWeirdness (0 ms)
[ RUN      ] NumpyTests.TestBooleanIndexingWeirdnessTensors
[       OK ] NumpyTests.TestBooleanIndexingWeirdnessTensors (0 ms)
[ RUN      ] NumpyTests.TestBooleanIndexingAlldims
[       OK ] NumpyTests.TestBooleanIndexingAlldims (0 ms)
[ RUN      ] NumpyTests.TestBooleanListIndexing
[       OK ] NumpyTests.TestBooleanListIndexing (0 ms)
[ RUN      ] NumpyTests.TestEverythingReturnsViews
[       OK ] NumpyTests.TestEverythingReturnsViews (0 ms)
[ RUN      ] NumpyTests.TestBroaderrorsIndexing
[       OK ] NumpyTests.TestBroaderrorsIndexing (0 ms)
[ RUN      ] NumpyTests.TestTrivialFancyOutOfBounds
[       OK ] NumpyTests.TestTrivialFancyOutOfBounds (0 ms)
[ RUN      ] NumpyTests.TestIndexIsLarger
[       OK ] NumpyTests.TestIndexIsLarger (0 ms)
[ RUN      ] NumpyTests.TestBroadcastSubspace
[       OK ] NumpyTests.TestBroadcastSubspace (0 ms)
[----------] 18 tests from NumpyTests (5 ms total)

[----------] 6 tests from TensorOptionsTest
[ RUN      ] TensorOptionsTest.DefaultsToTheRightValues
[       OK ] TensorOptionsTest.DefaultsToTheRightValues (0 ms)
[ RUN      ] TensorOptionsTest.UtilityFunctionsReturnTheRightTensorOptions
[       OK ] TensorOptionsTest.UtilityFunctionsReturnTheRightTensorOptions (0 ms)
[ RUN      ] TensorOptionsTest.ConstructsWellFromCPUTypes
[       OK ] TensorOptionsTest.ConstructsWellFromCPUTypes (0 ms)
[ RUN      ] TensorOptionsTest.ConstructsWellFromCPUTensors
[       OK ] TensorOptionsTest.ConstructsWellFromCPUTensors (0 ms)
[ RUN      ] TensorOptionsTest.ConstructsWellFromVariables
[       OK ] TensorOptionsTest.ConstructsWellFromVariables (0 ms)
[ RUN      ] TensorOptionsTest.MkldnnDeviceAllocationFailsCleanly
[       OK ] TensorOptionsTest.MkldnnDeviceAllocationFailsCleanly (0 ms)
[----------] 6 tests from TensorOptionsTest (0 ms total)

[----------] 1 test from DeviceTest
[ RUN      ] DeviceTest.ParsesCorrectlyFromString
[W1220 13:57:08.795295086 Device.cpp:42] Warning: 'mkldnn' is no longer used as device type. So torch.device('mkldnn') will be deprecated and removed in the future. Please use other valid device types instead. (function operator())
[       OK ] DeviceTest.ParsesCorrectlyFromString (0 ms)
[----------] 1 test from DeviceTest (0 ms total)

[----------] 3 tests from DefaultDtypeTest
[ RUN      ] DefaultDtypeTest.CanSetAndGetDefaultDtype
[       OK ] DefaultDtypeTest.CanSetAndGetDefaultDtype (0 ms)
[ RUN      ] DefaultDtypeTest.NewTensorOptionsHasCorrectDefault
[       OK ] DefaultDtypeTest.NewTensorOptionsHasCorrectDefault (0 ms)
[ RUN      ] DefaultDtypeTest.NewTensorsHaveCorrectDefaultDtype
[       OK ] DefaultDtypeTest.NewTensorsHaveCorrectDefaultDtype (0 ms)
[----------] 3 tests from DefaultDtypeTest (0 ms total)

[----------] 1 test from TorchIncludeTest
[ RUN      ] TorchIncludeTest.GetSetNumThreads
[       OK ] TorchIncludeTest.GetSetNumThreads (0 ms)
[----------] 1 test from TorchIncludeTest (0 ms total)

[----------] 28 tests from InferenceModeTest
[ RUN      ] InferenceModeTest.TestTLSState
[       OK ] InferenceModeTest.TestTLSState (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorCreation
[       OK ] InferenceModeTest.TestInferenceTensorCreation (0 ms)
[ RUN      ] InferenceModeTest.TestExistingAutogradSession
[       OK ] InferenceModeTest.TestExistingAutogradSession (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInInferenceModeFunctionalOp
[       OK ] InferenceModeTest.TestInferenceTensorInInferenceModeFunctionalOp (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInInferenceModeInplaceOp
[       OK ] InferenceModeTest.TestInferenceTensorInInferenceModeInplaceOp (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInInferenceModeViewOp
[       OK ] InferenceModeTest.TestInferenceTensorInInferenceModeViewOp (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInNormalModeFunctionalOp
[       OK ] InferenceModeTest.TestInferenceTensorInNormalModeFunctionalOp (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInNormalModeInplaceOp
[       OK ] InferenceModeTest.TestInferenceTensorInNormalModeInplaceOp (0 ms)
[ RUN      ] InferenceModeTest.TestInferenceTensorInNormalModeViewOp
[       OK ] InferenceModeTest.TestInferenceTensorInNormalModeViewOp (0 ms)
[ RUN      ] InferenceModeTest.TestNormalTensorInplaceOutputInInferenceMode
[       OK ] InferenceModeTest.TestNormalTensorInplaceOutputInInferenceMode (0 ms)
[ RUN      ] InferenceModeTest.TestNormalTensorInplaceOutputInNormalMode
[       OK ] InferenceModeTest.TestNormalTensorInplaceOutputInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestNormalTensorViewOutputInInferenceMode
[       OK ] InferenceModeTest.TestNormalTensorViewOutputInInferenceMode (0 ms)
[ RUN      ] InferenceModeTest.TestNormalTensorViewOutputInNormalMode
[       OK ] InferenceModeTest.TestNormalTensorViewOutputInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestMixInferenceAndNormalTensorFunctionalOp
[       OK ] InferenceModeTest.TestMixInferenceAndNormalTensorFunctionalOp (0 ms)
[ RUN      ] InferenceModeTest.TestMixInferenceAndNormalTensorInplaceOp
[       OK ] InferenceModeTest.TestMixInferenceAndNormalTensorInplaceOp (0 ms)
[ RUN      ] InferenceModeTest.TestMixInferenceAndNormalTensorViewOp
[       OK ] InferenceModeTest.TestMixInferenceAndNormalTensorViewOp (0 ms)
[ RUN      ] InferenceModeTest.TestHandleDirectViewOnRebase
[       OK ] InferenceModeTest.TestHandleDirectViewOnRebase (0 ms)
[ RUN      ] InferenceModeTest.TestHandleInDirectViewOnRebase
[       OK ] InferenceModeTest.TestHandleInDirectViewOnRebase (0 ms)
[ RUN      ] InferenceModeTest.TestCreationMetaPropagation
[       OK ] InferenceModeTest.TestCreationMetaPropagation (0 ms)
[ RUN      ] InferenceModeTest.TestCreationMetaPropagationInput
[       OK ] InferenceModeTest.TestCreationMetaPropagationInput (0 ms)
[ RUN      ] InferenceModeTest.TestInplaceCopyOnInferenceTensor
[       OK ] InferenceModeTest.TestInplaceCopyOnInferenceTensor (0 ms)
[ RUN      ] InferenceModeTest.TestSetRequiresGradInNormalMode
[       OK ] InferenceModeTest.TestSetRequiresGradInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestAccessVersionCounter
[       OK ] InferenceModeTest.TestAccessVersionCounter (0 ms)
[ RUN      ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor
[       OK ] InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInInferenceMode
[       OK ] InferenceModeTest.TestComplexViewInInferenceMode (0 ms)
[ RUN      ] InferenceModeTest.TestComplexViewInNormalMode
[       OK ] InferenceModeTest.TestComplexViewInNormalMode (0 ms)
[ RUN      ] InferenceModeTest.TestCustomFunction
[       OK ] InferenceModeTest.TestCustomFunction (0 ms)
[ RUN      ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning
[       OK ] InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning (0 ms)
[----------] 28 tests from InferenceModeTest (3 ms total)

[----------] 4 tests from GradModeTest
[ RUN      ] GradModeTest.TestRequiresGradFunctionalOp
[       OK ] GradModeTest.TestRequiresGradFunctionalOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradInplaceOp
[       OK ] GradModeTest.TestRequiresGradInplaceOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOp
[       OK ] GradModeTest.TestRequiresGradViewOp (0 ms)
[ RUN      ] GradModeTest.TestRequiresGradViewOpExiting
[       OK ] GradModeTest.TestRequiresGradViewOpExiting (0 ms)
[----------] 4 tests from GradModeTest (0 ms total)

[----------] 3 tests from OperationTest
[ RUN      ] OperationTest.Lerp
[       OK ] OperationTest.Lerp (2 ms)
[ RUN      ] OperationTest.Cross
[W1220 13:57:08.803578701 Cross.cpp:65] Warning: Using torch.cross without specifying the dim arg is deprecated.
Please either pass the dim explicitly or simply use torch.linalg.cross.
The default value of dim will change to agree with that of linalg.cross in a future release. (function operator())
[       OK ] OperationTest.Cross (11 ms)
[ RUN      ] OperationTest.Linear_out
[       OK ] OperationTest.Linear_out (0 ms)
[----------] 3 tests from OperationTest (14 ms total)

[----------] 2 tests from NestedIntTest
[ RUN      ] NestedIntTest.Comparisons
[       OK ] NestedIntTest.Comparisons (1 ms)
[ RUN      ] NestedIntTest.WithFactor
[       OK ] NestedIntTest.WithFactor (0 ms)
[----------] 2 tests from NestedIntTest (1 ms total)

[----------] Global test environment tear-down
[==========] 1024 tests from 51 test suites ran. (153116 ms total)
[  PASSED  ] 1024 tests.
```

</details>

| Case | Result |
|---|---|
| `AutogradAPITests.RegisterHookVoidReturnAcceptsUndefinedTensor` | PASS |
| `AutogradAPITests.RegisterHookTensorReturnAcceptsUndefinedTensor` | PASS |
| `AutogradAPITests.BackwardSimpleTest` | PASS |
| `AutogradAPITests.BackwardTest` | PASS |
| `AutogradAPITests.GradSimpleTest` | PASS |
| `AutogradAPITests.GradTest` | PASS |
| `AutogradAPITests.GradNonLeafTest` | PASS |
| `AutogradAPITests.GradUnreachableTest` | PASS |
| `AutogradAPITests.EmptyInput` | PASS |
| `AutogradAPITests.RetainGrad` | PASS |
| `AutogradAPITests.AnomalyMode` | PASS |
| `CustomAutogradTest.GradUnreachableDiscoveryTest` | PASS |
| `CustomAutogradTest.CustomFunctionReturnInputAsIsAndSavesIt` | PASS |
| `CustomAutogradTest.CppNodeReleaseResourcesBreaksRefCycle` | PASS |
| `CustomAutogradTest.CustomFunction` | PASS |
| `CustomAutogradTest.CustomFunctionWithTensorList` | PASS |
| `CustomAutogradTest.GraphTaskTrimEdges` | PASS |
| `CustomAutogradTest.FunctionReturnsInput` | PASS |
| `CustomAutogradTest.FunctionReturnsUndefined` | PASS |
| `CustomAutogradTest.MaterializeGrads` | PASS |
| `CustomAutogradTest.DontMaterializeGrads` | PASS |
| `CustomAutogradTest.NoGradCustomFunction` | PASS |
| `CustomAutogradTest.MarkDirty` | PASS |
| `CustomAutogradTest.MarkNonDifferentiable` | PASS |
| `CustomAutogradTest.MarkNonDifferentiableMixed` | PASS |
| `CustomAutogradTest.MarkNonDifferentiableNone` | PASS |
| `CustomAutogradTest.ReturnLeafInplace` | PASS |
| `CustomAutogradTest.ReturnDuplicateInplace` | PASS |
| `CustomAutogradTest.ReturnDuplicate` | PASS |
| `CustomAutogradTest.SaveEmptyForBackward` | PASS |
| `CustomAutogradTest.InvalidGradients` | PASS |
| `CustomAutogradTest.NoGradInput` | PASS |
| `CustomAutogradTest.TooManyGrads` | PASS |
| `CustomAutogradTest.DepNoGrad` | PASS |
| `CustomAutogradTest.Reentrant` | PASS |
| `CustomAutogradTest.DeepReentrant` | PASS |
| `CustomAutogradTest.ReentrantPriority` | PASS |
| `CustomAutogradTest.Hooks` | PASS |
| `CustomAutogradTest.HooksInplace` | PASS |
| `CustomAutogradTest.HooksInplaceWithRetainsGrad` | PASS |
| `CustomAutogradTest.HooksInplaceTwiceWithRetainsGrad` | PASS |
| `CustomAutogradTest.HookNone` | PASS |
| `CustomAutogradTest.BackwardWithInputs` | PASS |
| `CustomAutogradTest.BackwardWithEmptyInputs` | PASS |
| `CustomAutogradTest.BackwardWithNonLeafInputs` | PASS |
| `CustomAutogradTest.BackwardWithCreateGraphWarns` | PASS |
| `TestAutogradNotImplementedFallback.RetSingleNonTensor` | PASS |
| `TestAutogradNotImplementedFallback.InplaceOp` | PASS |
| `TestAutogradNotImplementedFallback.DoubleInplaceOp` | PASS |
| `TestAutogradNotImplementedFallback.OptOp` | PASS |
| `TestAutogradNotImplementedFallback.OutOfPlaceAddition` | PASS |
| `TestAutogradNotImplementedFallback.RetTupleNonTensor` | PASS |
| `TestAutogradNotImplementedFallback.ViewOp` | PASS |
| `TestAutogradNotImplementedFallback.RetTensorVectorView` | PASS |
| `TestAutogradNotImplementedFallback.DoubleViewOP` | PASS |
| `TestAutogradNotImplementedFallback.NonFirstViewOP` | PASS |
| `TestAutogradNotImplementedFallback.RetTensorVector` | PASS |
| `TestAutogradNotImplementedFallback.TensorlistOp` | PASS |
| `TestAutogradUtils.ValidateOutputsReduce` | PASS |
| `TestAutogradUtils.ValidateOutputsBasic` | PASS |
| `AnyModuleTest.SimpleReturnType` | PASS |
| `AnyModuleTest.SimpleReturnTypeAndSingleArgument` | PASS |
| `AnyModuleTest.StringLiteralReturnTypeAndArgument` | PASS |
| `AnyModuleTest.StringReturnTypeWithConstArgument` | PASS |
| `AnyModuleTest.TensorReturnTypeAndStringArgumentsWithFunkyQualifications` | PASS |
| `AnyModuleTest.WrongArgumentType` | PASS |
| `AnyModuleTest.WrongNumberOfArguments` | PASS |
| `AnyModuleTest.PassingArgumentsToModuleWithDefaultArgumentsInForwardMethod` | PASS |
| `AnyModuleTest.GetWithCorrectTypeSucceeds` | PASS |
| `AnyModuleTest.GetWithIncorrectTypeThrows` | PASS |
| `AnyModuleTest.PtrWithBaseClassSucceeds` | PASS |
| `AnyModuleTest.PtrWithGoodDowncastSuccceeds` | PASS |
| `AnyModuleTest.PtrWithBadDowncastThrows` | PASS |
| `AnyModuleTest.DefaultStateIsEmpty` | PASS |
| `AnyModuleTest.AllMethodsThrowForEmptyAnyModule` | PASS |
| `AnyModuleTest.CanMoveAssignDifferentModules` | PASS |
| `AnyModuleTest.ConstructsFromModuleHolder` | PASS |
| `AnyModuleTest.ConvertsVariableToTensorCorrectly` | PASS |
| `AnyValueTest.CorrectlyAccessesIntWhenCorrectType` | PASS |
| `AnyValueTest.CorrectlyAccessesStringLiteralWhenCorrectType` | PASS |
| `AnyValueTest.CorrectlyAccessesStringWhenCorrectType` | PASS |
| `AnyValueTest.CorrectlyAccessesPointersWhenCorrectType` | PASS |
| `AnyValueTest.CorrectlyAccessesReferencesWhenCorrectType` | PASS |
| `AnyValueTest.TryGetReturnsNullptrForTheWrongType` | PASS |
| `AnyValueTest.GetThrowsForTheWrongType` | PASS |
| `AnyValueTest.MoveConstructionIsAllowed` | PASS |
| `AnyValueTest.MoveAssignmentIsAllowed` | PASS |
| `AnyValueTest.TypeInfoIsCorrectForInt` | PASS |
| `AnyValueTest.TypeInfoIsCorrectForStringLiteral` | PASS |
| `AnyValueTest.TypeInfoIsCorrectForString` | PASS |
| `DataTest.DatasetCallsGetCorrectly` | PASS |
| `DataTest.TransformCallsGetApplyCorrectly` | PASS |
| `DataTest.ChunkDataSetWithInvalidInitParameter` | PASS |
| `DataTest.InfiniteStreamDataset` | PASS |
| `DataTest.NoSequencerIsIdentity` | PASS |
| `DataTest.OrderedSequencerIsSetUpWell` | PASS |
| `DataTest.OrderedSequencerReOrdersValues` | PASS |
| `DataTest.BatchLambdaAppliesFunctionToBatch` | PASS |
| `DataTest.LambdaAppliesFunctionToExample` | PASS |
| `DataTest.CollateReducesBatch` | PASS |
| `DataTest.CollationReducesBatch` | PASS |
| `DataTest.SequentialSamplerReturnsIndicesInOrder` | PASS |
| `DataTest.SequentialSamplerReturnsLessValuesForLastBatch` | PASS |
| `DataTest.SequentialSamplerResetsWell` | PASS |
| `DataTest.SequentialSamplerResetsWithNewSizeWell` | PASS |
| `DataTest.CanSaveAndLoadSequentialSampler` | PASS |
| `DataTest.RandomSamplerReturnsIndicesInCorrectRange` | PASS |
| `DataTest.RandomSamplerReturnsLessValuesForLastBatch` | PASS |
| `DataTest.RandomSamplerResetsWell` | PASS |
| `DataTest.RandomSamplerResetsWithNewSizeWell` | PASS |
| `DataTest.SavingAndLoadingRandomSamplerYieldsSameSequence` | PASS |
| `DataTest.StreamSamplerReturnsTheBatchSizeAndThenRemainder` | PASS |
| `DataTest.StreamSamplerResetsWell` | PASS |
| `DataTest.StreamSamplerResetsWithNewSizeWell` | PASS |
| `DataTest.TensorDatasetConstructsFromSingleTensor` | PASS |
| `DataTest.TensorDatasetConstructsFromInitializerListOfTensors` | PASS |
| `DataTest.StackTransformWorksForExample` | PASS |
| `DataTest.StackTransformWorksForTensorExample` | PASS |
| `DataTest.TensorTransformWorksForAnyTargetType` | PASS |
| `DataTest.TensorLambdaWorksforAnyTargetType` | PASS |
| `DataTest.NormalizeTransform` | PASS |
| `DataTest.MapDoesNotCopy` | PASS |
| `DataTest.QueuePushAndPopFromSameThread` | PASS |
| `DataTest.QueuePopWithTimeoutThrowsUponTimeout` | PASS |
| `DataTest.QueuePushAndPopFromDifferentThreads` | PASS |
| `DataTest.QueueClearEmptiesTheQueue` | PASS |
| `DataTest.DataShuttleCanPushAndPopJob` | PASS |
| `DataTest.DataShuttleCanPushAndPopResult` | PASS |
| `DataTest.DataShuttlePopResultReturnsNulloptWhenNoJobsInFlight` | PASS |
| `DataTest.DataShuttleDrainMeansPopResultReturnsNullopt` | PASS |
| `DataTest.DataShuttlePopResultTimesOut` | PASS |
| `DataTest.SharedBatchDatasetReallyIsShared` | PASS |
| `DataTest.SharedBatchDatasetDoesNotIncurCopyWhenPassedDatasetObject` | PASS |
| `DataTest.CanUseCustomTypeAsIndexType` | PASS |
| `DataTest.DistributedRandomSamplerSingleReplicaProduceCorrectSamples` | PASS |
| `DataTest.DistributedRandomSamplerMultiReplicaProduceCorrectSamples` | PASS |
| `DataTest.CanSaveAndLoadDistributedRandomSampler` | PASS |
| `DataTest.DistributedSequentialSamplerSingleReplicaProduceCorrectSamples` | PASS |
| `DataTest.DistributedSequentialSamplerMultiReplicaProduceCorrectSamples` | PASS |
| `DataTest.CanSaveAndLoadDistributedSequentialSampler` | PASS |
| `DataLoaderTest.DataLoaderOptionsDefaultAsExpected` | PASS |
| `DataLoaderTest.DataLoaderOptionsCoalesceOptionalValues` | PASS |
| `DataLoaderTest.MakeDataLoaderDefaultsAsExpected` | PASS |
| `DataLoaderTest.MakeDataLoaderThrowsWhenConstructingSamplerWithUnsizedDataset` | PASS |
| `DataLoaderTest.IteratorsCompareEqualToThemselves` | PASS |
| `DataLoaderTest.ValidIteratorsCompareUnequalToEachOther` | PASS |
| `DataLoaderTest.SentinelIteratorsCompareEqualToEachOther` | PASS |
| `DataLoaderTest.IteratorsCompareEqualToSentinelWhenExhausted` | PASS |
| `DataLoaderTest.IteratorsShareState` | PASS |
| `DataLoaderTest.CanDereferenceIteratorMultipleTimes` | PASS |
| `DataLoaderTest.CanUseIteratorAlgorithms` | PASS |
| `DataLoaderTest.CallingBeginWhileOtherIteratorIsInFlightThrows` | PASS |
| `DataLoaderTest.IncrementingExhaustedValidIteratorThrows` | PASS |
| `DataLoaderTest.DereferencingExhaustedValidIteratorThrows` | PASS |
| `DataLoaderTest.IncrementingSentinelIteratorThrows` | PASS |
| `DataLoaderTest.DereferencingSentinelIteratorThrows` | PASS |
| `DataLoaderTest.YieldsCorrectBatchSize` | PASS |
| `DataLoaderTest.ReturnsLastBatchWhenSmallerThanBatchSizeWhenDropLastIsFalse` | PASS |
| `DataLoaderTest.DoesNotReturnLastBatchWhenSmallerThanBatchSizeWhenDropLastIsTrue` | PASS |
| `DataLoaderTest.RespectsTimeout` | PASS |
| `DataLoaderTest.EnforcesOrderingAmongThreadsWhenConfigured` | PASS |
| `DataLoaderTest.Reset` | PASS |
| `DataLoaderTest.TestExceptionsArePropagatedFromWorkers` | PASS |
| `DataLoaderTest.StatefulDatasetWithNoWorkers` | PASS |
| `DataLoaderTest.StatefulDatasetWithManyWorkers` | PASS |
| `DataLoaderTest.StatefulDatasetWithMap` | PASS |
| `DataLoaderTest.StatefulDatasetWithCollate` | PASS |
| `DataLoaderTest.ChunkDataSetGetBatch` | PASS |
| `DataLoaderTest.ChunkDataSetWithBatchSizeMismatch` | PASS |
| `DataLoaderTest.ChunkDataSetWithEmptyBatch` | PASS |
| `DataLoaderTest.ChunkDataSetGetBatchWithUnevenBatchSize` | PASS |
| `DataLoaderTest.CanAccessChunkSamplerWithChunkDataSet` | PASS |
| `DataLoaderTest.ChunkDatasetDoesNotHang` | PASS |
| `DataLoaderTest.ChunkDatasetSave` | PASS |
| `DataLoaderTest.ChunkDatasetLoad` | PASS |
| `DataLoaderTest.ChunkDatasetCrossChunkShuffle` | PASS |
| `DataLoaderTest.CustomPreprocessPolicy` | PASS |
| `EnumTest.AllEnums` | PASS |
| `ExpandingArrayTest.CanConstructFromInitializerList` | PASS |
| `ExpandingArrayTest.CanConstructFromVector` | PASS |
| `ExpandingArrayTest.CanConstructFromArray` | PASS |
| `ExpandingArrayTest.CanConstructFromSingleValue` | PASS |
| `ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInInitializerList` | PASS |
| `ExpandingArrayTest.ThrowsWhenConstructedWithIncorrectNumberOfArgumentsInVector` | PASS |
| `FFTTest.fft` | PASS |
| `FFTTest.fft_real` | PASS |
| `FFTTest.fft_pad` | PASS |
| `FFTTest.fft_norm` | PASS |
| `FFTTest.ifft` | PASS |
| `FFTTest.fft_ifft` | PASS |
| `FFTTest.rfft` | PASS |
| `FFTTest.rfft_irfft` | PASS |
| `FFTTest.ihfft` | PASS |
| `FFTTest.hfft_ihfft` | PASS |
| `FunctionalTest.Conv1d` | PASS |
| `FunctionalTest.Conv2dEven` | PASS |
| `FunctionalTest.Conv2dUneven` | PASS |
| `FunctionalTest.Conv3d` | PASS |
| `FunctionalTest.MaxPool1d` | PASS |
| `FunctionalTest.MaxPool2d` | PASS |
| `FunctionalTest.MaxPool2dBackward` | PASS |
| `FunctionalTest.MaxPool3d` | PASS |
| `FunctionalTest.AvgPool1d` | PASS |
| `FunctionalTest.AvgPool2d` | PASS |
| `FunctionalTest.AvgPool3d` | PASS |
| `FunctionalTest.FractionalMaxPool2d` | PASS |
| `FunctionalTest.FractionalMaxPool3d` | PASS |
| `FunctionalTest.LPPool1d` | PASS |
| `FunctionalTest.LPPool2d` | PASS |
| `FunctionalTest.LPPool3d` | PASS |
| `FunctionalTest.CosineSimilarity` | PASS |
| `FunctionalTest.SmoothL1LossDefaultOptions` | PASS |
| `FunctionalTest.SmoothL1LossBeta` | PASS |
| `FunctionalTest.SmoothL1LossBetaOptions` | PASS |
| `FunctionalTest.SmoothL1LossNoReduction` | PASS |
| `FunctionalTest.HuberLossDefaultOptions` | PASS |
| `FunctionalTest.HuberLossDelta` | PASS |
| `FunctionalTest.HuberLossNoReduction` | PASS |
| `FunctionalTest.SoftMarginLossDefaultOptions` | PASS |
| `FunctionalTest.MultiLabelSoftMarginLossDefaultOptions` | PASS |
| `FunctionalTest.SoftMarginLossNoReduction` | PASS |
| `FunctionalTest.MultiLabelSoftMarginLossWeightedNoReduction` | PASS |
| `FunctionalTest.PairwiseDistance` | PASS |
| `FunctionalTest.PDist` | PASS |
| `FunctionalTest.AdaptiveMaxPool1d` | PASS |
| `FunctionalTest.AdaptiveMaxPool2d` | PASS |
| `FunctionalTest.AdaptiveMaxPool3d` | PASS |
| `FunctionalTest.AdaptiveAvgPool1d` | PASS |
| `FunctionalTest.AdaptiveAvgPool2d` | PASS |
| `FunctionalTest.AdaptiveAvgPool3d` | PASS |
| `FunctionalTest.L1Loss` | PASS |
| `FunctionalTest.MSELoss` | PASS |
| `FunctionalTest.BCELoss` | PASS |
| `FunctionalTest.KLDivLoss` | PASS |
| `FunctionalTest.HingeEmbeddingLoss` | PASS |
| `FunctionalTest.GridSample` | PASS |
| `FunctionalTest.AffineGrid` | PASS |
| `FunctionalTest.MultiMarginLoss` | PASS |
| `FunctionalTest.CosineEmbeddingLoss` | PASS |
| `FunctionalTest.MultiLabelMarginLossDefaultOptions` | PASS |
| `FunctionalTest.MultiLabelMarginLossNoReduction` | PASS |
| `FunctionalTest.TripletMarginLoss` | PASS |
| `FunctionalTest.TripletMarginWithDistanceLossDefaultParity` | PASS |
| `FunctionalTest.NLLLoss` | PASS |
| `FunctionalTest.CrossEntropy` | PASS |
| `FunctionalTest.MaxUnpool1d` | PASS |
| `FunctionalTest.MaxUnpool2d` | PASS |
| `FunctionalTest.MaxUnpool3d` | PASS |
| `FunctionalTest.ELU` | PASS |
| `FunctionalTest.SELU` | PASS |
| `FunctionalTest.GLU` | PASS |
| `FunctionalTest.GELU` | PASS |
| `FunctionalTest.TanhGELU` | PASS |
| `FunctionalTest.Hardshrink` | PASS |
| `FunctionalTest.OneHot` | PASS |
| `FunctionalTest.Hardtanh` | PASS |
| `FunctionalTest.LeakyReLU` | PASS |
| `FunctionalTest.LogSigmoid` | PASS |
| `FunctionalTest.GumbelSoftmax` | PASS |
| `FunctionalTest.Softmax` | PASS |
| `FunctionalTest.Softmin` | PASS |
| `FunctionalTest.LogSoftmax` | PASS |
| `FunctionalTest.PReLU` | PASS |
| `FunctionalTest.LayerNorm` | PASS |
| `FunctionalTest.GroupNorm` | PASS |
| `FunctionalTest.LocalResponseNorm` | PASS |
| `FunctionalTest.Linear` | PASS |
| `FunctionalTest.Embedding` | PASS |
| `FunctionalTest.EmbeddingBag` | PASS |
| `FunctionalTest.Bilinear` | PASS |
| `FunctionalTest.Normalize` | PASS |
| `FunctionalTest.ReLU` | PASS |
| `FunctionalTest.ReLUDefaultOptions` | PASS |
| `FunctionalTest.ReLU6` | PASS |
| `FunctionalTest.ReLU6DefaultOptions` | PASS |
| `FunctionalTest.RReLU` | PASS |
| `FunctionalTest.RReLUDefaultOptions` | PASS |
| `FunctionalTest.CELU` | PASS |
| `FunctionalTest.CELUDefaultOptions` | PASS |
| `FunctionalTest.PixelShuffle` | PASS |
| `FunctionalTest.PixelUnshuffle` | PASS |
| `FunctionalTest.Softplus` | PASS |
| `FunctionalTest.SoftplusDefaultOptions` | PASS |
| `FunctionalTest.Fold` | PASS |
| `FunctionalTest.Unfold` | PASS |
| `FunctionalTest.Softshrink` | PASS |
| `FunctionalTest.SoftshrinkDefaultOptions` | PASS |
| `FunctionalTest.Softsign` | PASS |
| `FunctionalTest.Mish` | PASS |
| `FunctionalTest.Tanhshrink` | PASS |
| `FunctionalTest.Threshold` | PASS |
| `FunctionalTest.BatchNorm1d` | PASS |
| `FunctionalTest.BatchNorm1dDefaultOptions` | PASS |
| `FunctionalTest.BatchNorm2d` | PASS |
| `FunctionalTest.BatchNorm2dDefaultOptions` | PASS |
| `FunctionalTest.BatchNorm3d` | PASS |
| `FunctionalTest.BatchNorm3dDefaultOptions` | PASS |
| `FunctionalTest.InstanceNorm1d` | PASS |
| `FunctionalTest.InstanceNorm1dDefaultOptions` | PASS |
| `FunctionalTest.InstanceNorm2d` | PASS |
| `FunctionalTest.InstanceNorm2dDefaultOptions` | PASS |
| `FunctionalTest.InstanceNorm3d` | PASS |
| `FunctionalTest.InstanceNorm3dDefaultOptions` | PASS |
| `FunctionalTest.Interpolate` | PASS |
| `FunctionalTest.Pad1` | PASS |
| `FunctionalTest.Pad2` | PASS |
| `FunctionalTest.Pad3` | PASS |
| `FunctionalTest.Pad4` | PASS |
| `FunctionalTest.Pad5` | PASS |
| `FunctionalTest.Pad6` | PASS |
| `FunctionalTest.Pad7` | PASS |
| `FunctionalTest.Pad8` | PASS |
| `FunctionalTest.CTCLoss` | PASS |
| `FunctionalTest.PoissonNLLLoss` | PASS |
| `FunctionalTest.MarginRankingLoss` | PASS |
| `FunctionalTest.ConvTranspose1d` | PASS |
| `FunctionalTest.ConvTranspose2dEven` | PASS |
| `FunctionalTest.ConvTranspose2dUneven` | PASS |
| `FunctionalTest.ConvTranspose3d` | PASS |
| `FunctionalTest.AlphaDropout` | PASS |
| `FunctionalTest.FeatureAlphaDropout` | PASS |
| `FunctionalTest.Dropout` | PASS |
| `FunctionalTest.Dropout2d` | PASS |
| `FunctionalTest.Dropout3d` | PASS |
| `FunctionalTest.isfinite` | PASS |
| `FunctionalTest.isinf` | PASS |
| `FunctionalTest.AllClose` | PASS |
| `FunctionalTest.BCEWithLogitsLoss` | PASS |
| `InitTest.ProducesPyTorchValues_XavierUniform` | PASS |
| `InitTest.ProducesPyTorchValues_XavierNormal` | PASS |
| `InitTest.ProducesPyTorchValues_KaimingNormal` | PASS |
| `InitTest.ProducesPyTorchValues_KaimingUniform` | PASS |
| `InitTest.CanInitializeTensorThatRequiresGrad` | PASS |
| `InitTest.CalculateGainWithTanh` | PASS |
| `InitTest.CalculateGainWithRelu` | PASS |
| `InitTest.CalculateGainWithLeakyRelu` | PASS |
| `InitTest.CanInitializeCnnWithOrthogonal` | PASS |
| `IntegrationTest.CartPole` | PASS |
| `IValueTest.DeepcopyTensors` | PASS |
| `TorchScriptTest.CanCompileMultipleFunctions` | PASS |
| `TorchScriptTest.TestNestedIValueModuleArgMatching` | PASS |
| `TorchScriptTest.TestDictArgMatching` | PASS |
| `TorchScriptTest.TestTupleArgMatching` | PASS |
| `TorchScriptTest.TestOptionalArgMatching` | PASS |
| `TorchScriptTest.TestPickle` | PASS |
| `MakeUniqueTest.ForwardRvaluesCorrectly` | PASS |
| `MakeUniqueTest.ForwardLvaluesCorrectly` | PASS |
| `MakeUniqueTest.CanConstructUniquePtrOfArray` | PASS |
| `MetaTensorTest.MetaDeviceApi` | PASS |
| `MetaTensorTest.MetaNamespaceApi` | PASS |
| `UtilsTest.WarnOnce` | PASS |
| `UtilsTest.AmbiguousOperatorDefaults` | PASS |
| `NoGradTest.SetsGradModeCorrectly` | PASS |
| `AutogradTest.CanTakeDerivatives` | PASS |
| `AutogradTest.CanTakeDerivativesOfZeroDimTensors` | PASS |
| `AutogradTest.CanPassCustomGradientInputs` | PASS |
| `OptionalArrayRefTest.DanglingPointerFix` | PASS |
| `ModuleTest.CanEnableAndDisableTrainingMode` | PASS |
| `ModuleTest.ZeroGrad` | PASS |
| `ModuleTest.ZeroGradWithUndefined` | PASS |
| `ModuleTest.RegisterModuleThrowsForEmptyOrDottedName` | PASS |
| `ModuleTest.RegisterModuleThrowsForDuplicateModuleName` | PASS |
| `ModuleTest.ReplaceModuleThrowsForUnknownModuleName` | PASS |
| `ModuleTest.ReplaceModule` | PASS |
| `ModuleTest.UnregisterModule` | PASS |
| `ModuleTest.RegisterParameterThrowsForEmptyOrDottedName` | PASS |
| `ModuleTest.RegisterParameterThrowsForDuplicateModuleName` | PASS |
| `ModuleTest.RegisterParameterUndefinedTensor` | PASS |
| `ModuleTest.RegisterBufferThrowsForEmptyOrDottedName` | PASS |
| `ModuleTest.RegisterBufferThrowsForDuplicateModuleName` | PASS |
| `ModuleTest.CanGetName` | PASS |
| `ModuleTest.AsCastsModulesCorrectly` | PASS |
| `ModuleTest.DeviceOrDtypeConversionSkipsUndefinedTensor` | PASS |
| `ModuleTest.ParametersAndBuffersAccessorSkipsUndefinedTensor` | PASS |
| `ModuleTest.CallingCloneOnModuleThatDoesNotOverrideCloneThrows` | PASS |
| `ModuleTest.CallingCloneOnModuleThatDoesOverrideCloneDoesNotThrow` | PASS |
| `ModuleTest.CloneCreatesDistinctParameters` | PASS |
| `ModuleTest.ClonePreservesExternalReferences` | PASS |
| `ModuleTest.CloneCopiesTheValuesOfVariablesOfSubmodules` | PASS |
| `ModuleTest.HasCorrectNumberOfParameters` | PASS |
| `ModuleTest.ContainsParametersWithTheCorrectName` | PASS |
| `ModuleTest.HasCorrectNumberOfBuffers` | PASS |
| `ModuleTest.ContainsBuffersWithTheCorrectName` | PASS |
| `ModuleTest.DefaultConstructorOfModuleHolderCallsDefaultConstructorOfImpl` | PASS |
| `ModuleTest.ValueConstructorOfModuleHolderCallsCorrectConstructorInImpl` | PASS |
| `ModuleTest.NullptrConstructorLeavesTheModuleHolderInEmptyState` | PASS |
| `ModuleTest.ModulesReturnsExpectedSubmodulesForFlatModel` | PASS |
| `ModuleTest.ModulesExcludesSelfWhenIncludeSelfSetToFalse` | PASS |
| `ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForFlatModel` | PASS |
| `ModuleTest.NamedModulesExcludesSelfWhenIncludeSelfSetToFalse` | PASS |
| `ModuleTest.ChildrenReturnsExpectedSubmodulesForFlatModel` | PASS |
| `ModuleTest.NamedChildrenReturnsExpectedNamedSubmodulesForFlatModel` | PASS |
| `ModuleTest.ParametersReturnsExpectedTensorsForFlatModel` | PASS |
| `ModuleTest.NamedParametersReturnsExpectedTensorsForFlatModel` | PASS |
| `ModuleTest.BuffersReturnsExpectedTensorsForFlatModel` | PASS |
| `ModuleTest.NamedBuffersReturnsExpectedTensorsForFlatModel` | PASS |
| `ModuleTest.ModulesReturnsExpectedSubmodulesForDeepModel` | PASS |
| `ModuleTest.NamedModulesReturnsExpectedNamedSubmodulesForDeepModel` | PASS |
| `ModuleTest.ChildrensReturnsExpectedSubmodulesForDeepModel` | PASS |
| `ModuleTest.NamedChildrensReturnsExpectedNamedSubmodulesForDeepModel` | PASS |
| `ModuleTest.ModuleApplyIteratesCorreclty` | PASS |
| `ModuleTest.ConstModuleApplyIteratesCorreclty` | PASS |
| `ModuleTest.NamedModuleApplyIteratesCorreclty` | PASS |
| `ModuleTest.ConstNamedModuleApplyIteratesCorreclty` | PASS |
| `ModuleTest.ModulePointerApplyIteratesCorreclty` | PASS |
| `ModuleTest.NamedModulePointerApplyIteratesCorreclty` | PASS |
| `ModuleTest.ThrowsWhenAttemptingtoGetTopLevelModuleAsSharedPtr` | PASS |
| `ModuleTest.PrettyPrint` | PASS |
| `ModuleTest.CanCallForwardOnNonTensorForwardThroughPimpl` | PASS |
| `ModuleDictTest.ConstructsFromList` | PASS |
| `ModuleDictTest.ConstructsFromordereddict` | PASS |
| `ModuleDictTest.UpdatePopClearContains` | PASS |
| `ModuleDictTest.UpdateExist` | PASS |
| `ModuleDictTest.Keys` | PASS |
| `ModuleDictTest.Values` | PASS |
| `ModuleDictTest.SanityCheckForHoldingStandardModules` | PASS |
| `ModuleDictTest.HasReferenceSemantics` | PASS |
| `ModuleDictTest.IsCloneable` | PASS |
| `ModuleDictTest.RegistersElementsAsSubmodules` | PASS |
| `ModuleDictTest.PrettyPrintModuleDict` | PASS |
| `ModuleDictTest.InvalidAt` | PASS |
| `ModuleListTest.ConstructsFromSharedPointer` | PASS |
| `ModuleListTest.ConstructsFromConcreteType` | PASS |
| `ModuleListTest.ConstructsFromModuleHolder` | PASS |
| `ModuleListTest.PushBackAddsAnElement` | PASS |
| `ModuleListTest.Insertion` | PASS |
| `ModuleListTest.AccessWithAt` | PASS |
| `ModuleListTest.AccessWithPtr` | PASS |
| `ModuleListTest.SanityCheckForHoldingStandardModules` | PASS |
| `ModuleListTest.ExtendPushesModulesFromOtherModuleList` | PASS |
| `ModuleListTest.HasReferenceSemantics` | PASS |
| `ModuleListTest.IsCloneable` | PASS |
| `ModuleListTest.RegistersElementsAsSubmodules` | PASS |
| `ModuleListTest.NestingIsPossible` | PASS |
| `ModuleListTest.PrettyPrintModuleList` | PASS |
| `ModuleListTest.RangeBasedForLoop` | PASS |
| `ModuleListTest.InvalidAt` | PASS |
| `ModulesTest.Conv1d` | PASS |
| `ModulesTest.Conv1dSameStrided` | PASS |
| `ModulesTest.Conv1dIvalidArg` | PASS |
| `ModulesTest.Conv2dEven` | PASS |
| `ModulesTest.Conv2dUneven` | PASS |
| `ModulesTest.Conv2dSameStrided` | PASS |
| `ModulesTest.Conv3d` | PASS |
| `ModulesTest.Conv3dSameStrided` | PASS |
| `ModulesTest.ConvTranspose1d` | PASS |
| `ModulesTest.ConvTranspose2dEven` | PASS |
| `ModulesTest.ConvTranspose2dUneven` | PASS |
| `ModulesTest.ConvTranspose3d` | PASS |
| `ModulesTest.MaxPool1d` | PASS |
| `ModulesTest.MaxPool1dReturnIndices` | PASS |
| `ModulesTest.MaxPool2dEven` | PASS |
| `ModulesTest.MaxPool2dUneven` | PASS |
| `ModulesTest.MaxPool2dReturnIndices` | PASS |
| `ModulesTest.MaxPool3d` | PASS |
| `ModulesTest.MaxPool3dReturnIndices` | PASS |
| `ModulesTest.AvgPool1d` | PASS |
| `ModulesTest.AvgPool2dEven` | PASS |
| `ModulesTest.AvgPool2dUneven` | PASS |
| `ModulesTest.AvgPool3d` | PASS |
| `ModulesTest.FractionalMaxPool2d` | PASS |
| `ModulesTest.FractionalMaxPool2dReturnIndices` | PASS |
| `ModulesTest.FractionalMaxPool3d` | PASS |
| `ModulesTest.FractionalMaxPool3dReturnIndices` | PASS |
| `ModulesTest.LPPool1d` | PASS |
| `ModulesTest.LPPool2d` | PASS |
| `ModulesTest.LPPool3d` | PASS |
| `ModulesTest.Identity` | PASS |
| `ModulesTest.Flatten` | PASS |
| `ModulesTest.Unflatten` | PASS |
| `ModulesTest.AdaptiveMaxPool1d` | PASS |
| `ModulesTest.AdaptiveMaxPool1dReturnIndices` | PASS |
| `ModulesTest.AdaptiveMaxPool2dEven` | PASS |
| `ModulesTest.AdaptiveMaxPool2dUneven` | PASS |
| `ModulesTest.AdaptiveMaxPool2dReturnIndicesEven` | PASS |
| `ModulesTest.AdaptiveMaxPool2dReturnIndicesUneven` | PASS |
| `ModulesTest.AdaptiveMaxPool3d` | PASS |
| `ModulesTest.AdaptiveMaxPool3dReturnIndices` | PASS |
| `ModulesTest.AdaptiveAvgPool1d` | PASS |
| `ModulesTest.AdaptiveAvgPool2dEven` | PASS |
| `ModulesTest.AdaptiveAvgPool2dUneven` | PASS |
| `ModulesTest.AdaptiveAvgPool3d` | PASS |
| `ModulesTest.MaxUnpool1d` | PASS |
| `ModulesTest.MaxPool1d_MaxUnpool1d` | PASS |
| `ModulesTest.MaxUnpool2d` | PASS |
| `ModulesTest.MaxPool2d_MaxUnpool2d` | PASS |
| `ModulesTest.MaxUnpool3d` | PASS |
| `ModulesTest.MaxUnpool3dOutputSize` | PASS |
| `ModulesTest.MaxPool3d_MaxUnpool3d` | PASS |
| `ModulesTest.Linear` | PASS |
| `ModulesTest.LocalResponseNorm` | PASS |
| `ModulesTest.LayerNorm` | PASS |
| `ModulesTest.GroupNorm` | PASS |
| `ModulesTest.Bilinear` | PASS |
| `ModulesTest.Fold` | PASS |
| `ModulesTest.Unfold` | PASS |
| `ModulesTest.SimpleContainer` | PASS |
| `ModulesTest.EmbeddingBasic` | PASS |
| `ModulesTest.EmbeddingList` | PASS |
| `ModulesTest.EmbeddingFromPretrained` | PASS |
| `ModulesTest.EmbeddingBagFromPretrained` | PASS |
| `ModulesTest.AlphaDropout` | PASS |
| `ModulesTest.FeatureAlphaDropout` | PASS |
| `ModulesTest.Dropout` | PASS |
| `ModulesTest.Dropout2d` | PASS |
| `ModulesTest.Dropout3d` | PASS |
| `ModulesTest.Parameters` | PASS |
| `ModulesTest.FunctionalCallsSuppliedFunction` | PASS |
| `ModulesTest.FunctionalWithTorchFunction` | PASS |
| `ModulesTest.FunctionalArgumentBinding` | PASS |
| `ModulesTest.BatchNorm1dStateful` | PASS |
| `ModulesTest.BatchNorm1dStateless` | PASS |
| `ModulesTest.BatchNorm1d` | PASS |
| `ModulesTest.BatchNorm2dStateful` | PASS |
| `ModulesTest.BatchNorm2dStateless` | PASS |
| `ModulesTest.BatchNorm2d` | PASS |
| `ModulesTest.BatchNorm3dStateful` | PASS |
| `ModulesTest.BatchNorm3dStateless` | PASS |
| `ModulesTest.BatchNorm3d` | PASS |
| `ModulesTest.InstanceNorm1dStateful` | PASS |
| `ModulesTest.InstanceNorm1dStateless` | PASS |
| `ModulesTest.InstanceNorm1d` | PASS |
| `ModulesTest.InstanceNorm2dStateful` | PASS |
| `ModulesTest.InstanceNorm2dStateless` | PASS |
| `ModulesTest.InstanceNorm2d` | PASS |
| `ModulesTest.InstanceNorm3dStateful` | PASS |
| `ModulesTest.InstanceNorm3dStateless` | PASS |
| `ModulesTest.InstanceNorm3d` | PASS |
| `ModulesTest.L1Loss` | PASS |
| `ModulesTest.MSELoss` | PASS |
| `ModulesTest.BCELoss` | PASS |
| `ModulesTest.KLDivLoss` | PASS |
| `ModulesTest.HingeEmbeddingLoss` | PASS |
| `ModulesTest.MultiMarginLoss` | PASS |
| `ModulesTest.CosineEmbeddingLoss` | PASS |
| `ModulesTest.SmoothL1LossDefaultOptions` | PASS |
| `ModulesTest.HuberLossDefaultOptions` | PASS |
| `ModulesTest.MultiLabelMarginLossDefaultOptions` | PASS |
| `ModulesTest.SmoothL1LossNoReduction` | PASS |
| `ModulesTest.HuberLossNoReduction` | PASS |
| `ModulesTest.MultiLabelMarginLossNoReduction` | PASS |
| `ModulesTest.SmoothL1LossBeta` | PASS |
| `ModulesTest.HuberLossDelta` | PASS |
| `ModulesTest.TripletMarginLoss` | PASS |
| `ModulesTest.TripletMarginWithDistanceLossDefaultParity` | PASS |
| `ModulesTest.TripletMarginWithDistanceLossFunctionalParity` | PASS |
| `ModulesTest.NLLLoss` | PASS |
| `ModulesTest.CrossEntropyLoss` | PASS |
| `ModulesTest.CosineSimilarity` | PASS |
| `ModulesTest.SoftMarginLossDefaultOptions` | PASS |
| `ModulesTest.MultiLabelSoftMarginLossDefaultOptions` | PASS |
| `ModulesTest.SoftMarginLossNoReduction` | PASS |
| `ModulesTest.MultiLabelSoftMarginLossWeightedNoReduction` | PASS |
| `ModulesTest.PairwiseDistance` | PASS |
| `ModulesTest.ELU` | PASS |
| `ModulesTest.SELU` | PASS |
| `ModulesTest.Hardshrink` | PASS |
| `ModulesTest.Hardtanh` | PASS |
| `ModulesTest.HardtanhMinValGEMaxVal` | PASS |
| `ModulesTest.LeakyReLU` | PASS |
| `ModulesTest.LogSigmoid` | PASS |
| `ModulesTest.Softmax` | PASS |
| `ModulesTest.Softmin` | PASS |
| `ModulesTest.LogSoftmax` | PASS |
| `ModulesTest.AdaptiveLogSoftmaxWithLoss` | PASS |
| `ModulesTest.Softmax2d` | PASS |
| `ModulesTest.PReLU` | PASS |
| `ModulesTest.ReLU` | PASS |
| `ModulesTest.ReLU6` | PASS |
| `ModulesTest.RReLU` | PASS |
| `ModulesTest.CELU` | PASS |
| `ModulesTest.GLU` | PASS |
| `ModulesTest.GELU` | PASS |
| `ModulesTest.TanhGELU` | PASS |
| `ModulesTest.Mish` | PASS |
| `ModulesTest.Sigmoid` | PASS |
| `ModulesTest.PixelShuffle` | PASS |
| `ModulesTest.PixelUnshuffle` | PASS |
| `ModulesTest.Softplus` | PASS |
| `ModulesTest.Softshrink` | PASS |
| `ModulesTest.Softsign` | PASS |
| `ModulesTest.Tanh` | PASS |
| `ModulesTest.Tanhshrink` | PASS |
| `ModulesTest.Threshold` | PASS |
| `ModulesTest.Upsampling1D` | PASS |
| `ModulesTest.Upsampling2D` | PASS |
| `ModulesTest.Upsampling3D` | PASS |
| `ModulesTest.CTCLoss` | PASS |
| `ModulesTest.PoissonNLLLoss` | PASS |
| `ModulesTest.MultiheadAttentionZeroNumHeads` | PASS |
| `ModulesTest.MarginRankingLoss` | PASS |
| `ModulesTest.BCEWithLogitsLoss` | PASS |
| `ModulesTest.MultiheadAttention` | PASS |
| `ModulesTest.PrettyPrintIdentity` | PASS |
| `ModulesTest.PrettyPrintFlatten` | PASS |
| `ModulesTest.PrettyPrintUnflatten` | PASS |
| `ModulesTest.ReflectionPad1d` | PASS |
| `ModulesTest.ReflectionPad2d` | PASS |
| `ModulesTest.ReflectionPad3d` | PASS |
| `ModulesTest.ReplicationPad1d` | PASS |
| `ModulesTest.ReplicationPad2d` | PASS |
| `ModulesTest.ReplicationPad3d` | PASS |
| `ModulesTest.ZeroPad1d` | PASS |
| `ModulesTest.ZeroPad2d` | PASS |
| `ModulesTest.ZeroPad3d` | PASS |
| `ModulesTest.ConstantPad1d` | PASS |
| `ModulesTest.ConstantPad2d` | PASS |
| `ModulesTest.ConstantPad3d` | PASS |
| `ModulesTest.CrossMapLRN2d` | PASS |
| `ModulesTest.RNNCell` | PASS |
| `ModulesTest.LSTMCell` | PASS |
| `ModulesTest.GRUCell` | PASS |
| `ModulesTest.PrettyPrintLinear` | PASS |
| `ModulesTest.PrettyPrintBilinear` | PASS |
| `ModulesTest.PrettyPrintConv` | PASS |
| `ModulesTest.PrettyPrintConvTranspose` | PASS |
| `ModulesTest.PrettyPrintUpsample` | PASS |
| `ModulesTest.PrettyPrintFold` | PASS |
| `ModulesTest.PrettyPrintUnfold` | PASS |
| `ModulesTest.PrettyPrintMaxPool` | PASS |
| `ModulesTest.PrettyPrintAvgPool` | PASS |
| `ModulesTest.PrettyPrinFractionalMaxPool` | PASS |
| `ModulesTest.PrettyPrintLPPool` | PASS |
| `ModulesTest.PrettyPrintAdaptiveMaxPool` | PASS |
| `ModulesTest.PrettyPrintAdaptiveAvgPool` | PASS |
| `ModulesTest.PrettyPrintMaxUnpool` | PASS |
| `ModulesTest.PrettyPrintDropout` | PASS |
| `ModulesTest.PrettyPrintDropout2d` | PASS |
| `ModulesTest.PrettyPrintDropout3d` | PASS |
| `ModulesTest.PrettyPrintFunctional` | PASS |
| `ModulesTest.PrettyPrintBatchNorm1d` | PASS |
| `ModulesTest.PrettyPrintBatchNorm2d` | PASS |
| `ModulesTest.PrettyPrintBatchNorm3d` | PASS |
| `ModulesTest.PrettyPrintInstanceNorm1d` | PASS |
| `ModulesTest.PrettyPrintInstanceNorm2d` | PASS |
| `ModulesTest.PrettyPrintInstanceNorm3d` | PASS |
| `ModulesTest.PrettyPrintLayerNorm` | PASS |
| `ModulesTest.PrettyPrintGroupNorm` | PASS |
| `ModulesTest.PrettyPrintLocalResponseNorm` | PASS |
| `ModulesTest.PrettyPrintEmbedding` | PASS |
| `ModulesTest.PrettyPrintEmbeddingBag` | PASS |
| `ModulesTest.PrettyPrintL1Loss` | PASS |
| `ModulesTest.PrettyPrintKLDivLoss` | PASS |
| `ModulesTest.PrettyPrintMSELoss` | PASS |
| `ModulesTest.PrettyPrintBCELoss` | PASS |
| `ModulesTest.PrettyPrintHingeEmbeddingLoss` | PASS |
| `ModulesTest.PrettyPrintCosineEmbeddingLoss` | PASS |
| `ModulesTest.PrettyPrintTripletMarginLoss` | PASS |
| `ModulesTest.PrettyPrintTripletMarginWithDistanceLoss` | PASS |
| `ModulesTest.PrettyPrintNLLLoss` | PASS |
| `ModulesTest.PrettyPrinCrossEntropyLoss` | PASS |
| `ModulesTest.PrettyPrintMultiLabelMarginLoss` | PASS |
| `ModulesTest.PrettyPrintMultiLabelSoftMarginLoss` | PASS |
| `ModulesTest.PrettyPrintSoftMarginLoss` | PASS |
| `ModulesTest.PrettyPrintCosineSimilarity` | PASS |
| `ModulesTest.PrettyPrintPairwiseDistance` | PASS |
| `ModulesTest.PrettyPrintReflectionPad` | PASS |
| `ModulesTest.PrettyPrintReplicationPad` | PASS |
| `ModulesTest.PrettyPrintZeroPad` | PASS |
| `ModulesTest.PrettyPrintConstantPad` | PASS |
| `ModulesTest.PrettyPrintNestedModel` | PASS |
| `ModulesTest.PrettyPrintELU` | PASS |
| `ModulesTest.PrettyPrintSELU` | PASS |
| `ModulesTest.PrettyPrintGLU` | PASS |
| `ModulesTest.PrettyPrintHardshrink` | PASS |
| `ModulesTest.PrettyPrintHardtanh` | PASS |
| `ModulesTest.PrettyPrintLeakyReLU` | PASS |
| `ModulesTest.PrettyPrintLogSigmoid` | PASS |
| `ModulesTest.PrettyPrintSoftmax` | PASS |
| `ModulesTest.PrettyPrintSoftmin` | PASS |
| `ModulesTest.PrettyPrintLogSoftmax` | PASS |
| `ModulesTest.PrettyPrintSoftmax2d` | PASS |
| `ModulesTest.PrettyPrintPReLU` | PASS |
| `ModulesTest.PrettyPrintReLU` | PASS |
| `ModulesTest.PrettyPrintReLU6` | PASS |
| `ModulesTest.PrettyPrintRReLU` | PASS |
| `ModulesTest.PrettyPrintCELU` | PASS |
| `ModulesTest.PrettyPrintSigmoid` | PASS |
| `ModulesTest.PrettyPrintPixelShuffle` | PASS |
| `ModulesTest.PrettyPrintPixelUnshuffle` | PASS |
| `ModulesTest.PrettyPrintSoftplus` | PASS |
| `ModulesTest.PrettyPrintSoftshrink` | PASS |
| `ModulesTest.PrettyPrintSoftsign` | PASS |
| `ModulesTest.PrettyPrintTanh` | PASS |
| `ModulesTest.PrettyPrintTanhshrink` | PASS |
| `ModulesTest.PrettyPrintThreshold` | PASS |
| `ModulesTest.PrettyPrintCTCLoss` | PASS |
| `ModulesTest.PrettyPrintPoissonNLLLoss` | PASS |
| `ModulesTest.PrettyPrintMarginRankingLoss` | PASS |
| `ModulesTest.PrettyPrintCrossMapLRN2d` | PASS |
| `ModulesTest.PrettyPrintAlphaDropout` | PASS |
| `ModulesTest.PrettyPrintFeatureAlphaDropout` | PASS |
| `ModulesTest.PrettyPrintBCEWithLogitsLoss` | PASS |
| `ModulesTest.MultiheadAttentionRejectsZeroNumHeads` | PASS |
| `ModulesTest.PrettyPrintMultiheadAttention` | PASS |
| `ModulesTest.PrettyPrintRNNCell` | PASS |
| `ModulesTest.PrettyPrintLSTMCell` | PASS |
| `ModulesTest.PrettyPrintGRUCell` | PASS |
| `ModulesTest.PrettyPrintAdaptiveLogSoftmaxWithLoss` | PASS |
| `NestedTest.Nested` | PASS |
| `ParameterDictTest.ConstructFromTensor` | PASS |
| `ParameterDictTest.ConstructFromOrderedDict` | PASS |
| `ParameterDictTest.InsertAndContains` | PASS |
| `ParameterDictTest.InsertAndClear` | PASS |
| `ParameterDictTest.InsertAndPop` | PASS |
| `ParameterDictTest.SimpleUpdate` | PASS |
| `ParameterDictTest.Keys` | PASS |
| `ParameterDictTest.Values` | PASS |
| `ParameterDictTest.Get` | PASS |
| `ParameterDictTest.PrettyPrintParameterDict` | PASS |
| `ParameterListTest.ConstructsFromSharedPointer` | PASS |
| `ParameterListTest.isEmpty` | PASS |
| `ParameterListTest.PushBackAddsAnElement` | PASS |
| `ParameterListTest.ForEachLoop` | PASS |
| `ParameterListTest.AccessWithAt` | PASS |
| `ParameterListTest.ExtendPushesParametersFromOtherParameterList` | PASS |
| `ParameterListTest.PrettyPrintParameterList` | PASS |
| `ParameterListTest.IncrementAdd` | PASS |
| `NamespaceTests.NotLeakingSymbolsFromTorchAutogradNamespace` | PASS |
| `NNUtilsTest.ClipGradNorm` | PASS |
| `NNUtilsTest.ClipGradNormErrorIfNonfinite` | PASS |
| `NNUtilsTest.ClipGradValue` | PASS |
| `NNUtilsTest.ConvertParameters` | PASS |
| `NNUtilsTest.PackSequence` | PASS |
| `NNUtilsTest.PackPaddedSequence` | PASS |
| `NNUtilsTest.PadSequence` | PASS |
| `PackedSequenceTest.WrongOrder` | PASS |
| `PackedSequenceTest.TotalLength` | PASS |
| `PackedSequenceTest.To` | PASS |
| `OptimTest.OptimizerAccessors` | PASS |
| `OptimTest.OldInterface` | PASS |
| `OptimTest.XORConvergence_SGD` | PASS |
| `OptimTest.XORConvergence_LBFGS` | PASS |
| `OptimTest.XORConvergence_Adagrad` | PASS |
| `OptimTest.XORConvergence_RMSprop` | PASS |
| `OptimTest.XORConvergence_RMSpropWithMomentum` | PASS |
| `OptimTest.XORConvergence_Adam` | PASS |
| `OptimTest.XORConvergence_AdamWithAmsgrad` | PASS |
| `OptimTest.ProducesPyTorchValues_Adam` | PASS |
| `OptimTest.ProducesPyTorchValues_AdamWithWeightDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_AdamWithWeightDecayAndAMSGrad` | PASS |
| `OptimTest.XORConvergence_AdamW` | PASS |
| `OptimTest.XORConvergence_AdamWWithAmsgrad` | PASS |
| `OptimTest.ProducesPyTorchValues_AdamW` | PASS |
| `OptimTest.ProducesPyTorchValues_AdamWWithoutWeightDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_AdamWWithAMSGrad` | PASS |
| `OptimTest.ProducesPyTorchValues_Adagrad` | PASS |
| `OptimTest.ProducesPyTorchValues_AdagradWithWeightDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_AdagradWithWeightDecayAndLRDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_RMSprop` | PASS |
| `OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCentered` | PASS |
| `OptimTest.ProducesPyTorchValues_RMSpropWithWeightDecayAndCenteredAndMomentum` | PASS |
| `OptimTest.ProducesPyTorchValues_SGD` | PASS |
| `OptimTest.ProducesPyTorchValues_SGDWithWeightDecay` | PASS |
| `OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndMomentum` | PASS |
| `OptimTest.ProducesPyTorchValues_SGDWithWeightDecayAndNesterovMomentum` | PASS |
| `OptimTest.ProducesPyTorchValues_LBFGS` | PASS |
| `OptimTest.ProducesPyTorchValues_LBFGS_with_line_search` | PASS |
| `OptimTest.ZeroGrad` | PASS |
| `OptimTest.ExternalVectorOfParameters` | PASS |
| `OptimTest.AddParameter_LBFGS` | PASS |
| `OptimTest.CheckLRChange_StepLR_Adam` | PASS |
| `OptimTest.CheckLRChange_ReduceLROnPlateau_Adam` | PASS |
| `OptimTest.MergeWithDefaultOptions_Adam` | PASS |
| `OptimTest.MergeWithDefaultOptions_SGD` | PASS |
| `OptimTest.MergeWithDefaultOptions_AdamW` | PASS |
| `OptimTest.MergeWithDefaultOptions_Adagrad` | PASS |
| `OptimTest.MergeWithDefaultOptions_RMSprop` | PASS |
| `OptimTest.MergeWithDefaultOptions_LBFGS` | PASS |
| `OptimTest.MergeWithDefaultOptions_NoOptionsInheritance` | PASS |
| `OptimTest.SerializationPreservesFieldTracking_Adam` | PASS |
| `OptimTest.SerializationPreservesFieldTracking_SGD` | PASS |
| `OrderedDictTest.IsEmptyAfterDefaultConstruction` | PASS |
| `OrderedDictTest.InsertAddsElementsWhenTheyAreYetNotPresent` | PASS |
| `OrderedDictTest.GetReturnsValuesWhenTheyArePresent` | PASS |
| `OrderedDictTest.GetThrowsWhenPassedKeysThatAreNotPresent` | PASS |
| `OrderedDictTest.CanInitializeFromList` | PASS |
| `OrderedDictTest.InsertThrowsWhenPassedElementsThatArePresent` | PASS |
| `OrderedDictTest.FrontReturnsTheFirstItem` | PASS |
| `OrderedDictTest.FrontThrowsWhenEmpty` | PASS |
| `OrderedDictTest.BackReturnsTheLastItem` | PASS |
| `OrderedDictTest.BackThrowsWhenEmpty` | PASS |
| `OrderedDictTest.FindReturnsPointersToValuesWhenPresent` | PASS |
| `OrderedDictTest.FindReturnsNullPointersWhenPasesdKeysThatAreNotPresent` | PASS |
| `OrderedDictTest.SubscriptOperatorThrowsWhenPassedKeysThatAreNotPresent` | PASS |
| `OrderedDictTest.SubscriptOperatorReturnsItemsPositionallyWhenPassedIntegers` | PASS |
| `OrderedDictTest.SubscriptOperatorsThrowswhenPassedKeysThatAreNotPresent` | PASS |
| `OrderedDictTest.UpdateInsertsAllItemsFromAnotherOrderedDict` | PASS |
| `OrderedDictTest.UpdateAlsoChecksForDuplicates` | PASS |
| `OrderedDictTest.CanIterateItems` | PASS |
| `OrderedDictTest.EraseWorks` | PASS |
| `OrderedDictTest.ClearMakesTheDictEmpty` | PASS |
| `OrderedDictTest.CanCopyConstruct` | PASS |
| `OrderedDictTest.CanCopyAssign` | PASS |
| `OrderedDictTest.CanMoveConstruct` | PASS |
| `OrderedDictTest.CanMoveAssign` | PASS |
| `OrderedDictTest.CanInsertWithBraces` | PASS |
| `OrderedDictTest.ErrorMessagesIncludeTheKeyDescription` | PASS |
| `OrderedDictTest.KeysReturnsAllKeys` | PASS |
| `OrderedDictTest.ValuesReturnsAllValues` | PASS |
| `OrderedDictTest.ItemsReturnsAllItems` | PASS |
| `RNNTest.CheckOutputSizes` | PASS |
| `RNNTest.CheckOutputSizesProj` | PASS |
| `RNNTest.CheckOutputValuesMatchPyTorch` | PASS |
| `RNNTest.EndToEndLSTM` | PASS |
| `RNNTest.EndToEndLSTMProj` | PASS |
| `RNNTest.EndToEndGRU` | PASS |
| `RNNTest.EndToEndRNNRelu` | PASS |
| `RNNTest.EndToEndRNNTanh` | PASS |
| `RNNTest.PrettyPrintRNNs` | PASS |
| `RNNTest.BidirectionalFlattenParameters` | PASS |
| `RNNTest.BidirectionalGRUReverseForward` | PASS |
| `RNNTest.BidirectionalLSTMReverseForward` | PASS |
| `RNNTest.UsePackedSequenceAsInput` | PASS |
| `RNNTest.CheckErrorInfos` | PASS |
| `SequentialTest.CanContainThings` | PASS |
| `SequentialTest.ConstructsFromSharedPointer` | PASS |
| `SequentialTest.ConstructsFromConcreteType` | PASS |
| `SequentialTest.ConstructsFromModuleHolder` | PASS |
| `SequentialTest.PushBackAddsAnElement` | PASS |
| `SequentialTest.AccessWithAt` | PASS |
| `SequentialTest.AccessWithPtr` | PASS |
| `SequentialTest.CallingForwardOnEmptySequentialIsDisallowed` | PASS |
| `SequentialTest.CallingForwardChainsCorrectly` | PASS |
| `SequentialTest.CallingForwardWithTheWrongReturnTypeThrows` | PASS |
| `SequentialTest.TheReturnTypeOfForwardDefaultsToTensor` | PASS |
| `SequentialTest.ForwardReturnsTheLastValue` | PASS |
| `SequentialTest.SanityCheckForHoldingStandardModules` | PASS |
| `SequentialTest.ExtendPushesModulesFromOtherSequential` | PASS |
| `SequentialTest.HasReferenceSemantics` | PASS |
| `SequentialTest.IsCloneable` | PASS |
| `SequentialTest.ClonePreservesSubmoduleNames` | PASS |
| `SequentialTest.RegistersElementsAsSubmodules` | PASS |
| `SequentialTest.PrettyPrintSequential` | PASS |
| `SequentialTest.ModuleForwardMethodOptionalArg` | PASS |
| `TransformerTest.TransformerEncoderLayer` | PASS |
| `TransformerTest.TransformerDecoderLayer` | PASS |
| `TransformerTest.TransformerDecoderLayer_gelu` | PASS |
| `TransformerTest.TransformerEncoder` | PASS |
| `TransformerTest.PrettyPrintTransformerEncoderLayer` | PASS |
| `TransformerTest.PrettyPrintTransformerEncoder` | PASS |
| `TransformerTest.PrettyPrintTransformerDecoderLayer` | PASS |
| `TransformerTest.TransformerDecoder` | PASS |
| `TransformerTest.PrettyPrintTransformerDecoder` | PASS |
| `TransformerTest.Transformer` | PASS |
| `TransformerTest.TransformerArgsCorrectness` | PASS |
| `SerializeTest.KeysFunc` | PASS |
| `SerializeTest.TryReadFunc` | PASS |
| `SerializeTest.Basic` | PASS |
| `SerializeTest.MathBits` | PASS |
| `SerializeTest.BasicToFile` | PASS |
| `SerializeTest.BasicViaFunc` | PASS |
| `SerializeTest.Resized` | PASS |
| `SerializeTest.Sliced` | PASS |
| `SerializeTest.NonContiguous` | PASS |
| `SerializeTest.ErrorOnMissingKey` | PASS |
| `SerializeTest.XOR` | PASS |
| `SerializeTest.Optim` | PASS |
| `SerializeTest.Optim_Adagrad` | PASS |
| `SerializeTest.Optim_SGD` | PASS |
| `SerializeTest.Optim_Adam` | PASS |
| `SerializeTest.Optim_AdamW` | PASS |
| `SerializeTest.Optim_RMSprop` | PASS |
| `SerializeTest.Optim_LBFGS` | PASS |
| `SerializeTest.CanSerializeModulesWithIntermediateModulesWithoutParametersOrBuffers` | PASS |
| `SerializeTest.VectorOfTensors` | PASS |
| `SerializeTest.IValue` | PASS |
| `SerializeTest.UnserializableSubmoduleIsSkippedWhenSavingModule` | PASS |
| `SerializeTest.UnserializableSubmoduleIsIgnoredWhenLoadingModule` | PASS |
| `SpecialTest.special` | PASS |
| `TestStatic.EnableIfModule` | PASS |
| `TestStatic.ReturnTypeOfForward` | PASS |
| `TestStatic.Apply` | PASS |
| `TensorTest.ToDtype` | PASS |
| `TensorTest.ToTensorAndTensorAttributes` | PASS |
| `TensorTest.TensorAttributes` | PASS |
| `TensorTest.ToOptionsWithRequiresGrad` | PASS |
| `TensorTest.ToDoesNotCopyWhenOptionsAreAllTheSame` | PASS |
| `TensorTest.AtTensorCtorScalar` | PASS |
| `TensorTest.AtTensorCtorSingleDim` | PASS |
| `TensorTest.AtTensorCastRealToComplex` | PASS |
| `TensorTest.AtTensorCastComplexToRealErrorChecks` | PASS |
| `TensorTest.TorchTensorCtorScalarIntegralType` | PASS |
| `TensorTest.TorchTensorCtorScalarFloatingType` | PASS |
| `TensorTest.TorchTensorCtorScalarBoolType` | PASS |
| `TensorTest.TorchTensorCtorSingleDimIntegralType` | PASS |
| `TensorTest.TorchTensorCtorSingleDimFloatingType` | PASS |
| `TensorTest.TorchTensorCtorSingleDimBoolType` | PASS |
| `TensorTest.TorchTensorCtorMultiDimIntegralType` | PASS |
| `TensorTest.TorchTensorCtorMultiDimFloatingType` | PASS |
| `TensorTest.TorchTensorCtorMultiDimBoolType` | PASS |
| `TensorTest.TorchTensorCtorMultiDimWithOptions` | PASS |
| `TensorTest.TorchTensorCtorMultiDimErrorChecks` | PASS |
| `TensorTest.TorchTensorCastRealToComplex` | PASS |
| `TensorTest.TorchTensorCastComplexToRealErrorChecks` | PASS |
| `TensorTest.TorchTensorCtorZeroSizedDim` | PASS |
| `TensorTest.TorchTensorCtorWithoutSpecifyingDtype` | PASS |
| `TensorTest.TorchTensorCtorWithNonDtypeOptions` | PASS |
| `TensorTest.Arange` | PASS |
| `TensorTest.PrettyPrintTensorDataContainer` | PASS |
| `TensorTest.TensorDataContainerCallingAccessorOfWrongType` | PASS |
| `TensorTest.FromBlob` | PASS |
| `TensorTest.FromBlobUsesDeleter` | PASS |
| `TensorTest.FromBlobWithStrides` | PASS |
| `TensorTest.Item` | PASS |
| `TensorTest.DataPtr` | PASS |
| `TensorTest.Data` | PASS |
| `TensorTest.BackwardAndGrad` | PASS |
| `TensorTest.BackwardCreatesOnesGrad` | PASS |
| `TensorTest.BackwardNonScalarOutputs` | PASS |
| `TensorTest.BackwardComplexScalarOutput` | PASS |
| `TensorTest.IsLeaf` | PASS |
| `TensorTest.OutputNr` | PASS |
| `TensorTest.Version` | PASS |
| `TensorTest.Detach` | PASS |
| `TensorTest.DetachInplace` | PASS |
| `TensorTest.SetData` | PASS |
| `TensorTest.RequiresGradInplace` | PASS |
| `TensorTest.StdDimension` | PASS |
| `TensorTest.ReshapeAlias` | PASS |
| `TensorTest.BackendMetadata` | PASS |
| `TensorIndexingTest.Slice` | PASS |
| `TensorIndexingTest.TensorIndex` | PASS |
| `TensorIndexingTest.TestNoIndices` | PASS |
| `TensorIndexingTest.TestAdvancedIndexingWithListOfTensor` | PASS |
| `TensorIndexingTest.TestSingleInt` | PASS |
| `TensorIndexingTest.TestMultipleInt` | PASS |
| `TensorIndexingTest.TestNone` | PASS |
| `TensorIndexingTest.TestStep` | PASS |
| `TensorIndexingTest.TestStepAssignment` | PASS |
| `TensorIndexingTest.TestBoolIndices` | PASS |
| `TensorIndexingTest.TestBoolIndicesAccumulate` | PASS |
| `TensorIndexingTest.TestMultipleBoolIndices` | PASS |
| `TensorIndexingTest.TestByteMask` | PASS |
| `TensorIndexingTest.TestByteMaskAccumulate` | PASS |
| `TensorIndexingTest.TestMultipleByteMask` | PASS |
| `TensorIndexingTest.TestByteMask2d` | PASS |
| `TensorIndexingTest.TestIntIndices` | PASS |
| `TensorIndexingTest.TestIntIndices2d` | PASS |
| `TensorIndexingTest.TestIntIndicesBroadcast` | PASS |
| `TensorIndexingTest.TestEmptyIndex` | PASS |
| `TensorIndexingTest.TestEmptyNdimIndex` | PASS |
| `TensorIndexingTest.TestEmptyNdimIndexBool` | PASS |
| `TensorIndexingTest.TestEmptySlice` | PASS |
| `TensorIndexingTest.TestIndexGetitemCopyBoolsSlices` | PASS |
| `TensorIndexingTest.TestIndexSetitemBoolsSlices` | PASS |
| `TensorIndexingTest.TestIndexScalarWithBoolMask` | PASS |
| `TensorIndexingTest.TestSetitemExpansionError` | PASS |
| `TensorIndexingTest.TestGetitemScalars` | PASS |
| `TensorIndexingTest.TestSetitemScalars` | PASS |
| `TensorIndexingTest.TestBasicAdvancedCombined` | PASS |
| `TensorIndexingTest.TestIntAssignment` | PASS |
| `TensorIndexingTest.TestByteTensorAssignment` | PASS |
| `TensorIndexingTest.TestVariableSlicing` | PASS |
| `TensorIndexingTest.TestEllipsisTensor` | PASS |
| `TensorIndexingTest.TestOutOfBoundIndex` | PASS |
| `TensorIndexingTest.TestZeroDimIndex` | PASS |
| `NumpyTests.TestNoneIndex` | PASS |
| `NumpyTests.TestEmptyFancyIndex` | PASS |
| `NumpyTests.TestEllipsisIndex` | PASS |
| `NumpyTests.TestSingleIntIndex` | PASS |
| `NumpyTests.TestSingleBoolIndex` | PASS |
| `NumpyTests.TestBooleanShapeMismatch` | PASS |
| `NumpyTests.TestBooleanIndexingOnedim` | PASS |
| `NumpyTests.TestBooleanAssignmentValueMismatch` | PASS |
| `NumpyTests.TestBooleanIndexingTwodim` | PASS |
| `NumpyTests.TestBooleanIndexingWeirdness` | PASS |
| `NumpyTests.TestBooleanIndexingWeirdnessTensors` | PASS |
| `NumpyTests.TestBooleanIndexingAlldims` | PASS |
| `NumpyTests.TestBooleanListIndexing` | PASS |
| `NumpyTests.TestEverythingReturnsViews` | PASS |
| `NumpyTests.TestBroaderrorsIndexing` | PASS |
| `NumpyTests.TestTrivialFancyOutOfBounds` | PASS |
| `NumpyTests.TestIndexIsLarger` | PASS |
| `NumpyTests.TestBroadcastSubspace` | PASS |
| `TensorOptionsTest.DefaultsToTheRightValues` | PASS |
| `TensorOptionsTest.UtilityFunctionsReturnTheRightTensorOptions` | PASS |
| `TensorOptionsTest.ConstructsWellFromCPUTypes` | PASS |
| `TensorOptionsTest.ConstructsWellFromCPUTensors` | PASS |
| `TensorOptionsTest.ConstructsWellFromVariables` | PASS |
| `TensorOptionsTest.MkldnnDeviceAllocationFailsCleanly` | PASS |
| `DeviceTest.ParsesCorrectlyFromString` | PASS |
| `DefaultDtypeTest.CanSetAndGetDefaultDtype` | PASS |
| `DefaultDtypeTest.NewTensorOptionsHasCorrectDefault` | PASS |
| `DefaultDtypeTest.NewTensorsHaveCorrectDefaultDtype` | PASS |
| `TorchIncludeTest.GetSetNumThreads` | PASS |
| `InferenceModeTest.TestTLSState` | PASS |
| `InferenceModeTest.TestInferenceTensorCreation` | PASS |
| `InferenceModeTest.TestExistingAutogradSession` | PASS |
| `InferenceModeTest.TestInferenceTensorInInferenceModeFunctionalOp` | PASS |
| `InferenceModeTest.TestInferenceTensorInInferenceModeInplaceOp` | PASS |
| `InferenceModeTest.TestInferenceTensorInInferenceModeViewOp` | PASS |
| `InferenceModeTest.TestInferenceTensorInNormalModeFunctionalOp` | PASS |
| `InferenceModeTest.TestInferenceTensorInNormalModeInplaceOp` | PASS |
| `InferenceModeTest.TestInferenceTensorInNormalModeViewOp` | PASS |
| `InferenceModeTest.TestNormalTensorInplaceOutputInInferenceMode` | PASS |
| `InferenceModeTest.TestNormalTensorInplaceOutputInNormalMode` | PASS |
| `InferenceModeTest.TestNormalTensorViewOutputInInferenceMode` | PASS |
| `InferenceModeTest.TestNormalTensorViewOutputInNormalMode` | PASS |
| `InferenceModeTest.TestMixInferenceAndNormalTensorFunctionalOp` | PASS |
| `InferenceModeTest.TestMixInferenceAndNormalTensorInplaceOp` | PASS |
| `InferenceModeTest.TestMixInferenceAndNormalTensorViewOp` | PASS |
| `InferenceModeTest.TestHandleDirectViewOnRebase` | PASS |
| `InferenceModeTest.TestHandleInDirectViewOnRebase` | PASS |
| `InferenceModeTest.TestCreationMetaPropagation` | PASS |
| `InferenceModeTest.TestCreationMetaPropagationInput` | PASS |
| `InferenceModeTest.TestInplaceCopyOnInferenceTensor` | PASS |
| `InferenceModeTest.TestSetRequiresGradInNormalMode` | PASS |
| `InferenceModeTest.TestAccessVersionCounter` | PASS |
| `InferenceModeTest.TestInplaceUpdateInferenceTensorWithNormalTensor` | PASS |
| `InferenceModeTest.TestComplexViewInInferenceMode` | PASS |
| `InferenceModeTest.TestComplexViewInNormalMode` | PASS |
| `InferenceModeTest.TestCustomFunction` | PASS |
| `InferenceModeTest.TestLegacyAutoNonVariableTypeModeWarning` | PASS |
| `GradModeTest.TestRequiresGradFunctionalOp` | PASS |
| `GradModeTest.TestRequiresGradInplaceOp` | PASS |
| `GradModeTest.TestRequiresGradViewOp` | PASS |
| `GradModeTest.TestRequiresGradViewOpExiting` | PASS |
| `OperationTest.Lerp` | PASS |
| `OperationTest.Cross` | PASS |
| `OperationTest.Linear_out` | PASS |
| `NestedIntTest.Comparisons` | PASS |
| `NestedIntTest.WithFactor` | PASS |
