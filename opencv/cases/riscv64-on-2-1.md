# opencv_test_core · 1–950

[Back to the test item](../riscv64-commands-and-output.md#on-2)

One invocation produced these results. Its exit status was <code>-9</code>.

```sh
/usr/bin/opencv_test_core
```

950 passed.

| Case | Result |
|---|---|
| <code>Core_TLS.HandleThreadTermination</code> | PASS |
| <code>Core_TLS.AccumulatorHoldData_detachData</code> | PASS |
| <code>Core_TLS.AccumulatorHoldData_gather</code> | PASS |
| <code>CommandLineParser.testFailure</code> | PASS |
| <code>CommandLineParser.testHas_noValues</code> | PASS |
| <code>CommandLineParser.testHas_TrueValues</code> | PASS |
| <code>CommandLineParser.testHas_TrueValues1</code> | PASS |
| <code>CommandLineParser.testHas_FalseValues0</code> | PASS |
| <code>CommandLineParser.testBoolOption_noArgs</code> | PASS |
| <code>CommandLineParser.testBoolOption_noValues</code> | PASS |
| <code>CommandLineParser.testBoolOption_TrueValues</code> | PASS |
| <code>CommandLineParser.testBoolOption_FalseValues</code> | PASS |
| <code>CommandLineParser.testBoolOption_InvalidValue</code> | PASS |
| <code>CommandLineParser.testBoolOption_InvalidNumericValue</code> | PASS |
| <code>CommandLineParser.testPositional_noArgs</code> | PASS |
| <code>CommandLineParser.testPositional_default</code> | PASS |
| <code>CommandLineParser.testPositional_withFlagsBefore</code> | PASS |
| <code>CommandLineParser.testPositional_withFlagsAfter</code> | PASS |
| <code>CommandLineParser.testEmptyStringValue</code> | PASS |
| <code>CommandLineParser.positional_regression_5074_equal_sign</code> | PASS |
| <code>CommandLineParser.testScalar</code> | PASS |
| <code>AutoBuffer.allocate_test</code> | PASS |
| <code>Samples.findFile</code> | PASS |
| <code>Samples.findFile_missing</code> | PASS |
| <code>UMatTestReshape.reshape_ndims_2</code> | PASS |
| <code>UMatTestReshape.reshape_ndims_4</code> | PASS |
| <code>UMatTestRoi.adjustRoiOverflow</code> | PASS |
| <code>UMat.BufferPoolGrowing</code> | PASS |
| <code>UMat.Sync</code> | PASS |
| <code>UMat.SyncTemp</code> | PASS |
| <code>UMat.CopyToIfDeviceCopyIsObsolete</code> | PASS |
| <code>UMat.setOpenCL</code> | PASS |
| <code>UMat.ReadBufferRect</code> | PASS |
| <code>UMat.synchronization_map_unmap</code> | PASS |
| <code>UMat.async_unmap</code> | PASS |
| <code>UMat.unmap_in_class</code> | PASS |
| <code>UMat.map_unmap_counting</code> | PASS |
| <code>UMat.async_cleanup_without_call_chain_warning</code> | PASS |
| <code>UMat.copyToConvertTo_Empty</code> | PASS |
| <code>UMat.mat_umat_sync</code> | PASS |
| <code>UMat.testTempObjects_UMat</code> | PASS |
| <code>UMat.testTempObjects_Mat</code> | PASS |
| <code>UMat.testWrongLifetime_UMat</code> | PASS |
| <code>UMat.testWrongLifetime_Mat</code> | PASS |
| <code>UMat.testTempObjects_Mat_issue_8693</code> | PASS |
| <code>UMat.resize_Mat_issue_13577</code> | PASS |
| <code>UMat.exceptions_refcounts_issue_20594</code> | PASS |
| <code>UMat.copy_scalar</code> | PASS |
| <code>UMat.copyTo_across_allocators</code> | PASS |
| <code>UMat.reshape_1d</code> | PASS |
| <code>UMat.reshape_0d</code> | PASS |
| <code>UMat.reshape_empty</code> | PASS |
| <code>Core_UMat.base</code> | PASS |
| <code>Core_UMat.getUMat</code> | PASS |
| <code>Core_StatParallelMinMax.first_occurrence</code> | PASS |
| <code>Core_MatShape.shape_ops</code> | PASS |
| <code>Core_MatShape.shape_ops_block_layout</code> | PASS |
| <code>Core_ShapeOps.views_and_copies</code> | PASS |
| <code>Core_RotatedRect.three_point_constructor</code> | PASS |
| <code>Core_ReduceND.random</code> | PASS |
| <code>Core_ReduceND.reduce_matches_2d</code> | PASS |
| <code>Core_ReduceND.reduce_nd_input</code> | PASS |
| <code>Core_ReduceND.special_cases</code> | PASS |
| <code>Core_Rand.quality</code> | PASS |
| <code>Core_Rand.range</code> | PASS |
| <code>Core_Rand.Regression_Stack_Corruption</code> | PASS |
| <code>Core_Rand.parallel_for_stable_results</code> | PASS |
| <code>Core_RNG_MT19937.regression</code> | PASS |
| <code>QuatTest.constructor</code> | PASS |
| <code>QuatTest.basicfuns</code> | PASS |
| <code>QuatTest.test_operator</code> | PASS |
| <code>QuatTest.quatAttrs</code> | PASS |
| <code>QuatTest.interpolation</code> | PASS |
| <code>QuatTest.EulerAngles</code> | PASS |
| <code>Core_Quat.smallVectorTrigonometric32f</code> | PASS |
| <code>Core_Quat.smallVectorTrigonometric64f</code> | PASS |
| <code>DualQuatTest.constructor</code> | PASS |
| <code>DualQuatTest.test_operator</code> | PASS |
| <code>DualQuatTest.basic_ops</code> | PASS |
| <code>DualQuatTest.interpolation</code> | PASS |
| <code>Core_Ptr.default_ctor</code> | PASS |
| <code>Core_Ptr.owning_ctor</code> | PASS |
| <code>Core_Ptr.sharing_ctor</code> | PASS |
| <code>Core_Ptr.assignment</code> | PASS |
| <code>Core_Ptr.release</code> | PASS |
| <code>Core_Ptr.reset</code> | PASS |
| <code>Core_Ptr.swap</code> | PASS |
| <code>Core_Ptr.accessors</code> | PASS |
| <code>Core_Ptr.casts</code> | PASS |
| <code>Core_Ptr.comparisons</code> | PASS |
| <code>Core_Ptr.make</code> | PASS |
| <code>Core_Ptr.specialized_deleter</code> | PASS |
| <code>Core_Ptr.specialized_deleter_via_reset</code> | PASS |
| <code>Core_Array.expressions</code> | PASS |
| <code>Core_Array.basic_operations</code> | PASS |
| <code>Core_SparseMat.iterations</code> | PASS |
| <code>Core_SparseMat.footprint</code> | PASS |
| <code>MatTestRoi.adjustRoiOverflow</code> | PASS |
| <code>MatTestRoi.adjustRoiUndefinedBehavior</code> | PASS |
| <code>Core_sort.large_integers</code> | PASS |
| <code>Core_sortIdx.regression_8941</code> | PASS |
| <code>Core_Mat.augmentation_operations_9688</code> | PASS |
| <code>Core_Mat.issue4457_pass_null_ptr</code> | PASS |
| <code>Core_Mat.reshape_1942</code> | PASS |
| <code>Core_Mat.reshape_ndims_2</code> | PASS |
| <code>Core_Mat.reshape_ndims_4</code> | PASS |
| <code>Core_Mat.reinterpret_Mat_8UC3_8SC3</code> | PASS |
| <code>Core_Mat.reinterpret_Mat_8UC4_32FC1</code> | PASS |
| <code>Core_Mat.reinterpret_OutputArray_8UC3_8SC3</code> | PASS |
| <code>Core_Mat.reinterpret_OutputArray_8UC4_32FC1</code> | PASS |
| <code>Core_Mat.push_back</code> | PASS |
| <code>Core_Mat.copyToConvertTo_Empty</code> | PASS |
| <code>Core_Mat.copyNx1ToVector</code> | PASS |
| <code>Core_Mat.copyMakeBoderUndefinedBehavior</code> | PASS |
| <code>Core_Mat.zeros</code> | PASS |
| <code>Core_Mat.regression_9507</code> | PASS |
| <code>Core_Mat.extractChannel_inplace_29568</code> | PASS |
| <code>Core_Mat.empty</code> | PASS |
| <code>Core_Mat.fitSameSize_keeps_layout</code> | PASS |
| <code>Core_MatExpr.empty_check_15760</code> | PASS |
| <code>Core_MatExpr.mul_scalar_use_after_scope_23577</code> | PASS |
| <code>Core_MatExpr.issue_13926</code> | PASS |
| <code>Core_MatExpr.issue_16655</code> | PASS |
| <code>Core_MatExpr.issue_16689</code> | PASS |
| <code>Core_Arithm.same_shape_is_elementwise</code> | PASS |
| <code>Core_Arithm.scalar_vs_4x1_64F_array</code> | PASS |
| <code>Core_Arithm.mul_overflow_28557</code> | PASS |
| <code>Core_Arithm.mul_overflow_tail_and_inplace</code> | PASS |
| <code>Core_Arithm.addWeighted_fp64_uses_fp32_intermediate_29880</code> | PASS |
| <code>Core_Arithm.inRange_unsupported_depth_30153</code> | PASS |
| <code>Core_Arithm.sum_unsupported_depth</code> | PASS |
| <code>Core_Arithm.min_empty</code> | PASS |
| <code>Core_Arithm.empty_sum</code> | PASS |
| <code>Core_Arithm.mul_8u_8s_uses_fp32_intermediate</code> | PASS |
| <code>Core_Arithm.div_8u_8s_uses_fp32_intermediate</code> | PASS |
| <code>Core_Arithm.addWeighted_8u_8s_uses_fp32_intermediate</code> | PASS |
| <code>OCL_Context.createFromDevice</code> | PASS |
| <code>OCL_OpenCLExecutionContextDefault.basic</code> | PASS |
| <code>OCL_OpenCLExecutionContextDefault.createAndBind</code> | PASS |
| <code>Core_EW_Compile.addweighted_f32</code> | PASS |
| <code>Core_EW_Compile.mixed_u8_inserts_casts</code> | PASS |
| <code>Core_EW_Compile.multi_output_tuple</code> | PASS |
| <code>Core_EW_Compile.temp_buffer_reuse</code> | PASS |
| <code>Core_EW_Compile.promoteArith_rules</code> | PASS |
| <code>Core_EW_Slice.binary_f32_same_shape</code> | PASS |
| <code>Core_EW_Slice.pow_f32_scalar_exp</code> | PASS |
| <code>Core_EW_Slice.broadcast_row_col</code> | PASS |
| <code>Core_EW_Slice.broadcast_channel</code> | PASS |
| <code>Core_EW_Slice.cast_basic</code> | PASS |
| <code>Core_EW_AddSub.saturation_s32_u32</code> | PASS |
| <code>Core_TransposeND.random</code> | PASS |
| <code>Core_TransposeND.odd_step</code> | PASS |
| <code>Core_TransposeND.inplace</code> | PASS |
| <code>Core_TransposeND.empty_keeps_buffer</code> | PASS |
| <code>Core_TransposeND.invalid_order</code> | PASS |
| <code>Core_FlipND.random</code> | PASS |
| <code>Core_FlipND.inplace</code> | PASS |
| <code>Core_FlipND.inplace_roi</code> | PASS |
| <code>Core_ConcatND.random</code> | PASS |
| <code>Core_ConcatND.matches_hconcat_vconcat</code> | PASS |
| <code>Core_ConcatND.large</code> | PASS |
| <code>Core_ConcatND.invalid</code> | PASS |
| <code>Core_ConcatND.input_aliases_dst</code> | PASS |
| <code>Core_SplitND.random</code> | PASS |
| <code>Core_SplitND.invalid</code> | PASS |
| <code>Core_TileND.random</code> | PASS |
| <code>Core_TileND.matches_repeat</code> | PASS |
| <code>Core_TileND.large</code> | PASS |
| <code>Core_SliceND.random</code> | PASS |
| <code>Core_SliceND.reverse_whole_axis</code> | PASS |
| <code>Core_SliceND.invalid</code> | PASS |
| <code>Core_NDTransform.scalar</code> | PASS |
| <code>Core_OutputArrayCreate._1997</code> | PASS |
| <code>Core_OutputArrayCreate._13772</code> | PASS |
| <code>Core_SaturateCast.NegativesAreClipped</code> | PASS |
| <code>Core_SaturateCast.FloatToIntSaturation</code> | PASS |
| <code>Core_SaturateCast.RoundHalfToEven</code> | PASS |
| <code>Core_SaturateCast.IntToNarrowerIntBoundaries</code> | PASS |
| <code>Core_OutputArrayAssign._Matxd_Matd</code> | PASS |
| <code>Core_OutputArrayAssign._Matxd_Matf</code> | PASS |
| <code>Core_OutputArrayAssign._Matxf_Matd</code> | PASS |
| <code>Core_OutputArrayAssign._Matxd_UMatd</code> | PASS |
| <code>Core_OutputArrayAssign._Matxd_UMatf</code> | PASS |
| <code>Core_OutputArrayAssign._Matxf_UMatd</code> | PASS |
| <code>Core_OutputArray.FixedType</code> | PASS |
| <code>Core_String.find_last_of__with__empty_string</code> | PASS |
| <code>Core_String.end_method_regression</code> | PASS |
| <code>Core_Copy.repeat_regression_8972</code> | PASS |
| <code>Core_BorderInterpolate.wrap_no_overflow_29232</code> | PASS |
| <code>Core_CopyMakeBorder.empty_src_and_overflow</code> | PASS |
| <code>Core_MixChannels.empty_and_mismatched_inputs</code> | PASS |
| <code>Core_Repeat.empty_and_overflow</code> | PASS |
| <code>Core_Parallel.propagate_exceptions</code> | PASS |
| <code>Core_Parallel.propagate_fp_denormals_ignore_hint</code> | PASS |
| <code>Core_Version.consistency</code> | PASS |
| <code>Core_Check.testEQ_int_fail</code> | PASS |
| <code>Core_Check.testEQ_int_pass</code> | PASS |
| <code>Core_Check.testEQ_float_fail</code> | PASS |
| <code>Core_Check.testEQ_float_pass</code> | PASS |
| <code>Core_Check.testEQ_double_fail</code> | PASS |
| <code>Core_Check.testEQ_double_pass</code> | PASS |
| <code>Core_Check.testNE_int_fail</code> | PASS |
| <code>Core_Check.testNE_int_pass</code> | PASS |
| <code>Core_Check.testLE_int_fail</code> | PASS |
| <code>Core_Check.testLE_int_pass</code> | PASS |
| <code>Core_Check.testLT_int_fail</code> | PASS |
| <code>Core_Check.testLT_int_fail_eq</code> | PASS |
| <code>Core_Check.testLT_int_pass</code> | PASS |
| <code>Core_Check.testGE_int_fail</code> | PASS |
| <code>Core_Check.testGE_int_pass</code> | PASS |
| <code>Core_Check.testGT_int_fail</code> | PASS |
| <code>Core_Check.testGT_int_fail_eq</code> | PASS |
| <code>Core_Check.testGT_int_pass</code> | PASS |
| <code>Core_Check.testMatType_pass</code> | PASS |
| <code>Core_Check.testMatType_fail_1</code> | PASS |
| <code>Core_Check.testMatType_fail_2</code> | PASS |
| <code>Core_Check.testMatDepth_pass</code> | PASS |
| <code>Core_Check.testMatDepth_fail_1</code> | PASS |
| <code>Core_Check.testMatDepth_fail_2</code> | PASS |
| <code>Core_Check.testSize_1</code> | PASS |
| <code>Core_Allocation.alignedAllocation</code> | PASS |
| <code>Core_Types.trivially_copyable</code> | PASS |
| <code>Core_Types.trivially_copyable_extra</code> | PASS |
| <code>Negative_Test/Rect_Test/0.Overflows, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Rect_Test/0.OnTheEdge, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Rect_Test/1.Overflows, where TypeParam = float</code> | PASS |
| <code>Negative_Test/Rect_Test/1.OnTheEdge, where TypeParam = float</code> | PASS |
| <code>Negative_Test/Rect_Test/2.Overflows, where TypeParam = double</code> | PASS |
| <code>Negative_Test/Rect_Test/2.OnTheEdge, where TypeParam = double</code> | PASS |
| <code>Core_Rect.unsigned_intersection_no_underflow</code> | PASS |
| <code>TestFixtureSkip.NoBodyRun</code> | PASS |
| <code>TestSetUpSkip.NoBodyRun</code> | PASS |
| <code>Core_HardwareSupport.OutOfBounds</code> | PASS |
| <code>Core_KeyPoint.ConvertOutOfBounds</code> | PASS |
| <code>Core_EmptyMat.FuzzRegressions</code> | PASS |
| <code>Core_SolveCubicConstant.accuracy</code> | PASS |
| <code>Core_SolveCubicLinear.accuracy</code> | PASS |
| <code>Core_SolveCubicQuadratic.accuracy</code> | PASS |
| <code>Core_SolveCubicCubic.accuracy</code> | PASS |
| <code>Core_SolveCubicNormalizedCubic.accuracy</code> | PASS |
| <code>Core_SolveCubic.regression_27323</code> | PASS |
| <code>Core_SolveCubic.regression_27748</code> | PASS |
| <code>Core_SolvePoly.regression_5599</code> | PASS |
| <code>Core_SolvePoly.regression_23644</code> | PASS |
| <code>Core_SolvePoly.degree_2_polynomials</code> | PASS |
| <code>Core_SolvePoly.degree_4_polynomials</code> | PASS |
| <code>Core_SolvePoly.different_magnitudes_polynomials</code> | PASS |
| <code>Core_SolvePoly.invalid_inputs</code> | PASS |
| <code>Core_SolvePoly.accuracy</code> | PASS |
| <code>Core_CheckRange_Empty.accuracy</code> | PASS |
| <code>Core_CheckRange_INT_MAX.accuracy</code> | PASS |
| <code>Core_CheckRange_INT_MAX1.accuracy</code> | PASS |
| <code>Core_CheckRange.NaN</code> | PASS |
| <code>Core_CheckRange.Inf</code> | PASS |
| <code>Core_CheckRange.Inf_Minus</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.Negative, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.Negative3CN, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.Positive, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.Bounds, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.Zero, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/0.One, where TypeParam = signed char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.Negative, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.Negative3CN, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.Positive, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.Bounds, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.Zero, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/1.One, where TypeParam = unsigned char</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.Negative, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.Negative3CN, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.Positive, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.Bounds, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.Zero, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/2.One, where TypeParam = short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.Negative, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.Negative3CN, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.Positive, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.Bounds, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.Zero, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/3.One, where TypeParam = unsigned short</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.Negative, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.Negative3CN, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.Positive, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.Bounds, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.Zero, where TypeParam = int</code> | PASS |
| <code>Negative_Test/Core_CheckRange/4.One, where TypeParam = int</code> | PASS |
| <code>Core_Invert.small</code> | PASS |
| <code>Core_Invert.accuracy</code> | PASS |
| <code>Core_CrossProduct.accuracy</code> | PASS |
| <code>Core_Determinant.accuracy</code> | PASS |
| <code>Core_DotProduct.accuracy</code> | PASS |
| <code>Core_GEMM.accuracy</code> | PASS |
| <code>Core_GEMM.inplace_complex</code> | PASS |
| <code>Core_Mahalanobis.accuracy</code> | PASS |
| <code>Core_MulTransposed.accuracy</code> | PASS |
| <code>Core_Transform.accuracy</code> | PASS |
| <code>Core_TransformLarge.accuracy</code> | PASS |
| <code>Core_PerspectiveTransform.accuracy</code> | PASS |
| <code>Core_Pow.accuracy</code> | PASS |
| <code>Core_Pow.special</code> | PASS |
| <code>Core_SolveLinearSystem.accuracy</code> | PASS |
| <code>Core_Trace.accuracy</code> | PASS |
| <code>Core_Phase.accuracy32f</code> | PASS |
| <code>Core_Phase.accuracy64f</code> | PASS |
| <code>Core_SVD.flt</code> | PASS |
| <code>Core_SVD.orthogonality</code> | PASS |
| <code>Core_KMeans.singular</code> | PASS |
| <code>Core_KMeans.compactness</code> | PASS |
| <code>CovariationMatrixVectorOfMat.accuracy</code> | PASS |
| <code>CovariationMatrixVectorOfMatWithMean.accuracy</code> | PASS |
| <code>CovariationMatrixVectorOfMatWithMean.non_contiguous_mean</code> | PASS |
| <code>Core_Cholesky.accuracy64f</code> | PASS |
| <code>Core_QR_Solver.accuracy64f</code> | PASS |
| <code>Core_Solve.regression_11888</code> | PASS |
| <code>Core_Solve.Matx_2_2</code> | PASS |
| <code>Core_Solve.Matx_3_3</code> | PASS |
| <code>Core_Solve.Matx_4_4</code> | PASS |
| <code>Core_SoftFloat.exp32</code> | PASS |
| <code>Core_SoftFloat.exp64</code> | PASS |
| <code>Core_SoftFloat.log32</code> | PASS |
| <code>Core_SoftFloat.log64</code> | PASS |
| <code>Core_SoftFloat.cbrt32</code> | PASS |
| <code>Core_SoftFloat.pow32</code> | PASS |
| <code>Core_SoftFloat.pow64</code> | PASS |
| <code>Core_SoftFloat.sincos64</code> | PASS |
| <code>Core_SoftFloat.CvRound</code> | PASS |
| <code>Core_FastMath.InlineRoundingOps</code> | PASS |
| <code>Core_FastMath.SaturatingRoundingOps</code> | PASS |
| <code>Core_FastMath.Round64</code> | PASS |
| <code>Core_FastMath.InlineNaN</code> | PASS |
| <code>Core_FastMath.InlineIsInf</code> | PASS |
| <code>Core_BFloat.CornerCases</code> | PASS |
| <code>Core_BFloat.convert</code> | PASS |
| <code>Core_PCA.accuracy</code> | PASS |
| <code>Core_Reduce.accuracy</code> | PASS |
| <code>Core_Reduce.int32_accumulator_does_not_overflow</code> | PASS |
| <code>Core_Reduce.int8_signed_extremes</code> | PASS |
| <code>Core_Merge.shape_operations</code> | PASS |
| <code>Core_Merge.hang_12171</code> | PASS |
| <code>Core_Merge.bug_13544</code> | PASS |
| <code>Core_Split.shape_operations</code> | PASS |
| <code>Core_Split.empty_std_array_output</code> | PASS |
| <code>Core_Split.hang_12171</code> | PASS |
| <code>Core_Split.crash_12171</code> | PASS |
| <code>Core_IOArray.submat_assignment</code> | PASS |
| <code>Core_IOArray.submat_create</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/0.EmptyFixedType, where TypeParam = unsigned char</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/1.EmptyFixedType, where TypeParam = signed char</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/2.EmptyFixedType, where TypeParam = unsigned short</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/3.EmptyFixedType, where TypeParam = short</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/4.EmptyFixedType, where TypeParam = int</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/5.EmptyFixedType, where TypeParam = float</code> | PASS |
| <code>CopyToTest/Core_Mat_copyTo/6.EmptyFixedType, where TypeParam = double</code> | PASS |
| <code>Core_Matx.fromMat_</code> | PASS |
| <code>Core_Matx.from_initializer_list</code> | PASS |
| <code>Core_InputArray.empty</code> | PASS |
| <code>Core_InputArray.element_empty</code> | PASS |
| <code>Core_InputArray.convert_from_vector_over2GB</code> | PASS |
| <code>Core_InputArray.support_CustomType</code> | PASS |
| <code>Core_InputArray.fetch_MatExpr</code> | PASS |
| <code>Core_InputArray.range_checking</code> | PASS |
| <code>Core_CopyMask.bug1918</code> | PASS |
| <code>Core_Mat_vector.copyTo_roi_column</code> | PASS |
| <code>Core_Mat_vector.copyTo_roi_row</code> | PASS |
| <code>Mat.regression_5991</code> | PASS |
| <code>Mat.regression_9720</code> | PASS |
| <code>Mat.push_back_vector</code> | PASS |
| <code>Mat.regression_5917_clone_empty</code> | PASS |
| <code>Mat.regression_7873_mat_vector_initialize</code> | PASS |
| <code>Mat.regression_10507_mat_setTo</code> | PASS |
| <code>Mat.regression_8680</code> | PASS |
| <code>Mat.from_initializer_list</code> | PASS |
| <code>Mat.template_based_ptr</code> | PASS |
| <code>Mat.regression_12943</code> | PASS |
| <code>Mat.empty_iterator_16855</code> | PASS |
| <code>Mat.regression_18473</code> | PASS |
| <code>Mat.ptrVecni_20044</code> | PASS |
| <code>Mat.VecMatx_4650</code> | PASS |
| <code>Mat.reverse_iterator_19967</code> | PASS |
| <code>Mat.Recreate1DMatWithSameMeta</code> | PASS |
| <code>Mat.regression_26322</code> | PASS |
| <code>Mat.reshape_1d</code> | PASS |
| <code>Mat.reshape_0d</code> | PASS |
| <code>Mat.reshape_empty</code> | PASS |
| <code>Mat.copyAt_regression27298</code> | PASS |
| <code>Mat.issue_27080</code> | PASS |
| <code>Mat.ScalarMul</code> | PASS |
| <code>Reduce.regression_should_fail_bug_4594</code> | PASS |
| <code>Core_Mat_array.outputArray_create_getMat</code> | PASS |
| <code>Core_Mat_array.copyTo_roi_column</code> | PASS |
| <code>Core_Mat_array.copyTo_roi_row</code> | PASS |
| <code>Mat_.range_based_for</code> | PASS |
| <code>Mat_.from_initializer_list</code> | PASS |
| <code>Mat_.template_based_ptr</code> | PASS |
| <code>Core_Vectors.issue_13078</code> | PASS |
| <code>Core_Vectors.issue_13078_workaround</code> | PASS |
| <code>Core_Eigen.eigen2cv_check_Mat_type</code> | PASS |
| <code>Core_Eigen.cv2eigen_check_RowMajor</code> | PASS |
| <code>Core_Eigen.quaternion_conversion</code> | PASS |
| <code>Core_Eigen.isometry_conversion</code> | PASS |
| <code>Core_Eigen.cv2eigen_check_tensor_conversion</code> | PASS |
| <code>Core_Eigen.eigen2cv_check_tensor_conversion</code> | PASS |
| <code>Core_Eigen.cv2eigen_tensormap_check_tensormap_access</code> | PASS |
| <code>Core_Eigen.scalar_32</code> | PASS |
| <code>Core_Eigen.scalar_64</code> | PASS |
| <code>Core_Eigen.vector_32</code> | PASS |
| <code>Core_Eigen.vector_64</code> | PASS |
| <code>Mat0D.basic</code> | PASS |
| <code>Mat1D.basic</code> | PASS |
| <code>InputArray.dumpEmpty</code> | PASS |
| <code>Core_InputOutputArray.std_vector_vector</code> | PASS |
| <code>Core_LPSolver.regression_basic</code> | PASS |
| <code>Core_LPSolver.regression_init_unfeasible</code> | PASS |
| <code>Core_LPSolver.regression_multiple_solutions</code> | PASS |
| <code>Core_LPSolver.regression_cycling</code> | PASS |
| <code>Core_LPSolver.issue_12337</code> | PASS |
| <code>Core_LPSolver.issue_12343</code> | PASS |
| <code>LogTagManagerGlobalSmokeTest.AfterCtorCanGetGlobalWithoutAssign</code> | PASS |
| <code>LogTagManagerGlobalSmokeTest.AfterCtorGetGlobalHasDefaultLevel</code> | PASS |
| <code>LogTagManagerGlobalSmokeTest.AfterCtorCanSetGlobalByFullName</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanAssignTagAndThenGet</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanAssignTagAndThenGetAndShouldHaveDefaultLevel</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByFullNameBeforeAssignTag</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByFirstPartBeforeAssignTag</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByAnyPartBeforeAssignTag</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByFullNameAfterAssignTag</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByFirstPartAfterAssignTag</code> | PASS |
| <code>LogTagManagerNonGlobalSmokeTest.CanSetLevelByAnyPartAfterAssignTag</code> | PASS |
| <code>Core_LogTagConfigParser.FullNameSmokeTest</code> | PASS |
| <code>Core_LogTagConfigParser.FirstPartSmokeTest_NoPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.FirstPartSmokeTest_WithPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeAsterisk_NoPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeAsterisk_WithPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeFollowAsterisks_NoPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.AnyPartSmokeTest_PrecedeFollowAsterisks_WithPeriod</code> | PASS |
| <code>Core_LogTagConfigParser.FullName_EqualSign_ShouldSucceed</code> | PASS |
| <code>Core_LogTagConfigParser.FirstPart_EqualSign_ShouldSucceed</code> | PASS |
| <code>Core_LogTagConfigParser.AnyPart_EqualSign_ShouldSucceed</code> | PASS |
| <code>Core_LogTagConfigParser.DuplicateColon_ShouldFail</code> | PASS |
| <code>Core_LogTagConfigParser.DuplicateEqual_ShouldFail</code> | PASS |
| <code>Core_LogTagConfigParser.DuplicateColonAndEqual_ShouldFail</code> | PASS |
| <code>Core_LogTagConfigParser.DuplicateEqualAndColon_ShouldFail</code> | PASS |
| <code>Core_Logger_Replace.WriteLogMessageRestoreCallWithNullOk</code> | PASS |
| <code>Core_Logger_Replace.WriteLogMessageExRestoreCallWithNullOk</code> | PASS |
| <code>Core_Logger_Replace.WriteLogMessageReplaceRestore</code> | PASS |
| <code>Core_Logger_Replace.WriteLogMessageExReplaceRestore</code> | PASS |
| <code>Core_LinearAssignment.regression_basic</code> | PASS |
| <code>Core_LinearAssignment.non_square_wide</code> | PASS |
| <code>Core_LinearAssignment.non_square_tall</code> | PASS |
| <code>Core_LinearAssignment.empty_input_throws</code> | PASS |
| <code>Core_LinearAssignment.all_infeasible</code> | PASS |
| <code>Core_LinearAssignment.threshold_limited</code> | PASS |
| <code>Core_LinearAssignment.partial_feasibility</code> | PASS |
| <code>Core_LinearAssignment.nan_is_forbidden</code> | PASS |
| <code>Core_LinearAssignment.transpose_invariance</code> | PASS |
| <code>Core_LinearAssignment.random_vs_bruteforce</code> | PASS |
| <code>Core_LinearAssignment.known_optimum_large</code> | PASS |
| <code>Core_LinearAssignment.unpadded_path_vs_bruteforce</code> | PASS |
| <code>Core_LinearAssignment.threshold_tie_objective</code> | PASS |
| <code>Core_LinearAssignment.integer_cost_matrix</code> | PASS |
| <code>Core_LinearAssignment.integer_matches_double</code> | PASS |
| <code>Core_LinearAssignment.types_and_errors</code> | PASS |
| <code>Core_InputOutput.write_read_consistency</code> | PASS |
| <code>Core_InputOutput.misc</code> | PASS |
| <code>Core_InputOutput.FileStorage</code> | PASS |
| <code>Core_InputOutput.FileStorageKey</code> | PASS |
| <code>Core_InputOutput.FileStorageSpaces</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_read_XML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_read_YAML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_read_JSON</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_rw_XML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_rw_YAML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_rw_JSON</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_memory_XML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_memory_YAML</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_basic_memory_JSON</code> | PASS |
| <code>Core_InputOutput.filestorage_heap_overflow</code> | PASS |
| <code>Core_InputOutput.filestorage_nd_matrix_too_many_dims</code> | PASS |
| <code>Core_InputOutput.filestorage_sparse_matrix_bad_index</code> | PASS |
| <code>Core_InputOutput.filestorage_matrix_dt_too_long</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_valid_call</code> | PASS |
| <code>Core_InputOutput.filestorage_base64_invalid_call</code> | PASS |
| <code>Core_InputOutput.filestorage_yml_vec2i</code> | PASS |
| <code>Core_InputOutput.filestorage_json_comment</code> | PASS |
| <code>Core_InputOutput.filestorage_json_escape_string</code> | PASS |
| <code>Core_InputOutput.filestorage_utf8_bom</code> | PASS |
| <code>Core_InputOutput.filestorage_vec_vec_io</code> | PASS |
| <code>Core_InputOutput.filestorage_yaml_advanvced_type_heading</code> | PASS |
| <code>Core_InputOutput.filestorage_matx_io</code> | PASS |
| <code>Core_InputOutput.filestorage_matx_io_size_mismatch</code> | PASS |
| <code>Core_InputOutput.filestorage_matx_io_with_mat</code> | PASS |
| <code>Core_InputOutput.filestorage_keypoints_vec_vec_io</code> | PASS |
| <code>Core_InputOutput.FileStorage_DMatch</code> | PASS |
| <code>Core_InputOutput.FileStorage_DMatch_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_DMatch_vector_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_KeyPoint</code> | PASS |
| <code>Core_InputOutput.FileStorage_KeyPoint_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_KeyPoint_vector_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_LEGACY_DMatch_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_LEGACY_KeyPoint_vector</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_xml</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_xml_gz</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_json</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_json_gz</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_yaml</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_yaml_gz</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_yml</code> | PASS |
| <code>Core_InputOutput.FileStorage_format_yml_gz</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_null_object</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_key_backslash</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_named_nodes</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_bool</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_unicode_escape</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_unicode_surrogate_pairs</code> | PASS |
| <code>Core_InputOutput.FileStorage_json_unicode_malformed_surrogates</code> | PASS |
| <code>Core_InputOutput.FileStorage_free_file_after_exception</code> | PASS |
| <code>Core_InputOutput.FileStorage_YAML_empty_key</code> | PASS |
| <code>Core_InputOutput.FileStorage_write_to_sequence</code> | PASS |
| <code>Core_InputOutput.FileStorage_YAML_parse_multiple_documents</code> | PASS |
| <code>Core_InputOutput.FileStorage_JSON_VeryLongLines</code> | PASS |
| <code>Core_InputOutput.FileStorage_empty_16823</code> | PASS |
| <code>Core_InputOutput.FileStorage_open_empty_16823</code> | PASS |
| <code>Core_InputOutput.FileStorage_copy_constructor_17412</code> | PASS |
| <code>Core_InputOutput.FileStorage_copy_constructor_17412_heap</code> | PASS |
| <code>Core_InputOutput.FileStorage_16F_xml</code> | PASS |
| <code>Core_InputOutput.FileStorage_16F_yml</code> | PASS |
| <code>Core_InputOutput.FileStorage_16F_json</code> | PASS |
| <code>Core_InputOutput.FileStorage_invalid_path_regression_21448_YAML</code> | PASS |
| <code>Core_InputOutput.FileStorage_invalid_path_regression_21448_XML</code> | PASS |
| <code>Core_InputOutput.FileStorage_invalid_path_regression_21448_JSON</code> | PASS |
| <code>Core_InputOutput.FileStorage_recursion_depth_limit_29939_XML</code> | PASS |
| <code>Core_InputOutput.FileStorage_recursion_depth_limit_29939_YAML</code> | PASS |
| <code>Core_InputOutput.FileStorage_recursion_depth_limit_29939_JSON</code> | PASS |
| <code>Core_InputOutput.FileStorage_invalid_attribute_value_regression_25946</code> | PASS |
| <code>Core_InputOutput.FileStorage_int64_26829</code> | PASS |
| <code>Core_InputOutput.FileStorage_read_bigint_as_real_29363</code> | PASS |
| <code>Core_InputOutput.fp8_base64</code> | PASS |
| <code>Core_InputOutput.fp8_scalar</code> | PASS |
| <code>Core_InputOutput.YAML_Compatibility</code> | PASS |
| <code>Core_InputOutput.filestorage_read_uppercase_exponent</code> | PASS |
| <code>Core_InputOutput.filestorage_32u_large_values</code> | PASS |
| <code>Core_globbing.accuracy</code> | PASS |
| <code>hal_intrin128.uint8x16_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.int8x16_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.uint16x8_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.int16x8_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.int32x4_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.uint32x4_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.uint64x2_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.int64x2_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.float32x4_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.float64x2_CPP_EMULATOR</code> | PASS |
| <code>hal_intrin128.uint8x16_BASELINE</code> | PASS |
| <code>hal_intrin128.int8x16_BASELINE</code> | PASS |
| <code>hal_intrin128.uint16x8_BASELINE</code> | PASS |
| <code>hal_intrin128.int16x8_BASELINE</code> | PASS |
| <code>hal_intrin128.int32x4_BASELINE</code> | PASS |
| <code>hal_intrin128.uint32x4_BASELINE</code> | PASS |
| <code>hal_intrin128.uint64x2_BASELINE</code> | PASS |
| <code>hal_intrin128.int64x2_BASELINE</code> | PASS |
| <code>hal_intrin128.float32x4_BASELINE</code> | PASS |
| <code>hal_intrin128.float64x2_BASELINE</code> | PASS |
| <code>hal_intrin128.float16x8_FP16</code> | PASS |
| <code>hal_intrin256.float16x16_FP16</code> | PASS |
| <code>hal_intrin512.float16x32_FP16</code> | PASS |
| <code>Core_FP8.type_basics</code> | PASS |
| <code>Core_FP8.scalar_roundtrip_exact</code> | PASS |
| <code>Core_FP8.format_specific_limits</code> | PASS |
| <code>Core_FP8.mat_convert_roundtrip</code> | PASS |
| <code>Core_FP8.convert_from_and_to_other_types</code> | PASS |
| <code>Core_FP8.cross_fp8_conversion</code> | PASS |
| <code>Core_FP8.convert_scale</code> | PASS |
| <code>Core_FP8.set_scalar</code> | PASS |
| <code>Core_FP8.convert_all_depths</code> | PASS |
| <code>Core_FP8.simd_encode_matches_scalar</code> | PASS |
| <code>Core_FP8.simd_scale_encode_matches_scalar</code> | PASS |
| <code>Core_FP8.print</code> | PASS |
| <code>Core_EigenSymmetric.float3x3</code> | PASS |
| <code>Core_EigenSymmetric.double3x3</code> | PASS |
| <code>Core_EigenSymmetric.float5x5</code> | PASS |
| <code>Core_EigenSymmetric.double5x5</code> | PASS |
| <code>Core_EigenNonSymmetric.float2x2</code> | PASS |
| <code>Core_EigenNonSymmetric.double2x2</code> | PASS |
| <code>Core_EigenNonSymmetric.float3x3</code> | PASS |
| <code>Core_EigenNonSymmetric.double3x3</code> | PASS |
| <code>Core_EigenNonSymmetric.convergence</code> | PASS |
| <code>Core_DCT.accuracy</code> | PASS |
| <code>Core_DCT.reverse</code> | PASS |
| <code>Core_DCT.sweep_1d</code> | PASS |
| <code>Core_DFT.accuracy</code> | PASS |
| <code>Core_DFT.complex_output</code> | PASS |
| <code>Core_DFT.complex_output2</code> | PASS |
| <code>Core_DFT.reverse</code> | PASS |
| <code>Core_DFT.sweep_1d</code> | PASS |
| <code>Core_DFT.sweep_rows</code> | PASS |
| <code>Core_DFT.parallel_large</code> | PASS |
| <code>Core_DFT.nonzero_rows</code> | PASS |
| <code>Core_MulSpectrums.accuracy</code> | PASS |
| <code>Core_DivSpectrums.accuracy</code> | PASS |
| <code>Core_DownhillSolver.regression_basic</code> | PASS |
| <code>Core_CountNonZero.accuracy</code> | PASS |
| <code>Core_ConjGradSolver.regression_basic</code> | PASS |
| <code>Core_Concatenation.empty</code> | PASS |
| <code>Core_Async.BasicCheck</code> | PASS |
| <code>Core_Async.ExceptionCheck</code> | PASS |
| <code>Core_Async.LikePythonTest</code> | PASS |
| <code>Core_Async.AsyncThread_Simple</code> | PASS |
| <code>Core_Async.AsyncThread_DetachedResult</code> | PASS |
| <code>Core_TExpr.add</code> | PASS |
| <code>Core_TExpr.empty_inputs</code> | PASS |
| <code>Core_TExpr.minmax_absdiff</code> | PASS |
| <code>Core_TExpr.addweighted_precedence</code> | PASS |
| <code>Core_TExpr.assignment</code> | PASS |
| <code>Core_TExpr.tuple_outputs</code> | PASS |
| <code>Core_TExpr.grouping_parens</code> | PASS |
| <code>Core_TExpr.cast_uint8</code> | PASS |
| <code>Core_TExpr.pow_call</code> | PASS |
| <code>Core_TExpr.pow_exponents</code> | PASS |
| <code>Core_TExpr.pow_negative_base</code> | PASS |
| <code>Core_TExpr.neg_abs</code> | PASS |
| <code>Core_TExpr.abs_sub_peephole</code> | PASS |
| <code>Core_TExpr.clamp</code> | PASS |
| <code>Core_TExpr.pow_operator</code> | PASS |
| <code>Core_TExpr.ternary_operator</code> | PASS |
| <code>Core_TExpr.hypot_mag</code> | PASS |
| <code>Core_TExpr.atan2</code> | PASS |
| <code>Core_TExpr.pow_array_exponent</code> | PASS |
| <code>Core_TExpr.math_int_input</code> | PASS |
| <code>Core_TExpr.math_inplace</code> | PASS |
| <code>Core_TExpr.select_basic</code> | PASS |
| <code>Core_TExpr.select_const_branch</code> | PASS |
| <code>Core_TExpr.select_float_mask</code> | PASS |
| <code>Core_TExpr.named_value_reused_after_abs_peephole</code> | PASS |
| <code>Core_TExpr.named_value_reused_in_tuple_after_abs_peephole</code> | PASS |
| <code>Core_TExpr.named_value_used_by_two_outputs</code> | PASS |
| <code>Core_TExpr.named_value_single_use_still_correct</code> | PASS |
| <code>Core_TExpr.addweighted_fusion_variants</code> | PASS |
| <code>Core_TExpr.addweighted_fusion_declined</code> | PASS |
| <code>Core_TExpr.select_branch_broadcast_per_row</code> | PASS |
| <code>Core_Bitwise.not_bool</code> | PASS |
| <code>Core_ArithmMask.uninitialized</code> | PASS |
| <code>Multiply.FloatingPointRounding</code> | PASS |
| <code>Core_Add.AddToColumnWhen3Rows</code> | PASS |
| <code>Core_Add.AddToColumnWhen4Rows</code> | PASS |
| <code>Core_round.CvRound</code> | PASS |
| <code>Core_FindNonZero.regression</code> | PASS |
| <code>Core_FindNonZero.fp8</code> | PASS |
| <code>Core_FindNonZero.wide_rows_8u</code> | PASS |
| <code>Core_BoolVector.support</code> | PASS |
| <code>MinMaxLoc.Mat_UcharMax_Without_Loc</code> | PASS |
| <code>MinMaxLoc.Mat_IntMax_Without_Mask</code> | PASS |
| <code>MinMaxLoc.regression_4955_nans</code> | PASS |
| <code>Normalize.regression_5876_inplace_change_type</code> | PASS |
| <code>Normalize.regression_6125</code> | PASS |
| <code>Subtract.scalarc1_matc3</code> | PASS |
| <code>Subtract.scalarc4_matc4</code> | PASS |
| <code>Compare.empty</code> | PASS |
| <code>Compare.regression_8999</code> | PASS |
| <code>Compare.regression_16F_do_not_crash</code> | PASS |
| <code>Core_minMaxIdx.regression_9207_1</code> | PASS |
| <code>Core_minMaxIdx.regression_9207_2</code> | PASS |
| <code>BroadcastTo.basic</code> | PASS |
| <code>BroadcastTo.regression_dst_dp_zero_when_last_dim_is_one</code> | PASS |
| <code>Core_MinMaxIdx.MatND</code> | PASS |
| <code>Core_MinMaxIdx.rows_overflow</code> | PASS |
| <code>Core_Set.regression_11044</code> | PASS |
| <code>Core_Norm.IPP_regression_NORM_L1_16UC3_small</code> | PASS |
| <code>Core_Norm.NORM_L2_8UC4</code> | PASS |
| <code>Core_Norm.NORM_L2SQR_16SC4_large</code> | PASS |
| <code>Core_CvAbs.lowest_signed_values</code> | PASS |
| <code>Core_ConvertTo.float_overflow_saturation</code> | PASS |
| <code>Core_ConvertTo.regression_12121</code> | PASS |
| <code>Core_MeanStdDev.regression_multichannel</code> | PASS |
| <code>Core_MeanStdDevTest.LargeImage</code> | PASS |
| <code>Core_Magnitude.regression_19506</code> | PASS |
| <code>NonZeroAccuracyNewTypes_BF16.negative_zero_is_zero</code> | PASS |
| <code>Core_Multiply.scale_simd_scalar_consistency</code> | PASS |
| <code>AllocatorTest.DummyAllocator</code> | PASS |
| <code>OpenCL.support_binary_programs</code> | PASS |
| <code>OpenCL.support_SPIR_programs</code> | PASS |
| <code>OpenCL.image2Dcount_regression_19334</code> | PASS |
| <code>OpenCL.move_construct_assign</code> | PASS |
| <code>Image2D.createAliasEmptyUMat</code> | PASS |
| <code>Image2D.createImage2DWithEmptyUMat</code> | PASS |
| <code>Image2D.createAlias</code> | PASS |
| <code>Image2D.turnOffOpenCL</code> | PASS |
| <code>OCL_Gemm.small</code> | PASS |
| <code>OCL_MeanStdDev_.ZeroMask</code> | PASS |
| <code>OCL_Arithm.predictOptimalVectorWidth_all_depths</code> | PASS |
| <code>OCL_Arithm.bf16_falls_back_to_cpu</code> | PASS |
| <code>BufferArea.basic/0, where GetParam() = true</code> | PASS |
| <code>BufferArea.basic/1, where GetParam() = false</code> | PASS |
| <code>BufferArea.align/0, where GetParam() = true</code> | PASS |
| <code>BufferArea.align/1, where GetParam() = false</code> | PASS |
| <code>BufferArea.default_align/0, where GetParam() = true</code> | PASS |
| <code>BufferArea.default_align/1, where GetParam() = false</code> | PASS |
| <code>BufferArea.bad/0, where GetParam() = true</code> | PASS |
| <code>BufferArea.bad/1, where GetParam() = false</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/10, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/11, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/12, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/13, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/14, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/15, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/16, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/17, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/18, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/19, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/20, where GetParam() = (6, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/21, where GetParam() = (6, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/22, where GetParam() = (6, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/23, where GetParam() = (6, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/24, where GetParam() = (6, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/25, where GetParam() = (6, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/26, where GetParam() = (6, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/27, where GetParam() = (6, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/28, where GetParam() = (6, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/29, where GetParam() = (6, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/30, where GetParam() = (6, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/31, where GetParam() = (6, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/32, where GetParam() = (6, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/33, where GetParam() = (6, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/34, where GetParam() = (6, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/35, where GetParam() = (6, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/36, where GetParam() = (6, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/37, where GetParam() = (6, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/38, where GetParam() = (6, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.createUMat/39, where GetParam() = (6, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/10, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/11, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/12, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/13, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/14, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/15, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/16, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/17, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/18, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/19, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/20, where GetParam() = (6, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/21, where GetParam() = (6, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/22, where GetParam() = (6, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/23, where GetParam() = (6, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/24, where GetParam() = (6, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/25, where GetParam() = (6, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/26, where GetParam() = (6, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/27, where GetParam() = (6, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/28, where GetParam() = (6, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/29, where GetParam() = (6, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/30, where GetParam() = (6, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/31, where GetParam() = (6, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/32, where GetParam() = (6, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/33, where GetParam() = (6, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/34, where GetParam() = (6, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/35, where GetParam() = (6, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/36, where GetParam() = (6, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/37, where GetParam() = (6, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/38, where GetParam() = (6, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.swap/39, where GetParam() = (6, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/10, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/11, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/12, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/13, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/14, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/15, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/16, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/17, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/18, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/19, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/20, where GetParam() = (6, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/21, where GetParam() = (6, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/22, where GetParam() = (6, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/23, where GetParam() = (6, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/24, where GetParam() = (6, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/25, where GetParam() = (6, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/26, where GetParam() = (6, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/27, where GetParam() = (6, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/28, where GetParam() = (6, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/29, where GetParam() = (6, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/30, where GetParam() = (6, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/31, where GetParam() = (6, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/32, where GetParam() = (6, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/33, where GetParam() = (6, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/34, where GetParam() = (6, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/35, where GetParam() = (6, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/36, where GetParam() = (6, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/37, where GetParam() = (6, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.base/38, where GetParam() = (6, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.base/39, where GetParam() = (6, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/10, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/11, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/12, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/13, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/14, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/15, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/16, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/17, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/18, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/19, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/20, where GetParam() = (6, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/21, where GetParam() = (6, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/22, where GetParam() = (6, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/23, where GetParam() = (6, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/24, where GetParam() = (6, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/25, where GetParam() = (6, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/26, where GetParam() = (6, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/27, where GetParam() = (6, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/28, where GetParam() = (6, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/29, where GetParam() = (6, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/30, where GetParam() = (6, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/31, where GetParam() = (6, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/32, where GetParam() = (6, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/33, where GetParam() = (6, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/34, where GetParam() = (6, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/35, where GetParam() = (6, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/36, where GetParam() = (6, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/37, where GetParam() = (6, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/38, where GetParam() = (6, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.copyTo/39, where GetParam() = (6, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/10, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/11, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/12, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/13, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/14, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/15, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/16, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/17, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/18, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/19, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/20, where GetParam() = (6, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/21, where GetParam() = (6, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/22, where GetParam() = (6, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/23, where GetParam() = (6, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/24, where GetParam() = (6, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/25, where GetParam() = (6, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/26, where GetParam() = (6, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/27, where GetParam() = (6, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/28, where GetParam() = (6, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/29, where GetParam() = (6, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/30, where GetParam() = (6, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/31, where GetParam() = (6, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/32, where GetParam() = (6, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/33, where GetParam() = (6, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/34, where GetParam() = (6, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/35, where GetParam() = (6, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/36, where GetParam() = (6, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/37, where GetParam() = (6, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/38, where GetParam() = (6, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatBasicTests.GetUMat/39, where GetParam() = (6, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/0, where GetParam() = (0, 1, 1x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/1, where GetParam() = (0, 1, 1x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/2, where GetParam() = (0, 1, 1x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/3, where GetParam() = (0, 1, 1x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/4, where GetParam() = (0, 1, 128x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/5, where GetParam() = (0, 1, 128x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/6, where GetParam() = (0, 1, 128x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/7, where GetParam() = (0, 1, 128x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/8, where GetParam() = (0, 1, 640x480, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/9, where GetParam() = (0, 1, 640x480, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/10, where GetParam() = (0, 1, 751x373, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/11, where GetParam() = (0, 1, 751x373, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/12, where GetParam() = (0, 1, 1200x1200, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/13, where GetParam() = (0, 1, 1200x1200, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/14, where GetParam() = (0, 2, 1x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/15, where GetParam() = (0, 2, 1x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/16, where GetParam() = (0, 2, 1x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/17, where GetParam() = (0, 2, 1x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/18, where GetParam() = (0, 2, 128x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/19, where GetParam() = (0, 2, 128x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/20, where GetParam() = (0, 2, 128x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/21, where GetParam() = (0, 2, 128x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/22, where GetParam() = (0, 2, 640x480, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/23, where GetParam() = (0, 2, 640x480, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/24, where GetParam() = (0, 2, 751x373, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/25, where GetParam() = (0, 2, 751x373, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/26, where GetParam() = (0, 2, 1200x1200, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/27, where GetParam() = (0, 2, 1200x1200, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/28, where GetParam() = (0, 3, 1x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/29, where GetParam() = (0, 3, 1x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/30, where GetParam() = (0, 3, 1x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/31, where GetParam() = (0, 3, 1x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/32, where GetParam() = (0, 3, 128x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/33, where GetParam() = (0, 3, 128x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/34, where GetParam() = (0, 3, 128x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/35, where GetParam() = (0, 3, 128x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/36, where GetParam() = (0, 3, 640x480, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/37, where GetParam() = (0, 3, 640x480, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/38, where GetParam() = (0, 3, 751x373, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/39, where GetParam() = (0, 3, 751x373, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/40, where GetParam() = (0, 3, 1200x1200, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/41, where GetParam() = (0, 3, 1200x1200, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/42, where GetParam() = (0, 4, 1x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/43, where GetParam() = (0, 4, 1x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/44, where GetParam() = (0, 4, 1x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/45, where GetParam() = (0, 4, 1x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/46, where GetParam() = (0, 4, 128x1, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/47, where GetParam() = (0, 4, 128x1, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/48, where GetParam() = (0, 4, 128x128, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/49, where GetParam() = (0, 4, 128x128, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/50, where GetParam() = (0, 4, 640x480, false)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/51, where GetParam() = (0, 4, 640x480, true)</code> | PASS |
| <code>UMat/UMatTestReshape.reshape/52, where GetParam() = (0, 4, 751x373, false)</code> | PASS |
