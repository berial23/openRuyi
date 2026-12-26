# test_aoti_abi_check · 1–104

[Back to the test item](../riscv64-commands-and-output.md#on-4)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/lib64/python3.15/site-packages/torch/bin/test_aoti_abi_check
```

104 passed.

| Case | Result |
|---|---|
| <code>TestAccessor.HeaderOnlyTensorAccessor</code> | PASS |
| <code>TestAccessor.HeaderOnlyGenericPackedTensorAccessor</code> | PASS |
| <code>TestCast.TestConvert</code> | PASS |
| <code>TestCast.TestBitcast</code> | PASS |
| <code>TestCopysign.TestFloatingPoint</code> | PASS |
| <code>TestCopysign.TestHalfAndBFloat16</code> | PASS |
| <code>TestDeviceType.TestDeviceType</code> | PASS |
| <code>TestDispatchV2.AT_FLOAT8_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_INTEGRAL_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_FLOATING_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_INTEGRAL_TYPES_V2_</code> | PASS |
| <code>TestDispatchV2.AT_COMPLEX_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_QINT_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_ALL_TYPES_</code> | PASS |
| <code>TestDispatchV2.AT_ALL_TYPES_AND_COMPLEX_</code> | PASS |
| <code>TestThoDispatchV2.AT_FLOAT8_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_INTEGRAL_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_FLOATING_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_BAREBONES_UNSIGNED_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_INTEGRAL_TYPES_V2_</code> | PASS |
| <code>TestThoDispatchV2.AT_COMPLEX_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_QINT_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_ALL_TYPES_</code> | PASS |
| <code>TestThoDispatchV2.AT_ALL_TYPES_AND_COMPLEX_</code> | PASS |
| <code>TestDtype.TestBFloat16</code> | PASS |
| <code>TestDtype.TestFloat8_e4m3fn</code> | PASS |
| <code>TestDtype.TestFloat8_e4m3fuz</code> | PASS |
| <code>TestDtype.TestFloat8_e5m2</code> | PASS |
| <code>TestDtype.TestFloat8_e5m2fnuz</code> | PASS |
| <code>TestDtype.TestFloat8_e8m0fnu</code> | PASS |
| <code>TestDtype.TestFloat4</code> | PASS |
| <code>TestDtype.TestHalf</code> | PASS |
| <code>TestDtype.TestComplexFloat</code> | PASS |
| <code>TestDtype.TestIsComplex</code> | PASS |
| <code>TestDtype.TestScalarValueType</code> | PASS |
| <code>TestDtype.TestComplexNumericLimitsAndIsnan</code> | PASS |
| <code>TestDtype.TestQuintsQintsAndBits</code> | PASS |
| <code>TestDtype.TestScalarType</code> | PASS |
| <code>TestExceptions.TestStdTorchCheck</code> | PASS |
| <code>TestExceptions.TestTorchErrorCodeCheck</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestEmpty</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestSingleton</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestAPIs</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestFromInitializerList</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestFromRange</code> | PASS |
| <code>TestHeaderOnlyArrayRef.TestEqualityOperators</code> | PASS |
| <code>TestIrange.TestRange</code> | PASS |
| <code>TestIrange.TestEnd</code> | PASS |
| <code>TestIrange.TestEmptyReverseRange</code> | PASS |
| <code>TestLayout.TestLayout</code> | PASS |
| <code>TestLoad.TestLoadScalar</code> | PASS |
| <code>TestLoad.TestLoadBool</code> | PASS |
| <code>TestMacros.TestC10API</code> | PASS |
| <code>TestMath.TestDivFloor</code> | PASS |
| <code>TestMath.TestIsNan</code> | PASS |
| <code>TestMath.TestIsInf</code> | PASS |
| <code>TestMath.TestIsReducedFloatingPoint</code> | PASS |
| <code>TestMathConstants.TestDoubleConstants</code> | PASS |
| <code>TestMathConstants.TestReducedPrecisionSpecializations</code> | PASS |
| <code>TestMemoryFormat.TestMemoryFormat</code> | PASS |
| <code>TestMemoryFormat.get_contiguous_memory_format</code> | PASS |
| <code>MetaprogrammingTest.TupleElements_subsetSelection</code> | PASS |
| <code>MetaprogrammingTest.TupleElements_reorderSelection</code> | PASS |
| <code>MetaprogrammingTest.TupleTake_nonemptyPrefix</code> | PASS |
| <code>MetaprogrammingTest.TupleTake_fullPrefix</code> | PASS |
| <code>MetaprogrammingTest.TupleTake_negative</code> | PASS |
| <code>MetaprogrammingTest.TupleSlice_middle</code> | PASS |
| <code>MetaprogrammingTest.TupleSlice_full</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_simple</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_mapperTakesDifferentButConvertibleType</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_mapperTakesConstRef</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_mapsToDifferentTypes</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_differentiatesLRValueReferences</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_canWorkWithMovableOnlyType</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_doesntUnecessarilyCopyValues</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_doesntUnecessarilyMoveValues</code> | PASS |
| <code>MetaprogrammingTest.TupleMap_canBeUsedWithAutoLambdas</code> | PASS |
| <code>TestRand.TestRandn</code> | PASS |
| <code>TestRand.TestRandint64</code> | PASS |
| <code>TestScalarType.ScalarTypeToCPPTypeT</code> | PASS |
| <code>TestScalarType.CppTypeToScalarType</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_EXCEPT_COMPLEX_HALF_F8NZ</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_WITH_COMPLEX_AND_QINTS</code> | PASS |
| <code>TestScalarType.AT_FORALL_INT_TYPES</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_AND</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_AND2</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_AND3</code> | PASS |
| <code>TestScalarType.AT_FORALL_SCALAR_TYPES_AND7</code> | PASS |
| <code>TestScalarType.AT_FORALL_QINT_TYPES</code> | PASS |
| <code>TestScalarType.AT_FORALL_FLOAT8_TYPES</code> | PASS |
| <code>TestScalarType.AT_FORALL_COMPLEX_TYPES</code> | PASS |
| <code>TestScalarType.toString</code> | PASS |
| <code>TestScalarType.operator_left_shift</code> | PASS |
| <code>TestScalarType.toUnderlying</code> | PASS |
| <code>TestScalarType.isQIntType</code> | PASS |
| <code>TestVec.TestAdd</code> | PASS |
| <code>TestVec.TestMax</code> | PASS |
| <code>TestVec.TestMin</code> | PASS |
| <code>TestVec.TestConvert</code> | PASS |
| <code>TestVec.TestClampMin</code> | PASS |
| <code>TestVecHalf.TestConversion</code> | PASS |
