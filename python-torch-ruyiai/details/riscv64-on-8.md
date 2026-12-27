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

<a id="on-8"></a>

## 8. test_jit · 588 cases · 587 passed, 1 skipped

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_jit
```

<details>
<summary>Command output · exit 0</summary>

```text
CUDA not available. Disabling CUDA and MultiCUDA tests
Note: Google Test filter = *-*_CUDA:*_MultiCUDA
[==========] Running 588 tests from 124 test suites.
[----------] Global test environment set-up.
[----------] 5 tests from SourceRangeTest
[ RUN      ] SourceRangeTest.test_find
[       OK ] SourceRangeTest.test_find (0 ms)
[ RUN      ] SourceRangeTest.test_substr
[       OK ] SourceRangeTest.test_substr (1 ms)
[ RUN      ] SourceRangeTest.test_iter_simple
[       OK ] SourceRangeTest.test_iter_simple (0 ms)
[ RUN      ] SourceRangeTest.test_iter
[       OK ] SourceRangeTest.test_iter (0 ms)
[ RUN      ] SourceRangeTest.SimpleString
[       OK ] SourceRangeTest.SimpleString (0 ms)
[----------] 5 tests from SourceRangeTest (1 ms total)

[----------] 2 tests from AddIfThenElseOpTest
[ RUN      ] AddIfThenElseOpTest.AddIfThenElseOpSimple
[       OK ] AddIfThenElseOpTest.AddIfThenElseOpSimple (17 ms)
[ RUN      ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs
[       OK ] AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs (0 ms)
[----------] 2 tests from AddIfThenElseOpTest (17 ms total)

[----------] 15 tests from TopologicalMoveTest
[ RUN      ] TopologicalMoveTest.SplitsDeps
[       OK ] TopologicalMoveTest.SplitsDeps (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterBackwardSimple
[       OK ] TopologicalMoveTest.MoveAfterBackwardSimple (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterBackwardInvalid
[       OK ] TopologicalMoveTest.MoveAfterBackwardInvalid (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterNoOp
[       OK ] TopologicalMoveTest.MoveAfterNoOp (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterBackwardMultipleDeps
[       OK ] TopologicalMoveTest.MoveAfterBackwardMultipleDeps (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterBackwardNonZeroWorkingSet
[       OK ] TopologicalMoveTest.MoveAfterBackwardNonZeroWorkingSet (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterForwardSimple
[       OK ] TopologicalMoveTest.MoveAfterForwardSimple (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterForwardNonZeroWorkingSet
[       OK ] TopologicalMoveTest.MoveAfterForwardNonZeroWorkingSet (0 ms)
[ RUN      ] TopologicalMoveTest.MoveBeforeForwardSimple
[       OK ] TopologicalMoveTest.MoveBeforeForwardSimple (0 ms)
[ RUN      ] TopologicalMoveTest.MoveBeforeBackwardSimple
[       OK ] TopologicalMoveTest.MoveBeforeBackwardSimple (0 ms)
[ RUN      ] TopologicalMoveTest.MoveBeforeNoOp
[       OK ] TopologicalMoveTest.MoveBeforeNoOp (0 ms)
[ RUN      ] TopologicalMoveTest.MoveBeforeForwardWithDeps
[       OK ] TopologicalMoveTest.MoveBeforeForwardWithDeps (0 ms)
[ RUN      ] TopologicalMoveTest.MoveBeforeBackwardWithDeps
[       OK ] TopologicalMoveTest.MoveBeforeBackwardWithDeps (0 ms)
[ RUN      ] TopologicalMoveTest.DepsDisallowMove
[       OK ] TopologicalMoveTest.DepsDisallowMove (0 ms)
[ RUN      ] TopologicalMoveTest.MoveAfterBeforeWithDeps
[       OK ] TopologicalMoveTest.MoveAfterBeforeWithDeps (0 ms)
[----------] 15 tests from TopologicalMoveTest (4 ms total)

[----------] 6 tests from AliasAnalysisTest
[ RUN      ] AliasAnalysisTest.AliasingMutationBlocksMoves
[       OK ] AliasAnalysisTest.AliasingMutationBlocksMoves (11 ms)
[ RUN      ] AliasAnalysisTest.AliasingMutationBlocksMoves2
[       OK ] AliasAnalysisTest.AliasingMutationBlocksMoves2 (0 ms)
[ RUN      ] AliasAnalysisTest.SideEffectsBlockMoves
[       OK ] AliasAnalysisTest.SideEffectsBlockMoves (0 ms)
[ RUN      ] AliasAnalysisTest.MovingAcrossInnerBlocks
[       OK ] AliasAnalysisTest.MovingAcrossInnerBlocks (0 ms)
[ RUN      ] AliasAnalysisTest.NoneHasNoWriters
[       OK ] AliasAnalysisTest.NoneHasNoWriters (0 ms)
[ RUN      ] AliasAnalysisTest.SafeToChangeAliasingRelationship
[       OK ] AliasAnalysisTest.SafeToChangeAliasingRelationship (0 ms)
[----------] 6 tests from AliasAnalysisTest (12 ms total)

[----------] 4 tests from WriteTrackingTest
[ RUN      ] WriteTrackingTest.Basic
[       OK ] WriteTrackingTest.Basic (0 ms)
[ RUN      ] WriteTrackingTest.IsMutable
[       OK ] WriteTrackingTest.IsMutable (0 ms)
[ RUN      ] WriteTrackingTest.IsImmutable
[       OK ] WriteTrackingTest.IsImmutable (0 ms)
[ RUN      ] WriteTrackingTest.HasWriters
[       OK ] WriteTrackingTest.HasWriters (0 ms)
[----------] 4 tests from WriteTrackingTest (0 ms total)

[----------] 13 tests from ContainerAliasingTest
[ RUN      ] ContainerAliasingTest.MayContainAlias
[       OK ] ContainerAliasingTest.MayContainAlias (0 ms)
[ RUN      ] ContainerAliasingTest.MayContainAlias_cast
[       OK ] ContainerAliasingTest.MayContainAlias_cast (0 ms)
[ RUN      ] ContainerAliasingTest.PrimitveValuesDontAliasContainers
[       OK ] ContainerAliasingTest.PrimitveValuesDontAliasContainers (0 ms)
[ RUN      ] ContainerAliasingTest.UnionAliasing
[       OK ] ContainerAliasingTest.UnionAliasing (0 ms)
[ RUN      ] ContainerAliasingTest.InputsCanAliasOutputs
[       OK ] ContainerAliasingTest.InputsCanAliasOutputs (0 ms)
[ RUN      ] ContainerAliasingTest.NestedTupleConstruct
[       OK ] ContainerAliasingTest.NestedTupleConstruct (0 ms)
[ RUN      ] ContainerAliasingTest.NestedTypes
[       OK ] ContainerAliasingTest.NestedTypes (0 ms)
[ RUN      ] ContainerAliasingTest.Simple
[       OK ] ContainerAliasingTest.Simple (0 ms)
[ RUN      ] ContainerAliasingTest.Lists
[       OK ] ContainerAliasingTest.Lists (0 ms)
[ RUN      ] ContainerAliasingTest.Lists2
[       OK ] ContainerAliasingTest.Lists2 (0 ms)
[ RUN      ] ContainerAliasingTest.Conservative
[       OK ] ContainerAliasingTest.Conservative (0 ms)
[ RUN      ] ContainerAliasingTest.MovesAcrossContainedWrites
[       OK ] ContainerAliasingTest.MovesAcrossContainedWrites (0 ms)
[ RUN      ] ContainerAliasingTest.MovesAcrossContainedWritesNested
[       OK ] ContainerAliasingTest.MovesAcrossContainedWritesNested (0 ms)
[----------] 13 tests from ContainerAliasingTest (2 ms total)

[----------] 3 tests from WildcardsTest
[ RUN      ] WildcardsTest.Basic
[       OK ] WildcardsTest.Basic (0 ms)
[ RUN      ] WildcardsTest.TypeIsolation
[       OK ] WildcardsTest.TypeIsolation (0 ms)
[ RUN      ] WildcardsTest.InvariantContainerAliasing
[       OK ] WildcardsTest.InvariantContainerAliasing (0 ms)
[----------] 3 tests from WildcardsTest (0 ms total)

[----------] 18 tests from AliasRegistrationTest
[ RUN      ] AliasRegistrationTest.ConservativeWithInferredSchema
[       OK ] AliasRegistrationTest.ConservativeWithInferredSchema (0 ms)
[ RUN      ] AliasRegistrationTest.ConservativeWithSpecifiedSchema
[       OK ] AliasRegistrationTest.ConservativeWithSpecifiedSchema (0 ms)
[ RUN      ] AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError
[       OK ] AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError (2 ms)
[ RUN      ] AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError2
[       OK ] AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError2 (2 ms)
[ RUN      ] AliasRegistrationTest.FromSchemaWithInferredSchemaShouldError
[       OK ] AliasRegistrationTest.FromSchemaWithInferredSchemaShouldError (1 ms)
[ RUN      ] AliasRegistrationTest.FromSchemaInferredPure
[       OK ] AliasRegistrationTest.FromSchemaInferredPure (0 ms)
[ RUN      ] AliasRegistrationTest.FromSchemaAliased
[       OK ] AliasRegistrationTest.FromSchemaAliased (0 ms)
[ RUN      ] AliasRegistrationTest.FromSchemaPure
[       OK ] AliasRegistrationTest.FromSchemaPure (0 ms)
[ RUN      ] AliasRegistrationTest.PureNoSchema
[       OK ] AliasRegistrationTest.PureNoSchema (0 ms)
[ RUN      ] AliasRegistrationTest.PureWithSchema
[       OK ] AliasRegistrationTest.PureWithSchema (0 ms)
[ RUN      ] AliasRegistrationTest.PureWithAnnotationsShouldError
[       OK ] AliasRegistrationTest.PureWithAnnotationsShouldError (2 ms)
[ RUN      ] AliasRegistrationTest.AliasMoveAtenListOp
[       OK ] AliasRegistrationTest.AliasMoveAtenListOp (0 ms)
[ RUN      ] AliasRegistrationTest.AliasMoveForTupleConstructWithSingleUseAsGraphOutput
[       OK ] AliasRegistrationTest.AliasMoveForTupleConstructWithSingleUseAsGraphOutput (0 ms)
[ RUN      ] AliasRegistrationTest.RecursiveSubgraphTupleContainment
[       OK ] AliasRegistrationTest.RecursiveSubgraphTupleContainment (0 ms)
[ RUN      ] AliasRegistrationTest.WildcardAliasForTupleConstructWithUses
[       OK ] AliasRegistrationTest.WildcardAliasForTupleConstructWithUses (0 ms)
[ RUN      ] AliasRegistrationTest.ATenSplitIntListAliasCheck
[       OK ] AliasRegistrationTest.ATenSplitIntListAliasCheck (0 ms)
[ RUN      ] AliasRegistrationTest.ATenSplitIntAliasCheck
[       OK ] AliasRegistrationTest.ATenSplitIntAliasCheck (0 ms)
[ RUN      ] AliasRegistrationTest.PureWithAnnotationsShouldError2
[       OK ] AliasRegistrationTest.PureWithAnnotationsShouldError2 (2 ms)
[----------] 18 tests from AliasRegistrationTest (13 ms total)

[----------] 2 tests from IRNonDeterminismTest
[ RUN      ] IRNonDeterminismTest.Basic
[       OK ] IRNonDeterminismTest.Basic (0 ms)
[ RUN      ] IRNonDeterminismTest.DropoutSpecialCase
[       OK ] IRNonDeterminismTest.DropoutSpecialCase (0 ms)
[----------] 2 tests from IRNonDeterminismTest (0 ms total)

[----------] 1 test from NonDeterminismBackwardsCompatibility
[ RUN      ] NonDeterminismBackwardsCompatibility.BackwardsCompatibility
[       OK ] NonDeterminismBackwardsCompatibility.BackwardsCompatibility (0 ms)
[----------] 1 test from NonDeterminismBackwardsCompatibility (0 ms total)

[----------] 1 test from TypeHashing
[ RUN      ] TypeHashing.HashTypes
[       OK ] TypeHashing.HashTypes (0 ms)
[----------] 1 test from TypeHashing (0 ms total)

[----------] 3 tests from AutodiffTest
[ RUN      ] AutodiffTest.ADFormulas
[       OK ] AutodiffTest.ADFormulas (138 ms)
[ RUN      ] AutodiffTest.Differentiate
[       OK ] AutodiffTest.Differentiate (1 ms)
[ RUN      ] AutodiffTest.DifferentiateWithRequiresGrad
[       OK ] AutodiffTest.DifferentiateWithRequiresGrad (6 ms)
[----------] 3 tests from AutodiffTest (146 ms total)

[----------] 1 test from AutodiffRemoveUnusedGradientsTest
[ RUN      ] AutodiffRemoveUnusedGradientsTest.Linear
[       OK ] AutodiffRemoveUnusedGradientsTest.Linear (3 ms)
[----------] 1 test from AutodiffRemoveUnusedGradientsTest (3 ms total)

[----------] 1 test from UpgraderLoad
[ RUN      ] UpgraderLoad.CanPopulateUpgradersGraph
[       OK ] UpgraderLoad.CanPopulateUpgradersGraph (12 ms)
[----------] 1 test from UpgraderLoad (12 ms total)

[----------] 4 tests from OpReplacementTest
[ RUN      ] OpReplacementTest.ReplaceDivInSimpleFunction
[       OK ] OpReplacementTest.ReplaceDivInSimpleFunction (0 ms)
[ RUN      ] OpReplacementTest.ReplaceTwoOpsInSimpleFunction
[       OK ] OpReplacementTest.ReplaceTwoOpsInSimpleFunction (0 ms)
[ RUN      ] OpReplacementTest.ReplaceDivInNestedFunction
[       OK ] OpReplacementTest.ReplaceDivInNestedFunction (0 ms)
[ RUN      ] OpReplacementTest.ReplaceTestSubcmulInSimpleFunction
[       OK ] OpReplacementTest.ReplaceTestSubcmulInSimpleFunction (0 ms)
[----------] 4 tests from OpReplacementTest (2 ms total)

[----------] 4 tests from UpgraderUtils
[ RUN      ] UpgraderUtils.FindCorrectUpgrader
[       OK ] UpgraderUtils.FindCorrectUpgrader (0 ms)
[ RUN      ] UpgraderUtils.IsVersionMapSorted
[       OK ] UpgraderUtils.IsVersionMapSorted (0 ms)
[ RUN      ] UpgraderUtils.FindIfOpIsCurrent
[       OK ] UpgraderUtils.FindIfOpIsCurrent (0 ms)
[ RUN      ] UpgraderUtils.CanLoadHistoricOp
[       OK ] UpgraderUtils.CanLoadHistoricOp (0 ms)
[----------] 4 tests from UpgraderUtils (0 ms total)

[----------] 9 tests from BackendTest
[ RUN      ] BackendTest.ToBackend
[       OK ] BackendTest.ToBackend (14 ms)
[ RUN      ] BackendTest.ToBackendNotAvailable
[W1220 13:57:13.638691507 backend_detail.cpp:391] Warning: Backend [test_backend_unavailable] is not available. Execution of this Module is still possible by saving and loading on a device where the backend is available. (function codegen_backend_module)
[       OK ] BackendTest.ToBackendNotAvailable (11 ms)
[ RUN      ] BackendTest.TestCompiler
[       OK ] BackendTest.TestCompiler (16 ms)
[ RUN      ] BackendTest.TestCompilerWithStringTable
[       OK ] BackendTest.TestCompilerWithStringTable (16 ms)
[ RUN      ] BackendTest.TestComposite
[       OK ] BackendTest.TestComposite (32 ms)
[ RUN      ] BackendTest.TestPrimDtype
[       OK ] BackendTest.TestPrimDtype (1 ms)
[ RUN      ] BackendTest.TestCompositeWithSetStates
[       OK ] BackendTest.TestCompositeWithSetStates (32 ms)
[ RUN      ] BackendTest.TestConsistencyOfCompositeWithSetStates
[       OK ] BackendTest.TestConsistencyOfCompositeWithSetStates (59 ms)
[ RUN      ] BackendTest.TestCompilerNotSupport
[       OK ] BackendTest.TestCompilerNotSupport (1 ms)
[----------] 9 tests from BackendTest (188 ms total)

[----------] 6 tests from BackendTestDebugInfo
[ RUN      ] BackendTestDebugInfo.TestCompiler
[       OK ] BackendTestDebugInfo.TestCompiler (20 ms)
[ RUN      ] BackendTestDebugInfo.TestCompilerWithStringTable
[       OK ] BackendTestDebugInfo.TestCompilerWithStringTable (20 ms)
[ RUN      ] BackendTestDebugInfo.TestExceptionStackForCompilerWithModuleHierarchy
[       OK ] BackendTestDebugInfo.TestExceptionStackForCompilerWithModuleHierarchy (21 ms)
[ RUN      ] BackendTestDebugInfo.TestExceptionStackForCompilerWithTwoLevelModuleHierarchy
[       OK ] BackendTestDebugInfo.TestExceptionStackForCompilerWithTwoLevelModuleHierarchy (21 ms)
[ RUN      ] BackendTestDebugInfo.TestExceptionStackForCompilerWithLoweredSubModule
[       OK ] BackendTestDebugInfo.TestExceptionStackForCompilerWithLoweredSubModule (21 ms)
[ RUN      ] BackendTestDebugInfo.TestExceptionStackForCompilerWithSelectiveLoweredSubModule
[       OK ] BackendTestDebugInfo.TestExceptionStackForCompilerWithSelectiveLoweredSubModule (22 ms)
[----------] 6 tests from BackendTestDebugInfo (127 ms total)

[----------] 4 tests from ClassImportTest
[ RUN      ] ClassImportTest.Basic
[       OK ] ClassImportTest.Basic (1 ms)
[ RUN      ] ClassImportTest.ScriptObject
[       OK ] ClassImportTest.ScriptObject (5 ms)
[ RUN      ] ClassImportTest.ClassDerive
[       OK ] ClassImportTest.ClassDerive (0 ms)
[ RUN      ] ClassImportTest.CustomClass
[       OK ] ClassImportTest.CustomClass (0 ms)
[----------] 4 tests from ClassImportTest (7 ms total)

[----------] 1 test from ClassParserTest
[ RUN      ] ClassParserTest.Basic
[       OK ] ClassParserTest.Basic (0 ms)
[----------] 1 test from ClassParserTest (0 ms total)

[----------] 3 tests from ClassTypeTest
[ RUN      ] ClassTypeTest.AddRemoveAttr
[       OK ] ClassTypeTest.AddRemoveAttr (0 ms)
[ RUN      ] ClassTypeTest.AddRemoveConstant
[       OK ] ClassTypeTest.AddRemoveConstant (0 ms)
[ RUN      ] ClassTypeTest.IdenticalTypesDifferentCus
[       OK ] ClassTypeTest.IdenticalTypesDifferentCus (1 ms)
[----------] 3 tests from ClassTypeTest (1 ms total)

[----------] 2 tests from TestCodeTemplate
[ RUN      ] TestCodeTemplate.Copying
[       OK ] TestCodeTemplate.Copying (0 ms)
[ RUN      ] TestCodeTemplate.Formatting
[       OK ] TestCodeTemplate.Formatting (0 ms)
[----------] 2 tests from TestCodeTemplate (0 ms total)

[----------] 13 tests from ConcatOptTest
[ RUN      ] ConcatOptTest.SimpleCommonInputsEliminationPrefix
[       OK ] ConcatOptTest.SimpleCommonInputsEliminationPrefix (25 ms)
[ RUN      ] ConcatOptTest.SimpleCommonInputsEliminationSuffix
[       OK ] ConcatOptTest.SimpleCommonInputsEliminationSuffix (21 ms)
[ RUN      ] ConcatOptTest.CommonInputsEliminationWithDifferentOrderInputs
[       OK ] ConcatOptTest.CommonInputsEliminationWithDifferentOrderInputs (21 ms)
[ RUN      ] ConcatOptTest.MoreCommonInputsElimination
[       OK ] ConcatOptTest.MoreCommonInputsElimination (44 ms)
[ RUN      ] ConcatOptTest.ExpandConcat
[       OK ] ConcatOptTest.ExpandConcat (14 ms)
[ RUN      ] ConcatOptTest.ConcatWithoutResultShape
[       OK ] ConcatOptTest.ConcatWithoutResultShape (16 ms)
[ RUN      ] ConcatOptTest.ConcatWithoutInputShape
[       OK ] ConcatOptTest.ConcatWithoutInputShape (15 ms)
[ RUN      ] ConcatOptTest.UseVariadicCat
[       OK ] ConcatOptTest.UseVariadicCat (33 ms)
[ RUN      ] ConcatOptTest.UseVariadicCatWithMultipleListUses
[       OK ] ConcatOptTest.UseVariadicCatWithMultipleListUses (13 ms)
[ RUN      ] ConcatOptTest.UseVariadicCatWithListMutationAfterCat
[       OK ] ConcatOptTest.UseVariadicCatWithListMutationAfterCat (18 ms)
[ RUN      ] ConcatOptTest.UseVariadicCatWithListMutationBeforeCat
[       OK ] ConcatOptTest.UseVariadicCatWithListMutationBeforeCat (20 ms)
[ RUN      ] ConcatOptTest.UseVariadicCatWithMultipleListMutations
[       OK ] ConcatOptTest.UseVariadicCatWithMultipleListMutations (37 ms)
[ RUN      ] ConcatOptTest.RemoveListMutationUseVariadicCatAndCommonInputsElimination
[       OK ] ConcatOptTest.RemoveListMutationUseVariadicCatAndCommonInputsElimination (23 ms)
[----------] 13 tests from ConcatOptTest (306 ms total)

[----------] 1 test from OptimizeConcatTest
[ RUN      ] OptimizeConcatTest.UseVariadicCatReplaceMultiple
[       OK ] OptimizeConcatTest.UseVariadicCatReplaceMultiple (21 ms)
[----------] 1 test from OptimizeConcatTest (21 ms total)

[----------] 3 tests from ConcatOpt
[ RUN      ] ConcatOpt.CombineConcatsSimpleCase
[       OK ] ConcatOpt.CombineConcatsSimpleCase (0 ms)
[ RUN      ] ConcatOpt.CombineConcatsLongChain
[       OK ] ConcatOpt.CombineConcatsLongChain (0 ms)
[ RUN      ] ConcatOpt.CombineConcatsMutation
[       OK ] ConcatOpt.CombineConcatsMutation (0 ms)
[----------] 3 tests from ConcatOpt (1 ms total)

[----------] 4 tests from ConstantPoolingTest
[ RUN      ] ConstantPoolingTest.Int
[       OK ] ConstantPoolingTest.Int (0 ms)
[ RUN      ] ConstantPoolingTest.PoolingAcrossBlocks
[       OK ] ConstantPoolingTest.PoolingAcrossBlocks (0 ms)
[ RUN      ] ConstantPoolingTest.PoolingDifferentDevices
[       OK ] ConstantPoolingTest.PoolingDifferentDevices (0 ms)
[ RUN      ] ConstantPoolingTest.DictConstantPooling
[       OK ] ConstantPoolingTest.DictConstantPooling (0 ms)
[----------] 4 tests from ConstantPoolingTest (1 ms total)

[----------] 1 test from CleanupPassTest
[ RUN      ] CleanupPassTest.Basic
[       OK ] CleanupPassTest.Basic (0 ms)
[----------] 1 test from CleanupPassTest (0 ms total)

[----------] 1 test from CreateAutodiffSubgraphsTest
[ RUN      ] CreateAutodiffSubgraphsTest.Basic
[       OK ] CreateAutodiffSubgraphsTest.Basic (1 ms)
[----------] 1 test from CreateAutodiffSubgraphsTest (1 ms total)

[----------] 4 tests from CustomClassTest
[ RUN      ] CustomClassTest.TorchbindIValueAPI
[       OK ] CustomClassTest.TorchbindIValueAPI (1 ms)
[ RUN      ] CustomClassTest.ScalarTypeClass
[       OK ] CustomClassTest.ScalarTypeClass (0 ms)
[ RUN      ] CustomClassTest.TestDocString
[       OK ] CustomClassTest.TestDocString (0 ms)
[ RUN      ] CustomClassTest.Serialization
[       OK ] CustomClassTest.Serialization (3 ms)
[----------] 4 tests from CustomClassTest (5 ms total)

[----------] 5 tests from CustomOperatorTest
[ RUN      ] CustomOperatorTest.InferredSchema
[       OK ] CustomOperatorTest.InferredSchema (0 ms)
[ RUN      ] CustomOperatorTest.ExplicitSchema
[       OK ] CustomOperatorTest.ExplicitSchema (0 ms)
[ RUN      ] CustomOperatorTest.ListParameters
[       OK ] CustomOperatorTest.ListParameters (0 ms)
[ RUN      ] CustomOperatorTest.ListParameters2
[       OK ] CustomOperatorTest.ListParameters2 (0 ms)
[ RUN      ] CustomOperatorTest.Aliasing
[       OK ] CustomOperatorTest.Aliasing (0 ms)
[----------] 5 tests from CustomOperatorTest (2 ms total)

[----------] 2 tests from TestCustomOperator
[ RUN      ] TestCustomOperator.OperatorGeneratorUndeclared
[       OK ] TestCustomOperator.OperatorGeneratorUndeclared (0 ms)
[ RUN      ] TestCustomOperator.OperatorGeneratorBasic
[       OK ] TestCustomOperator.OperatorGeneratorBasic (0 ms)
[----------] 2 tests from TestCustomOperator (0 ms total)

[----------] 1 test from EliminateDeadCodeTest
[ RUN      ] EliminateDeadCodeTest.Basic
[       OK ] EliminateDeadCodeTest.Basic (0 ms)
[----------] 1 test from EliminateDeadCodeTest (0 ms total)

[----------] 2 tests from FuserTest
[ RUN      ] FuserTest.FusionAliasing
[W1220 13:57:13.283488144 interface.cpp:13] Warning: torch::jit::fuser::cuda::setEnabled() is deprecated (function operator())
[       OK ] FuserTest.FusionAliasing (1 ms)
[ RUN      ] FuserTest.KernelCaching
[       OK ] FuserTest.KernelCaching (0 ms)
[----------] 2 tests from FuserTest (1 ms total)

[----------] 1 test from GraphExecutorTest
[ RUN      ] GraphExecutorTest.runAsync_executor
[       OK ] GraphExecutorTest.runAsync_executor (8 ms)
[----------] 1 test from GraphExecutorTest (8 ms total)

[----------] 5 tests from GraphIteratorTest
[ RUN      ] GraphIteratorTest.ConstantReturnGraph
[       OK ] GraphIteratorTest.ConstantReturnGraph (0 ms)
[ RUN      ] GraphIteratorTest.GraphWithParameters
[       OK ] GraphIteratorTest.GraphWithParameters (0 ms)
[ RUN      ] GraphIteratorTest.GraphWithIf
[       OK ] GraphIteratorTest.GraphWithIf (0 ms)
[ RUN      ] GraphIteratorTest.GraphWithNestedIf
[       OK ] GraphIteratorTest.GraphWithNestedIf (0 ms)
[ RUN      ] GraphIteratorTest.GraphWithLoop
[       OK ] GraphIteratorTest.GraphWithLoop (0 ms)
[----------] 5 tests from GraphIteratorTest (0 ms total)

[----------] 1 test from CSDebugInfoSerializaitionTest
[ RUN      ] CSDebugInfoSerializaitionTest.TwoSubmodules
[       OK ] CSDebugInfoSerializaitionTest.TwoSubmodules (1 ms)
[----------] 1 test from CSDebugInfoSerializaitionTest (1 ms total)

[----------] 1 test from InlinerTest
[ RUN      ] InlinerTest.Basic
[       OK ] InlinerTest.Basic (0 ms)
[----------] 1 test from InlinerTest (0 ms total)

[----------] 1 test from InterfaceTest
[ RUN      ] InterfaceTest.ModuleInterfaceSerialization
[       OK ] InterfaceTest.ModuleInterfaceSerialization (4 ms)
[----------] 1 test from InterfaceTest (4 ms total)

[----------] 4 tests from TypeCheckTest
[ RUN      ] TypeCheckTest.MatchingType
[       OK ] TypeCheckTest.MatchingType (0 ms)
[ RUN      ] TypeCheckTest.SizeMismatch
[       OK ] TypeCheckTest.SizeMismatch (0 ms)
[ RUN      ] TypeCheckTest.GradientMismatch
[       OK ] TypeCheckTest.GradientMismatch (0 ms)
[ RUN      ] TypeCheckTest.ScalarTypeMismatch
[       OK ] TypeCheckTest.ScalarTypeMismatch (0 ms)
[----------] 4 tests from TypeCheckTest (1 ms total)

[----------] 3 tests from InterpreterTest
[ RUN      ] InterpreterTest.IgnorableArgsInSchema
[       OK ] InterpreterTest.IgnorableArgsInSchema (1 ms)
[ RUN      ] InterpreterTest.IgnorableArgsInSchemaWithOut
[       OK ] InterpreterTest.IgnorableArgsInSchemaWithOut (0 ms)
[ RUN      ] InterpreterTest.runAsyncBasicTest
[       OK ] InterpreterTest.runAsyncBasicTest (5 ms)
[----------] 3 tests from InterpreterTest (7 ms total)

[----------] 1 test from EnableRethrowCaughtExceptionTest
[ RUN      ] EnableRethrowCaughtExceptionTest.EnableRethrowCaughtExceptionTestRethrowsCaughtException
[       OK ] EnableRethrowCaughtExceptionTest.EnableRethrowCaughtExceptionTestRethrowsCaughtException (0 ms)
[----------] 1 test from EnableRethrowCaughtExceptionTest (0 ms total)

[----------] 4 tests from IRTest
[ RUN      ] IRTest.Attributes
[       OK ] IRTest.Attributes (0 ms)
[ RUN      ] IRTest.Blocks
[       OK ] IRTest.Blocks (0 ms)
[ RUN      ] IRTest.CommonAncestor
[       OK ] IRTest.CommonAncestor (0 ms)
[ RUN      ] IRTest.OperatorMap
[       OK ] IRTest.OperatorMap (0 ms)
[----------] 4 tests from IRTest (1 ms total)

[----------] 21 tests from IRParserTest
[ RUN      ] IRParserTest.Basic
[       OK ] IRParserTest.Basic (0 ms)
[ RUN      ] IRParserTest.NestedBlock
[       OK ] IRParserTest.NestedBlock (0 ms)
[ RUN      ] IRParserTest.If
[       OK ] IRParserTest.If (0 ms)
[ RUN      ] IRParserTest.If2
[       OK ] IRParserTest.If2 (0 ms)
[ RUN      ] IRParserTest.InferredTypeIsTensor
[       OK ] IRParserTest.InferredTypeIsTensor (0 ms)
[ RUN      ] IRParserTest.ValueReuse
[       OK ] IRParserTest.ValueReuse (0 ms)
[ RUN      ] IRParserTest.Attributes
[       OK ] IRParserTest.Attributes (0 ms)
[ RUN      ] IRParserTest.OptionalTypes
[       OK ] IRParserTest.OptionalTypes (0 ms)
[ RUN      ] IRParserTest.StarTensor
[       OK ] IRParserTest.StarTensor (0 ms)
[ RUN      ] IRParserTest.UnshapedTensor
[       OK ] IRParserTest.UnshapedTensor (0 ms)
[ RUN      ] IRParserTest.ShapedTensor
[       OK ] IRParserTest.ShapedTensor (0 ms)
[ RUN      ] IRParserTest.NestedContrainer
[       OK ] IRParserTest.NestedContrainer (0 ms)
[ RUN      ] IRParserTest.MalformedShapeAnnotation
[       OK ] IRParserTest.MalformedShapeAnnotation (0 ms)
[ RUN      ] IRParserTest.FileCheck
[       OK ] IRParserTest.FileCheck (0 ms)
[ RUN      ] IRParserTest.Strides
[       OK ] IRParserTest.Strides (0 ms)
[ RUN      ] IRParserTest.MalformedStrides
[       OK ] IRParserTest.MalformedStrides (0 ms)
[ RUN      ] IRParserTest.TensorShapes
[       OK ] IRParserTest.TensorShapes (0 ms)
[ RUN      ] IRParserTest.DeviceAndRequiresGradTensors
[       OK ] IRParserTest.DeviceAndRequiresGradTensors (0 ms)
[ RUN      ] IRParserTest.ListConstant
[       OK ] IRParserTest.ListConstant (0 ms)
[ RUN      ] IRParserTest.PartialStarTensor
[       OK ] IRParserTest.PartialStarTensor (0 ms)
[ RUN      ] IRParserTest.ComplexTensorAttributes
[       OK ] IRParserTest.ComplexTensorAttributes (0 ms)
[----------] 21 tests from IRParserTest (2 ms total)

[----------] 2 tests from JitTypeTest
[ RUN      ] JitTypeTest.IsComplete
[       OK ] JitTypeTest.IsComplete (0 ms)
[ RUN      ] JitTypeTest.UnifyTypes
[       OK ] JitTypeTest.UnifyTypes (0 ms)
[----------] 2 tests from JitTypeTest (0 ms total)

[----------] 5 tests from LexerTest
[ RUN      ] LexerTest.AllTokens
[       OK ] LexerTest.AllTokens (0 ms)
[ RUN      ] LexerTest.SlightlyOffIsNot
[       OK ] LexerTest.SlightlyOffIsNot (0 ms)
[ RUN      ] LexerTest.SlightlyOffNotIn
[       OK ] LexerTest.SlightlyOffNotIn (0 ms)
[ RUN      ] LexerTest.IsNoteBug
[       OK ] LexerTest.IsNoteBug (0 ms)
[ RUN      ] LexerTest.NotInpBug
[       OK ] LexerTest.NotInpBug (0 ms)
[----------] 5 tests from LexerTest (0 ms total)

[----------] 42 tests from LiteInterpreterTest
[ RUN      ] LiteInterpreterTest.UpsampleNearest2d
[       OK ] LiteInterpreterTest.UpsampleNearest2d (4 ms)
[ RUN      ] LiteInterpreterTest.CheckAttrAccess
[       OK ] LiteInterpreterTest.CheckAttrAccess (0 ms)
[ RUN      ] LiteInterpreterTest.MethodInvocation
[       OK ] LiteInterpreterTest.MethodInvocation (7 ms)
[ RUN      ] LiteInterpreterTest.Conv
[       OK ] LiteInterpreterTest.Conv (4 ms)
[ RUN      ] LiteInterpreterTest.Inline
[       OK ] LiteInterpreterTest.Inline (2 ms)
[ RUN      ] LiteInterpreterTest.Tuple
[       OK ] LiteInterpreterTest.Tuple (1 ms)
[ RUN      ] LiteInterpreterTest.AtenFormat
[       OK ] LiteInterpreterTest.AtenFormat (1 ms)
[ RUN      ] LiteInterpreterTest.PrimDevice
[       OK ] LiteInterpreterTest.PrimDevice (0 ms)
[ RUN      ] LiteInterpreterTest.Dict
[       OK ] LiteInterpreterTest.Dict (1 ms)
[ RUN      ] LiteInterpreterTest.List
[       OK ] LiteInterpreterTest.List (2 ms)
[ RUN      ] LiteInterpreterTest.PrimOverload
[       OK ] LiteInterpreterTest.PrimOverload (0 ms)
[ RUN      ] LiteInterpreterTest.Prim
[       OK ] LiteInterpreterTest.Prim (1 ms)
[ RUN      ] LiteInterpreterTest.PrimScalar
[       OK ] LiteInterpreterTest.PrimScalar (1 ms)
[ RUN      ] LiteInterpreterTest.LoadOrigJit
[       OK ] LiteInterpreterTest.LoadOrigJit (4 ms)
[ RUN      ] LiteInterpreterTest.WrongMethodName
[       OK ] LiteInterpreterTest.WrongMethodName (2 ms)
[ RUN      ] LiteInterpreterTest.SetState
[       OK ] LiteInterpreterTest.SetState (7 ms)
[ RUN      ] LiteInterpreterTest.BuiltinClass
[       OK ] LiteInterpreterTest.BuiltinClass (2 ms)
[ RUN      ] LiteInterpreterTest.BuiltinFunction
[       OK ] LiteInterpreterTest.BuiltinFunction (0 ms)
[ RUN      ] LiteInterpreterTest.GetRuntimeByteCodeVersion
[       OK ] LiteInterpreterTest.GetRuntimeByteCodeVersion (0 ms)
[ RUN      ] LiteInterpreterTest.GetRuntimeOperatorsVersion
[       OK ] LiteInterpreterTest.GetRuntimeOperatorsVersion (0 ms)
[ RUN      ] LiteInterpreterTest.GetByteCodeVersion
[       OK ] LiteInterpreterTest.GetByteCodeVersion (0 ms)
[ RUN      ] LiteInterpreterTest.GetContainTypes
[       OK ] LiteInterpreterTest.GetContainTypes (0 ms)
[ RUN      ] LiteInterpreterTest.BackPortByteCodeModelAllVersions
[       OK ] LiteInterpreterTest.BackPortByteCodeModelAllVersions (117 ms)
[ RUN      ] LiteInterpreterTest.GetRuntimeOpsAndInfo
[       OK ] LiteInterpreterTest.GetRuntimeOpsAndInfo (19 ms)
[ RUN      ] LiteInterpreterTest.isCompatibleSuccess
[       OK ] LiteInterpreterTest.isCompatibleSuccess (21 ms)
[ RUN      ] LiteInterpreterTest.isCompatibleFail
[       OK ] LiteInterpreterTest.isCompatibleFail (42 ms)
[ RUN      ] LiteInterpreterTest.Eval
[       OK ] LiteInterpreterTest.Eval (2 ms)
[ RUN      ] LiteInterpreterTest.FindWrongMethodName
[       OK ] LiteInterpreterTest.FindWrongMethodName (1 ms)
[ RUN      ] LiteInterpreterTest.FindAndRunMethod
[       OK ] LiteInterpreterTest.FindAndRunMethod (1 ms)
[ RUN      ] LiteInterpreterTest.RunMethodVariadic
[       OK ] LiteInterpreterTest.RunMethodVariadic (1 ms)
[ RUN      ] LiteInterpreterTest.DuplicateSetState
[       OK ] LiteInterpreterTest.DuplicateSetState (2 ms)
[ RUN      ] LiteInterpreterTest.ExtraFiles
[       OK ] LiteInterpreterTest.ExtraFiles (1 ms)
[ RUN      ] LiteInterpreterTest.OpNameExportFetchRootOperators
[       OK ] LiteInterpreterTest.OpNameExportFetchRootOperators (2 ms)
[ RUN      ] LiteInterpreterTest.DefaultArgsConv
[       OK ] LiteInterpreterTest.DefaultArgsConv (2 ms)
[ RUN      ] LiteInterpreterTest.DefaultArgsPinv
[       OK ] LiteInterpreterTest.DefaultArgsPinv (10 ms)
[ RUN      ] LiteInterpreterTest.DefaultArgsTensorinvSpecifyDefault
[       OK ] LiteInterpreterTest.DefaultArgsTensorinvSpecifyDefault (2 ms)
[ RUN      ] LiteInterpreterTest.DefaultArgsPinvWithOutArg
[       OK ] LiteInterpreterTest.DefaultArgsPinvWithOutArg (4 ms)
[ RUN      ] LiteInterpreterTest.DefaultArgsWithOutArg
[       OK ] LiteInterpreterTest.DefaultArgsWithOutArg (1 ms)
[ RUN      ] LiteInterpreterTest.TestExceptionStackWithTwoLevelModuleHierarchy
[       OK ] LiteInterpreterTest.TestExceptionStackWithTwoLevelModuleHierarchy (9 ms)
[ RUN      ] LiteInterpreterTest.OperatorCacheDifferentiatesDefaultArgs
[       OK ] LiteInterpreterTest.OperatorCacheDifferentiatesDefaultArgs (9 ms)
[ RUN      ] LiteInterpreterTest.OperatorSize1
[       OK ] LiteInterpreterTest.OperatorSize1 (1 ms)
[ RUN      ] LiteInterpreterTest.OperatorTest2
[       OK ] LiteInterpreterTest.OperatorTest2 (4 ms)
[----------] 42 tests from LiteInterpreterTest (308 ms total)

[----------] 3 tests from RunTimeTest
[ RUN      ] RunTimeTest.ParseBytecode
[       OK ] RunTimeTest.ParseBytecode (0 ms)
[ RUN      ] RunTimeTest.ParseOperator
[       OK ] RunTimeTest.ParseOperator (0 ms)
[ RUN      ] RunTimeTest.RuntimeCall
[       OK ] RunTimeTest.RuntimeCall (0 ms)
[----------] 3 tests from RunTimeTest (0 ms total)

[----------] 11 tests from LiteInterpreterUpgraderTest
[ RUN      ] LiteInterpreterUpgraderTest.DivTensorV2
[       OK ] LiteInterpreterUpgraderTest.DivTensorV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivTensorOutV2
[       OK ] LiteInterpreterUpgraderTest.DivTensorOutV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivTensorInplaceV2
[       OK ] LiteInterpreterUpgraderTest.DivTensorInplaceV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarFloatV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarFloatV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarReciprocalFloatV2
expect output:  0.5000
[ CPUFloatType{1} ]actual output:  0.5000
[ CPUFloatType{1} ][       OK ] LiteInterpreterUpgraderTest.DivScalarReciprocalFloatV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarReciprocalIntV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarReciprocalIntV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarScalarV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarScalarV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarIntV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarIntV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarInplaceFloatV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarInplaceFloatV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.DivScalarInplaceIntV2
[       OK ] LiteInterpreterUpgraderTest.DivScalarInplaceIntV2 (0 ms)
[ RUN      ] LiteInterpreterUpgraderTest.Upgrader
[       OK ] LiteInterpreterUpgraderTest.Upgrader (0 ms)
[----------] 11 tests from LiteInterpreterUpgraderTest (3 ms total)

[----------] 29 tests from LiteInterpreterDirectTest
[ RUN      ] LiteInterpreterDirectTest.UpsampleNearest2d
[       OK ] LiteInterpreterDirectTest.UpsampleNearest2d (3 ms)
[ RUN      ] LiteInterpreterDirectTest.CheckAttrAccess
[       OK ] LiteInterpreterDirectTest.CheckAttrAccess (0 ms)
[ RUN      ] LiteInterpreterDirectTest.MethodInvocation
hello 
hello 3
hello 
hello 3
hello 
hello 3
[       OK ] LiteInterpreterDirectTest.MethodInvocation (5 ms)
[ RUN      ] LiteInterpreterDirectTest.Conv
[       OK ] LiteInterpreterDirectTest.Conv (2 ms)
[ RUN      ] LiteInterpreterDirectTest.Inline
[       OK ] LiteInterpreterDirectTest.Inline (1 ms)
[ RUN      ] LiteInterpreterDirectTest.Tuple
[       OK ] LiteInterpreterDirectTest.Tuple (0 ms)
[ RUN      ] LiteInterpreterDirectTest.Dict
[       OK ] LiteInterpreterDirectTest.Dict (0 ms)
[ RUN      ] LiteInterpreterDirectTest.Prim
[       OK ] LiteInterpreterDirectTest.Prim (0 ms)
[ RUN      ] LiteInterpreterDirectTest.PrimScalar
[       OK ] LiteInterpreterDirectTest.PrimScalar (0 ms)
[ RUN      ] LiteInterpreterDirectTest.WrongMethodName
[       OK ] LiteInterpreterDirectTest.WrongMethodName (1 ms)
[ RUN      ] LiteInterpreterDirectTest.SetState
[       OK ] LiteInterpreterDirectTest.SetState (5 ms)
[ RUN      ] LiteInterpreterDirectTest.BuiltinFunction
[       OK ] LiteInterpreterDirectTest.BuiltinFunction (0 ms)
[ RUN      ] LiteInterpreterDirectTest.GetRuntimeByteCodeVersion
[       OK ] LiteInterpreterDirectTest.GetRuntimeByteCodeVersion (0 ms)
[ RUN      ] LiteInterpreterDirectTest.GetRuntimeOperatorsVersion
[       OK ] LiteInterpreterDirectTest.GetRuntimeOperatorsVersion (0 ms)
[ RUN      ] LiteInterpreterDirectTest.GetByteCodeVersion
[       OK ] LiteInterpreterDirectTest.GetByteCodeVersion (0 ms)
[ RUN      ] LiteInterpreterDirectTest.GetRuntimeOpsAndInfo
[       OK ] LiteInterpreterDirectTest.GetRuntimeOpsAndInfo (19 ms)
[ RUN      ] LiteInterpreterDirectTest.Eval
[       OK ] LiteInterpreterDirectTest.Eval (1 ms)
[ RUN      ] LiteInterpreterDirectTest.FindWrongMethodName
[       OK ] LiteInterpreterDirectTest.FindWrongMethodName (0 ms)
[ RUN      ] LiteInterpreterDirectTest.FindAndRunMethod
[       OK ] LiteInterpreterDirectTest.FindAndRunMethod (1 ms)
[ RUN      ] LiteInterpreterDirectTest.RunMethodVariadic
[       OK ] LiteInterpreterDirectTest.RunMethodVariadic (1 ms)
[ RUN      ] LiteInterpreterDirectTest.DuplicateSetState
[       OK ] LiteInterpreterDirectTest.DuplicateSetState (1 ms)
[ RUN      ] LiteInterpreterDirectTest.OpNameExportFetchRootOperators
[       OK ] LiteInterpreterDirectTest.OpNameExportFetchRootOperators (1 ms)
[ RUN      ] LiteInterpreterDirectTest.DefaultArgsConv
[       OK ] LiteInterpreterDirectTest.DefaultArgsConv (2 ms)
[ RUN      ] LiteInterpreterDirectTest.DefaultArgsPinv
[       OK ] LiteInterpreterDirectTest.DefaultArgsPinv (8 ms)
[ RUN      ] LiteInterpreterDirectTest.DefaultArgsTensorinvSpecifyDefault
[       OK ] LiteInterpreterDirectTest.DefaultArgsTensorinvSpecifyDefault (1 ms)
[ RUN      ] LiteInterpreterDirectTest.DefaultArgsPinvWithOutArg
[       OK ] LiteInterpreterDirectTest.DefaultArgsPinvWithOutArg (4 ms)
[ RUN      ] LiteInterpreterDirectTest.DefaultArgsWithOutArg
[       OK ] LiteInterpreterDirectTest.DefaultArgsWithOutArg (1 ms)
[ RUN      ] LiteInterpreterDirectTest.TestExceptionStackWithTwoLevelModuleHierarchy
[       OK ] LiteInterpreterDirectTest.TestExceptionStackWithTwoLevelModuleHierarchy (8 ms)
[ RUN      ] LiteInterpreterDirectTest.OperatorCacheDifferentiatesDefaultArgs
[       OK ] LiteInterpreterDirectTest.OperatorCacheDifferentiatesDefaultArgs (6 ms)
[----------] 29 tests from LiteInterpreterDirectTest (83 ms total)

[----------] 7 tests from LiteTrainerTest
[ RUN      ] LiteTrainerTest.Params
[       OK ] LiteTrainerTest.Params (23 ms)
[ RUN      ] LiteTrainerTest.SGD
[       OK ] LiteTrainerTest.SGD (22 ms)
[ RUN      ] LiteTrainerTest.SequentialSampler
[       OK ] LiteTrainerTest.SequentialSampler (0 ms)
[ RUN      ] LiteTrainerTest.RandomSamplerReturnsIndicesInCorrectRange
[       OK ] LiteTrainerTest.RandomSamplerReturnsIndicesInCorrectRange (0 ms)
[ RUN      ] LiteTrainerTest.RandomSamplerReturnsLessValuesForLastBatch
[       OK ] LiteTrainerTest.RandomSamplerReturnsLessValuesForLastBatch (0 ms)
[ RUN      ] LiteTrainerTest.RandomSamplerResetsWell
[       OK ] LiteTrainerTest.RandomSamplerResetsWell (0 ms)
[ RUN      ] LiteTrainerTest.RandomSamplerResetsWithNewSizeWell
[       OK ] LiteTrainerTest.RandomSamplerResetsWithNewSizeWell (0 ms)
[----------] 7 tests from LiteTrainerTest (46 ms total)

[----------] 7 tests from MobileTest
[ RUN      ] MobileTest.SaveLoadParametersEmpty
[       OK ] MobileTest.SaveLoadParametersEmpty (1 ms)
[ RUN      ] MobileTest.SaveParametersDefaultsToZip
[       OK ] MobileTest.SaveParametersDefaultsToZip (0 ms)
[ RUN      ] MobileTest.SaveParametersCanUseFlatbuffer
[       OK ] MobileTest.SaveParametersCanUseFlatbuffer (0 ms)
[ RUN      ] MobileTest.SaveLoadParametersUsingFlatbuffers
[       OK ] MobileTest.SaveLoadParametersUsingFlatbuffers (0 ms)
[ RUN      ] MobileTest.LoadParametersUnexpectedFormatShouldThrow
[       OK ] MobileTest.LoadParametersUnexpectedFormatShouldThrow (0 ms)
[ RUN      ] MobileTest.LoadParametersEmptyDataShouldThrow
[       OK ] MobileTest.LoadParametersEmptyDataShouldThrow (0 ms)
[ RUN      ] MobileTest.LoadParametersMalformedFlatbuffer
[       OK ] MobileTest.LoadParametersMalformedFlatbuffer (2 ms)
[----------] 7 tests from MobileTest (4 ms total)

[----------] 1 test from MemoryDAGTest
[ RUN      ] MemoryDAGTest.Basic
[       OK ] MemoryDAGTest.Basic (0 ms)
[----------] 1 test from MemoryDAGTest (0 ms total)

[----------] 1 test from InternedStringsTest
[ RUN      ] InternedStringsTest.Basic
[       OK ] InternedStringsTest.Basic (0 ms)
[----------] 1 test from InternedStringsTest (0 ms total)

[----------] 1 test from FromQualStringTest
[ RUN      ] FromQualStringTest.Basic
[       OK ] FromQualStringTest.Basic (0 ms)
[----------] 1 test from FromQualStringTest (0 ms total)

[----------] 1 test from THNNConvTest
[ RUN      ] THNNConvTest.Basic
[       OK ] THNNConvTest.Basic (3 ms)
[----------] 1 test from THNNConvTest (3 ms total)

[----------] 1 test from ATenNativeBatchNormTest
[ RUN      ] ATenNativeBatchNormTest.Basic
[       OK ] ATenNativeBatchNormTest.Basic (2 ms)
[----------] 1 test from ATenNativeBatchNormTest (2 ms total)

[----------] 2 tests from CustomFusionTest
[ RUN      ] CustomFusionTest.Basic
[       OK ] CustomFusionTest.Basic (0 ms)
[ RUN      ] CustomFusionTest.NestedBlocks
[       OK ] CustomFusionTest.NestedBlocks (0 ms)
[----------] 2 tests from CustomFusionTest (0 ms total)

[----------] 1 test from ControlFlowTest
[ RUN      ] ControlFlowTest.Basic
[       OK ] ControlFlowTest.Basic (2 ms)
[----------] 1 test from ControlFlowTest (2 ms total)

[----------] 1 test from ProtoTest
[ RUN      ] ProtoTest.Basic
[       OK ] ProtoTest.Basic (0 ms)
[----------] 1 test from ProtoTest (0 ms total)

[----------] 9 tests from SchemaParserTest
[ RUN      ] SchemaParserTest.NestedArrays
[       OK ] SchemaParserTest.NestedArrays (0 ms)
[ RUN      ] SchemaParserTest.OutVariant
[       OK ] SchemaParserTest.OutVariant (0 ms)
[ RUN      ] SchemaParserTest.NamedReturns
[       OK ] SchemaParserTest.NamedReturns (0 ms)
[ RUN      ] SchemaParserTest.Futures
[       OK ] SchemaParserTest.Futures (0 ms)
[ RUN      ] SchemaParserTest.AnnotatedAliasSets
[       OK ] SchemaParserTest.AnnotatedAliasSets (0 ms)
[ RUN      ] SchemaParserTest.TensorListAnnotatedAliasSets
[       OK ] SchemaParserTest.TensorListAnnotatedAliasSets (0 ms)
[ RUN      ] SchemaParserTest.AnnotatedAliasWithoutBeforeSet
[       OK ] SchemaParserTest.AnnotatedAliasWithoutBeforeSet (0 ms)
[ RUN      ] SchemaParserTest.BeforeAfterSets
[       OK ] SchemaParserTest.BeforeAfterSets (0 ms)
[ RUN      ] SchemaParserTest.BeforeAfterSets2
[       OK ] SchemaParserTest.BeforeAfterSets2 (0 ms)
[----------] 9 tests from SchemaParserTest (0 ms total)

[----------] 2 tests from TopologicalIndexTest
[ RUN      ] TopologicalIndexTest.Basic
[       OK ] TopologicalIndexTest.Basic (0 ms)
[ RUN      ] TopologicalIndexTest.Reindex
[       OK ] TopologicalIndexTest.Reindex (0 ms)
[----------] 2 tests from TopologicalIndexTest (0 ms total)

[----------] 7 tests from RecordFunctionTest
[ RUN      ] RecordFunctionTest.TracedTestInputsOutputs
[       OK ] RecordFunctionTest.TracedTestInputsOutputs (1 ms)
[ RUN      ] RecordFunctionTest.SampledCallbacks
[       OK ] RecordFunctionTest.SampledCallbacks (21 ms)
[ RUN      ] RecordFunctionTest.RecordFunctionGuard
[       OK ] RecordFunctionTest.RecordFunctionGuard (0 ms)
[ RUN      ] RecordFunctionTest.Callbacks
[       OK ] RecordFunctionTest.Callbacks (0 ms)
[ RUN      ] RecordFunctionTest.ShouldRun
[       OK ] RecordFunctionTest.ShouldRun (0 ms)
[ RUN      ] RecordFunctionTest.Basic
[       OK ] RecordFunctionTest.Basic (0 ms)
[ RUN      ] RecordFunctionTest.OperatorNameOverload
[       OK ] RecordFunctionTest.OperatorNameOverload (0 ms)
[----------] 7 tests from RecordFunctionTest (24 ms total)

[----------] 1 test from ThreadLocalDebugInfoTest
[ RUN      ] ThreadLocalDebugInfoTest.Basic
[       OK ] ThreadLocalDebugInfoTest.Basic (0 ms)
[----------] 1 test from ThreadLocalDebugInfoTest (0 ms total)

[----------] 1 test from TestSymIntArrayRef
[ RUN      ] TestSymIntArrayRef.BasicConversion
[       OK ] TestSymIntArrayRef.BasicConversion (0 ms)
[----------] 1 test from TestSymIntArrayRef (0 ms total)

[----------] 3 tests from TestSymInt
[ RUN      ] TestSymInt.NarrowCopyWithSymbolicInt
[       OK ] TestSymInt.NarrowCopyWithSymbolicInt (0 ms)
[ RUN      ] TestSymInt.NarrowCopy
[       OK ] TestSymInt.NarrowCopy (0 ms)
[ RUN      ] TestSymInt.AddSymbolicInt
[       OK ] TestSymInt.AddSymbolicInt (0 ms)
[----------] 3 tests from TestSymInt (0 ms total)

[----------] 1 test from FallbackGraphsTest
[ RUN      ] FallbackGraphsTest.Basic
[       OK ] FallbackGraphsTest.Basic (2 ms)
[----------] 1 test from FallbackGraphsTest (2 ms total)

[----------] 1 test from NoneSchemaMatchTest
[ RUN      ] NoneSchemaMatchTest.Basic
[       OK ] NoneSchemaMatchTest.Basic (0 ms)
[----------] 1 test from NoneSchemaMatchTest (0 ms total)

[----------] 1 test from PassManagementTest
[ RUN      ] PassManagementTest.Basic
[       OK ] PassManagementTest.Basic (0 ms)
[----------] 1 test from PassManagementTest (0 ms total)

[----------] 5 tests from LoopPeelerTest
[ RUN      ] LoopPeelerTest.NoInductionVariableUse
[       OK ] LoopPeelerTest.NoInductionVariableUse (0 ms)
[ RUN      ] LoopPeelerTest.YesInductionVariableUse
[       OK ] LoopPeelerTest.YesInductionVariableUse (0 ms)
[ RUN      ] LoopPeelerTest.LoopWithTerminationCondition
[       OK ] LoopPeelerTest.LoopWithTerminationCondition (1 ms)
[ RUN      ] LoopPeelerTest.SimpleNestedLoops
[       OK ] LoopPeelerTest.SimpleNestedLoops (1 ms)
[ RUN      ] LoopPeelerTest.SimpleNestedLoops2
[       OK ] LoopPeelerTest.SimpleNestedLoops2 (2 ms)
[----------] 5 tests from LoopPeelerTest (7 ms total)

[----------] 1 test from JitTracing
[ RUN      ] JitTracing.Basic
[       OK ] JitTracing.Basic (174 ms)
[----------] 1 test from JitTracing (174 ms total)

[----------] 1 test from InsertAndEliminateRedundantGuardsTest
[ RUN      ] InsertAndEliminateRedundantGuardsTest.Basic
[       OK ] InsertAndEliminateRedundantGuardsTest.Basic (1 ms)
[----------] 1 test from InsertAndEliminateRedundantGuardsTest (1 ms total)

[----------] 1 test from InsertBailOutsTest
[ RUN      ] InsertBailOutsTest.Basic
[       OK ] InsertBailOutsTest.Basic (2 ms)
[----------] 1 test from InsertBailOutsTest (2 ms total)

[----------] 2 tests from ProfilerTest
[ RUN      ] ProfilerTest.Basic
[       OK ] ProfilerTest.Basic (163 ms)
[ RUN      ] ProfilerTest.OptionalProfiling
[       OK ] ProfilerTest.OptionalProfiling (0 ms)
[----------] 2 tests from ProfilerTest (163 ms total)

[----------] 2 tests from CallStackTest
[ RUN      ] CallStackTest.Basic
[       OK ] CallStackTest.Basic (1 ms)
[ RUN      ] CallStackTest.Caching
[       OK ] CallStackTest.Caching (1 ms)
[----------] 2 tests from CallStackTest (2 ms total)

[----------] 2 tests from InlinedCallStackTest
[ RUN      ] InlinedCallStackTest.BlockAnnotation
[       OK ] InlinedCallStackTest.BlockAnnotation (1 ms)
[ RUN      ] InlinedCallStackTest.SelfCallMethods
[       OK ] InlinedCallStackTest.SelfCallMethods (2 ms)
[----------] 2 tests from InlinedCallStackTest (4 ms total)

[----------] 1 test from AutogradSymbolsTest
[ RUN      ] AutogradSymbolsTest.Basic
[       OK ] AutogradSymbolsTest.Basic (0 ms)
[----------] 1 test from AutogradSymbolsTest (0 ms total)

[----------] 1 test from DefaultArgTypeHintingTest
[ RUN      ] DefaultArgTypeHintingTest.Basic
[       OK ] DefaultArgTypeHintingTest.Basic (0 ms)
[----------] 1 test from DefaultArgTypeHintingTest (0 ms total)

[----------] 5 tests from FuturesTest
[ RUN      ] FuturesTest.Basic
[       OK ] FuturesTest.Basic (0 ms)
[ RUN      ] FuturesTest.Error
[       OK ] FuturesTest.Error (1 ms)
[ RUN      ] FuturesTest.Then
[       OK ] FuturesTest.Then (0 ms)
[ RUN      ] FuturesTest.CollectAll
[       OK ] FuturesTest.CollectAll (0 ms)
[ RUN      ] FuturesTest.CollectAny
[       OK ] FuturesTest.CollectAny (0 ms)
[----------] 5 tests from FuturesTest (1 ms total)

[----------] 1 test from FutureTest
[ RUN      ] FutureTest.SparseTensor
WARNING: All log messages before absl::InitializeLog() is called are written to STDERR
I0000 00:00:1797775034.725572     627 test_misc.cpp:2429] CUDA not available, skipping test
[       OK ] FutureTest.SparseTensor (0 ms)
[----------] 1 test from FutureTest (0 ms total)

[----------] 1 test from TLSFutureCallbacksTest
[ RUN      ] TLSFutureCallbacksTest.Basic
[       OK ] TLSFutureCallbacksTest.Basic (0 ms)
[----------] 1 test from TLSFutureCallbacksTest (0 ms total)

[----------] 1 test from ProfilerDisableInCallbackTest
[ RUN      ] ProfilerDisableInCallbackTest.Basic
[       OK ] ProfilerDisableInCallbackTest.Basic (0 ms)
[----------] 1 test from ProfilerDisableInCallbackTest (0 ms total)

[----------] 2 tests from RecordDebugHandles
[ RUN      ] RecordDebugHandles.Basic
/home/abuild/rpmbuild/BUILD/python-torch-ruyiai-2.15.0_a0+git20260921.6d667e1-build/pytorch-6d667e1e03a30da647baea22b06ad3564019d002/test/cpp/jit/test_misc.cpp:2712: Skipped
Test is flaky and sometimes hangs on CI. 

[  SKIPPED ] RecordDebugHandles.Basic (0 ms)
[ RUN      ] RecordDebugHandles.ScopedCallbacks
[       OK ] RecordDebugHandles.ScopedCallbacks (6 ms)
[----------] 2 tests from RecordDebugHandles (6 ms total)

[----------] 1 test from IValueKWargsTest
[ RUN      ] IValueKWargsTest.Basic
[       OK ] IValueKWargsTest.Basic (1 ms)
[----------] 1 test from IValueKWargsTest (1 ms total)

[----------] 1 test from ComputeFlopsTest
[ RUN      ] ComputeFlopsTest.Basic
[W1220 13:57:14.169511643 util.cpp:842] Warning: Failed to compute flops for op aten::conv2d because both input and weight must be size 4. (function computeFlops)
[W1220 13:57:14.169533184 util.cpp:857] Warning: Failed to compute flops for op aten::conv2d because stride must be size 2 and cannot be 0. (function computeFlops)
[W1220 13:57:14.169544433 util.cpp:813] Warning: Calculating flops for aten::conv2d requires groups, padding, stride, dilation, input_size, and weight_size in saved arguments. (function computeFlops)
[W1220 13:57:14.169565266 util.cpp:883] Warning: Calculating flops for aten::mm requires mat1_size and mat2_size in saved arguments. (function computeFlops)
[       OK ] ComputeFlopsTest.Basic (0 ms)
[----------] 1 test from ComputeFlopsTest (0 ms total)

[----------] 1 test from TestConstant
[ RUN      ] TestConstant.TensorGrad
[       OK ] TestConstant.TensorGrad (0 ms)
[----------] 1 test from TestConstant (0 ms total)

[----------] 1 test from TestMutation
[ RUN      ] TestMutation.Basic
[       OK ] TestMutation.Basic (0 ms)
[----------] 1 test from TestMutation (0 ms total)

[----------] 1 test from TestInplaceToFunctionalActivation
[ RUN      ] TestInplaceToFunctionalActivation.Basic
[       OK ] TestInplaceToFunctionalActivation.Basic (0 ms)
[----------] 1 test from TestInplaceToFunctionalActivation (0 ms total)

[----------] 1 test from TestRegisterShapeOp
[ RUN      ] TestRegisterShapeOp.Basic
[       OK ] TestRegisterShapeOp.Basic (420 ms)
[----------] 1 test from TestRegisterShapeOp (420 ms total)

[----------] 1 test from TestFunctionalToInplaceActivation
[ RUN      ] TestFunctionalToInplaceActivation.Basic
[       OK ] TestFunctionalToInplaceActivation.Basic (0 ms)
[----------] 1 test from TestFunctionalToInplaceActivation (0 ms total)

[----------] 2 tests from TestFunctionExecutor
[ RUN      ] TestFunctionExecutor.SimpleExecutorTest
[       OK ] TestFunctionExecutor.SimpleExecutorTest (1 ms)
[ RUN      ] TestFunctionExecutor.RunDecompositionTest
[       OK ] TestFunctionExecutor.RunDecompositionTest (7 ms)
[----------] 2 tests from TestFunctionExecutor (8 ms total)

[----------] 1 test from TestShapeGraphLinting
[ RUN      ] TestShapeGraphLinting.Basic
[       OK ] TestShapeGraphLinting.Basic (2 ms)
[----------] 1 test from TestShapeGraphLinting (2 ms total)

[----------] 1 test from Composed
[ RUN      ] Composed.ComposedOp
[       OK ] Composed.ComposedOp (0 ms)
[----------] 1 test from Composed (0 ms total)

[----------] 1 test from ConstantPropagation
[ RUN      ] ConstantPropagation.CustomClassesCanBePropagated
[       OK ] ConstantPropagation.CustomClassesCanBePropagated (0 ms)
[----------] 1 test from ConstantPropagation (0 ms total)

[----------] 19 tests from MobileTypeParserTest
[ RUN      ] MobileTypeParserTest.Int
[       OK ] MobileTypeParserTest.Int (0 ms)
[ RUN      ] MobileTypeParserTest.NestedContainersAnnotationStr
[       OK ] MobileTypeParserTest.NestedContainersAnnotationStr (0 ms)
[ RUN      ] MobileTypeParserTest.TorchBindClass
[       OK ] MobileTypeParserTest.TorchBindClass (0 ms)
[ RUN      ] MobileTypeParserTest.ListOfTorchBindClass
[       OK ] MobileTypeParserTest.ListOfTorchBindClass (0 ms)
[ RUN      ] MobileTypeParserTest.NestedContainersAnnotationStrWithSpaces
[       OK ] MobileTypeParserTest.NestedContainersAnnotationStrWithSpaces (0 ms)
[ RUN      ] MobileTypeParserTest.NamedTuple
[       OK ] MobileTypeParserTest.NamedTuple (0 ms)
[ RUN      ] MobileTypeParserTest.DictNestedNamedTupleTypeList
[       OK ] MobileTypeParserTest.DictNestedNamedTupleTypeList (0 ms)
[ RUN      ] MobileTypeParserTest.NamedTupleNestedNamedTupleTypeList
[       OK ] MobileTypeParserTest.NamedTupleNestedNamedTupleTypeList (0 ms)
[ RUN      ] MobileTypeParserTest.NamedTupleNestedNamedTuple
[       OK ] MobileTypeParserTest.NamedTupleNestedNamedTuple (0 ms)
[ RUN      ] MobileTypeParserTest.Empty
[       OK ] MobileTypeParserTest.Empty (0 ms)
[ RUN      ] MobileTypeParserTest.TypoRaises
[       OK ] MobileTypeParserTest.TypoRaises (0 ms)
[ RUN      ] MobileTypeParserTest.MismatchBracketRaises
[       OK ] MobileTypeParserTest.MismatchBracketRaises (0 ms)
[ RUN      ] MobileTypeParserTest.MismatchBracketRaises2
[       OK ] MobileTypeParserTest.MismatchBracketRaises2 (0 ms)
[ RUN      ] MobileTypeParserTest.DictWithoutValueRaises
[       OK ] MobileTypeParserTest.DictWithoutValueRaises (0 ms)
[ RUN      ] MobileTypeParserTest.ListArgCountMismatchRaises
[       OK ] MobileTypeParserTest.ListArgCountMismatchRaises (0 ms)
[ RUN      ] MobileTypeParserTest.DictArgCountMismatchRaises
[       OK ] MobileTypeParserTest.DictArgCountMismatchRaises (0 ms)
[ RUN      ] MobileTypeParserTest.ValidTypeWithExtraStuffRaises
[       OK ] MobileTypeParserTest.ValidTypeWithExtraStuffRaises (0 ms)
[ RUN      ] MobileTypeParserTest.NonIdentifierRaises
[       OK ] MobileTypeParserTest.NonIdentifierRaises (0 ms)
[ RUN      ] MobileTypeParserTest.DictNestedNamedTupleTypeListRaises
[       OK ] MobileTypeParserTest.DictNestedNamedTupleTypeListRaises (3 ms)
[----------] 19 tests from MobileTypeParserTest (4 ms total)

[----------] 14 tests from ModuleAPITest
[ RUN      ] ModuleAPITest.MethodRunAsync
[       OK ] ModuleAPITest.MethodRunAsync (7 ms)
[ RUN      ] ModuleAPITest.Clone
[       OK ] ModuleAPITest.Clone (0 ms)
[ RUN      ] ModuleAPITest.CloneWithModuleInterface
[       OK ] ModuleAPITest.CloneWithModuleInterface (2 ms)
[ RUN      ] ModuleAPITest.Copy
[       OK ] ModuleAPITest.Copy (0 ms)
[ RUN      ] ModuleAPITest.DeepCopy
[       OK ] ModuleAPITest.DeepCopy (0 ms)
[ RUN      ] ModuleAPITest.DeepCopyString
[       OK ] ModuleAPITest.DeepCopyString (0 ms)
[ RUN      ] ModuleAPITest.DeepCopyEnum
[       OK ] ModuleAPITest.DeepCopyEnum (0 ms)
[ RUN      ] ModuleAPITest.DeepCopyPreservesAliasing
[       OK ] ModuleAPITest.DeepCopyPreservesAliasing (0 ms)
[ RUN      ] ModuleAPITest.Constants
[       OK ] ModuleAPITest.Constants (0 ms)
[ RUN      ] ModuleAPITest.Parameters
[       OK ] ModuleAPITest.Parameters (0 ms)
[ RUN      ] ModuleAPITest.Define
[       OK ] ModuleAPITest.Define (1 ms)
[ RUN      ] ModuleAPITest.Freezing
[       OK ] ModuleAPITest.Freezing (1 ms)
[ RUN      ] ModuleAPITest.OfiFreezesTraining
[       OK ] ModuleAPITest.OfiFreezesTraining (1 ms)
[ RUN      ] ModuleAPITest.OfiFreezesNoForward
[       OK ] ModuleAPITest.OfiFreezesNoForward (2 ms)
[----------] 14 tests from ModuleAPITest (16 ms total)

[----------] 6 tests from PeepholeOptimizeTest
[ RUN      ] PeepholeOptimizeTest.IsAndIsNot
[       OK ] PeepholeOptimizeTest.IsAndIsNot (0 ms)
[ RUN      ] PeepholeOptimizeTest.IsAndIsNot2
[       OK ] PeepholeOptimizeTest.IsAndIsNot2 (0 ms)
[ RUN      ] PeepholeOptimizeTest.IsAndIsNot3
[       OK ] PeepholeOptimizeTest.IsAndIsNot3 (0 ms)
[ RUN      ] PeepholeOptimizeTest.UnwrapOptional
[       OK ] PeepholeOptimizeTest.UnwrapOptional (0 ms)
[ RUN      ] PeepholeOptimizeTest.UnwrapOptional2
[       OK ] PeepholeOptimizeTest.UnwrapOptional2 (0 ms)
[ RUN      ] PeepholeOptimizeTest.AddMMFusion
[       OK ] PeepholeOptimizeTest.AddMMFusion (0 ms)
[----------] 6 tests from PeepholeOptimizeTest (1 ms total)

[----------] 5 tests from QualifiedNameTest
[ RUN      ] QualifiedNameTest.PrefixConstruction
[       OK ] QualifiedNameTest.PrefixConstruction (0 ms)
[ RUN      ] QualifiedNameTest.DottedConstruction
[       OK ] QualifiedNameTest.DottedConstruction (0 ms)
[ RUN      ] QualifiedNameTest.BadInputRaises
[       OK ] QualifiedNameTest.BadInputRaises (0 ms)
[ RUN      ] QualifiedNameTest.Equality
[       OK ] QualifiedNameTest.Equality (0 ms)
[ RUN      ] QualifiedNameTest.IsPrefixOf
[       OK ] QualifiedNameTest.IsPrefixOf (0 ms)
[----------] 5 tests from QualifiedNameTest (0 ms total)

[----------] 10 tests from SerializationTest
[ RUN      ] SerializationTest.ExtraFilesHookPreference
[W1220 13:57:15.626263194 export_module.cpp:595] Warning: An extra files hook attempted to write metadata.json but this is already written in extra files and so will be skipped. This warning will only appear once per process. (function operator())
[       OK ] SerializationTest.ExtraFilesHookPreference (1 ms)
[ RUN      ] SerializationTest.ExtraFileHooksNoSecret
[       OK ] SerializationTest.ExtraFileHooksNoSecret (0 ms)
[ RUN      ] SerializationTest.ExtraFileHooksWithSecret
[       OK ] SerializationTest.ExtraFileHooksWithSecret (0 ms)
[ RUN      ] SerializationTest.TypeTags
[       OK ] SerializationTest.TypeTags (0 ms)
[ RUN      ] SerializationTest.ObjLoaderRestoresTypeTagsForLegacyArchive
[       OK ] SerializationTest.ObjLoaderRestoresTypeTagsForLegacyArchive (0 ms)
[ RUN      ] SerializationTest.ObjLoaderWithoutVersionRestoresTypeTags
[       OK ] SerializationTest.ObjLoaderWithoutVersionRestoresTypeTags (0 ms)
[ RUN      ] SerializationTest.ObjLoaderSkipsTypeTagRestorationForModernArchive
[       OK ] SerializationTest.ObjLoaderSkipsTypeTagRestorationForModernArchive (0 ms)
[ RUN      ] SerializationTest.ParentDirNotExist
[       OK ] SerializationTest.ParentDirNotExist (0 ms)
[ RUN      ] SerializationTest.CalculateNecessaryArgsTest
[       OK ] SerializationTest.CalculateNecessaryArgsTest (0 ms)
[ RUN      ] SerializationTest.TestPickleAppend
[       OK ] SerializationTest.TestPickleAppend (0 ms)
[----------] 10 tests from SerializationTest (5 ms total)

[----------] 3 tests from TestSourceRoundTrip
[ RUN      ] TestSourceRoundTrip.UpsampleNearest2d
[       OK ] TestSourceRoundTrip.UpsampleNearest2d (4 ms)
[ RUN      ] TestSourceRoundTrip.CheckAttrAccess
[       OK ] TestSourceRoundTrip.CheckAttrAccess (0 ms)
[ RUN      ] TestSourceRoundTrip.MethodInvocation
[       OK ] TestSourceRoundTrip.MethodInvocation (15 ms)
[----------] 3 tests from TestSourceRoundTrip (20 ms total)

[----------] 1 test from TestSaveLoad
[ RUN      ] TestSaveLoad.LoadWithoutDebugInfo
[       OK ] TestSaveLoad.LoadWithoutDebugInfo (6 ms)
[----------] 1 test from TestSaveLoad (6 ms total)

[----------] 2 tests from FunctionSchemaIsAliasingTest
[ RUN      ] FunctionSchemaIsAliasingTest.Basic
[       OK ] FunctionSchemaIsAliasingTest.Basic (0 ms)
[ RUN      ] FunctionSchemaIsAliasingTest.InvalidArgument
[       OK ] FunctionSchemaIsAliasingTest.InvalidArgument (0 ms)
[----------] 2 tests from FunctionSchemaIsAliasingTest (0 ms total)

[----------] 2 tests from FunctionSchemaIsMutableTest
[ RUN      ] FunctionSchemaIsMutableTest.Basic
[       OK ] FunctionSchemaIsMutableTest.Basic (0 ms)
[ RUN      ] FunctionSchemaIsMutableTest.InvalidArgument
[       OK ] FunctionSchemaIsMutableTest.InvalidArgument (0 ms)
[----------] 2 tests from FunctionSchemaIsMutableTest (0 ms total)

[----------] 5 tests from SchemaInfoIsMutableTest
[ RUN      ] SchemaInfoIsMutableTest.Basic
[       OK ] SchemaInfoIsMutableTest.Basic (0 ms)
[ RUN      ] SchemaInfoIsMutableTest.InvalidArgument
[       OK ] SchemaInfoIsMutableTest.InvalidArgument (0 ms)
[ RUN      ] SchemaInfoIsMutableTest.AliasingInputs
[       OK ] SchemaInfoIsMutableTest.AliasingInputs (0 ms)
[ RUN      ] SchemaInfoIsMutableTest.InstanceNorm
[       OK ] SchemaInfoIsMutableTest.InstanceNorm (0 ms)
[ RUN      ] SchemaInfoIsMutableTest.BatchNorm
[       OK ] SchemaInfoIsMutableTest.BatchNorm (0 ms)
[----------] 5 tests from SchemaInfoIsMutableTest (1 ms total)

[----------] 2 tests from SchemaInfoIsNonDeterministicTest
[ RUN      ] SchemaInfoIsNonDeterministicTest.Basic
[       OK ] SchemaInfoIsNonDeterministicTest.Basic (0 ms)
[ RUN      ] SchemaInfoIsNonDeterministicTest.Dropout
[       OK ] SchemaInfoIsNonDeterministicTest.Dropout (0 ms)
[----------] 2 tests from SchemaInfoIsNonDeterministicTest (0 ms total)

[----------] 3 tests from FunctionSchemaMayAliasTest
[ RUN      ] FunctionSchemaMayAliasTest.Basic
[       OK ] FunctionSchemaMayAliasTest.Basic (0 ms)
[ RUN      ] FunctionSchemaMayAliasTest.InvalidArgument
[       OK ] FunctionSchemaMayAliasTest.InvalidArgument (0 ms)
[ RUN      ] FunctionSchemaMayAliasTest.Wildcard
[       OK ] FunctionSchemaMayAliasTest.Wildcard (0 ms)
[----------] 3 tests from FunctionSchemaMayAliasTest (0 ms total)

[----------] 7 tests from SchemaInfoMayAliasTest
[ RUN      ] SchemaInfoMayAliasTest.AliasingInputs
[       OK ] SchemaInfoMayAliasTest.AliasingInputs (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.AliasingOutputs
[       OK ] SchemaInfoMayAliasTest.AliasingOutputs (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.AliasingInputOutput
[       OK ] SchemaInfoMayAliasTest.AliasingInputOutput (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.MultipleWildcardInputs
[       OK ] SchemaInfoMayAliasTest.MultipleWildcardInputs (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.MultipleNonWildcardInputs
[W1220 13:57:15.660293990 schema_info.cpp:339] Warning: alias::a appears twice in same argument list which will make aliasing checks more conservative. (function operator())
[       OK ] SchemaInfoMayAliasTest.MultipleNonWildcardInputs (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.MultipleNonWildcardOutputs
[W1220 13:57:15.660404610 schema_info.cpp:339] Warning: alias::a appears twice in same argument list which will make aliasing checks more conservative. (function operator())
[       OK ] SchemaInfoMayAliasTest.MultipleNonWildcardOutputs (0 ms)
[ RUN      ] SchemaInfoMayAliasTest.MismatchingTypes
[       OK ] SchemaInfoMayAliasTest.MismatchingTypes (0 ms)
[----------] 7 tests from SchemaInfoMayAliasTest (0 ms total)

[----------] 3 tests from FunctionSchemaMayContainAliasTest
[ RUN      ] FunctionSchemaMayContainAliasTest.Basic
[       OK ] FunctionSchemaMayContainAliasTest.Basic (0 ms)
[ RUN      ] FunctionSchemaMayContainAliasTest.Wildcard
[       OK ] FunctionSchemaMayContainAliasTest.Wildcard (0 ms)
[ RUN      ] FunctionSchemaMayContainAliasTest.InputAndOutputContainers
[       OK ] FunctionSchemaMayContainAliasTest.InputAndOutputContainers (0 ms)
[----------] 3 tests from FunctionSchemaMayContainAliasTest (0 ms total)

[----------] 6 tests from SchemaInfoMayContainAliasTest
[ RUN      ] SchemaInfoMayContainAliasTest.ContainAliasInputsEqual
[       OK ] SchemaInfoMayContainAliasTest.ContainAliasInputsEqual (0 ms)
[ RUN      ] SchemaInfoMayContainAliasTest.ContainAliasInputsContained
[       OK ] SchemaInfoMayContainAliasTest.ContainAliasInputsContained (0 ms)
[ RUN      ] SchemaInfoMayContainAliasTest.ContainAliasOutputs
[       OK ] SchemaInfoMayContainAliasTest.ContainAliasOutputs (0 ms)
[ RUN      ] SchemaInfoMayContainAliasTest.ContainAliasInputOutput
[       OK ] SchemaInfoMayContainAliasTest.ContainAliasInputOutput (0 ms)
[ RUN      ] SchemaInfoMayContainAliasTest.InputAndOutputContainers
[       OK ] SchemaInfoMayContainAliasTest.InputAndOutputContainers (0 ms)
[ RUN      ] SchemaInfoMayContainAliasTest.Wildcard
[       OK ] SchemaInfoMayContainAliasTest.Wildcard (0 ms)
[----------] 6 tests from SchemaInfoMayContainAliasTest (0 ms total)

[----------] 2 tests from SchemaMatchingTest
[ RUN      ] SchemaMatchingTest.VarType
[       OK ] SchemaMatchingTest.VarType (1 ms)
[ RUN      ] SchemaMatchingTest.VarType2
[       OK ] SchemaMatchingTest.VarType2 (1 ms)
[----------] 2 tests from SchemaMatchingTest (2 ms total)

[----------] 6 tests from StackOptTest
[ RUN      ] StackOptTest.UseVariadicStack
[       OK ] StackOptTest.UseVariadicStack (51 ms)
[ RUN      ] StackOptTest.UseVariadicStackReplaceMultiple
[       OK ] StackOptTest.UseVariadicStackReplaceMultiple (28 ms)
[ RUN      ] StackOptTest.UseVariadicStackWithMultipleListUses
[       OK ] StackOptTest.UseVariadicStackWithMultipleListUses (14 ms)
[ RUN      ] StackOptTest.UseVariadicStackWithListMutationAfterCat
[       OK ] StackOptTest.UseVariadicStackWithListMutationAfterCat (21 ms)
[ RUN      ] StackOptTest.UseVariadicStackWithListMutationBeforeCat
[       OK ] StackOptTest.UseVariadicStackWithListMutationBeforeCat (24 ms)
[ RUN      ] StackOptTest.UseVariadicStackWithMultipleListMutations
[       OK ] StackOptTest.UseVariadicStackWithMultipleListMutations (47 ms)
[----------] 6 tests from StackOptTest (188 ms total)

[----------] 16 tests from SubgraphMatcherTest
[ RUN      ] SubgraphMatcherTest.Trivial1
[       OK ] SubgraphMatcherTest.Trivial1 (0 ms)
[ RUN      ] SubgraphMatcherTest.Trivial2
[       OK ] SubgraphMatcherTest.Trivial2 (0 ms)
[ RUN      ] SubgraphMatcherTest.Trivial3
[       OK ] SubgraphMatcherTest.Trivial3 (0 ms)
[ RUN      ] SubgraphMatcherTest.Trivial4
[       OK ] SubgraphMatcherTest.Trivial4 (0 ms)
[ RUN      ] SubgraphMatcherTest.Linear1
[       OK ] SubgraphMatcherTest.Linear1 (0 ms)
[ RUN      ] SubgraphMatcherTest.Linear2
[       OK ] SubgraphMatcherTest.Linear2 (0 ms)
[ RUN      ] SubgraphMatcherTest.Diamond1
[       OK ] SubgraphMatcherTest.Diamond1 (0 ms)
[ RUN      ] SubgraphMatcherTest.Diamond2
[       OK ] SubgraphMatcherTest.Diamond2 (0 ms)
[ RUN      ] SubgraphMatcherTest.XPattern
[       OK ] SubgraphMatcherTest.XPattern (0 ms)
[ RUN      ] SubgraphMatcherTest.MultipleMatches
[       OK ] SubgraphMatcherTest.MultipleMatches (0 ms)
[ RUN      ] SubgraphMatcherTest.OverlappingMatches
[       OK ] SubgraphMatcherTest.OverlappingMatches (0 ms)
[ RUN      ] SubgraphMatcherTest.MatchInBasicBlocks1
[       OK ] SubgraphMatcherTest.MatchInBasicBlocks1 (0 ms)
[ RUN      ] SubgraphMatcherTest.MatchInBasicBlocks2
[       OK ] SubgraphMatcherTest.MatchInBasicBlocks2 (0 ms)
[ RUN      ] SubgraphMatcherTest.MatchesAttributes
[       OK ] SubgraphMatcherTest.MatchesAttributes (0 ms)
[ RUN      ] SubgraphMatcherTest.BadPattern
[       OK ] SubgraphMatcherTest.BadPattern (0 ms)
[ RUN      ] SubgraphMatcherTest.MultiOutput
[       OK ] SubgraphMatcherTest.MultiOutput (0 ms)
[----------] 16 tests from SubgraphMatcherTest (2 ms total)

[----------] 4 tests from SubgraphRewriterTest
[ RUN      ] SubgraphRewriterTest.FilterMatch
[       OK ] SubgraphRewriterTest.FilterMatch (0 ms)
[ RUN      ] SubgraphRewriterTest.FilterNoMatch
[       OK ] SubgraphRewriterTest.FilterNoMatch (0 ms)
[ RUN      ] SubgraphRewriterTest.MultiOutput
[       OK ] SubgraphRewriterTest.MultiOutput (1 ms)
[ RUN      ] SubgraphRewriterTest.OutputType
[       OK ] SubgraphRewriterTest.OutputType (0 ms)
[----------] 4 tests from SubgraphRewriterTest (2 ms total)

[----------] 3 tests from SubgraphUtilsTest
[ RUN      ] SubgraphUtilsTest.Basic
[       OK ] SubgraphUtilsTest.Basic (1 ms)
[ RUN      ] SubgraphUtilsTest.MergeSubgraphs
[       OK ] SubgraphUtilsTest.MergeSubgraphs (0 ms)
[ RUN      ] SubgraphUtilsTest.GraphName
[       OK ] SubgraphUtilsTest.GraphName (0 ms)
[----------] 3 tests from SubgraphUtilsTest (2 ms total)

[----------] 1 test from TETest
[ RUN      ] TETest.RemoveProfiling
[       OK ] TETest.RemoveProfiling (0 ms)
[----------] 1 test from TETest (0 ms total)

[----------] 8 tests from UnionTypeTest
[ RUN      ] UnionTypeTest.UnionOperatorEquals
[       OK ] UnionTypeTest.UnionOperatorEquals (0 ms)
[ RUN      ] UnionTypeTest.UnionCreate_OptionalT1AndOptionalT2
[       OK ] UnionTypeTest.UnionCreate_OptionalT1AndOptionalT2 (0 ms)
[ RUN      ] UnionTypeTest.UnionCreate_OptionalTAndT
[       OK ] UnionTypeTest.UnionCreate_OptionalTAndT (0 ms)
[ RUN      ] UnionTypeTest.UnionCreate_TupleWithSubtypingRelationship
[       OK ] UnionTypeTest.UnionCreate_TupleWithSubtypingRelationship (0 ms)
[ RUN      ] UnionTypeTest.UnionCreate_ContainerTAndT
[       OK ] UnionTypeTest.UnionCreate_ContainerTAndT (0 ms)
[ RUN      ] UnionTypeTest.UnionCreate_OptionalContainerTAndContainerTAndT
[       OK ] UnionTypeTest.UnionCreate_OptionalContainerTAndContainerTAndT (0 ms)
[ RUN      ] UnionTypeTest.Subtyping_NumberType
[       OK ] UnionTypeTest.Subtyping_NumberType (0 ms)
[ RUN      ] UnionTypeTest.Subtyping_OptionalType
[       OK ] UnionTypeTest.Subtyping_OptionalType (0 ms)
[----------] 8 tests from UnionTypeTest (0 ms total)

[----------] 2 tests from ScriptProfileTest
[ RUN      ] ScriptProfileTest.Basic
[       OK ] ScriptProfileTest.Basic (0 ms)
[ RUN      ] ScriptProfileTest.CallingOrder
[       OK ] ScriptProfileTest.CallingOrder (0 ms)
[----------] 2 tests from ScriptProfileTest (0 ms total)

[----------] 7 tests from ShapeAnalysisTest
[ RUN      ] ShapeAnalysisTest.DynamicShapesFusion
[       OK ] ShapeAnalysisTest.DynamicShapesFusion (23 ms)
[ RUN      ] ShapeAnalysisTest.MovingConstantOutOfFusionGroups
[       OK ] ShapeAnalysisTest.MovingConstantOutOfFusionGroups (5 ms)
[ RUN      ] ShapeAnalysisTest.SymbolicShapeAPI
[       OK ] ShapeAnalysisTest.SymbolicShapeAPI (24 ms)
[ RUN      ] ShapeAnalysisTest.BoundedSymbolicShapes
[       OK ] ShapeAnalysisTest.BoundedSymbolicShapes (2 ms)
[ RUN      ] ShapeAnalysisTest.SymbolicShapeCaching
[       OK ] ShapeAnalysisTest.SymbolicShapeCaching (2 ms)
[ RUN      ] ShapeAnalysisTest.ShapeCacheMultipleFns
[       OK ] ShapeAnalysisTest.ShapeCacheMultipleFns (9 ms)
[ RUN      ] ShapeAnalysisTest.TestShapeMultipleReturns
[       OK ] ShapeAnalysisTest.TestShapeMultipleReturns (3 ms)
[----------] 7 tests from ShapeAnalysisTest (71 ms total)

[----------] 5 tests from JitLoggingTest
[ RUN      ] JitLoggingTest.CheckSetLoggingLevel
[       OK ] JitLoggingTest.CheckSetLoggingLevel (0 ms)
[ RUN      ] JitLoggingTest.CheckSetMultipleLogLevels
[       OK ] JitLoggingTest.CheckSetMultipleLogLevels (0 ms)
[ RUN      ] JitLoggingTest.CheckLoggingLevelAfterUnset
[       OK ] JitLoggingTest.CheckLoggingLevelAfterUnset (0 ms)
[ RUN      ] JitLoggingTest.CheckAfterChangingLevel
[       OK ] JitLoggingTest.CheckAfterChangingLevel (0 ms)
[ RUN      ] JitLoggingTest.CheckOutputStreamSetting
[       OK ] JitLoggingTest.CheckOutputStreamSetting (0 ms)
[----------] 5 tests from JitLoggingTest (0 ms total)

[----------] 9 tests from FileFormatTest
[ RUN      ] FileFormatTest.IdentifiesFlatbufferStream
[       OK ] FileFormatTest.IdentifiesFlatbufferStream (0 ms)
[ RUN      ] FileFormatTest.IdentifiesZipStream
[       OK ] FileFormatTest.IdentifiesZipStream (0 ms)
[ RUN      ] FileFormatTest.FlatbufferTakesPrecedence
[       OK ] FileFormatTest.FlatbufferTakesPrecedence (0 ms)
[ RUN      ] FileFormatTest.HandlesUnknownStream
[       OK ] FileFormatTest.HandlesUnknownStream (0 ms)
[ RUN      ] FileFormatTest.ShortStreamIsUnknown
[       OK ] FileFormatTest.ShortStreamIsUnknown (0 ms)
[ RUN      ] FileFormatTest.EmptyStreamIsUnknown
[       OK ] FileFormatTest.EmptyStreamIsUnknown (0 ms)
[ RUN      ] FileFormatTest.BadStreamIsUnknown
[       OK ] FileFormatTest.BadStreamIsUnknown (0 ms)
[ RUN      ] FileFormatTest.StreamOffsetIsObservedAndRestored
[       OK ] FileFormatTest.StreamOffsetIsObservedAndRestored (0 ms)
[ RUN      ] FileFormatTest.HandlesMissingFile
[       OK ] FileFormatTest.HandlesMissingFile (0 ms)
[----------] 9 tests from FileFormatTest (0 ms total)

[----------] 36 tests from FlatbufferTest
[ RUN      ] FlatbufferTest.LoadMalformedModule
[       OK ] FlatbufferTest.LoadMalformedModule (4 ms)
[ RUN      ] FlatbufferTest.UpsampleNearest2d
[       OK ] FlatbufferTest.UpsampleNearest2d (3 ms)
[ RUN      ] FlatbufferTest.UpsampleNearest2dWithCopyTensorMemory
[       OK ] FlatbufferTest.UpsampleNearest2dWithCopyTensorMemory (3 ms)
[ RUN      ] FlatbufferTest.CheckAttrAccess
[       OK ] FlatbufferTest.CheckAttrAccess (0 ms)
[ RUN      ] FlatbufferTest.MethodInvocation
[       OK ] FlatbufferTest.MethodInvocation (6 ms)
[ RUN      ] FlatbufferTest.FlatbufferBackPortTest
[       OK ] FlatbufferTest.FlatbufferBackPortTest (8 ms)
[ RUN      ] FlatbufferTest.ExtraFiles
[       OK ] FlatbufferTest.ExtraFiles (0 ms)
[ RUN      ] FlatbufferTest.Conv
[       OK ] FlatbufferTest.Conv (3 ms)
[ RUN      ] FlatbufferTest.ConvWithCopyTensorMemory
[       OK ] FlatbufferTest.ConvWithCopyTensorMemory (3 ms)
[ RUN      ] FlatbufferTest.Inline
[       OK ] FlatbufferTest.Inline (1 ms)
[ RUN      ] FlatbufferTest.InlineWithCopyTensorMemory
[       OK ] FlatbufferTest.InlineWithCopyTensorMemory (1 ms)
[ RUN      ] FlatbufferTest.Tuple
[       OK ] FlatbufferTest.Tuple (1 ms)
[ RUN      ] FlatbufferTest.Dict
[       OK ] FlatbufferTest.Dict (1 ms)
[ RUN      ] FlatbufferTest.Prim
[       OK ] FlatbufferTest.Prim (0 ms)
[ RUN      ] FlatbufferTest.PrimScalar
[       OK ] FlatbufferTest.PrimScalar (1 ms)
[ RUN      ] FlatbufferTest.WrongMethodName
[       OK ] FlatbufferTest.WrongMethodName (3 ms)
[ RUN      ] FlatbufferTest.SetState
[       OK ] FlatbufferTest.SetState (6 ms)
[ RUN      ] FlatbufferTest.BuiltinClass
[       OK ] FlatbufferTest.BuiltinClass (1 ms)
[ RUN      ] FlatbufferTest.BuiltinFunction
[       OK ] FlatbufferTest.BuiltinFunction (0 ms)
[ RUN      ] FlatbufferTest.Eval
[       OK ] FlatbufferTest.Eval (1 ms)
[ RUN      ] FlatbufferTest.FindWrongMethodName
[       OK ] FlatbufferTest.FindWrongMethodName (0 ms)
[ RUN      ] FlatbufferTest.FindAndRunMethod
[       OK ] FlatbufferTest.FindAndRunMethod (1 ms)
[ RUN      ] FlatbufferTest.RunMethodVariadic
[       OK ] FlatbufferTest.RunMethodVariadic (1 ms)
[ RUN      ] FlatbufferTest.DuplicateSetState
[       OK ] FlatbufferTest.DuplicateSetState (2 ms)
[ RUN      ] FlatbufferTest.OpNameExportFetchRootOperators
[       OK ] FlatbufferTest.OpNameExportFetchRootOperators (1 ms)
[ RUN      ] FlatbufferTest.DefaultArgsConv
[       OK ] FlatbufferTest.DefaultArgsConv (2 ms)
[ RUN      ] FlatbufferTest.DefaultArgsPinv
[       OK ] FlatbufferTest.DefaultArgsPinv (12 ms)
[ RUN      ] FlatbufferTest.DefaultArgsTensorinvSpecifyDefault
[       OK ] FlatbufferTest.DefaultArgsTensorinvSpecifyDefault (2 ms)
[ RUN      ] FlatbufferTest.DefaultArgsPinvWithOutArg
[       OK ] FlatbufferTest.DefaultArgsPinvWithOutArg (4 ms)
[ RUN      ] FlatbufferTest.DefaultArgsWithOutArg
[       OK ] FlatbufferTest.DefaultArgsWithOutArg (2 ms)
[ RUN      ] FlatbufferTest.OperatorCacheDifferentiatesDefaultArgs
[       OK ] FlatbufferTest.OperatorCacheDifferentiatesDefaultArgs (7 ms)
[ RUN      ] FlatbufferTest.OperatorSize1
[       OK ] FlatbufferTest.OperatorSize1 (0 ms)
[ RUN      ] FlatbufferTest.BoolAndDoubleList
[       OK ] FlatbufferTest.BoolAndDoubleList (0 ms)
[ RUN      ] FlatbufferTest.OperatorTest2
[       OK ] FlatbufferTest.OperatorTest2 (3 ms)
[ RUN      ] FlatbufferTest.DetachedBufferSmoke
[       OK ] FlatbufferTest.DetachedBufferSmoke (0 ms)
[ RUN      ] FlatbufferTest.DetachedBufferNullOwner
[       OK ] FlatbufferTest.DetachedBufferNullOwner (0 ms)
[----------] 36 tests from FlatbufferTest (99 ms total)

[----------] 3 tests from TestSourceFlatbuffer
[ RUN      ] TestSourceFlatbuffer.UpsampleNearest2d
[       OK ] TestSourceFlatbuffer.UpsampleNearest2d (5 ms)
[ RUN      ] TestSourceFlatbuffer.CheckAttrAccess
[       OK ] TestSourceFlatbuffer.CheckAttrAccess (0 ms)
[ RUN      ] TestSourceFlatbuffer.MethodInvocation
[       OK ] TestSourceFlatbuffer.MethodInvocation (16 ms)
[----------] 3 tests from TestSourceFlatbuffer (22 ms total)

[----------] 10 tests from FlatbufferUpgraderTest
[ RUN      ] FlatbufferUpgraderTest.DivTensorV2
[       OK ] FlatbufferUpgraderTest.DivTensorV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivTensorOutV2
[       OK ] FlatbufferUpgraderTest.DivTensorOutV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivTensorInplaceV2
[       OK ] FlatbufferUpgraderTest.DivTensorInplaceV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarFloatV2
[       OK ] FlatbufferUpgraderTest.DivScalarFloatV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarReciprocalFloatV2
[       OK ] FlatbufferUpgraderTest.DivScalarReciprocalFloatV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarReciprocalIntV2
[       OK ] FlatbufferUpgraderTest.DivScalarReciprocalIntV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarScalarV2
[       OK ] FlatbufferUpgraderTest.DivScalarScalarV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarIntV2
[       OK ] FlatbufferUpgraderTest.DivScalarIntV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarInplaceFloatV2
[       OK ] FlatbufferUpgraderTest.DivScalarInplaceFloatV2 (0 ms)
[ RUN      ] FlatbufferUpgraderTest.DivScalarInplaceIntV2
[       OK ] FlatbufferUpgraderTest.DivScalarInplaceIntV2 (0 ms)
[----------] 10 tests from FlatbufferUpgraderTest (2 ms total)

[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2 (0 ms)
[ RUN      ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3
[       OK ] AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3 (0 ms)
[----------] 12 tests from AliasAnalysisTest/BatchAndInstanceNormFixture (2 ms total)

[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0 (3901 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1 (5439 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2 (6834 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3 (6344 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4 (6515 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5 (6371 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6 (6302 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7 (6251 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8 (5812 ms)
[ RUN      ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9
[       OK ] PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9 (5859 ms)
[----------] 10 tests from PyTorch/LiteInterpreterDynamicTypeTestFixture (59668 ms total)

[----------] Global test environment tear-down
[==========] 588 tests from 124 test suites ran. (62329 ms total)
[  PASSED  ] 587 tests.
[  SKIPPED ] 1 test, listed below:
[  SKIPPED ] RecordDebugHandles.Basic
```

</details>

| Case | Result |
|---|---|
| `SourceRangeTest.test_find` | PASS |
| `SourceRangeTest.test_substr` | PASS |
| `SourceRangeTest.test_iter_simple` | PASS |
| `SourceRangeTest.test_iter` | PASS |
| `SourceRangeTest.SimpleString` | PASS |
| `AddIfThenElseOpTest.AddIfThenElseOpSimple` | PASS |
| `AddIfThenElseOpTest.NoIfThenElseOpMultipleOutputs` | PASS |
| `TopologicalMoveTest.SplitsDeps` | PASS |
| `TopologicalMoveTest.MoveAfterBackwardSimple` | PASS |
| `TopologicalMoveTest.MoveAfterBackwardInvalid` | PASS |
| `TopologicalMoveTest.MoveAfterNoOp` | PASS |
| `TopologicalMoveTest.MoveAfterBackwardMultipleDeps` | PASS |
| `TopologicalMoveTest.MoveAfterBackwardNonZeroWorkingSet` | PASS |
| `TopologicalMoveTest.MoveAfterForwardSimple` | PASS |
| `TopologicalMoveTest.MoveAfterForwardNonZeroWorkingSet` | PASS |
| `TopologicalMoveTest.MoveBeforeForwardSimple` | PASS |
| `TopologicalMoveTest.MoveBeforeBackwardSimple` | PASS |
| `TopologicalMoveTest.MoveBeforeNoOp` | PASS |
| `TopologicalMoveTest.MoveBeforeForwardWithDeps` | PASS |
| `TopologicalMoveTest.MoveBeforeBackwardWithDeps` | PASS |
| `TopologicalMoveTest.DepsDisallowMove` | PASS |
| `TopologicalMoveTest.MoveAfterBeforeWithDeps` | PASS |
| `AliasAnalysisTest.AliasingMutationBlocksMoves` | PASS |
| `AliasAnalysisTest.AliasingMutationBlocksMoves2` | PASS |
| `AliasAnalysisTest.SideEffectsBlockMoves` | PASS |
| `AliasAnalysisTest.MovingAcrossInnerBlocks` | PASS |
| `AliasAnalysisTest.NoneHasNoWriters` | PASS |
| `AliasAnalysisTest.SafeToChangeAliasingRelationship` | PASS |
| `WriteTrackingTest.Basic` | PASS |
| `WriteTrackingTest.IsMutable` | PASS |
| `WriteTrackingTest.IsImmutable` | PASS |
| `WriteTrackingTest.HasWriters` | PASS |
| `ContainerAliasingTest.MayContainAlias` | PASS |
| `ContainerAliasingTest.MayContainAlias_cast` | PASS |
| `ContainerAliasingTest.PrimitveValuesDontAliasContainers` | PASS |
| `ContainerAliasingTest.UnionAliasing` | PASS |
| `ContainerAliasingTest.InputsCanAliasOutputs` | PASS |
| `ContainerAliasingTest.NestedTupleConstruct` | PASS |
| `ContainerAliasingTest.NestedTypes` | PASS |
| `ContainerAliasingTest.Simple` | PASS |
| `ContainerAliasingTest.Lists` | PASS |
| `ContainerAliasingTest.Lists2` | PASS |
| `ContainerAliasingTest.Conservative` | PASS |
| `ContainerAliasingTest.MovesAcrossContainedWrites` | PASS |
| `ContainerAliasingTest.MovesAcrossContainedWritesNested` | PASS |
| `WildcardsTest.Basic` | PASS |
| `WildcardsTest.TypeIsolation` | PASS |
| `WildcardsTest.InvariantContainerAliasing` | PASS |
| `AliasRegistrationTest.ConservativeWithInferredSchema` | PASS |
| `AliasRegistrationTest.ConservativeWithSpecifiedSchema` | PASS |
| `AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError` | PASS |
| `AliasRegistrationTest.ConservativeWithAliasingAnnotationsShouldError2` | PASS |
| `AliasRegistrationTest.FromSchemaWithInferredSchemaShouldError` | PASS |
| `AliasRegistrationTest.FromSchemaInferredPure` | PASS |
| `AliasRegistrationTest.FromSchemaAliased` | PASS |
| `AliasRegistrationTest.FromSchemaPure` | PASS |
| `AliasRegistrationTest.PureNoSchema` | PASS |
| `AliasRegistrationTest.PureWithSchema` | PASS |
| `AliasRegistrationTest.PureWithAnnotationsShouldError` | PASS |
| `AliasRegistrationTest.AliasMoveAtenListOp` | PASS |
| `AliasRegistrationTest.AliasMoveForTupleConstructWithSingleUseAsGraphOutput` | PASS |
| `AliasRegistrationTest.RecursiveSubgraphTupleContainment` | PASS |
| `AliasRegistrationTest.WildcardAliasForTupleConstructWithUses` | PASS |
| `AliasRegistrationTest.ATenSplitIntListAliasCheck` | PASS |
| `AliasRegistrationTest.ATenSplitIntAliasCheck` | PASS |
| `AliasRegistrationTest.PureWithAnnotationsShouldError2` | PASS |
| `IRNonDeterminismTest.Basic` | PASS |
| `IRNonDeterminismTest.DropoutSpecialCase` | PASS |
| `NonDeterminismBackwardsCompatibility.BackwardsCompatibility` | PASS |
| `TypeHashing.HashTypes` | PASS |
| `AutodiffTest.ADFormulas` | PASS |
| `AutodiffTest.Differentiate` | PASS |
| `AutodiffTest.DifferentiateWithRequiresGrad` | PASS |
| `AutodiffRemoveUnusedGradientsTest.Linear` | PASS |
| `UpgraderLoad.CanPopulateUpgradersGraph` | PASS |
| `OpReplacementTest.ReplaceDivInSimpleFunction` | PASS |
| `OpReplacementTest.ReplaceTwoOpsInSimpleFunction` | PASS |
| `OpReplacementTest.ReplaceDivInNestedFunction` | PASS |
| `OpReplacementTest.ReplaceTestSubcmulInSimpleFunction` | PASS |
| `UpgraderUtils.FindCorrectUpgrader` | PASS |
| `UpgraderUtils.IsVersionMapSorted` | PASS |
| `UpgraderUtils.FindIfOpIsCurrent` | PASS |
| `UpgraderUtils.CanLoadHistoricOp` | PASS |
| `BackendTest.ToBackend` | PASS |
| `BackendTest.ToBackendNotAvailable` | PASS |
| `BackendTest.TestCompiler` | PASS |
| `BackendTest.TestCompilerWithStringTable` | PASS |
| `BackendTest.TestComposite` | PASS |
| `BackendTest.TestPrimDtype` | PASS |
| `BackendTest.TestCompositeWithSetStates` | PASS |
| `BackendTest.TestConsistencyOfCompositeWithSetStates` | PASS |
| `BackendTest.TestCompilerNotSupport` | PASS |
| `BackendTestDebugInfo.TestCompiler` | PASS |
| `BackendTestDebugInfo.TestCompilerWithStringTable` | PASS |
| `BackendTestDebugInfo.TestExceptionStackForCompilerWithModuleHierarchy` | PASS |
| `BackendTestDebugInfo.TestExceptionStackForCompilerWithTwoLevelModuleHierarchy` | PASS |
| `BackendTestDebugInfo.TestExceptionStackForCompilerWithLoweredSubModule` | PASS |
| `BackendTestDebugInfo.TestExceptionStackForCompilerWithSelectiveLoweredSubModule` | PASS |
| `ClassImportTest.Basic` | PASS |
| `ClassImportTest.ScriptObject` | PASS |
| `ClassImportTest.ClassDerive` | PASS |
| `ClassImportTest.CustomClass` | PASS |
| `ClassParserTest.Basic` | PASS |
| `ClassTypeTest.AddRemoveAttr` | PASS |
| `ClassTypeTest.AddRemoveConstant` | PASS |
| `ClassTypeTest.IdenticalTypesDifferentCus` | PASS |
| `TestCodeTemplate.Copying` | PASS |
| `TestCodeTemplate.Formatting` | PASS |
| `ConcatOptTest.SimpleCommonInputsEliminationPrefix` | PASS |
| `ConcatOptTest.SimpleCommonInputsEliminationSuffix` | PASS |
| `ConcatOptTest.CommonInputsEliminationWithDifferentOrderInputs` | PASS |
| `ConcatOptTest.MoreCommonInputsElimination` | PASS |
| `ConcatOptTest.ExpandConcat` | PASS |
| `ConcatOptTest.ConcatWithoutResultShape` | PASS |
| `ConcatOptTest.ConcatWithoutInputShape` | PASS |
| `ConcatOptTest.UseVariadicCat` | PASS |
| `ConcatOptTest.UseVariadicCatWithMultipleListUses` | PASS |
| `ConcatOptTest.UseVariadicCatWithListMutationAfterCat` | PASS |
| `ConcatOptTest.UseVariadicCatWithListMutationBeforeCat` | PASS |
| `ConcatOptTest.UseVariadicCatWithMultipleListMutations` | PASS |
| `ConcatOptTest.RemoveListMutationUseVariadicCatAndCommonInputsElimination` | PASS |
| `OptimizeConcatTest.UseVariadicCatReplaceMultiple` | PASS |
| `ConcatOpt.CombineConcatsSimpleCase` | PASS |
| `ConcatOpt.CombineConcatsLongChain` | PASS |
| `ConcatOpt.CombineConcatsMutation` | PASS |
| `ConstantPoolingTest.Int` | PASS |
| `ConstantPoolingTest.PoolingAcrossBlocks` | PASS |
| `ConstantPoolingTest.PoolingDifferentDevices` | PASS |
| `ConstantPoolingTest.DictConstantPooling` | PASS |
| `CleanupPassTest.Basic` | PASS |
| `CreateAutodiffSubgraphsTest.Basic` | PASS |
| `CustomClassTest.TorchbindIValueAPI` | PASS |
| `CustomClassTest.ScalarTypeClass` | PASS |
| `CustomClassTest.TestDocString` | PASS |
| `CustomClassTest.Serialization` | PASS |
| `CustomOperatorTest.InferredSchema` | PASS |
| `CustomOperatorTest.ExplicitSchema` | PASS |
| `CustomOperatorTest.ListParameters` | PASS |
| `CustomOperatorTest.ListParameters2` | PASS |
| `CustomOperatorTest.Aliasing` | PASS |
| `TestCustomOperator.OperatorGeneratorUndeclared` | PASS |
| `TestCustomOperator.OperatorGeneratorBasic` | PASS |
| `EliminateDeadCodeTest.Basic` | PASS |
| `FuserTest.FusionAliasing` | PASS |
| `FuserTest.KernelCaching` | PASS |
| `GraphExecutorTest.runAsync_executor` | PASS |
| `GraphIteratorTest.ConstantReturnGraph` | PASS |
| `GraphIteratorTest.GraphWithParameters` | PASS |
| `GraphIteratorTest.GraphWithIf` | PASS |
| `GraphIteratorTest.GraphWithNestedIf` | PASS |
| `GraphIteratorTest.GraphWithLoop` | PASS |
| `CSDebugInfoSerializaitionTest.TwoSubmodules` | PASS |
| `InlinerTest.Basic` | PASS |
| `InterfaceTest.ModuleInterfaceSerialization` | PASS |
| `TypeCheckTest.MatchingType` | PASS |
| `TypeCheckTest.SizeMismatch` | PASS |
| `TypeCheckTest.GradientMismatch` | PASS |
| `TypeCheckTest.ScalarTypeMismatch` | PASS |
| `InterpreterTest.IgnorableArgsInSchema` | PASS |
| `InterpreterTest.IgnorableArgsInSchemaWithOut` | PASS |
| `InterpreterTest.runAsyncBasicTest` | PASS |
| `EnableRethrowCaughtExceptionTest.EnableRethrowCaughtExceptionTestRethrowsCaughtException` | PASS |
| `IRTest.Attributes` | PASS |
| `IRTest.Blocks` | PASS |
| `IRTest.CommonAncestor` | PASS |
| `IRTest.OperatorMap` | PASS |
| `IRParserTest.Basic` | PASS |
| `IRParserTest.NestedBlock` | PASS |
| `IRParserTest.If` | PASS |
| `IRParserTest.If2` | PASS |
| `IRParserTest.InferredTypeIsTensor` | PASS |
| `IRParserTest.ValueReuse` | PASS |
| `IRParserTest.Attributes` | PASS |
| `IRParserTest.OptionalTypes` | PASS |
| `IRParserTest.StarTensor` | PASS |
| `IRParserTest.UnshapedTensor` | PASS |
| `IRParserTest.ShapedTensor` | PASS |
| `IRParserTest.NestedContrainer` | PASS |
| `IRParserTest.MalformedShapeAnnotation` | PASS |
| `IRParserTest.FileCheck` | PASS |
| `IRParserTest.Strides` | PASS |
| `IRParserTest.MalformedStrides` | PASS |
| `IRParserTest.TensorShapes` | PASS |
| `IRParserTest.DeviceAndRequiresGradTensors` | PASS |
| `IRParserTest.ListConstant` | PASS |
| `IRParserTest.PartialStarTensor` | PASS |
| `IRParserTest.ComplexTensorAttributes` | PASS |
| `JitTypeTest.IsComplete` | PASS |
| `JitTypeTest.UnifyTypes` | PASS |
| `LexerTest.AllTokens` | PASS |
| `LexerTest.SlightlyOffIsNot` | PASS |
| `LexerTest.SlightlyOffNotIn` | PASS |
| `LexerTest.IsNoteBug` | PASS |
| `LexerTest.NotInpBug` | PASS |
| `LiteInterpreterTest.UpsampleNearest2d` | PASS |
| `LiteInterpreterTest.CheckAttrAccess` | PASS |
| `LiteInterpreterTest.MethodInvocation` | PASS |
| `LiteInterpreterTest.Conv` | PASS |
| `LiteInterpreterTest.Inline` | PASS |
| `LiteInterpreterTest.Tuple` | PASS |
| `LiteInterpreterTest.AtenFormat` | PASS |
| `LiteInterpreterTest.PrimDevice` | PASS |
| `LiteInterpreterTest.Dict` | PASS |
| `LiteInterpreterTest.List` | PASS |
| `LiteInterpreterTest.PrimOverload` | PASS |
| `LiteInterpreterTest.Prim` | PASS |
| `LiteInterpreterTest.PrimScalar` | PASS |
| `LiteInterpreterTest.LoadOrigJit` | PASS |
| `LiteInterpreterTest.WrongMethodName` | PASS |
| `LiteInterpreterTest.SetState` | PASS |
| `LiteInterpreterTest.BuiltinClass` | PASS |
| `LiteInterpreterTest.BuiltinFunction` | PASS |
| `LiteInterpreterTest.GetRuntimeByteCodeVersion` | PASS |
| `LiteInterpreterTest.GetRuntimeOperatorsVersion` | PASS |
| `LiteInterpreterTest.GetByteCodeVersion` | PASS |
| `LiteInterpreterTest.GetContainTypes` | PASS |
| `LiteInterpreterTest.BackPortByteCodeModelAllVersions` | PASS |
| `LiteInterpreterTest.GetRuntimeOpsAndInfo` | PASS |
| `LiteInterpreterTest.isCompatibleSuccess` | PASS |
| `LiteInterpreterTest.isCompatibleFail` | PASS |
| `LiteInterpreterTest.Eval` | PASS |
| `LiteInterpreterTest.FindWrongMethodName` | PASS |
| `LiteInterpreterTest.FindAndRunMethod` | PASS |
| `LiteInterpreterTest.RunMethodVariadic` | PASS |
| `LiteInterpreterTest.DuplicateSetState` | PASS |
| `LiteInterpreterTest.ExtraFiles` | PASS |
| `LiteInterpreterTest.OpNameExportFetchRootOperators` | PASS |
| `LiteInterpreterTest.DefaultArgsConv` | PASS |
| `LiteInterpreterTest.DefaultArgsPinv` | PASS |
| `LiteInterpreterTest.DefaultArgsTensorinvSpecifyDefault` | PASS |
| `LiteInterpreterTest.DefaultArgsPinvWithOutArg` | PASS |
| `LiteInterpreterTest.DefaultArgsWithOutArg` | PASS |
| `LiteInterpreterTest.TestExceptionStackWithTwoLevelModuleHierarchy` | PASS |
| `LiteInterpreterTest.OperatorCacheDifferentiatesDefaultArgs` | PASS |
| `LiteInterpreterTest.OperatorSize1` | PASS |
| `LiteInterpreterTest.OperatorTest2` | PASS |
| `RunTimeTest.ParseBytecode` | PASS |
| `RunTimeTest.ParseOperator` | PASS |
| `RunTimeTest.RuntimeCall` | PASS |
| `LiteInterpreterUpgraderTest.DivTensorV2` | PASS |
| `LiteInterpreterUpgraderTest.DivTensorOutV2` | PASS |
| `LiteInterpreterUpgraderTest.DivTensorInplaceV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarFloatV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarReciprocalFloatV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarReciprocalIntV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarScalarV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarIntV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarInplaceFloatV2` | PASS |
| `LiteInterpreterUpgraderTest.DivScalarInplaceIntV2` | PASS |
| `LiteInterpreterUpgraderTest.Upgrader` | PASS |
| `LiteInterpreterDirectTest.UpsampleNearest2d` | PASS |
| `LiteInterpreterDirectTest.CheckAttrAccess` | PASS |
| `LiteInterpreterDirectTest.MethodInvocation` | PASS |
| `LiteInterpreterDirectTest.Conv` | PASS |
| `LiteInterpreterDirectTest.Inline` | PASS |
| `LiteInterpreterDirectTest.Tuple` | PASS |
| `LiteInterpreterDirectTest.Dict` | PASS |
| `LiteInterpreterDirectTest.Prim` | PASS |
| `LiteInterpreterDirectTest.PrimScalar` | PASS |
| `LiteInterpreterDirectTest.WrongMethodName` | PASS |
| `LiteInterpreterDirectTest.SetState` | PASS |
| `LiteInterpreterDirectTest.BuiltinFunction` | PASS |
| `LiteInterpreterDirectTest.GetRuntimeByteCodeVersion` | PASS |
| `LiteInterpreterDirectTest.GetRuntimeOperatorsVersion` | PASS |
| `LiteInterpreterDirectTest.GetByteCodeVersion` | PASS |
| `LiteInterpreterDirectTest.GetRuntimeOpsAndInfo` | PASS |
| `LiteInterpreterDirectTest.Eval` | PASS |
| `LiteInterpreterDirectTest.FindWrongMethodName` | PASS |
| `LiteInterpreterDirectTest.FindAndRunMethod` | PASS |
| `LiteInterpreterDirectTest.RunMethodVariadic` | PASS |
| `LiteInterpreterDirectTest.DuplicateSetState` | PASS |
| `LiteInterpreterDirectTest.OpNameExportFetchRootOperators` | PASS |
| `LiteInterpreterDirectTest.DefaultArgsConv` | PASS |
| `LiteInterpreterDirectTest.DefaultArgsPinv` | PASS |
| `LiteInterpreterDirectTest.DefaultArgsTensorinvSpecifyDefault` | PASS |
| `LiteInterpreterDirectTest.DefaultArgsPinvWithOutArg` | PASS |
| `LiteInterpreterDirectTest.DefaultArgsWithOutArg` | PASS |
| `LiteInterpreterDirectTest.TestExceptionStackWithTwoLevelModuleHierarchy` | PASS |
| `LiteInterpreterDirectTest.OperatorCacheDifferentiatesDefaultArgs` | PASS |
| `LiteTrainerTest.Params` | PASS |
| `LiteTrainerTest.SGD` | PASS |
| `LiteTrainerTest.SequentialSampler` | PASS |
| `LiteTrainerTest.RandomSamplerReturnsIndicesInCorrectRange` | PASS |
| `LiteTrainerTest.RandomSamplerReturnsLessValuesForLastBatch` | PASS |
| `LiteTrainerTest.RandomSamplerResetsWell` | PASS |
| `LiteTrainerTest.RandomSamplerResetsWithNewSizeWell` | PASS |
| `MobileTest.SaveLoadParametersEmpty` | PASS |
| `MobileTest.SaveParametersDefaultsToZip` | PASS |
| `MobileTest.SaveParametersCanUseFlatbuffer` | PASS |
| `MobileTest.SaveLoadParametersUsingFlatbuffers` | PASS |
| `MobileTest.LoadParametersUnexpectedFormatShouldThrow` | PASS |
| `MobileTest.LoadParametersEmptyDataShouldThrow` | PASS |
| `MobileTest.LoadParametersMalformedFlatbuffer` | PASS |
| `MemoryDAGTest.Basic` | PASS |
| `InternedStringsTest.Basic` | PASS |
| `FromQualStringTest.Basic` | PASS |
| `THNNConvTest.Basic` | PASS |
| `ATenNativeBatchNormTest.Basic` | PASS |
| `CustomFusionTest.Basic` | PASS |
| `CustomFusionTest.NestedBlocks` | PASS |
| `ControlFlowTest.Basic` | PASS |
| `ProtoTest.Basic` | PASS |
| `SchemaParserTest.NestedArrays` | PASS |
| `SchemaParserTest.OutVariant` | PASS |
| `SchemaParserTest.NamedReturns` | PASS |
| `SchemaParserTest.Futures` | PASS |
| `SchemaParserTest.AnnotatedAliasSets` | PASS |
| `SchemaParserTest.TensorListAnnotatedAliasSets` | PASS |
| `SchemaParserTest.AnnotatedAliasWithoutBeforeSet` | PASS |
| `SchemaParserTest.BeforeAfterSets` | PASS |
| `SchemaParserTest.BeforeAfterSets2` | PASS |
| `TopologicalIndexTest.Basic` | PASS |
| `TopologicalIndexTest.Reindex` | PASS |
| `RecordFunctionTest.TracedTestInputsOutputs` | PASS |
| `RecordFunctionTest.SampledCallbacks` | PASS |
| `RecordFunctionTest.RecordFunctionGuard` | PASS |
| `RecordFunctionTest.Callbacks` | PASS |
| `RecordFunctionTest.ShouldRun` | PASS |
| `RecordFunctionTest.Basic` | PASS |
| `RecordFunctionTest.OperatorNameOverload` | PASS |
| `ThreadLocalDebugInfoTest.Basic` | PASS |
| `TestSymIntArrayRef.BasicConversion` | PASS |
| `TestSymInt.NarrowCopyWithSymbolicInt` | PASS |
| `TestSymInt.NarrowCopy` | PASS |
| `TestSymInt.AddSymbolicInt` | PASS |
| `FallbackGraphsTest.Basic` | PASS |
| `NoneSchemaMatchTest.Basic` | PASS |
| `PassManagementTest.Basic` | PASS |
| `LoopPeelerTest.NoInductionVariableUse` | PASS |
| `LoopPeelerTest.YesInductionVariableUse` | PASS |
| `LoopPeelerTest.LoopWithTerminationCondition` | PASS |
| `LoopPeelerTest.SimpleNestedLoops` | PASS |
| `LoopPeelerTest.SimpleNestedLoops2` | PASS |
| `JitTracing.Basic` | PASS |
| `InsertAndEliminateRedundantGuardsTest.Basic` | PASS |
| `InsertBailOutsTest.Basic` | PASS |
| `ProfilerTest.Basic` | PASS |
| `ProfilerTest.OptionalProfiling` | PASS |
| `CallStackTest.Basic` | PASS |
| `CallStackTest.Caching` | PASS |
| `InlinedCallStackTest.BlockAnnotation` | PASS |
| `InlinedCallStackTest.SelfCallMethods` | PASS |
| `AutogradSymbolsTest.Basic` | PASS |
| `DefaultArgTypeHintingTest.Basic` | PASS |
| `FuturesTest.Basic` | PASS |
| `FuturesTest.Error` | PASS |
| `FuturesTest.Then` | PASS |
| `FuturesTest.CollectAll` | PASS |
| `FuturesTest.CollectAny` | PASS |
| `FutureTest.SparseTensor` | PASS |
| `TLSFutureCallbacksTest.Basic` | PASS |
| `ProfilerDisableInCallbackTest.Basic` | PASS |
| `RecordDebugHandles.Basic` | SKIP |
| `RecordDebugHandles.ScopedCallbacks` | PASS |
| `IValueKWargsTest.Basic` | PASS |
| `ComputeFlopsTest.Basic` | PASS |
| `TestConstant.TensorGrad` | PASS |
| `TestMutation.Basic` | PASS |
| `TestInplaceToFunctionalActivation.Basic` | PASS |
| `TestRegisterShapeOp.Basic` | PASS |
| `TestFunctionalToInplaceActivation.Basic` | PASS |
| `TestFunctionExecutor.SimpleExecutorTest` | PASS |
| `TestFunctionExecutor.RunDecompositionTest` | PASS |
| `TestShapeGraphLinting.Basic` | PASS |
| `Composed.ComposedOp` | PASS |
| `ConstantPropagation.CustomClassesCanBePropagated` | PASS |
| `MobileTypeParserTest.Int` | PASS |
| `MobileTypeParserTest.NestedContainersAnnotationStr` | PASS |
| `MobileTypeParserTest.TorchBindClass` | PASS |
| `MobileTypeParserTest.ListOfTorchBindClass` | PASS |
| `MobileTypeParserTest.NestedContainersAnnotationStrWithSpaces` | PASS |
| `MobileTypeParserTest.NamedTuple` | PASS |
| `MobileTypeParserTest.DictNestedNamedTupleTypeList` | PASS |
| `MobileTypeParserTest.NamedTupleNestedNamedTupleTypeList` | PASS |
| `MobileTypeParserTest.NamedTupleNestedNamedTuple` | PASS |
| `MobileTypeParserTest.Empty` | PASS |
| `MobileTypeParserTest.TypoRaises` | PASS |
| `MobileTypeParserTest.MismatchBracketRaises` | PASS |
| `MobileTypeParserTest.MismatchBracketRaises2` | PASS |
| `MobileTypeParserTest.DictWithoutValueRaises` | PASS |
| `MobileTypeParserTest.ListArgCountMismatchRaises` | PASS |
| `MobileTypeParserTest.DictArgCountMismatchRaises` | PASS |
| `MobileTypeParserTest.ValidTypeWithExtraStuffRaises` | PASS |
| `MobileTypeParserTest.NonIdentifierRaises` | PASS |
| `MobileTypeParserTest.DictNestedNamedTupleTypeListRaises` | PASS |
| `ModuleAPITest.MethodRunAsync` | PASS |
| `ModuleAPITest.Clone` | PASS |
| `ModuleAPITest.CloneWithModuleInterface` | PASS |
| `ModuleAPITest.Copy` | PASS |
| `ModuleAPITest.DeepCopy` | PASS |
| `ModuleAPITest.DeepCopyString` | PASS |
| `ModuleAPITest.DeepCopyEnum` | PASS |
| `ModuleAPITest.DeepCopyPreservesAliasing` | PASS |
| `ModuleAPITest.Constants` | PASS |
| `ModuleAPITest.Parameters` | PASS |
| `ModuleAPITest.Define` | PASS |
| `ModuleAPITest.Freezing` | PASS |
| `ModuleAPITest.OfiFreezesTraining` | PASS |
| `ModuleAPITest.OfiFreezesNoForward` | PASS |
| `PeepholeOptimizeTest.IsAndIsNot` | PASS |
| `PeepholeOptimizeTest.IsAndIsNot2` | PASS |
| `PeepholeOptimizeTest.IsAndIsNot3` | PASS |
| `PeepholeOptimizeTest.UnwrapOptional` | PASS |
| `PeepholeOptimizeTest.UnwrapOptional2` | PASS |
| `PeepholeOptimizeTest.AddMMFusion` | PASS |
| `QualifiedNameTest.PrefixConstruction` | PASS |
| `QualifiedNameTest.DottedConstruction` | PASS |
| `QualifiedNameTest.BadInputRaises` | PASS |
| `QualifiedNameTest.Equality` | PASS |
| `QualifiedNameTest.IsPrefixOf` | PASS |
| `SerializationTest.ExtraFilesHookPreference` | PASS |
| `SerializationTest.ExtraFileHooksNoSecret` | PASS |
| `SerializationTest.ExtraFileHooksWithSecret` | PASS |
| `SerializationTest.TypeTags` | PASS |
| `SerializationTest.ObjLoaderRestoresTypeTagsForLegacyArchive` | PASS |
| `SerializationTest.ObjLoaderWithoutVersionRestoresTypeTags` | PASS |
| `SerializationTest.ObjLoaderSkipsTypeTagRestorationForModernArchive` | PASS |
| `SerializationTest.ParentDirNotExist` | PASS |
| `SerializationTest.CalculateNecessaryArgsTest` | PASS |
| `SerializationTest.TestPickleAppend` | PASS |
| `TestSourceRoundTrip.UpsampleNearest2d` | PASS |
| `TestSourceRoundTrip.CheckAttrAccess` | PASS |
| `TestSourceRoundTrip.MethodInvocation` | PASS |
| `TestSaveLoad.LoadWithoutDebugInfo` | PASS |
| `FunctionSchemaIsAliasingTest.Basic` | PASS |
| `FunctionSchemaIsAliasingTest.InvalidArgument` | PASS |
| `FunctionSchemaIsMutableTest.Basic` | PASS |
| `FunctionSchemaIsMutableTest.InvalidArgument` | PASS |
| `SchemaInfoIsMutableTest.Basic` | PASS |
| `SchemaInfoIsMutableTest.InvalidArgument` | PASS |
| `SchemaInfoIsMutableTest.AliasingInputs` | PASS |
| `SchemaInfoIsMutableTest.InstanceNorm` | PASS |
| `SchemaInfoIsMutableTest.BatchNorm` | PASS |
| `SchemaInfoIsNonDeterministicTest.Basic` | PASS |
| `SchemaInfoIsNonDeterministicTest.Dropout` | PASS |
| `FunctionSchemaMayAliasTest.Basic` | PASS |
| `FunctionSchemaMayAliasTest.InvalidArgument` | PASS |
| `FunctionSchemaMayAliasTest.Wildcard` | PASS |
| `SchemaInfoMayAliasTest.AliasingInputs` | PASS |
| `SchemaInfoMayAliasTest.AliasingOutputs` | PASS |
| `SchemaInfoMayAliasTest.AliasingInputOutput` | PASS |
| `SchemaInfoMayAliasTest.MultipleWildcardInputs` | PASS |
| `SchemaInfoMayAliasTest.MultipleNonWildcardInputs` | PASS |
| `SchemaInfoMayAliasTest.MultipleNonWildcardOutputs` | PASS |
| `SchemaInfoMayAliasTest.MismatchingTypes` | PASS |
| `FunctionSchemaMayContainAliasTest.Basic` | PASS |
| `FunctionSchemaMayContainAliasTest.Wildcard` | PASS |
| `FunctionSchemaMayContainAliasTest.InputAndOutputContainers` | PASS |
| `SchemaInfoMayContainAliasTest.ContainAliasInputsEqual` | PASS |
| `SchemaInfoMayContainAliasTest.ContainAliasInputsContained` | PASS |
| `SchemaInfoMayContainAliasTest.ContainAliasOutputs` | PASS |
| `SchemaInfoMayContainAliasTest.ContainAliasInputOutput` | PASS |
| `SchemaInfoMayContainAliasTest.InputAndOutputContainers` | PASS |
| `SchemaInfoMayContainAliasTest.Wildcard` | PASS |
| `SchemaMatchingTest.VarType` | PASS |
| `SchemaMatchingTest.VarType2` | PASS |
| `StackOptTest.UseVariadicStack` | PASS |
| `StackOptTest.UseVariadicStackReplaceMultiple` | PASS |
| `StackOptTest.UseVariadicStackWithMultipleListUses` | PASS |
| `StackOptTest.UseVariadicStackWithListMutationAfterCat` | PASS |
| `StackOptTest.UseVariadicStackWithListMutationBeforeCat` | PASS |
| `StackOptTest.UseVariadicStackWithMultipleListMutations` | PASS |
| `SubgraphMatcherTest.Trivial1` | PASS |
| `SubgraphMatcherTest.Trivial2` | PASS |
| `SubgraphMatcherTest.Trivial3` | PASS |
| `SubgraphMatcherTest.Trivial4` | PASS |
| `SubgraphMatcherTest.Linear1` | PASS |
| `SubgraphMatcherTest.Linear2` | PASS |
| `SubgraphMatcherTest.Diamond1` | PASS |
| `SubgraphMatcherTest.Diamond2` | PASS |
| `SubgraphMatcherTest.XPattern` | PASS |
| `SubgraphMatcherTest.MultipleMatches` | PASS |
| `SubgraphMatcherTest.OverlappingMatches` | PASS |
| `SubgraphMatcherTest.MatchInBasicBlocks1` | PASS |
| `SubgraphMatcherTest.MatchInBasicBlocks2` | PASS |
| `SubgraphMatcherTest.MatchesAttributes` | PASS |
| `SubgraphMatcherTest.BadPattern` | PASS |
| `SubgraphMatcherTest.MultiOutput` | PASS |
| `SubgraphRewriterTest.FilterMatch` | PASS |
| `SubgraphRewriterTest.FilterNoMatch` | PASS |
| `SubgraphRewriterTest.MultiOutput` | PASS |
| `SubgraphRewriterTest.OutputType` | PASS |
| `SubgraphUtilsTest.Basic` | PASS |
| `SubgraphUtilsTest.MergeSubgraphs` | PASS |
| `SubgraphUtilsTest.GraphName` | PASS |
| `TETest.RemoveProfiling` | PASS |
| `UnionTypeTest.UnionOperatorEquals` | PASS |
| `UnionTypeTest.UnionCreate_OptionalT1AndOptionalT2` | PASS |
| `UnionTypeTest.UnionCreate_OptionalTAndT` | PASS |
| `UnionTypeTest.UnionCreate_TupleWithSubtypingRelationship` | PASS |
| `UnionTypeTest.UnionCreate_ContainerTAndT` | PASS |
| `UnionTypeTest.UnionCreate_OptionalContainerTAndContainerTAndT` | PASS |
| `UnionTypeTest.Subtyping_NumberType` | PASS |
| `UnionTypeTest.Subtyping_OptionalType` | PASS |
| `ScriptProfileTest.Basic` | PASS |
| `ScriptProfileTest.CallingOrder` | PASS |
| `ShapeAnalysisTest.DynamicShapesFusion` | PASS |
| `ShapeAnalysisTest.MovingConstantOutOfFusionGroups` | PASS |
| `ShapeAnalysisTest.SymbolicShapeAPI` | PASS |
| `ShapeAnalysisTest.BoundedSymbolicShapes` | PASS |
| `ShapeAnalysisTest.SymbolicShapeCaching` | PASS |
| `ShapeAnalysisTest.ShapeCacheMultipleFns` | PASS |
| `ShapeAnalysisTest.TestShapeMultipleReturns` | PASS |
| `JitLoggingTest.CheckSetLoggingLevel` | PASS |
| `JitLoggingTest.CheckSetMultipleLogLevels` | PASS |
| `JitLoggingTest.CheckLoggingLevelAfterUnset` | PASS |
| `JitLoggingTest.CheckAfterChangingLevel` | PASS |
| `JitLoggingTest.CheckOutputStreamSetting` | PASS |
| `FileFormatTest.IdentifiesFlatbufferStream` | PASS |
| `FileFormatTest.IdentifiesZipStream` | PASS |
| `FileFormatTest.FlatbufferTakesPrecedence` | PASS |
| `FileFormatTest.HandlesUnknownStream` | PASS |
| `FileFormatTest.ShortStreamIsUnknown` | PASS |
| `FileFormatTest.EmptyStreamIsUnknown` | PASS |
| `FileFormatTest.BadStreamIsUnknown` | PASS |
| `FileFormatTest.StreamOffsetIsObservedAndRestored` | PASS |
| `FileFormatTest.HandlesMissingFile` | PASS |
| `FlatbufferTest.LoadMalformedModule` | PASS |
| `FlatbufferTest.UpsampleNearest2d` | PASS |
| `FlatbufferTest.UpsampleNearest2dWithCopyTensorMemory` | PASS |
| `FlatbufferTest.CheckAttrAccess` | PASS |
| `FlatbufferTest.MethodInvocation` | PASS |
| `FlatbufferTest.FlatbufferBackPortTest` | PASS |
| `FlatbufferTest.ExtraFiles` | PASS |
| `FlatbufferTest.Conv` | PASS |
| `FlatbufferTest.ConvWithCopyTensorMemory` | PASS |
| `FlatbufferTest.Inline` | PASS |
| `FlatbufferTest.InlineWithCopyTensorMemory` | PASS |
| `FlatbufferTest.Tuple` | PASS |
| `FlatbufferTest.Dict` | PASS |
| `FlatbufferTest.Prim` | PASS |
| `FlatbufferTest.PrimScalar` | PASS |
| `FlatbufferTest.WrongMethodName` | PASS |
| `FlatbufferTest.SetState` | PASS |
| `FlatbufferTest.BuiltinClass` | PASS |
| `FlatbufferTest.BuiltinFunction` | PASS |
| `FlatbufferTest.Eval` | PASS |
| `FlatbufferTest.FindWrongMethodName` | PASS |
| `FlatbufferTest.FindAndRunMethod` | PASS |
| `FlatbufferTest.RunMethodVariadic` | PASS |
| `FlatbufferTest.DuplicateSetState` | PASS |
| `FlatbufferTest.OpNameExportFetchRootOperators` | PASS |
| `FlatbufferTest.DefaultArgsConv` | PASS |
| `FlatbufferTest.DefaultArgsPinv` | PASS |
| `FlatbufferTest.DefaultArgsTensorinvSpecifyDefault` | PASS |
| `FlatbufferTest.DefaultArgsPinvWithOutArg` | PASS |
| `FlatbufferTest.DefaultArgsWithOutArg` | PASS |
| `FlatbufferTest.OperatorCacheDifferentiatesDefaultArgs` | PASS |
| `FlatbufferTest.OperatorSize1` | PASS |
| `FlatbufferTest.BoolAndDoubleList` | PASS |
| `FlatbufferTest.OperatorTest2` | PASS |
| `FlatbufferTest.DetachedBufferSmoke` | PASS |
| `FlatbufferTest.DetachedBufferNullOwner` | PASS |
| `TestSourceFlatbuffer.UpsampleNearest2d` | PASS |
| `TestSourceFlatbuffer.CheckAttrAccess` | PASS |
| `TestSourceFlatbuffer.MethodInvocation` | PASS |
| `FlatbufferUpgraderTest.DivTensorV2` | PASS |
| `FlatbufferUpgraderTest.DivTensorOutV2` | PASS |
| `FlatbufferUpgraderTest.DivTensorInplaceV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarFloatV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarReciprocalFloatV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarReciprocalIntV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarScalarV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarIntV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarInplaceFloatV2` | PASS |
| `FlatbufferUpgraderTest.DivScalarInplaceIntV2` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/0` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/1` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/2` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNorm/3` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/0` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/1` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/2` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchAndInstanceNormTrainingUnknown/3` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/0` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/1` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/2` | PASS |
| `AliasAnalysisTest/BatchAndInstanceNormFixture.BatchNormTrainingWithNoMeanOrVar/3` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/0` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/1` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/2` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/3` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/4` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/5` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/6` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/7` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/8` | PASS |
| `PyTorch/LiteInterpreterDynamicTypeTestFixture.Conformance/9` | PASS |
