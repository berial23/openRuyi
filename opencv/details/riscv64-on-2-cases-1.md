# opencv_test_core · riscv64 · 1–1100

1,100 passed

```sh
/usr/bin/opencv_test_core
```

| Case | Result |
|---|---|
| `Core_TLS.HandleThreadTermination` | PASS |
| `Core_TLS.AccumulatorHoldData_detachData` | PASS |
| `Core_TLS.AccumulatorHoldData_gather` | PASS |
| `CommandLineParser.testFailure` | PASS |
| `CommandLineParser.testHas_noValues` | PASS |
| `CommandLineParser.testHas_TrueValues` | PASS |
| `CommandLineParser.testHas_TrueValues1` | PASS |
| `CommandLineParser.testHas_FalseValues0` | PASS |
| `CommandLineParser.testBoolOption_noArgs` | PASS |
| `CommandLineParser.testBoolOption_noValues` | PASS |
| `CommandLineParser.testBoolOption_TrueValues` | PASS |
| `CommandLineParser.testBoolOption_FalseValues` | PASS |
| `CommandLineParser.testBoolOption_InvalidValue` | PASS |
| `CommandLineParser.testBoolOption_InvalidNumericValue` | PASS |
| `CommandLineParser.testPositional_noArgs` | PASS |
| `CommandLineParser.testPositional_default` | PASS |
| `CommandLineParser.testPositional_withFlagsBefore` | PASS |
| `CommandLineParser.testPositional_withFlagsAfter` | PASS |
| `CommandLineParser.testEmptyStringValue` | PASS |
| `CommandLineParser.positional_regression_5074_equal_sign` | PASS |
| `CommandLineParser.testScalar` | PASS |
| `AutoBuffer.allocate_test` | PASS |
| `Samples.findFile` | PASS |
| `Samples.findFile_missing` | PASS |
| `UMatTestReshape.reshape_ndims_2` | PASS |
| `UMatTestReshape.reshape_ndims_4` | PASS |
| `UMatTestRoi.adjustRoiOverflow` | PASS |
| `UMat.BufferPoolGrowing` | PASS |
| `UMat.Sync` | PASS |
| `UMat.SyncTemp` | PASS |
| `UMat.CopyToIfDeviceCopyIsObsolete` | PASS |
| `UMat.setOpenCL` | PASS |
| `UMat.ReadBufferRect` | PASS |
| `UMat.synchronization_map_unmap` | PASS |
| `UMat.async_unmap` | PASS |
| `UMat.unmap_in_class` | PASS |
| `UMat.map_unmap_counting` | PASS |
| `UMat.async_cleanup_without_call_chain_warning` | PASS |
| `UMat.copyToConvertTo_Empty` | PASS |
| `UMat.mat_umat_sync` | PASS |
| `UMat.testTempObjects_UMat` | PASS |
| `UMat.testTempObjects_Mat` | PASS |
| `UMat.testWrongLifetime_UMat` | PASS |
| `UMat.testWrongLifetime_Mat` | PASS |
| `UMat.testTempObjects_Mat_issue_8693` | PASS |
| `UMat.resize_Mat_issue_13577` | PASS |
| `UMat.exceptions_refcounts_issue_20594` | PASS |
| `UMat.copy_scalar` | PASS |
| `UMat.copyTo_across_allocators` | PASS |
| `UMat.reshape_1d` | PASS |
| `UMat.reshape_0d` | PASS |
| `UMat.reshape_empty` | PASS |
| `Core_UMat.base` | PASS |
| `Core_UMat.getUMat` | PASS |
| `Core_StatParallelMinMax.first_occurrence` | PASS |
| `Core_MatShape.shape_ops` | PASS |
| `Core_MatShape.shape_ops_block_layout` | PASS |
| `Core_ShapeOps.views_and_copies` | PASS |
| `Core_RotatedRect.three_point_constructor` | PASS |
| `Core_ReduceND.random` | PASS |
| `Core_ReduceND.reduce_matches_2d` | PASS |
| `Core_ReduceND.reduce_nd_input` | PASS |
| `Core_ReduceND.special_cases` | PASS |
| `Core_Rand.quality` | PASS |
| `Core_Rand.range` | PASS |
| `Core_Rand.Regression_Stack_Corruption` | PASS |
| `Core_Rand.parallel_for_stable_results` | PASS |
| `Core_RNG_MT19937.regression` | PASS |
| `QuatTest.constructor` | PASS |
| `QuatTest.basicfuns` | PASS |
| `QuatTest.test_operator` | PASS |
| `QuatTest.quatAttrs` | PASS |
| `QuatTest.interpolation` | PASS |
| `QuatTest.EulerAngles` | PASS |
| `Core_Quat.smallVectorTrigonometric32f` | PASS |
| `Core_Quat.smallVectorTrigonometric64f` | PASS |
| `DualQuatTest.constructor` | PASS |
| `DualQuatTest.test_operator` | PASS |
| `DualQuatTest.basic_ops` | PASS |
| `DualQuatTest.interpolation` | PASS |
| `Core_Ptr.default_ctor` | PASS |
| `Core_Ptr.owning_ctor` | PASS |
| `Core_Ptr.sharing_ctor` | PASS |
| `Core_Ptr.assignment` | PASS |
| `Core_Ptr.release` | PASS |
| `Core_Ptr.reset` | PASS |
| `Core_Ptr.swap` | PASS |
| `Core_Ptr.accessors` | PASS |
| `Core_Ptr.casts` | PASS |
| `Core_Ptr.comparisons` | PASS |
| `Core_Ptr.make` | PASS |
| `Core_Ptr.specialized_deleter` | PASS |
| `Core_Ptr.specialized_deleter_via_reset` | PASS |
| `Core_Array.expressions` | PASS |
| `Core_Array.basic_operations` | PASS |
| `Core_SparseMat.iterations` | PASS |
| `Core_SparseMat.footprint` | PASS |
| `MatTestRoi.adjustRoiOverflow` | PASS |
| `MatTestRoi.adjustRoiUndefinedBehavior` | PASS |
| `Core_sort.large_integers` | PASS |
| `Core_sortIdx.regression_8941` | PASS |
| `Core_Mat.augmentation_operations_9688` | PASS |
| `Core_Mat.issue4457_pass_null_ptr` | PASS |
| `Core_Mat.reshape_1942` | PASS |
| `Core_Mat.reshape_ndims_2` | PASS |
| `Core_Mat.reshape_ndims_4` | PASS |
| `Core_Mat.reinterpret_Mat_8UC3_8SC3` | PASS |
| `Core_Mat.reinterpret_Mat_8UC4_32FC1` | PASS |
| `Core_Mat.reinterpret_OutputArray_8UC3_8SC3` | PASS |
| `Core_Mat.reinterpret_OutputArray_8UC4_32FC1` | PASS |
| `Core_Mat.push_back` | PASS |
| `Core_Mat.copyToConvertTo_Empty` | PASS |
| `Core_Mat.copyNx1ToVector` | PASS |
| `Core_Mat.copyMakeBoderUndefinedBehavior` | PASS |
| `Core_Mat.zeros` | PASS |
| `Core_Mat.regression_9507` | PASS |
| `Core_Mat.extractChannel_inplace_29568` | PASS |
| `Core_Mat.empty` | PASS |
| `Core_Mat.fitSameSize_keeps_layout` | PASS |
| `Core_MatExpr.empty_check_15760` | PASS |
| `Core_MatExpr.mul_scalar_use_after_scope_23577` | PASS |
| `Core_MatExpr.issue_13926` | PASS |
| `Core_MatExpr.issue_16655` | PASS |
| `Core_MatExpr.issue_16689` | PASS |
| `Core_Arithm.same_shape_is_elementwise` | PASS |
| `Core_Arithm.scalar_vs_4x1_64F_array` | PASS |
| `Core_Arithm.mul_overflow_28557` | PASS |
| `Core_Arithm.mul_overflow_tail_and_inplace` | PASS |
| `Core_Arithm.addWeighted_fp64_uses_fp32_intermediate_29880` | PASS |
| `Core_Arithm.inRange_unsupported_depth_30153` | PASS |
| `Core_Arithm.sum_unsupported_depth` | PASS |
| `Core_Arithm.min_empty` | PASS |
| `Core_Arithm.empty_sum` | PASS |
| `Core_Arithm.mul_8u_8s_uses_fp32_intermediate` | PASS |
| `Core_Arithm.div_8u_8s_uses_fp32_intermediate` | PASS |
| `Core_Arithm.addWeighted_8u_8s_uses_fp32_intermediate` | PASS |
| `OCL_Context.createFromDevice` | PASS |
| `OCL_OpenCLExecutionContextDefault.basic` | PASS |
| `OCL_OpenCLExecutionContextDefault.createAndBind` | PASS |
| `Core_EW_Compile.addweighted_f32` | PASS |
| `Core_EW_Compile.mixed_u8_inserts_casts` | PASS |
| `Core_EW_Compile.multi_output_tuple` | PASS |
| `Core_EW_Compile.temp_buffer_reuse` | PASS |
| `Core_EW_Compile.promoteArith_rules` | PASS |
| `Core_EW_Slice.binary_f32_same_shape` | PASS |
| `Core_EW_Slice.pow_f32_scalar_exp` | PASS |
| `Core_EW_Slice.broadcast_row_col` | PASS |
| `Core_EW_Slice.broadcast_channel` | PASS |
| `Core_EW_Slice.cast_basic` | PASS |
| `Core_EW_AddSub.saturation_s32_u32` | PASS |
| `Core_TransposeND.random` | PASS |
| `Core_TransposeND.odd_step` | PASS |
| `Core_TransposeND.inplace` | PASS |
| `Core_TransposeND.empty_keeps_buffer` | PASS |
| `Core_TransposeND.invalid_order` | PASS |
| `Core_FlipND.random` | PASS |
| `Core_FlipND.inplace` | PASS |
| `Core_FlipND.inplace_roi` | PASS |
| `Core_ConcatND.random` | PASS |
| `Core_ConcatND.matches_hconcat_vconcat` | PASS |
| `Core_ConcatND.large` | PASS |
| `Core_ConcatND.invalid` | PASS |
| `Core_ConcatND.input_aliases_dst` | PASS |
| `Core_SplitND.random` | PASS |
| `Core_SplitND.invalid` | PASS |
| `Core_TileND.random` | PASS |
| `Core_TileND.matches_repeat` | PASS |
| `Core_TileND.large` | PASS |
| `Core_SliceND.random` | PASS |
| `Core_SliceND.reverse_whole_axis` | PASS |
| `Core_SliceND.invalid` | PASS |
| `Core_NDTransform.scalar` | PASS |
| `Core_OutputArrayCreate._1997` | PASS |
| `Core_OutputArrayCreate._13772` | PASS |
| `Core_SaturateCast.NegativesAreClipped` | PASS |
| `Core_SaturateCast.FloatToIntSaturation` | PASS |
| `Core_SaturateCast.RoundHalfToEven` | PASS |
| `Core_SaturateCast.IntToNarrowerIntBoundaries` | PASS |
| `Core_OutputArrayAssign._Matxd_Matd` | PASS |
| `Core_OutputArrayAssign._Matxd_Matf` | PASS |
| `Core_OutputArrayAssign._Matxf_Matd` | PASS |
| `Core_OutputArrayAssign._Matxd_UMatd` | PASS |
| `Core_OutputArrayAssign._Matxd_UMatf` | PASS |
| `Core_OutputArrayAssign._Matxf_UMatd` | PASS |
| `Core_OutputArray.FixedType` | PASS |
| `Core_String.find_last_of__with__empty_string` | PASS |
| `Core_String.end_method_regression` | PASS |
| `Core_Copy.repeat_regression_8972` | PASS |
| `Core_BorderInterpolate.wrap_no_overflow_29232` | PASS |
| `Core_CopyMakeBorder.empty_src_and_overflow` | PASS |
| `Core_MixChannels.empty_and_mismatched_inputs` | PASS |
| `Core_Repeat.empty_and_overflow` | PASS |
| `Core_Parallel.propagate_exceptions` | PASS |
| `Core_Parallel.propagate_fp_denormals_ignore_hint` | PASS |
| `Core_Version.consistency` | PASS |
| `Core_Check.testEQ_int_fail` | PASS |
| `Core_Check.testEQ_int_pass` | PASS |
| `Core_Check.testEQ_float_fail` | PASS |
| `Core_Check.testEQ_float_pass` | PASS |
| `Core_Check.testEQ_double_fail` | PASS |
| `Core_Check.testEQ_double_pass` | PASS |
| `Core_Check.testNE_int_fail` | PASS |
| `Core_Check.testNE_int_pass` | PASS |
| `Core_Check.testLE_int_fail` | PASS |
| `Core_Check.testLE_int_pass` | PASS |
| `Core_Check.testLT_int_fail` | PASS |
| `Core_Check.testLT_int_fail_eq` | PASS |
| `Core_Check.testLT_int_pass` | PASS |
| `Core_Check.testGE_int_fail` | PASS |
| `Core_Check.testGE_int_pass` | PASS |
| `Core_Check.testGT_int_fail` | PASS |
| `Core_Check.testGT_int_fail_eq` | PASS |
| `Core_Check.testGT_int_pass` | PASS |
| `Core_Check.testMatType_pass` | PASS |
| `Core_Check.testMatType_fail_1` | PASS |
| `Core_Check.testMatType_fail_2` | PASS |
| `Core_Check.testMatDepth_pass` | PASS |
| `Core_Check.testMatDepth_fail_1` | PASS |
| `Core_Check.testMatDepth_fail_2` | PASS |
| `Core_Check.testSize_1` | PASS |
| `Core_Allocation.alignedAllocation` | PASS |
| `Core_Types.trivially_copyable` | PASS |
| `Core_Types.trivially_copyable_extra` | PASS |
| `Negative_Test/Rect_Test/0.Overflows, where TypeParam = int` | PASS |
| `Negative_Test/Rect_Test/0.OnTheEdge, where TypeParam = int` | PASS |
| `Negative_Test/Rect_Test/1.Overflows, where TypeParam = float` | PASS |
| `Negative_Test/Rect_Test/1.OnTheEdge, where TypeParam = float` | PASS |
| `Negative_Test/Rect_Test/2.Overflows, where TypeParam = double` | PASS |
| `Negative_Test/Rect_Test/2.OnTheEdge, where TypeParam = double` | PASS |
| `Core_Rect.unsigned_intersection_no_underflow` | PASS |
| `TestFixtureSkip.NoBodyRun` | PASS |
| `TestSetUpSkip.NoBodyRun` | PASS |
| `Core_HardwareSupport.OutOfBounds` | PASS |
| `Core_KeyPoint.ConvertOutOfBounds` | PASS |
| `Core_EmptyMat.FuzzRegressions` | PASS |
| `Core_SolveCubicConstant.accuracy` | PASS |
| `Core_SolveCubicLinear.accuracy` | PASS |
| `Core_SolveCubicQuadratic.accuracy` | PASS |
| `Core_SolveCubicCubic.accuracy` | PASS |
| `Core_SolveCubicNormalizedCubic.accuracy` | PASS |
| `Core_SolveCubic.regression_27323` | PASS |
| `Core_SolveCubic.regression_27748` | PASS |
| `Core_SolvePoly.regression_5599` | PASS |
| `Core_SolvePoly.regression_23644` | PASS |
| `Core_SolvePoly.degree_2_polynomials` | PASS |
| `Core_SolvePoly.degree_4_polynomials` | PASS |
| `Core_SolvePoly.different_magnitudes_polynomials` | PASS |
| `Core_SolvePoly.invalid_inputs` | PASS |
| `Core_SolvePoly.accuracy` | PASS |
| `Core_CheckRange_Empty.accuracy` | PASS |
| `Core_CheckRange_INT_MAX.accuracy` | PASS |
| `Core_CheckRange_INT_MAX1.accuracy` | PASS |
| `Core_CheckRange.NaN` | PASS |
| `Core_CheckRange.Inf` | PASS |
| `Core_CheckRange.Inf_Minus` | PASS |
| `Negative_Test/Core_CheckRange/0.Negative, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/0.Negative3CN, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/0.Positive, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/0.Bounds, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/0.Zero, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/0.One, where TypeParam = signed char` | PASS |
| `Negative_Test/Core_CheckRange/1.Negative, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/1.Negative3CN, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/1.Positive, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/1.Bounds, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/1.Zero, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/1.One, where TypeParam = unsigned char` | PASS |
| `Negative_Test/Core_CheckRange/2.Negative, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/2.Negative3CN, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/2.Positive, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/2.Bounds, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/2.Zero, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/2.One, where TypeParam = short` | PASS |
| `Negative_Test/Core_CheckRange/3.Negative, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/3.Negative3CN, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/3.Positive, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/3.Bounds, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/3.Zero, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/3.One, where TypeParam = unsigned short` | PASS |
| `Negative_Test/Core_CheckRange/4.Negative, where TypeParam = int` | PASS |
| `Negative_Test/Core_CheckRange/4.Negative3CN, where TypeParam = int` | PASS |
| `Negative_Test/Core_CheckRange/4.Positive, where TypeParam = int` | PASS |
| `Negative_Test/Core_CheckRange/4.Bounds, where TypeParam = int` | PASS |
| `Negative_Test/Core_CheckRange/4.Zero, where TypeParam = int` | PASS |
| `Negative_Test/Core_CheckRange/4.One, where TypeParam = int` | PASS |
| `Core_Invert.small` | PASS |
| `Core_Invert.accuracy` | PASS |
| `Core_CrossProduct.accuracy` | PASS |
| `Core_Determinant.accuracy` | PASS |
| `Core_DotProduct.accuracy` | PASS |
| `Core_GEMM.accuracy` | PASS |
| `Core_GEMM.inplace_complex` | PASS |
| `Core_Mahalanobis.accuracy` | PASS |
| `Core_MulTransposed.accuracy` | PASS |
| `Core_Transform.accuracy` | PASS |
| `Core_TransformLarge.accuracy` | PASS |
| `Core_PerspectiveTransform.accuracy` | PASS |
| `Core_Pow.accuracy` | PASS |
| `Core_Pow.special` | PASS |
| `Core_SolveLinearSystem.accuracy` | PASS |
| `Core_Trace.accuracy` | PASS |
| `Core_Phase.accuracy32f` | PASS |
| `Core_Phase.accuracy64f` | PASS |
| `Core_SVD.flt` | PASS |
| `Core_SVD.orthogonality` | PASS |
| `Core_KMeans.singular` | PASS |
| `Core_KMeans.compactness` | PASS |
| `CovariationMatrixVectorOfMat.accuracy` | PASS |
| `CovariationMatrixVectorOfMatWithMean.accuracy` | PASS |
| `CovariationMatrixVectorOfMatWithMean.non_contiguous_mean` | PASS |
| `Core_Cholesky.accuracy64f` | PASS |
| `Core_QR_Solver.accuracy64f` | PASS |
| `Core_Solve.regression_11888` | PASS |
| `Core_Solve.Matx_2_2` | PASS |
| `Core_Solve.Matx_3_3` | PASS |
| `Core_Solve.Matx_4_4` | PASS |
| `Core_SoftFloat.exp32` | PASS |
| `Core_SoftFloat.exp64` | PASS |
| `Core_SoftFloat.log32` | PASS |
| `Core_SoftFloat.log64` | PASS |
| `Core_SoftFloat.cbrt32` | PASS |
| `Core_SoftFloat.pow32` | PASS |
| `Core_SoftFloat.pow64` | PASS |
| `Core_SoftFloat.sincos64` | PASS |
| `Core_SoftFloat.CvRound` | PASS |
| `Core_FastMath.InlineRoundingOps` | PASS |
| `Core_FastMath.SaturatingRoundingOps` | PASS |
| `Core_FastMath.Round64` | PASS |
| `Core_FastMath.InlineNaN` | PASS |
| `Core_FastMath.InlineIsInf` | PASS |
| `Core_BFloat.CornerCases` | PASS |
| `Core_BFloat.convert` | PASS |
| `Core_PCA.accuracy` | PASS |
| `Core_Reduce.accuracy` | PASS |
| `Core_Reduce.int32_accumulator_does_not_overflow` | PASS |
| `Core_Reduce.int8_signed_extremes` | PASS |
| `Core_Merge.shape_operations` | PASS |
| `Core_Merge.hang_12171` | PASS |
| `Core_Merge.bug_13544` | PASS |
| `Core_Split.shape_operations` | PASS |
| `Core_Split.empty_std_array_output` | PASS |
| `Core_Split.hang_12171` | PASS |
| `Core_Split.crash_12171` | PASS |
| `Core_IOArray.submat_assignment` | PASS |
| `Core_IOArray.submat_create` | PASS |
| `CopyToTest/Core_Mat_copyTo/0.EmptyFixedType, where TypeParam = unsigned char` | PASS |
| `CopyToTest/Core_Mat_copyTo/1.EmptyFixedType, where TypeParam = signed char` | PASS |
| `CopyToTest/Core_Mat_copyTo/2.EmptyFixedType, where TypeParam = unsigned short` | PASS |
| `CopyToTest/Core_Mat_copyTo/3.EmptyFixedType, where TypeParam = short` | PASS |
| `CopyToTest/Core_Mat_copyTo/4.EmptyFixedType, where TypeParam = int` | PASS |
| `CopyToTest/Core_Mat_copyTo/5.EmptyFixedType, where TypeParam = float` | PASS |
| `CopyToTest/Core_Mat_copyTo/6.EmptyFixedType, where TypeParam = double` | PASS |
| `Core_Matx.fromMat_` | PASS |
| `Core_Matx.from_initializer_list` | PASS |
| `Core_InputArray.empty` | PASS |
| `Core_InputArray.element_empty` | PASS |
| `Core_InputArray.convert_from_vector_over2GB` | PASS |
| `Core_InputArray.support_CustomType` | PASS |
| `Core_InputArray.fetch_MatExpr` | PASS |
| `Core_InputArray.range_checking` | PASS |
| `Core_CopyMask.bug1918` | PASS |
| `Core_Mat_vector.copyTo_roi_column` | PASS |
| `Core_Mat_vector.copyTo_roi_row` | PASS |
| `Mat.regression_5991` | PASS |
| `Mat.regression_9720` | PASS |
| `Mat.push_back_vector` | PASS |
| `Mat.regression_5917_clone_empty` | PASS |
| `Mat.regression_7873_mat_vector_initialize` | PASS |
| `Mat.regression_10507_mat_setTo` | PASS |
| `Mat.regression_8680` | PASS |
| `Mat.from_initializer_list` | PASS |
| `Mat.template_based_ptr` | PASS |
| `Mat.regression_12943` | PASS |
| `Mat.empty_iterator_16855` | PASS |
| `Mat.regression_18473` | PASS |
| `Mat.ptrVecni_20044` | PASS |
| `Mat.VecMatx_4650` | PASS |
| `Mat.reverse_iterator_19967` | PASS |
| `Mat.Recreate1DMatWithSameMeta` | PASS |
| `Mat.regression_26322` | PASS |
| `Mat.reshape_1d` | PASS |
| `Mat.reshape_0d` | PASS |
| `Mat.reshape_empty` | PASS |
| `Mat.copyAt_regression27298` | PASS |
| `Mat.issue_27080` | PASS |
| `Mat.ScalarMul` | PASS |
| `Reduce.regression_should_fail_bug_4594` | PASS |
| `Core_Mat_array.outputArray_create_getMat` | PASS |
| `Core_Mat_array.copyTo_roi_column` | PASS |
| `Core_Mat_array.copyTo_roi_row` | PASS |
| `Mat_.range_based_for` | PASS |
| `Mat_.from_initializer_list` | PASS |
| `Mat_.template_based_ptr` | PASS |
| `Core_Vectors.issue_13078` | PASS |
| `Core_Vectors.issue_13078_workaround` | PASS |
| `Core_Eigen.eigen2cv_check_Mat_type` | PASS |
| `Core_Eigen.cv2eigen_check_RowMajor` | PASS |
| `Core_Eigen.quaternion_conversion` | PASS |
| `Core_Eigen.isometry_conversion` | PASS |
| `Core_Eigen.cv2eigen_check_tensor_conversion` | PASS |
| `Core_Eigen.eigen2cv_check_tensor_conversion` | PASS |
| `Core_Eigen.cv2eigen_tensormap_check_tensormap_access` | PASS |
| `Core_Eigen.scalar_32` | PASS |
| `Core_Eigen.scalar_64` | PASS |
| `Core_Eigen.vector_32` | PASS |
| `Core_Eigen.vector_64` | PASS |
| `Mat0D.basic` | PASS |
| `Mat1D.basic` | PASS |
| `InputArray.dumpEmpty` | PASS |
| `Core_InputOutputArray.std_vector_vector` | PASS |
| `Core_LPSolver.regression_basic` | PASS |
| `Core_LPSolver.regression_init_unfeasible` | PASS |
| `Core_LPSolver.regression_multiple_solutions` | PASS |
| `Core_LPSolver.regression_cycling` | PASS |
| `Core_LPSolver.issue_12337` | PASS |
| `Core_LPSolver.issue_12343` | PASS |
| `LogTagManagerGlobalSmokeTest.AfterCtorCanGetGlobalWithoutAssign` | PASS |
| `LogTagManagerGlobalSmokeTest.AfterCtorGetGlobalHasDefaultLevel` | PASS |
| `LogTagManagerGlobalSmokeTest.AfterCtorCanSetGlobalByFullName` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanAssignTagAndThenGet` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanAssignTagAndThenGetAndShouldHaveDefaultLevel` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByFullNameBeforeAssignTag` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByFirstPartBeforeAssignTag` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByAnyPartBeforeAssignTag` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByFullNameAfterAssignTag` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByFirstPartAfterAssignTag` | PASS |
| `LogTagManagerNonGlobalSmokeTest.CanSetLevelByAnyPartAfterAssignTag` | PASS |
| `Core_LogTagConfigParser.FullNameSmokeTest` | PASS |
| `Core_LogTagConfigParser.FirstPartSmokeTest_NoPeriod` | PASS |
| `Core_LogTagConfigParser.FirstPartSmokeTest_WithPeriod` | PASS |
| `Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeAsterisk_NoPeriod` | PASS |
| `Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeAsterisk_WithPeriod` | PASS |
| `Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeFollowAsterisks_NoPeriod` | PASS |
| `Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeFollowAsterisks_WithPeriod` | PASS |
| `Core_LogTagConfigParser.FullName_EqualSign_ShouldSucceed` | PASS |
| `Core_LogTagConfigParser.FirstPart_EqualSign_ShouldSucceed` | PASS |
| `Core_LogTagConfigParser.AnyPart_EqualSign_ShouldSucceed` | PASS |
| `Core_LogTagConfigParser.DuplicateColon_ShouldFail` | PASS |
| `Core_LogTagConfigParser.DuplicateEqual_ShouldFail` | PASS |
| `Core_LogTagConfigParser.DuplicateColonAndEqual_ShouldFail` | PASS |
| `Core_LogTagConfigParser.DuplicateEqualAndColon_ShouldFail` | PASS |
| `Core_Logger_Replace.WriteLogMessageRestoreCallWithNullOk` | PASS |
| `Core_Logger_Replace.WriteLogMessageExRestoreCallWithNullOk` | PASS |
| `Core_Logger_Replace.WriteLogMessageReplaceRestore` | PASS |
| `Core_Logger_Replace.WriteLogMessageExReplaceRestore` | PASS |
| `Core_LinearAssignment.regression_basic` | PASS |
| `Core_LinearAssignment.non_square_wide` | PASS |
| `Core_LinearAssignment.non_square_tall` | PASS |
| `Core_LinearAssignment.empty_input_throws` | PASS |
| `Core_LinearAssignment.all_infeasible` | PASS |
| `Core_LinearAssignment.threshold_limited` | PASS |
| `Core_LinearAssignment.partial_feasibility` | PASS |
| `Core_LinearAssignment.nan_is_forbidden` | PASS |
| `Core_LinearAssignment.transpose_invariance` | PASS |
| `Core_LinearAssignment.random_vs_bruteforce` | PASS |
| `Core_LinearAssignment.known_optimum_large` | PASS |
| `Core_LinearAssignment.unpadded_path_vs_bruteforce` | PASS |
| `Core_LinearAssignment.threshold_tie_objective` | PASS |
| `Core_LinearAssignment.integer_cost_matrix` | PASS |
| `Core_LinearAssignment.integer_matches_double` | PASS |
| `Core_LinearAssignment.types_and_errors` | PASS |
| `Core_InputOutput.write_read_consistency` | PASS |
| `Core_InputOutput.misc` | PASS |
| `Core_InputOutput.FileStorage` | PASS |
| `Core_InputOutput.FileStorageKey` | PASS |
| `Core_InputOutput.FileStorageSpaces` | PASS |
| `Core_InputOutput.filestorage_base64_basic_read_XML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_read_YAML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_read_JSON` | PASS |
| `Core_InputOutput.filestorage_base64_basic_rw_XML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_rw_YAML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_rw_JSON` | PASS |
| `Core_InputOutput.filestorage_base64_basic_memory_XML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_memory_YAML` | PASS |
| `Core_InputOutput.filestorage_base64_basic_memory_JSON` | PASS |
| `Core_InputOutput.filestorage_heap_overflow` | PASS |
| `Core_InputOutput.filestorage_nd_matrix_too_many_dims` | PASS |
| `Core_InputOutput.filestorage_sparse_matrix_bad_index` | PASS |
| `Core_InputOutput.filestorage_matrix_dt_too_long` | PASS |
| `Core_InputOutput.filestorage_base64_valid_call` | PASS |
| `Core_InputOutput.filestorage_base64_invalid_call` | PASS |
| `Core_InputOutput.filestorage_yml_vec2i` | PASS |
| `Core_InputOutput.filestorage_json_comment` | PASS |
| `Core_InputOutput.filestorage_json_escape_string` | PASS |
| `Core_InputOutput.filestorage_utf8_bom` | PASS |
| `Core_InputOutput.filestorage_vec_vec_io` | PASS |
| `Core_InputOutput.filestorage_yaml_advanvced_type_heading` | PASS |
| `Core_InputOutput.filestorage_matx_io` | PASS |
| `Core_InputOutput.filestorage_matx_io_size_mismatch` | PASS |
| `Core_InputOutput.filestorage_matx_io_with_mat` | PASS |
| `Core_InputOutput.filestorage_keypoints_vec_vec_io` | PASS |
| `Core_InputOutput.FileStorage_DMatch` | PASS |
| `Core_InputOutput.FileStorage_DMatch_vector` | PASS |
| `Core_InputOutput.FileStorage_DMatch_vector_vector` | PASS |
| `Core_InputOutput.FileStorage_KeyPoint` | PASS |
| `Core_InputOutput.FileStorage_KeyPoint_vector` | PASS |
| `Core_InputOutput.FileStorage_KeyPoint_vector_vector` | PASS |
| `Core_InputOutput.FileStorage_LEGACY_DMatch_vector` | PASS |
| `Core_InputOutput.FileStorage_LEGACY_KeyPoint_vector` | PASS |
| `Core_InputOutput.FileStorage_format_xml` | PASS |
| `Core_InputOutput.FileStorage_format_xml_gz` | PASS |
| `Core_InputOutput.FileStorage_format_json` | PASS |
| `Core_InputOutput.FileStorage_format_json_gz` | PASS |
| `Core_InputOutput.FileStorage_format_yaml` | PASS |
| `Core_InputOutput.FileStorage_format_yaml_gz` | PASS |
| `Core_InputOutput.FileStorage_format_yml` | PASS |
| `Core_InputOutput.FileStorage_format_yml_gz` | PASS |
| `Core_InputOutput.FileStorage_json_null_object` | PASS |
| `Core_InputOutput.FileStorage_json_key_backslash` | PASS |
| `Core_InputOutput.FileStorage_json_named_nodes` | PASS |
| `Core_InputOutput.FileStorage_json_bool` | PASS |
| `Core_InputOutput.FileStorage_json_unicode_escape` | PASS |
| `Core_InputOutput.FileStorage_json_unicode_surrogate_pairs` | PASS |
| `Core_InputOutput.FileStorage_json_unicode_malformed_surrogates` | PASS |
| `Core_InputOutput.FileStorage_free_file_after_exception` | PASS |
| `Core_InputOutput.FileStorage_YAML_empty_key` | PASS |
| `Core_InputOutput.FileStorage_write_to_sequence` | PASS |
| `Core_InputOutput.FileStorage_YAML_parse_multiple_documents` | PASS |
| `Core_InputOutput.FileStorage_JSON_VeryLongLines` | PASS |
| `Core_InputOutput.FileStorage_empty_16823` | PASS |
| `Core_InputOutput.FileStorage_open_empty_16823` | PASS |
| `Core_InputOutput.FileStorage_copy_constructor_17412` | PASS |
| `Core_InputOutput.FileStorage_copy_constructor_17412_heap` | PASS |
| `Core_InputOutput.FileStorage_16F_xml` | PASS |
| `Core_InputOutput.FileStorage_16F_yml` | PASS |
| `Core_InputOutput.FileStorage_16F_json` | PASS |
| `Core_InputOutput.FileStorage_invalid_path_regression_21448_YAML` | PASS |
| `Core_InputOutput.FileStorage_invalid_path_regression_21448_XML` | PASS |
| `Core_InputOutput.FileStorage_invalid_path_regression_21448_JSON` | PASS |
| `Core_InputOutput.FileStorage_recursion_depth_limit_29939_XML` | PASS |
| `Core_InputOutput.FileStorage_recursion_depth_limit_29939_YAML` | PASS |
| `Core_InputOutput.FileStorage_recursion_depth_limit_29939_JSON` | PASS |
| `Core_InputOutput.FileStorage_invalid_attribute_value_regression_25946` | PASS |
| `Core_InputOutput.FileStorage_int64_26829` | PASS |
| `Core_InputOutput.FileStorage_read_bigint_as_real_29363` | PASS |
| `Core_InputOutput.fp8_base64` | PASS |
| `Core_InputOutput.fp8_scalar` | PASS |
| `Core_InputOutput.YAML_Compatibility` | PASS |
| `Core_InputOutput.filestorage_read_uppercase_exponent` | PASS |
| `Core_InputOutput.filestorage_32u_large_values` | PASS |
| `Core_globbing.accuracy` | PASS |
| `hal_intrin128.uint8x16_CPP_EMULATOR` | PASS |
| `hal_intrin128.int8x16_CPP_EMULATOR` | PASS |
| `hal_intrin128.uint16x8_CPP_EMULATOR` | PASS |
| `hal_intrin128.int16x8_CPP_EMULATOR` | PASS |
| `hal_intrin128.int32x4_CPP_EMULATOR` | PASS |
| `hal_intrin128.uint32x4_CPP_EMULATOR` | PASS |
| `hal_intrin128.uint64x2_CPP_EMULATOR` | PASS |
| `hal_intrin128.int64x2_CPP_EMULATOR` | PASS |
| `hal_intrin128.float32x4_CPP_EMULATOR` | PASS |
| `hal_intrin128.float64x2_CPP_EMULATOR` | PASS |
| `hal_intrin128.uint8x16_BASELINE` | PASS |
| `hal_intrin128.int8x16_BASELINE` | PASS |
| `hal_intrin128.uint16x8_BASELINE` | PASS |
| `hal_intrin128.int16x8_BASELINE` | PASS |
| `hal_intrin128.int32x4_BASELINE` | PASS |
| `hal_intrin128.uint32x4_BASELINE` | PASS |
| `hal_intrin128.uint64x2_BASELINE` | PASS |
| `hal_intrin128.int64x2_BASELINE` | PASS |
| `hal_intrin128.float32x4_BASELINE` | PASS |
| `hal_intrin128.float64x2_BASELINE` | PASS |
| `hal_intrin128.float16x8_FP16` | PASS |
| `hal_intrin256.float16x16_FP16` | PASS |
| `hal_intrin512.float16x32_FP16` | PASS |
| `Core_FP8.type_basics` | PASS |
| `Core_FP8.scalar_roundtrip_exact` | PASS |
| `Core_FP8.format_specific_limits` | PASS |
| `Core_FP8.mat_convert_roundtrip` | PASS |
| `Core_FP8.convert_from_and_to_other_types` | PASS |
| `Core_FP8.cross_fp8_conversion` | PASS |
| `Core_FP8.convert_scale` | PASS |
| `Core_FP8.set_scalar` | PASS |
| `Core_FP8.convert_all_depths` | PASS |
| `Core_FP8.simd_encode_matches_scalar` | PASS |
| `Core_FP8.simd_scale_encode_matches_scalar` | PASS |
| `Core_FP8.print` | PASS |
| `Core_EigenSymmetric.float3x3` | PASS |
| `Core_EigenSymmetric.double3x3` | PASS |
| `Core_EigenSymmetric.float5x5` | PASS |
| `Core_EigenSymmetric.double5x5` | PASS |
| `Core_EigenNonSymmetric.float2x2` | PASS |
| `Core_EigenNonSymmetric.double2x2` | PASS |
| `Core_EigenNonSymmetric.float3x3` | PASS |
| `Core_EigenNonSymmetric.double3x3` | PASS |
| `Core_EigenNonSymmetric.convergence` | PASS |
| `Core_DCT.accuracy` | PASS |
| `Core_DCT.reverse` | PASS |
| `Core_DCT.sweep_1d` | PASS |
| `Core_DFT.accuracy` | PASS |
| `Core_DFT.complex_output` | PASS |
| `Core_DFT.complex_output2` | PASS |
| `Core_DFT.reverse` | PASS |
| `Core_DFT.sweep_1d` | PASS |
| `Core_DFT.sweep_rows` | PASS |
| `Core_DFT.parallel_large` | PASS |
| `Core_DFT.nonzero_rows` | PASS |
| `Core_MulSpectrums.accuracy` | PASS |
| `Core_DivSpectrums.accuracy` | PASS |
| `Core_DownhillSolver.regression_basic` | PASS |
| `Core_CountNonZero.accuracy` | PASS |
| `Core_ConjGradSolver.regression_basic` | PASS |
| `Core_Concatenation.empty` | PASS |
| `Core_Async.BasicCheck` | PASS |
| `Core_Async.ExceptionCheck` | PASS |
| `Core_Async.LikePythonTest` | PASS |
| `Core_Async.AsyncThread_Simple` | PASS |
| `Core_Async.AsyncThread_DetachedResult` | PASS |
| `Core_TExpr.add` | PASS |
| `Core_TExpr.empty_inputs` | PASS |
| `Core_TExpr.minmax_absdiff` | PASS |
| `Core_TExpr.addweighted_precedence` | PASS |
| `Core_TExpr.assignment` | PASS |
| `Core_TExpr.tuple_outputs` | PASS |
| `Core_TExpr.grouping_parens` | PASS |
| `Core_TExpr.cast_uint8` | PASS |
| `Core_TExpr.pow_call` | PASS |
| `Core_TExpr.pow_exponents` | PASS |
| `Core_TExpr.pow_negative_base` | PASS |
| `Core_TExpr.neg_abs` | PASS |
| `Core_TExpr.abs_sub_peephole` | PASS |
| `Core_TExpr.clamp` | PASS |
| `Core_TExpr.pow_operator` | PASS |
| `Core_TExpr.ternary_operator` | PASS |
| `Core_TExpr.hypot_mag` | PASS |
| `Core_TExpr.atan2` | PASS |
| `Core_TExpr.pow_array_exponent` | PASS |
| `Core_TExpr.math_int_input` | PASS |
| `Core_TExpr.math_inplace` | PASS |
| `Core_TExpr.select_basic` | PASS |
| `Core_TExpr.select_const_branch` | PASS |
| `Core_TExpr.select_float_mask` | PASS |
| `Core_TExpr.named_value_reused_after_abs_peephole` | PASS |
| `Core_TExpr.named_value_reused_in_tuple_after_abs_peephole` | PASS |
| `Core_TExpr.named_value_used_by_two_outputs` | PASS |
| `Core_TExpr.named_value_single_use_still_correct` | PASS |
| `Core_TExpr.addweighted_fusion_variants` | PASS |
| `Core_TExpr.addweighted_fusion_declined` | PASS |
| `Core_TExpr.select_branch_broadcast_per_row` | PASS |
| `Core_Bitwise.not_bool` | PASS |
| `Core_ArithmMask.uninitialized` | PASS |
| `Multiply.FloatingPointRounding` | PASS |
| `Core_Add.AddToColumnWhen3Rows` | PASS |
| `Core_Add.AddToColumnWhen4Rows` | PASS |
| `Core_round.CvRound` | PASS |
| `Core_FindNonZero.regression` | PASS |
| `Core_FindNonZero.fp8` | PASS |
| `Core_FindNonZero.wide_rows_8u` | PASS |
| `Core_BoolVector.support` | PASS |
| `MinMaxLoc.Mat_UcharMax_Without_Loc` | PASS |
| `MinMaxLoc.Mat_IntMax_Without_Mask` | PASS |
| `MinMaxLoc.regression_4955_nans` | PASS |
| `Normalize.regression_5876_inplace_change_type` | PASS |
| `Normalize.regression_6125` | PASS |
| `Subtract.scalarc1_matc3` | PASS |
| `Subtract.scalarc4_matc4` | PASS |
| `Compare.empty` | PASS |
| `Compare.regression_8999` | PASS |
| `Compare.regression_16F_do_not_crash` | PASS |
| `Core_minMaxIdx.regression_9207_1` | PASS |
| `Core_minMaxIdx.regression_9207_2` | PASS |
| `BroadcastTo.basic` | PASS |
| `BroadcastTo.regression_dst_dp_zero_when_last_dim_is_one` | PASS |
| `Core_MinMaxIdx.MatND` | PASS |
| `Core_MinMaxIdx.rows_overflow` | PASS |
| `Core_Set.regression_11044` | PASS |
| `Core_Norm.IPP_regression_NORM_L1_16UC3_small` | PASS |
| `Core_Norm.NORM_L2_8UC4` | PASS |
| `Core_Norm.NORM_L2SQR_16SC4_large` | PASS |
| `Core_CvAbs.lowest_signed_values` | PASS |
| `Core_ConvertTo.float_overflow_saturation` | PASS |
| `Core_ConvertTo.regression_12121` | PASS |
| `Core_MeanStdDev.regression_multichannel` | PASS |
| `Core_MeanStdDevTest.LargeImage` | PASS |
| `Core_Magnitude.regression_19506` | PASS |
| `NonZeroAccuracyNewTypes_BF16.negative_zero_is_zero` | PASS |
| `Core_Multiply.scale_simd_scalar_consistency` | PASS |
| `AllocatorTest.DummyAllocator` | PASS |
| `OpenCL.support_binary_programs` | PASS |
| `OpenCL.support_SPIR_programs` | PASS |
| `OpenCL.image2Dcount_regression_19334` | PASS |
| `OpenCL.move_construct_assign` | PASS |
| `Image2D.createAliasEmptyUMat` | PASS |
| `Image2D.createImage2DWithEmptyUMat` | PASS |
| `Image2D.createAlias` | PASS |
| `Image2D.turnOffOpenCL` | PASS |
| `OCL_Gemm.small` | PASS |
| `OCL_MeanStdDev_.ZeroMask` | PASS |
| `OCL_Arithm.predictOptimalVectorWidth_all_depths` | PASS |
| `OCL_Arithm.bf16_falls_back_to_cpu` | PASS |
| `BufferArea.basic/0, where GetParam() = true` | PASS |
| `BufferArea.basic/1, where GetParam() = false` | PASS |
| `BufferArea.align/0, where GetParam() = true` | PASS |
| `BufferArea.align/1, where GetParam() = false` | PASS |
| `BufferArea.default_align/0, where GetParam() = true` | PASS |
| `BufferArea.default_align/1, where GetParam() = false` | PASS |
| `BufferArea.bad/0, where GetParam() = true` | PASS |
| `BufferArea.bad/1, where GetParam() = false` | PASS |
| `UMat/UMatBasicTests.createUMat/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/10, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/11, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/12, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/13, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/14, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/15, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/16, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/17, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/18, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/19, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/20, where GetParam() = (6, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/21, where GetParam() = (6, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/22, where GetParam() = (6, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/23, where GetParam() = (6, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/24, where GetParam() = (6, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/25, where GetParam() = (6, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/26, where GetParam() = (6, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/27, where GetParam() = (6, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/28, where GetParam() = (6, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/29, where GetParam() = (6, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/30, where GetParam() = (6, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/31, where GetParam() = (6, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/32, where GetParam() = (6, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/33, where GetParam() = (6, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/34, where GetParam() = (6, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/35, where GetParam() = (6, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/36, where GetParam() = (6, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/37, where GetParam() = (6, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.createUMat/38, where GetParam() = (6, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.createUMat/39, where GetParam() = (6, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.swap/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.swap/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.swap/10, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/11, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/12, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/13, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/14, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/15, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/16, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/17, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/18, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.swap/19, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.swap/20, where GetParam() = (6, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/21, where GetParam() = (6, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/22, where GetParam() = (6, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/23, where GetParam() = (6, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/24, where GetParam() = (6, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/25, where GetParam() = (6, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/26, where GetParam() = (6, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/27, where GetParam() = (6, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/28, where GetParam() = (6, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.swap/29, where GetParam() = (6, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.swap/30, where GetParam() = (6, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/31, where GetParam() = (6, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/32, where GetParam() = (6, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/33, where GetParam() = (6, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/34, where GetParam() = (6, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.swap/35, where GetParam() = (6, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.swap/36, where GetParam() = (6, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.swap/37, where GetParam() = (6, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.swap/38, where GetParam() = (6, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.swap/39, where GetParam() = (6, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.base/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.base/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.base/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.base/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.base/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.base/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.base/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.base/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.base/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.base/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.base/10, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.base/11, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.base/12, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.base/13, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.base/14, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.base/15, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.base/16, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.base/17, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.base/18, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.base/19, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.base/20, where GetParam() = (6, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.base/21, where GetParam() = (6, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.base/22, where GetParam() = (6, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.base/23, where GetParam() = (6, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.base/24, where GetParam() = (6, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.base/25, where GetParam() = (6, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.base/26, where GetParam() = (6, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.base/27, where GetParam() = (6, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.base/28, where GetParam() = (6, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.base/29, where GetParam() = (6, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.base/30, where GetParam() = (6, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.base/31, where GetParam() = (6, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.base/32, where GetParam() = (6, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.base/33, where GetParam() = (6, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.base/34, where GetParam() = (6, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.base/35, where GetParam() = (6, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.base/36, where GetParam() = (6, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.base/37, where GetParam() = (6, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.base/38, where GetParam() = (6, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.base/39, where GetParam() = (6, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/10, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/11, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/12, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/13, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/14, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/15, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/16, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/17, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/18, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/19, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/20, where GetParam() = (6, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/21, where GetParam() = (6, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/22, where GetParam() = (6, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/23, where GetParam() = (6, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/24, where GetParam() = (6, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/25, where GetParam() = (6, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/26, where GetParam() = (6, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/27, where GetParam() = (6, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/28, where GetParam() = (6, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/29, where GetParam() = (6, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/30, where GetParam() = (6, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/31, where GetParam() = (6, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/32, where GetParam() = (6, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/33, where GetParam() = (6, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/34, where GetParam() = (6, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/35, where GetParam() = (6, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/36, where GetParam() = (6, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/37, where GetParam() = (6, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.copyTo/38, where GetParam() = (6, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.copyTo/39, where GetParam() = (6, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/10, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/11, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/12, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/13, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/14, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/15, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/16, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/17, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/18, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/19, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/20, where GetParam() = (6, 1, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/21, where GetParam() = (6, 1, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/22, where GetParam() = (6, 1, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/23, where GetParam() = (6, 1, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/24, where GetParam() = (6, 1, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/25, where GetParam() = (6, 1, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/26, where GetParam() = (6, 1, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/27, where GetParam() = (6, 1, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/28, where GetParam() = (6, 1, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/29, where GetParam() = (6, 1, 640x480, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/30, where GetParam() = (6, 2, 1x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/31, where GetParam() = (6, 2, 1x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/32, where GetParam() = (6, 2, 1x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/33, where GetParam() = (6, 2, 1x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/34, where GetParam() = (6, 2, 128x1, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/35, where GetParam() = (6, 2, 128x1, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/36, where GetParam() = (6, 2, 128x128, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/37, where GetParam() = (6, 2, 128x128, true)` | PASS |
| `UMat/UMatBasicTests.GetUMat/38, where GetParam() = (6, 2, 640x480, false)` | PASS |
| `UMat/UMatBasicTests.GetUMat/39, where GetParam() = (6, 2, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/0, where GetParam() = (0, 1, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/1, where GetParam() = (0, 1, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/2, where GetParam() = (0, 1, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/3, where GetParam() = (0, 1, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/4, where GetParam() = (0, 1, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/5, where GetParam() = (0, 1, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/6, where GetParam() = (0, 1, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/7, where GetParam() = (0, 1, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/8, where GetParam() = (0, 1, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/9, where GetParam() = (0, 1, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/10, where GetParam() = (0, 1, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/11, where GetParam() = (0, 1, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/12, where GetParam() = (0, 1, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/13, where GetParam() = (0, 1, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/14, where GetParam() = (0, 2, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/15, where GetParam() = (0, 2, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/16, where GetParam() = (0, 2, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/17, where GetParam() = (0, 2, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/18, where GetParam() = (0, 2, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/19, where GetParam() = (0, 2, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/20, where GetParam() = (0, 2, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/21, where GetParam() = (0, 2, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/22, where GetParam() = (0, 2, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/23, where GetParam() = (0, 2, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/24, where GetParam() = (0, 2, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/25, where GetParam() = (0, 2, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/26, where GetParam() = (0, 2, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/27, where GetParam() = (0, 2, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/28, where GetParam() = (0, 3, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/29, where GetParam() = (0, 3, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/30, where GetParam() = (0, 3, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/31, where GetParam() = (0, 3, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/32, where GetParam() = (0, 3, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/33, where GetParam() = (0, 3, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/34, where GetParam() = (0, 3, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/35, where GetParam() = (0, 3, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/36, where GetParam() = (0, 3, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/37, where GetParam() = (0, 3, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/38, where GetParam() = (0, 3, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/39, where GetParam() = (0, 3, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/40, where GetParam() = (0, 3, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/41, where GetParam() = (0, 3, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/42, where GetParam() = (0, 4, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/43, where GetParam() = (0, 4, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/44, where GetParam() = (0, 4, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/45, where GetParam() = (0, 4, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/46, where GetParam() = (0, 4, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/47, where GetParam() = (0, 4, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/48, where GetParam() = (0, 4, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/49, where GetParam() = (0, 4, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/50, where GetParam() = (0, 4, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/51, where GetParam() = (0, 4, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/52, where GetParam() = (0, 4, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/53, where GetParam() = (0, 4, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/54, where GetParam() = (0, 4, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/55, where GetParam() = (0, 4, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/56, where GetParam() = (1, 1, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/57, where GetParam() = (1, 1, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/58, where GetParam() = (1, 1, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/59, where GetParam() = (1, 1, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/60, where GetParam() = (1, 1, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/61, where GetParam() = (1, 1, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/62, where GetParam() = (1, 1, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/63, where GetParam() = (1, 1, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/64, where GetParam() = (1, 1, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/65, where GetParam() = (1, 1, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/66, where GetParam() = (1, 1, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/67, where GetParam() = (1, 1, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/68, where GetParam() = (1, 1, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/69, where GetParam() = (1, 1, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/70, where GetParam() = (1, 2, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/71, where GetParam() = (1, 2, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/72, where GetParam() = (1, 2, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/73, where GetParam() = (1, 2, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/74, where GetParam() = (1, 2, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/75, where GetParam() = (1, 2, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/76, where GetParam() = (1, 2, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/77, where GetParam() = (1, 2, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/78, where GetParam() = (1, 2, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/79, where GetParam() = (1, 2, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/80, where GetParam() = (1, 2, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/81, where GetParam() = (1, 2, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/82, where GetParam() = (1, 2, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/83, where GetParam() = (1, 2, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/84, where GetParam() = (1, 3, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/85, where GetParam() = (1, 3, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/86, where GetParam() = (1, 3, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/87, where GetParam() = (1, 3, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/88, where GetParam() = (1, 3, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/89, where GetParam() = (1, 3, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/90, where GetParam() = (1, 3, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/91, where GetParam() = (1, 3, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/92, where GetParam() = (1, 3, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/93, where GetParam() = (1, 3, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/94, where GetParam() = (1, 3, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/95, where GetParam() = (1, 3, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/96, where GetParam() = (1, 3, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/97, where GetParam() = (1, 3, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/98, where GetParam() = (1, 4, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/99, where GetParam() = (1, 4, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/100, where GetParam() = (1, 4, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/101, where GetParam() = (1, 4, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/102, where GetParam() = (1, 4, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/103, where GetParam() = (1, 4, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/104, where GetParam() = (1, 4, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/105, where GetParam() = (1, 4, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/106, where GetParam() = (1, 4, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/107, where GetParam() = (1, 4, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/108, where GetParam() = (1, 4, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/109, where GetParam() = (1, 4, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/110, where GetParam() = (1, 4, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/111, where GetParam() = (1, 4, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/112, where GetParam() = (2, 1, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/113, where GetParam() = (2, 1, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/114, where GetParam() = (2, 1, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/115, where GetParam() = (2, 1, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/116, where GetParam() = (2, 1, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/117, where GetParam() = (2, 1, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/118, where GetParam() = (2, 1, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/119, where GetParam() = (2, 1, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/120, where GetParam() = (2, 1, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/121, where GetParam() = (2, 1, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/122, where GetParam() = (2, 1, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/123, where GetParam() = (2, 1, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/124, where GetParam() = (2, 1, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/125, where GetParam() = (2, 1, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/126, where GetParam() = (2, 2, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/127, where GetParam() = (2, 2, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/128, where GetParam() = (2, 2, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/129, where GetParam() = (2, 2, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/130, where GetParam() = (2, 2, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/131, where GetParam() = (2, 2, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/132, where GetParam() = (2, 2, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/133, where GetParam() = (2, 2, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/134, where GetParam() = (2, 2, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/135, where GetParam() = (2, 2, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/136, where GetParam() = (2, 2, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/137, where GetParam() = (2, 2, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/138, where GetParam() = (2, 2, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/139, where GetParam() = (2, 2, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/140, where GetParam() = (2, 3, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/141, where GetParam() = (2, 3, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/142, where GetParam() = (2, 3, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/143, where GetParam() = (2, 3, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/144, where GetParam() = (2, 3, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/145, where GetParam() = (2, 3, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/146, where GetParam() = (2, 3, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/147, where GetParam() = (2, 3, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/148, where GetParam() = (2, 3, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/149, where GetParam() = (2, 3, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/150, where GetParam() = (2, 3, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/151, where GetParam() = (2, 3, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/152, where GetParam() = (2, 3, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/153, where GetParam() = (2, 3, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/154, where GetParam() = (2, 4, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/155, where GetParam() = (2, 4, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/156, where GetParam() = (2, 4, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/157, where GetParam() = (2, 4, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/158, where GetParam() = (2, 4, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/159, where GetParam() = (2, 4, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/160, where GetParam() = (2, 4, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/161, where GetParam() = (2, 4, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/162, where GetParam() = (2, 4, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/163, where GetParam() = (2, 4, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/164, where GetParam() = (2, 4, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/165, where GetParam() = (2, 4, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/166, where GetParam() = (2, 4, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/167, where GetParam() = (2, 4, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/168, where GetParam() = (3, 1, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/169, where GetParam() = (3, 1, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/170, where GetParam() = (3, 1, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/171, where GetParam() = (3, 1, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/172, where GetParam() = (3, 1, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/173, where GetParam() = (3, 1, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/174, where GetParam() = (3, 1, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/175, where GetParam() = (3, 1, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/176, where GetParam() = (3, 1, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/177, where GetParam() = (3, 1, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/178, where GetParam() = (3, 1, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/179, where GetParam() = (3, 1, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/180, where GetParam() = (3, 1, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/181, where GetParam() = (3, 1, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/182, where GetParam() = (3, 2, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/183, where GetParam() = (3, 2, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/184, where GetParam() = (3, 2, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/185, where GetParam() = (3, 2, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/186, where GetParam() = (3, 2, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/187, where GetParam() = (3, 2, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/188, where GetParam() = (3, 2, 128x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/189, where GetParam() = (3, 2, 128x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/190, where GetParam() = (3, 2, 640x480, false)` | PASS |
| `UMat/UMatTestReshape.reshape/191, where GetParam() = (3, 2, 640x480, true)` | PASS |
| `UMat/UMatTestReshape.reshape/192, where GetParam() = (3, 2, 751x373, false)` | PASS |
| `UMat/UMatTestReshape.reshape/193, where GetParam() = (3, 2, 751x373, true)` | PASS |
| `UMat/UMatTestReshape.reshape/194, where GetParam() = (3, 2, 1200x1200, false)` | PASS |
| `UMat/UMatTestReshape.reshape/195, where GetParam() = (3, 2, 1200x1200, true)` | PASS |
| `UMat/UMatTestReshape.reshape/196, where GetParam() = (3, 3, 1x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/197, where GetParam() = (3, 3, 1x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/198, where GetParam() = (3, 3, 1x128, false)` | PASS |
| `UMat/UMatTestReshape.reshape/199, where GetParam() = (3, 3, 1x128, true)` | PASS |
| `UMat/UMatTestReshape.reshape/200, where GetParam() = (3, 3, 128x1, false)` | PASS |
| `UMat/UMatTestReshape.reshape/201, where GetParam() = (3, 3, 128x1, true)` | PASS |
| `UMat/UMatTestReshape.reshape/202, where GetParam() = (3, 3, 128x128, false)` | PASS |
