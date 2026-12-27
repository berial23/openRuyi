# opencv_test_imgproc · x86_64 · 1–1100

1,100 passed

```sh
/usr/bin/opencv_test_imgproc
```

| Case | Result |
|---|---|
| `Imgproc_Watershed.regression` | PASS |
| `BigData_Imgproc_Threshold.huge` | PASS |
| `Imgproc_Threshold.threshold_dryrun` | PASS |
| `Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085` | PASS |
| `Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258` | PASS |
| `Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Min` | PASS |
| `Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Max` | PASS |
| `Imgproc_AdaptiveThreshold.mean` | PASS |
| `Imgproc_AdaptiveThreshold.mean_inv` | PASS |
| `Imgproc_AdaptiveThreshold.gauss` | PASS |
| `Imgproc_AdaptiveThreshold.gauss_inv` | PASS |
| `Imgproc_MatchTemplateWithMask.bug_26389` | PASS |
| `Imgproc_MatchTemplate.bug_9597` | PASS |
| `Imgproc_MatchTemplate.bug_21786` | PASS |
| `MorphShapes.getStructuringElementDiamond` | PASS |
| `Imgproc_StackBlur.regression_28233` | PASS |
| `GaussianBlur_Bitexact.Linear8U` | PASS |
| `GaussianBlur_Bitexact.Linear16U` | PASS |
| `GaussianBlur_Bitexact.regression_15015` | PASS |
| `GaussianBlur_Bitexact.overflow_20121` | PASS |
| `GaussianBlur_Bitexact.regression_9863` | PASS |
| `GaussianBlur_Bitexact.overflow_20792` | PASS |
| `Resize_Bitexact.Linear8U` | PASS |
| `Resize_Bitexact.Nearest8U` | PASS |
| `Resize_Bitexact.NearestExact_PillowCompat` | PASS |
| `Imgproc_PyrUp.pyrUp_regression_22184` | PASS |
| `Imgproc_PyrUp.pyrUp_regression_22194` | PASS |
| `Imgproc_PhaseCorrelatorTest.accuracy` | PASS |
| `Imgproc_PhaseCorrelatorTest.accuracy_real_img` | PASS |
| `Imgproc_PhaseCorrelatorTest.accuracy_1d_odd_fft` | PASS |
| `Imgproc_PhaseCorrelatorTest.float32_overflow` | PASS |
| `Imgproc_LSD_ADV.whiteNoise` | PASS |
| `Imgproc_LSD_ADV.constColor` | PASS |
| `Imgproc_LSD_ADV.lines` | PASS |
| `Imgproc_LSD_ADV.rotatedRect` | PASS |
| `Imgproc_LSD_STD.whiteNoise` | PASS |
| `Imgproc_LSD_STD.constColor` | PASS |
| `Imgproc_LSD_STD.lines` | PASS |
| `Imgproc_LSD_STD.rotatedRect` | PASS |
| `Imgproc_LSD_NONE.whiteNoise` | PASS |
| `Imgproc_LSD_NONE.constColor` | PASS |
| `Imgproc_LSD_NONE.lines` | PASS |
| `Imgproc_LSD_NONE.rotatedRect` | PASS |
| `Imgproc_LSD_Common.supportsVec4iResult` | PASS |
| `Imgproc_LSD_Common.drawSegmentsVec4f` | PASS |
| `Imgproc_LSD_Common.drawSegmentsVec4i` | PASS |
| `Imgproc_LSD_Common.compareSegmentsVec4f` | PASS |
| `Imgproc_LSD_Common.compareSegmentsVec4i` | PASS |
| `Imgproc_LSD_Common.drawSegmentsEmpty` | PASS |
| `Imgproc_fitLine_vector_3d.regression` | PASS |
| `Imgproc_fitLine_vector_2d.regression` | PASS |
| `Imgproc_fitLine_Mat_2dC2.regression` | PASS |
| `Imgproc_fitLine_Mat_2dC1.regression` | PASS |
| `Imgproc_fitLine_Mat_3dC3.regression` | PASS |
| `Imgproc_fitLine_Mat_3dC1.regression` | PASS |
| `Imgproc_PhaseCorrelationIterative.256x128_accuracy` | PASS |
| `Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_1` | PASS |
| `Imgproc_PhaseCorrelationIterative.64x64_accuracy_shift_16` | PASS |
| `Imgproc_PhaseCorrelationIterative.64x64_float32_accuracy` | PASS |
| `Imgproc_PhaseCorrelationIterative.0x0_image` | PASS |
| `Imgproc_PhaseCorrelationIterative.1x1_image` | PASS |
| `Imgproc_PhaseCorrelationIterative.accuracy_real_img` | PASS |
| `Imgproc_Resize_Test.accuracy` | PASS |
| `Imgproc_Remap_Test.accuracy` | PASS |
| `Imgproc_WarpAffine_Test.accuracy` | PASS |
| `Imgproc_WarpPerspective_Test.accuracy` | PASS |
| `Imgproc_resize_area.regression` | PASS |
| `Imgproc_resize_area.regression_half_round` | PASS |
| `Imgproc_resize_area.regression_quarter_round` | PASS |
| `Imgproc_Remap.accuracy` | PASS |
| `Imgproc_Remap.issue_23562` | PASS |
| `Imgproc_Remap.lanczos4_unsupported_depth` | PASS |
| `Imgproc_GetRectSubPix.accuracy` | PASS |
| `Resize.Area_half` | PASS |
| `Resize.lanczos4_regression_16192` | PASS |
| `Resize.nearest_regression_15075` | PASS |
| `Resize.horizontal_upscale_left_edge_regression` | PASS |
| `Imgproc_Warp.multichannel` | PASS |
| `Imgproc_Warp.regression_19566` | PASS |
| `Imgproc_Warp.regression_28554` | PASS |
| `Imgproc_Warp.reject_nd_input` | PASS |
| `Imgproc_GetAffineTransform.singularity` | PASS |
| `Imgproc_warpPolar.identity` | PASS |
| `Imgproc_Resize.issue_26497` | PASS |
| `Imgproc_getPerspectiveTransform.issue_26916` | PASS |
| `Imgproc_Warping.Bicubic64F` | PASS |
| `Imgproc_Warping.infinite_loop` | PASS |
| `Imgproc_Warping.interpolate_loop` | PASS |
| `Imgproc_Warping.convertMaps_remap_warpPolar_validation` | PASS |
| `Imgproc_ConvertMaps.regression_22763` | PASS |
| `Imgproc_UMat.regression` | PASS |
| `HoughLinesPointSet.regression_21029` | PASS |
| `HoughLines.regression_21983` | PASS |
| `HoughLines.regression_25038_vertical` | PASS |
| `HoughLines.regression_25038_even` | PASS |
| `HoughLines.regression_25038_horizontal` | PASS |
| `WeightedHoughLines.horizontal` | PASS |
| `WeightedHoughLines.diagonal` | PASS |
| `Imgproc_HoughLines.invalid_parameters` | PASS |
| `Imgproc_HoughLines.threshold_zero_single_vote` | PASS |
| `Imgproc_Hist_Calc.calcHist_regression_11544` | PASS |
| `Imgproc_Hist_Calc.badarg` | PASS |
| `Imgproc_Hist_Calc.IPP_ranges_with_equal_exponent_21595` | PASS |
| `Imgproc_Hist_Calc.IPP_ranges_with_nonequal_exponent_21595` | PASS |
| `Imgproc_Hist_Calc.boundary_exclusion_1d_32f` | PASS |
| `Imgproc_Hist_Calc.boundary_exclusion_2d` | PASS |
| `Imgproc_Hist_Compare.intersect_regression_24757` | PASS |
| `Imgproc_GrabCut.regression` | PASS |
| `Imgproc_GrabCut.repeatability` | PASS |
| `Imgproc_FloodFill.maskValue` | PASS |
| `Imgproc_Sobel.accuracy` | PASS |
| `Imgproc_Sobel.borderTypes` | PASS |
| `Imgproc_Sobel.s16_regression_13506` | PASS |
| `Imgproc_SpatialGradient.accuracy` | PASS |
| `Imgproc_Laplace.accuracy` | PASS |
| `Imgproc_PreCornerDetect.accuracy` | PASS |
| `Imgproc_Blur.borderTypes` | PASS |
| `Imgproc_GaussianBlur.borderTypes` | PASS |
| `Imgproc_GaussianBlur.regression_11303` | PASS |
| `Imgproc_Morphology.iterated` | PASS |
| `Imgproc_MorphEx.hitmiss_regression_8957` | PASS |
| `Imgproc_MorphEx.hitmiss_zero_kernel` | PASS |
| `Imgproc_Filter2D.dftFilter2d_regression_10683` | PASS |
| `Imgproc_Filter2D.dftFilter2d_regression_13179` | PASS |
| `Imgproc_Filter2D.padding_bounds_extreme_anchor` | PASS |
| `Imgproc_Filter2D.padding_bounds_roi_isolated` | PASS |
| `Imgproc_MedianBlur.hires_regression_13409` | PASS |
| `Imgproc_MedianBlur.regression_28385` | PASS |
| `Imgproc_Pyrdown.issue_12961` | PASS |
| `Imgproc.filter_empty_src_16857` | PASS |
| `Imgproc.morphologyEx_small_input_22893` | PASS |
| `Imgproc_sepFilter2D.identity` | PASS |
| `Imgproc_sepFilter2D.shift` | PASS |
| `Imgproc_sepFilter2D.zeroPadding` | PASS |
| `Imgproc_sepFilter2D.anchor` | PASS |
| `Imgproc_sepFilter2D.delta` | PASS |
| `ImgProc_ParallelFilter.morphology_compound` | PASS |
| `FastFilterEngineTest.Submatrix` | PASS |
| `FastFilterEngineTest.FullImage` | PASS |
| `Imgproc_Gabor.invalid_parameters` | PASS |
| `Imgproc_EMD.regression` | PASS |
| `Imgproc_EMD.distance_types` | PASS |
| `Imgproc_EMD.invalid` | PASS |
| `Drawing.cpp_regression` | PASS |
| `Drawing.far_regression` | PASS |
| `Drawing.fillconvexpoly_clipping` | PASS |
| `Drawing.utf8_support` | PASS |
| `Drawing._914` | PASS |
| `Drawing.polylines_empty` | PASS |
| `Drawing.polylines` | PASS |
| `Drawing.longline` | PASS |
| `Drawing.putText_no_garbage` | PASS |
| `Drawing.line` | PASS |
| `Drawing.regression_16308` | PASS |
| `Drawing.fillpoly_circle` | PASS |
| `Drawing.fromJava_getTextSize` | PASS |
| `Drawing.fromJava_testPutTextMatStringPointIntDoubleScalarIntIntBoolean` | PASS |
| `Drawing.ttf_text` | PASS |
| `Drawing.builtin_font_slots` | PASS |
| `Drawing.fillpoly_contours` | PASS |
| `Drawing.fillpoly_match_lines` | PASS |
| `Drawing.fillpoly_fully` | PASS |
| `Drawing.circle_overflow` | PASS |
| `Drawing.circle_memory_access` | PASS |
| `Drawing.contours_filled` | PASS |
| `Drawing.line_connectivity_regression_26413` | PASS |
| `Imgproc_Drawing.arrowedLine_tipLength_validation` | PASS |
| `BigData_Imgproc_DistanceTransform.large_image_12218` | PASS |
| `BigData_Imgproc_DistanceTransform.issue_23895_3x3` | PASS |
| `BigData_Imgproc_DistanceTransform.issue_23895_5x5` | PASS |
| `BigData_Imgproc_DistanceTransform.issue_23895_5x5_labels` | PASS |
| `Imgproc_DistanceTransform.wide_image_22732` | PASS |
| `Imgproc_DistanceTransform.large_square_22732` | PASS |
| `Imgproc_DistanceTransform.max_distance_3x3` | PASS |
| `Imgproc_DistanceTransform.max_distance_5x5` | PASS |
| `Imgproc_DistanceTransform.max_distance_5x5_labels` | PASS |
| `Imgproc_DistanceTransform.precise_long_dist` | PASS |
| `Imgproc_DistanceTransform.ipp_deterministic_corner` | PASS |
| `Imgproc_DistanceTransform.ipp_deterministic` | PASS |
| `Imgproc_DistanceTransform.bool_mask_29596` | PASS |
| `cvtColorUYVY.size_issue_21035` | PASS |
| `Imgproc_CornerSubPix.out_of_image_corners` | PASS |
| `Imgproc_CornerSubPix.corners_on_the_edge` | PASS |
| `Imgproc_FindContours.link_runs` | PASS |
| `Imgproc_FindContours.hilbert` | PASS |
| `Imgproc_FindContours.border` | PASS |
| `Imgproc_FindContours.empty_input` | PASS |
| `Imgproc_FindContours.regression_4363_shared_nbd` | PASS |
| `Imgproc_DrawContours.regression_26264` | PASS |
| `Imgproc_DrawContours.MatListOfMatIntScalarInt` | PASS |
| `Imgproc_ConnectedComponents.regression` | PASS |
| `Imgproc_ConnectedComponents.grana_buffer_overflow` | PASS |
| `Imgproc_ConnectedComponents.parallel_wu_labels` | PASS |
| `Imgproc_ConnectedComponents.missing_background_pixels` | PASS |
| `Imgproc_ConnectedComponents.spaghetti_bbdt_sauf_stats` | PASS |
| `Imgproc_ConnectedComponents.chessboard_even` | PASS |
| `Imgproc_ConnectedComponents.chessboard_odd` | PASS |
| `Imgproc_ConnectedComponents.maxlabels_8conn_even` | PASS |
| `Imgproc_ConnectedComponents.maxlabels_8conn_odd` | PASS |
| `Imgproc_ConnectedComponents.single_row` | PASS |
| `Imgproc_ConnectedComponents.single_column` | PASS |
| `Imgproc_ConnectedComponents.bool_mask_29593` | PASS |
| `Imgproc_ConnectedComponents.4conn_regression_21366` | PASS |
| `Imgproc_ConnectedComponents.regression_27568` | PASS |
| `Imgproc_ConnectedComponents.empty_input_29854` | PASS |
| `Imgproc_ColorGray.accuracy` | PASS |
| `Imgproc_ColorYCrCb.accuracy` | PASS |
| `Imgproc_ColorHSV.accuracy` | PASS |
| `Imgproc_ColorHLS.accuracy` | PASS |
| `Imgproc_ColorXYZ.accuracy` | PASS |
| `Imgproc_ColorLab.accuracy` | PASS |
| `Imgproc_ColorLuv.accuracy` | PASS |
| `Imgproc_ColorLuv.Overflow_21112` | PASS |
| `Imgproc_ColorRGB.accuracy` | PASS |
| `Imgproc_ColorBayer.accuracy` | PASS |
| `Imgproc_ColorBayer.regression` | PASS |
| `Imgproc_ColorOklab.reference_values` | PASS |
| `Imgproc_ColorOklab.channel_order` | PASS |
| `Imgproc_ColorOklab.roundtrip_32f` | PASS |
| `Imgproc_ColorOklab.roundtrip_8u` | PASS |
| `Imgproc_ColorOklab.alpha_channel` | PASS |
| `Imgproc_ColorBayer2Gray.regression_25823` | PASS |
| `Imgproc_ColorBayerVNG.regression` | PASS |
| `Imgproc_ColorBayerVNG_Strict.regression` | PASS |
| `Imgproc_ColorLab_Full.accuracy` | PASS |
| `Imgproc_ColorLab_Full.bitExactness` | PASS |
| `Imgproc_ColorLuv_Full.bitExactness` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGB2GRAY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGBA2GRAY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGR2GRAY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGRA2GRAY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGR2YUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGB2YUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_NV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_NV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_NV21` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_NV21` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_NV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_NV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_NV21` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_NV21` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_IYUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_IYUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_IYUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_IYUV` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2GRAY_420` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_UYVY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_UYVY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_UYVY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_UYVY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_YUY2` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_YUY2` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGB_YVYU` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGR_YVYU` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_YUY2` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_YUY2` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2RGBA_YVYU` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2BGRA_YVYU` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2GRAY_UYVY` | PASS |
| `Imgproc_cvtColor_BE.COLOR_YUV2GRAY_YUY2` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGB2YUV_I420` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGR2YUV_I420` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGBA2YUV_I420` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGRA2YUV_I420` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGB2YUV_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGR2YUV_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_RGBA2YUV_YV12` | PASS |
| `Imgproc_cvtColor_BE.COLOR_BGRA2YUV_YV12` | PASS |
| `ImgProc_BayerEdgeAwareDemosaicing.accuracy` | PASS |
| `ImgProc_Bayer2RGBA.accuracy` | PASS |
| `ImgProc_BGR2RGBA.regression_8696` | PASS |
| `ImgProc_BGR2RGBA.3ch24ch` | PASS |
| `ImgProc_RGB2YUV.regression_13668` | PASS |
| `ImgProc_cvtColorTwoPlane.y_plane_padding_differs_from_uv_plane_padding_17036` | PASS |
| `ImgProc_RGB2Lab.NaN_21111` | PASS |
| `ImgProc_cvtColor_InvalidNumOfChannels.regression_25971` | PASS |
| `ImgProc_applyColorMap.dimensions` | PASS |
| `ImgProc_applyColorMap.empty_src` | PASS |
| `Imgproc_BilateralFilter.accuracy` | PASS |
| `Imgproc_BilateralFilter.regression_28254_oob_read` | PASS |
| `Imgproc_AlphaComposite.TransparentOverlayLeavesNoColorFringe` | PASS |
| `Imgproc_AlphaComposite.OpaqueOverlayReproducesItsColor` | PASS |
| `Imgproc_AlphaComposite.AlphaRampStaysBetweenOperands` | PASS |
| `Imgproc_AlphaComposite.DestKeepsBackground` | PASS |
| `Imgproc_AlphaComposite.ClearErasesBoth` | PASS |
| `Imgproc_AlphaComposite.PlusOntoBlackIsPremultipliedOverlay` | PASS |
| `Imgproc_AlphaComposite.CompositedAlphaOnFourChannelBackground` | PASS |
| `Imgproc_AlphaComposite.RejectsInvalidInputs` | PASS |
| `OCL_Resize.overflow_21198` | PASS |
| `MatchTemplate.ccoeff_normed_large_low_contrast_image_21788` | PASS |
| `CalcHistMask.CheckMask` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/0, where GetParam() = (false, 0, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/1, where GetParam() = (false, 0, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/2, where GetParam() = (false, 0, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/3, where GetParam() = (false, 0, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/4, where GetParam() = (false, 0, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/5, where GetParam() = (false, 0, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/6, where GetParam() = (false, 0, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/7, where GetParam() = (false, 0, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/8, where GetParam() = (false, 0, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/9, where GetParam() = (false, 0, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/10, where GetParam() = (false, 2, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/11, where GetParam() = (false, 2, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/12, where GetParam() = (false, 2, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/13, where GetParam() = (false, 2, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/14, where GetParam() = (false, 2, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/15, where GetParam() = (false, 2, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/16, where GetParam() = (false, 2, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/17, where GetParam() = (false, 2, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/18, where GetParam() = (false, 2, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/19, where GetParam() = (false, 2, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/20, where GetParam() = (false, 3, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/21, where GetParam() = (false, 3, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/22, where GetParam() = (false, 3, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/23, where GetParam() = (false, 3, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/24, where GetParam() = (false, 3, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/25, where GetParam() = (false, 3, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/26, where GetParam() = (false, 3, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/27, where GetParam() = (false, 3, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/28, where GetParam() = (false, 3, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/29, where GetParam() = (false, 3, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/30, where GetParam() = (false, 5, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/31, where GetParam() = (false, 5, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/32, where GetParam() = (false, 5, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/33, where GetParam() = (false, 5, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/34, where GetParam() = (false, 5, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/35, where GetParam() = (false, 5, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/36, where GetParam() = (false, 5, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/37, where GetParam() = (false, 5, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/38, where GetParam() = (false, 5, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/39, where GetParam() = (false, 5, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/40, where GetParam() = (false, 6, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/41, where GetParam() = (false, 6, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/42, where GetParam() = (false, 6, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/43, where GetParam() = (false, 6, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/44, where GetParam() = (false, 6, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/45, where GetParam() = (false, 6, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/46, where GetParam() = (false, 6, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/47, where GetParam() = (false, 6, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/48, where GetParam() = (false, 6, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/49, where GetParam() = (false, 6, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/50, where GetParam() = (true, 0, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/51, where GetParam() = (true, 0, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/52, where GetParam() = (true, 0, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/53, where GetParam() = (true, 0, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/54, where GetParam() = (true, 0, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/55, where GetParam() = (true, 0, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/56, where GetParam() = (true, 0, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/57, where GetParam() = (true, 0, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/58, where GetParam() = (true, 0, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/59, where GetParam() = (true, 0, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/60, where GetParam() = (true, 2, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/61, where GetParam() = (true, 2, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/62, where GetParam() = (true, 2, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/63, where GetParam() = (true, 2, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/64, where GetParam() = (true, 2, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/65, where GetParam() = (true, 2, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/66, where GetParam() = (true, 2, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/67, where GetParam() = (true, 2, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/68, where GetParam() = (true, 2, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/69, where GetParam() = (true, 2, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/70, where GetParam() = (true, 3, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/71, where GetParam() = (true, 3, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/72, where GetParam() = (true, 3, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/73, where GetParam() = (true, 3, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/74, where GetParam() = (true, 3, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/75, where GetParam() = (true, 3, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/76, where GetParam() = (true, 3, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/77, where GetParam() = (true, 3, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/78, where GetParam() = (true, 3, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/79, where GetParam() = (true, 3, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/80, where GetParam() = (true, 5, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/81, where GetParam() = (true, 5, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/82, where GetParam() = (true, 5, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/83, where GetParam() = (true, 5, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/84, where GetParam() = (true, 5, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/85, where GetParam() = (true, 5, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/86, where GetParam() = (true, 5, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/87, where GetParam() = (true, 5, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/88, where GetParam() = (true, 5, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/89, where GetParam() = (true, 5, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/90, where GetParam() = (true, 6, 1, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/91, where GetParam() = (true, 6, 1, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/92, where GetParam() = (true, 6, 1, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/93, where GetParam() = (true, 6, 1, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/94, where GetParam() = (true, 6, 1, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/95, where GetParam() = (true, 6, 3, 0, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/96, where GetParam() = (true, 6, 3, 1, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/97, where GetParam() = (true, 6, 3, 2, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/98, where GetParam() = (true, 6, 3, 3, 0)` | PASS |
| `Imgproc_Threshold_Masked_Fixed.threshold_mask_fixed/99, where GetParam() = (true, 6, 3, 4, 0)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/0, where GetParam() = (false, 0, 1, 0, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/1, where GetParam() = (false, 0, 1, 0, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/2, where GetParam() = (false, 0, 1, 1, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/3, where GetParam() = (false, 0, 1, 1, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/4, where GetParam() = (false, 0, 1, 2, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/5, where GetParam() = (false, 0, 1, 2, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/6, where GetParam() = (false, 0, 1, 3, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/7, where GetParam() = (false, 0, 1, 3, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/8, where GetParam() = (false, 0, 1, 4, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/9, where GetParam() = (false, 0, 1, 4, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/10, where GetParam() = (false, 2, 1, 0, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/11, where GetParam() = (false, 2, 1, 0, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/12, where GetParam() = (false, 2, 1, 1, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/13, where GetParam() = (false, 2, 1, 1, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/14, where GetParam() = (false, 2, 1, 2, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/15, where GetParam() = (false, 2, 1, 2, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/16, where GetParam() = (false, 2, 1, 3, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/17, where GetParam() = (false, 2, 1, 3, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/18, where GetParam() = (false, 2, 1, 4, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/19, where GetParam() = (false, 2, 1, 4, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/20, where GetParam() = (true, 0, 1, 0, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/21, where GetParam() = (true, 0, 1, 0, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/22, where GetParam() = (true, 0, 1, 1, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/23, where GetParam() = (true, 0, 1, 1, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/24, where GetParam() = (true, 0, 1, 2, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/25, where GetParam() = (true, 0, 1, 2, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/26, where GetParam() = (true, 0, 1, 3, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/27, where GetParam() = (true, 0, 1, 3, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/28, where GetParam() = (true, 0, 1, 4, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/29, where GetParam() = (true, 0, 1, 4, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/30, where GetParam() = (true, 2, 1, 0, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/31, where GetParam() = (true, 2, 1, 0, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/32, where GetParam() = (true, 2, 1, 1, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/33, where GetParam() = (true, 2, 1, 1, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/34, where GetParam() = (true, 2, 1, 2, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/35, where GetParam() = (true, 2, 1, 2, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/36, where GetParam() = (true, 2, 1, 3, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/37, where GetParam() = (true, 2, 1, 3, 16)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/38, where GetParam() = (true, 2, 1, 4, 8)` | PASS |
| `Imgproc_Threshold_Masked_Auto.threshold_mask_auto/39, where GetParam() = (true, 2, 1, 4, 16)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/0, where GetParam() = (CV_16F, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/1, where GetParam() = (CV_16F, 2)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/2, where GetParam() = (CV_16BF, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/3, where GetParam() = (CV_16BF, 2)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/4, where GetParam() = (CV_Bool, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/5, where GetParam() = (CV_Bool, 2)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/6, where GetParam() = (CV_64U, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/7, where GetParam() = (CV_64U, 2)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/8, where GetParam() = (CV_64S, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/9, where GetParam() = (CV_64S, 2)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/10, where GetParam() = (CV_32U, 0)` | PASS |
| `Imgproc_Threshold_Unsupported_Depth.umat/11, where GetParam() = (CV_32U, 2)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/0, where GetParam() = (32FC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/1, where GetParam() = (32FC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/2, where GetParam() = (32FC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/3, where GetParam() = (32FC3, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/4, where GetParam() = (8UC1, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/5, where GetParam() = (8UC1, 8UC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/6, where GetParam() = (8UC3, 32FC1)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/7, where GetParam() = (8UC3, 8UC1)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplSQDIFF_NORMED/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCORR_NORMED/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/0, where GetParam() = (32FC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/1, where GetParam() = (32FC3, 8UC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/2, where GetParam() = (8UC3, 32FC3)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask.CompareNaiveImplCCOEFF_NORMED/3, where GetParam() = (8UC3, 8UC3)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/0, where GetParam() = (32FC1, 32FC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/1, where GetParam() = (32FC1, 32FC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/2, where GetParam() = (32FC1, 32FC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/3, where GetParam() = (32FC1, 32FC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/4, where GetParam() = (32FC1, 32FC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/5, where GetParam() = (32FC1, 32FC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/6, where GetParam() = (32FC1, 8UC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/7, where GetParam() = (32FC1, 8UC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/8, where GetParam() = (32FC1, 8UC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/9, where GetParam() = (32FC1, 8UC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/10, where GetParam() = (32FC1, 8UC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/11, where GetParam() = (32FC1, 8UC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/12, where GetParam() = (32FC3, 32FC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/13, where GetParam() = (32FC3, 32FC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/14, where GetParam() = (32FC3, 32FC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/15, where GetParam() = (32FC3, 32FC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/16, where GetParam() = (32FC3, 32FC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/17, where GetParam() = (32FC3, 32FC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/18, where GetParam() = (32FC3, 8UC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/19, where GetParam() = (32FC3, 8UC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/20, where GetParam() = (32FC3, 8UC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/21, where GetParam() = (32FC3, 8UC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/22, where GetParam() = (32FC3, 8UC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/23, where GetParam() = (32FC3, 8UC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/24, where GetParam() = (8UC1, 32FC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/25, where GetParam() = (8UC1, 32FC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/26, where GetParam() = (8UC1, 32FC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/27, where GetParam() = (8UC1, 32FC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/28, where GetParam() = (8UC1, 32FC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/29, where GetParam() = (8UC1, 32FC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/30, where GetParam() = (8UC1, 8UC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/31, where GetParam() = (8UC1, 8UC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/32, where GetParam() = (8UC1, 8UC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/33, where GetParam() = (8UC1, 8UC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/34, where GetParam() = (8UC1, 8UC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/35, where GetParam() = (8UC1, 8UC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/36, where GetParam() = (8UC3, 32FC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/37, where GetParam() = (8UC3, 32FC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/38, where GetParam() = (8UC3, 32FC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/39, where GetParam() = (8UC3, 32FC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/40, where GetParam() = (8UC3, 32FC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/41, where GetParam() = (8UC3, 32FC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/42, where GetParam() = (8UC3, 8UC1, cv::TM_SQDIFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/43, where GetParam() = (8UC3, 8UC1, cv::TM_SQDIFF_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/44, where GetParam() = (8UC3, 8UC1, cv::TM_CCORR)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/45, where GetParam() = (8UC3, 8UC1, cv::TM_CCORR_NORMED)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/46, where GetParam() = (8UC3, 8UC1, cv::TM_CCOEFF)` | PASS |
| `SingleChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/47, where GetParam() = (8UC3, 8UC1, cv::TM_CCOEFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/0, where GetParam() = (32FC3, 32FC3, cv::TM_SQDIFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/1, where GetParam() = (32FC3, 32FC3, cv::TM_SQDIFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/2, where GetParam() = (32FC3, 32FC3, cv::TM_CCORR)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/3, where GetParam() = (32FC3, 32FC3, cv::TM_CCORR_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/4, where GetParam() = (32FC3, 32FC3, cv::TM_CCOEFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/5, where GetParam() = (32FC3, 32FC3, cv::TM_CCOEFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/6, where GetParam() = (32FC3, 8UC3, cv::TM_SQDIFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/7, where GetParam() = (32FC3, 8UC3, cv::TM_SQDIFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/8, where GetParam() = (32FC3, 8UC3, cv::TM_CCORR)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/9, where GetParam() = (32FC3, 8UC3, cv::TM_CCORR_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/10, where GetParam() = (32FC3, 8UC3, cv::TM_CCOEFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/11, where GetParam() = (32FC3, 8UC3, cv::TM_CCOEFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/12, where GetParam() = (8UC3, 32FC3, cv::TM_SQDIFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/13, where GetParam() = (8UC3, 32FC3, cv::TM_SQDIFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/14, where GetParam() = (8UC3, 32FC3, cv::TM_CCORR)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/15, where GetParam() = (8UC3, 32FC3, cv::TM_CCORR_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/16, where GetParam() = (8UC3, 32FC3, cv::TM_CCOEFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/17, where GetParam() = (8UC3, 32FC3, cv::TM_CCOEFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/18, where GetParam() = (8UC3, 8UC3, cv::TM_SQDIFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/19, where GetParam() = (8UC3, 8UC3, cv::TM_SQDIFF_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/20, where GetParam() = (8UC3, 8UC3, cv::TM_CCORR)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/21, where GetParam() = (8UC3, 8UC3, cv::TM_CCORR_NORMED)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/22, where GetParam() = (8UC3, 8UC3, cv::TM_CCOEFF)` | PASS |
| `MultiChannelMask/Imgproc_MatchTemplateWithMask2.CompareWithAndWithoutMask/23, where GetParam() = (8UC3, 8UC3, cv::TM_CCOEFF_NORMED)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/0, where GetParam() = (8UC1, 0)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/1, where GetParam() = (8UC1, 1)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/2, where GetParam() = (8UC1, 2)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/3, where GetParam() = (8UC1, 3)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/4, where GetParam() = (8UC1, 4)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/5, where GetParam() = (8UC1, 5)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/6, where GetParam() = (8UC3, 0)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/7, where GetParam() = (8UC3, 1)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/8, where GetParam() = (8UC3, 2)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/9, where GetParam() = (8UC3, 3)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/10, where GetParam() = (8UC3, 4)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/11, where GetParam() = (8UC3, 5)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/12, where GetParam() = (32FC1, 0)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/13, where GetParam() = (32FC1, 1)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/14, where GetParam() = (32FC1, 2)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/15, where GetParam() = (32FC1, 3)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/16, where GetParam() = (32FC1, 4)` | PASS |
| `Imgproc_MatchTemplateBoolMask.matches_uchar_mask/17, where GetParam() = (32FC1, 5)` | PASS |
| `matchTemplate_Modes.accuracy/0, where GetParam() = (CV_8U, 1, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.accuracy/1, where GetParam() = (CV_8U, 1, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/2, where GetParam() = (CV_8U, 1, TM_CCORR)` | PASS |
| `matchTemplate_Modes.accuracy/3, where GetParam() = (CV_8U, 1, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/4, where GetParam() = (CV_8U, 1, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.accuracy/5, where GetParam() = (CV_8U, 1, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/6, where GetParam() = (CV_8U, 3, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.accuracy/7, where GetParam() = (CV_8U, 3, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/8, where GetParam() = (CV_8U, 3, TM_CCORR)` | PASS |
| `matchTemplate_Modes.accuracy/9, where GetParam() = (CV_8U, 3, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/10, where GetParam() = (CV_8U, 3, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.accuracy/11, where GetParam() = (CV_8U, 3, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/12, where GetParam() = (CV_32F, 1, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.accuracy/13, where GetParam() = (CV_32F, 1, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/14, where GetParam() = (CV_32F, 1, TM_CCORR)` | PASS |
| `matchTemplate_Modes.accuracy/15, where GetParam() = (CV_32F, 1, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/16, where GetParam() = (CV_32F, 1, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.accuracy/17, where GetParam() = (CV_32F, 1, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/18, where GetParam() = (CV_32F, 3, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.accuracy/19, where GetParam() = (CV_32F, 3, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/20, where GetParam() = (CV_32F, 3, TM_CCORR)` | PASS |
| `matchTemplate_Modes.accuracy/21, where GetParam() = (CV_32F, 3, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.accuracy/22, where GetParam() = (CV_32F, 3, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.accuracy/23, where GetParam() = (CV_32F, 3, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/0, where GetParam() = (CV_8U, 1, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.small_roi/1, where GetParam() = (CV_8U, 1, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/2, where GetParam() = (CV_8U, 1, TM_CCORR)` | PASS |
| `matchTemplate_Modes.small_roi/3, where GetParam() = (CV_8U, 1, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/4, where GetParam() = (CV_8U, 1, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.small_roi/5, where GetParam() = (CV_8U, 1, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/6, where GetParam() = (CV_8U, 3, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.small_roi/7, where GetParam() = (CV_8U, 3, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/8, where GetParam() = (CV_8U, 3, TM_CCORR)` | PASS |
| `matchTemplate_Modes.small_roi/9, where GetParam() = (CV_8U, 3, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/10, where GetParam() = (CV_8U, 3, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.small_roi/11, where GetParam() = (CV_8U, 3, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/12, where GetParam() = (CV_32F, 1, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.small_roi/13, where GetParam() = (CV_32F, 1, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/14, where GetParam() = (CV_32F, 1, TM_CCORR)` | PASS |
| `matchTemplate_Modes.small_roi/15, where GetParam() = (CV_32F, 1, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/16, where GetParam() = (CV_32F, 1, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.small_roi/17, where GetParam() = (CV_32F, 1, TM_CCOEFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/18, where GetParam() = (CV_32F, 3, TM_SQDIFF)` | PASS |
| `matchTemplate_Modes.small_roi/19, where GetParam() = (CV_32F, 3, TM_SQDIFF_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/20, where GetParam() = (CV_32F, 3, TM_CCORR)` | PASS |
| `matchTemplate_Modes.small_roi/21, where GetParam() = (CV_32F, 3, TM_CCORR_NORMED)` | PASS |
| `matchTemplate_Modes.small_roi/22, where GetParam() = (CV_32F, 3, TM_CCOEFF)` | PASS |
| `matchTemplate_Modes.small_roi/23, where GetParam() = (CV_32F, 3, TM_CCOEFF_NORMED)` | PASS |
| `Imgproc/StackBlur.regression/0, where GetParam() = (1, 0, 0)` | PASS |
| `Imgproc/StackBlur.regression/1, where GetParam() = (1, 0, 3)` | PASS |
| `Imgproc/StackBlur.regression/2, where GetParam() = (1, 0, 2)` | PASS |
| `Imgproc/StackBlur.regression/3, where GetParam() = (1, 0, 5)` | PASS |
| `Imgproc/StackBlur.regression/4, where GetParam() = (1, 1, 0)` | PASS |
| `Imgproc/StackBlur.regression/5, where GetParam() = (1, 1, 3)` | PASS |
| `Imgproc/StackBlur.regression/6, where GetParam() = (1, 1, 2)` | PASS |
| `Imgproc/StackBlur.regression/7, where GetParam() = (1, 1, 5)` | PASS |
| `Imgproc/StackBlur.regression/8, where GetParam() = (1, 2, 0)` | PASS |
| `Imgproc/StackBlur.regression/9, where GetParam() = (1, 2, 3)` | PASS |
| `Imgproc/StackBlur.regression/10, where GetParam() = (1, 2, 2)` | PASS |
| `Imgproc/StackBlur.regression/11, where GetParam() = (1, 2, 5)` | PASS |
| `Imgproc/StackBlur.regression/12, where GetParam() = (1, 3, 0)` | PASS |
| `Imgproc/StackBlur.regression/13, where GetParam() = (1, 3, 3)` | PASS |
| `Imgproc/StackBlur.regression/14, where GetParam() = (1, 3, 2)` | PASS |
| `Imgproc/StackBlur.regression/15, where GetParam() = (1, 3, 5)` | PASS |
| `Imgproc/StackBlur.regression/16, where GetParam() = (3, 0, 0)` | PASS |
| `Imgproc/StackBlur.regression/17, where GetParam() = (3, 0, 3)` | PASS |
| `Imgproc/StackBlur.regression/18, where GetParam() = (3, 0, 2)` | PASS |
| `Imgproc/StackBlur.regression/19, where GetParam() = (3, 0, 5)` | PASS |
| `Imgproc/StackBlur.regression/20, where GetParam() = (3, 1, 0)` | PASS |
| `Imgproc/StackBlur.regression/21, where GetParam() = (3, 1, 3)` | PASS |
| `Imgproc/StackBlur.regression/22, where GetParam() = (3, 1, 2)` | PASS |
| `Imgproc/StackBlur.regression/23, where GetParam() = (3, 1, 5)` | PASS |
| `Imgproc/StackBlur.regression/24, where GetParam() = (3, 2, 0)` | PASS |
| `Imgproc/StackBlur.regression/25, where GetParam() = (3, 2, 3)` | PASS |
| `Imgproc/StackBlur.regression/26, where GetParam() = (3, 2, 2)` | PASS |
| `Imgproc/StackBlur.regression/27, where GetParam() = (3, 2, 5)` | PASS |
| `Imgproc/StackBlur.regression/28, where GetParam() = (3, 3, 0)` | PASS |
| `Imgproc/StackBlur.regression/29, where GetParam() = (3, 3, 3)` | PASS |
| `Imgproc/StackBlur.regression/30, where GetParam() = (3, 3, 2)` | PASS |
| `Imgproc/StackBlur.regression/31, where GetParam() = (3, 3, 5)` | PASS |
| `Imgproc/StackBlur.regression/32, where GetParam() = (4, 0, 0)` | PASS |
| `Imgproc/StackBlur.regression/33, where GetParam() = (4, 0, 3)` | PASS |
| `Imgproc/StackBlur.regression/34, where GetParam() = (4, 0, 2)` | PASS |
| `Imgproc/StackBlur.regression/35, where GetParam() = (4, 0, 5)` | PASS |
| `Imgproc/StackBlur.regression/36, where GetParam() = (4, 1, 0)` | PASS |
| `Imgproc/StackBlur.regression/37, where GetParam() = (4, 1, 3)` | PASS |
| `Imgproc/StackBlur.regression/38, where GetParam() = (4, 1, 2)` | PASS |
| `Imgproc/StackBlur.regression/39, where GetParam() = (4, 1, 5)` | PASS |
| `Imgproc/StackBlur.regression/40, where GetParam() = (4, 2, 0)` | PASS |
| `Imgproc/StackBlur.regression/41, where GetParam() = (4, 2, 3)` | PASS |
| `Imgproc/StackBlur.regression/42, where GetParam() = (4, 2, 2)` | PASS |
| `Imgproc/StackBlur.regression/43, where GetParam() = (4, 2, 5)` | PASS |
| `Imgproc/StackBlur.regression/44, where GetParam() = (4, 3, 0)` | PASS |
| `Imgproc/StackBlur.regression/45, where GetParam() = (4, 3, 3)` | PASS |
| `Imgproc/StackBlur.regression/46, where GetParam() = (4, 3, 2)` | PASS |
| `Imgproc/StackBlur.regression/47, where GetParam() = (4, 3, 5)` | PASS |
| `Imgproc/StackBlur_GaussianBlur.compare/0, where GetParam() = (0)` | PASS |
| `Imgproc/StackBlur_GaussianBlur.compare/1, where GetParam() = (3)` | PASS |
| `Imgproc/StackBlur_GaussianBlur.compare/2, where GetParam() = (2)` | PASS |
| `Imgproc/StackBlur_GaussianBlur.compare/3, where GetParam() = (5)` | PASS |
| `GaussianBlurVsBitexact.approx/0, where GetParam() = (CV_8U, 3, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/1, where GetParam() = (CV_8U, 3, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/2, where GetParam() = (CV_8U, 3, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/3, where GetParam() = (CV_8U, 3, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/4, where GetParam() = (CV_8U, 3, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/5, where GetParam() = (CV_8U, 3, 1.25, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/6, where GetParam() = (CV_8U, 5, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/7, where GetParam() = (CV_8U, 5, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/8, where GetParam() = (CV_8U, 5, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/9, where GetParam() = (CV_8U, 5, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/10, where GetParam() = (CV_8U, 5, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/11, where GetParam() = (CV_8U, 5, 1.25, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/12, where GetParam() = (CV_8U, 7, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/13, where GetParam() = (CV_8U, 7, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/14, where GetParam() = (CV_8U, 7, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/15, where GetParam() = (CV_8U, 7, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/16, where GetParam() = (CV_8U, 7, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/17, where GetParam() = (CV_8U, 7, 1.25, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/18, where GetParam() = (CV_16S, 3, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/19, where GetParam() = (CV_16S, 3, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/20, where GetParam() = (CV_16S, 3, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/21, where GetParam() = (CV_16S, 3, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/22, where GetParam() = (CV_16S, 3, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/23, where GetParam() = (CV_16S, 3, 1.25, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/24, where GetParam() = (CV_16S, 5, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/25, where GetParam() = (CV_16S, 5, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/26, where GetParam() = (CV_16S, 5, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/27, where GetParam() = (CV_16S, 5, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/28, where GetParam() = (CV_16S, 5, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/29, where GetParam() = (CV_16S, 5, 1.25, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/30, where GetParam() = (CV_16S, 7, 0.75, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/31, where GetParam() = (CV_16S, 7, 0.75, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/32, where GetParam() = (CV_16S, 7, 0.75, BORDER_REFLECT_101)` | PASS |
| `GaussianBlurVsBitexact.approx/33, where GetParam() = (CV_16S, 7, 1.25, BORDER_CONSTANT)` | PASS |
| `GaussianBlurVsBitexact.approx/34, where GetParam() = (CV_16S, 7, 1.25, BORDER_REPLICATE)` | PASS |
| `GaussianBlurVsBitexact.approx/35, where GetParam() = (CV_16S, 7, 1.25, BORDER_REFLECT_101)` | PASS |
| `Imgproc/Resize_Bitexact.Nearest8U_vsNonExact/0, where GetParam() = (0)` | PASS |
| `Imgproc/Resize_Bitexact.Nearest8U_vsNonExact/1, where GetParam() = (2)` | PASS |
| `Imgproc/Resize_Bitexact.Nearest8U_vsNonExact/2, where GetParam() = (5)` | PASS |
| `Imgproc/Resize_Bitexact.Nearest8U_vsNonExact/3, where GetParam() = (6)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/0, where GetParam() = (5, 32, 0)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/1, where GetParam() = (5, 32, 2)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/2, where GetParam() = (5, 31, 0)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/3, where GetParam() = (5, 31, 2)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/4, where GetParam() = (6, 32, 0)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/5, where GetParam() = (6, 32, 2)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/6, where GetParam() = (6, 31, 0)` | PASS |
| `FullImage/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/7, where GetParam() = (6, 31, 2)` | PASS |
| `ROI/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/0, where GetParam() = (5, 32, 1)` | PASS |
| `ROI/Imgproc_PhaseCorrelatorTest_Inputs.preserves_inputs/1, where GetParam() = (6, 32, 1)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/0, where GetParam() = (0, 1, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/1, where GetParam() = (0, 1, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/2, where GetParam() = (0, 1, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/3, where GetParam() = (0, 1, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/4, where GetParam() = (0, 1, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/5, where GetParam() = (0, 1, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/6, where GetParam() = (0, 1, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/7, where GetParam() = (0, 1, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/8, where GetParam() = (0, 1, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/9, where GetParam() = (0, 1, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/10, where GetParam() = (0, 1, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/11, where GetParam() = (0, 1, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/12, where GetParam() = (0, 1, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/13, where GetParam() = (0, 1, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/14, where GetParam() = (0, 1, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/15, where GetParam() = (0, 1, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/16, where GetParam() = (0, 1, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/17, where GetParam() = (0, 1, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/18, where GetParam() = (0, 1, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/19, where GetParam() = (0, 1, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/20, where GetParam() = (0, 1, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/21, where GetParam() = (0, 1, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/22, where GetParam() = (0, 1, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/23, where GetParam() = (0, 1, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/24, where GetParam() = (0, 1, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/25, where GetParam() = (0, 1, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/26, where GetParam() = (0, 1, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/27, where GetParam() = (0, 1, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/28, where GetParam() = (0, 1, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/29, where GetParam() = (0, 1, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/30, where GetParam() = (0, 1, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/31, where GetParam() = (0, 1, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/32, where GetParam() = (0, 1, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/33, where GetParam() = (0, 1, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/34, where GetParam() = (0, 1, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/35, where GetParam() = (0, 1, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/36, where GetParam() = (0, 1, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/37, where GetParam() = (0, 1, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/38, where GetParam() = (0, 1, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/39, where GetParam() = (0, 1, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/40, where GetParam() = (0, 3, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/41, where GetParam() = (0, 3, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/42, where GetParam() = (0, 3, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/43, where GetParam() = (0, 3, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/44, where GetParam() = (0, 3, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/45, where GetParam() = (0, 3, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/46, where GetParam() = (0, 3, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/47, where GetParam() = (0, 3, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/48, where GetParam() = (0, 3, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/49, where GetParam() = (0, 3, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/50, where GetParam() = (0, 3, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/51, where GetParam() = (0, 3, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/52, where GetParam() = (0, 3, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/53, where GetParam() = (0, 3, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/54, where GetParam() = (0, 3, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/55, where GetParam() = (0, 3, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/56, where GetParam() = (0, 3, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/57, where GetParam() = (0, 3, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/58, where GetParam() = (0, 3, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/59, where GetParam() = (0, 3, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/60, where GetParam() = (0, 3, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/61, where GetParam() = (0, 3, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/62, where GetParam() = (0, 3, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/63, where GetParam() = (0, 3, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/64, where GetParam() = (0, 3, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/65, where GetParam() = (0, 3, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/66, where GetParam() = (0, 3, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/67, where GetParam() = (0, 3, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/68, where GetParam() = (0, 3, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/69, where GetParam() = (0, 3, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/70, where GetParam() = (0, 3, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/71, where GetParam() = (0, 3, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/72, where GetParam() = (0, 3, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/73, where GetParam() = (0, 3, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/74, where GetParam() = (0, 3, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/75, where GetParam() = (0, 3, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/76, where GetParam() = (0, 3, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/77, where GetParam() = (0, 3, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/78, where GetParam() = (0, 3, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/79, where GetParam() = (0, 3, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/80, where GetParam() = (0, 4, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/81, where GetParam() = (0, 4, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/82, where GetParam() = (0, 4, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/83, where GetParam() = (0, 4, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/84, where GetParam() = (0, 4, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/85, where GetParam() = (0, 4, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/86, where GetParam() = (0, 4, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/87, where GetParam() = (0, 4, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/88, where GetParam() = (0, 4, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/89, where GetParam() = (0, 4, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/90, where GetParam() = (0, 4, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/91, where GetParam() = (0, 4, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/92, where GetParam() = (0, 4, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/93, where GetParam() = (0, 4, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/94, where GetParam() = (0, 4, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/95, where GetParam() = (0, 4, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/96, where GetParam() = (0, 4, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/97, where GetParam() = (0, 4, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/98, where GetParam() = (0, 4, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/99, where GetParam() = (0, 4, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/100, where GetParam() = (0, 4, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/101, where GetParam() = (0, 4, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/102, where GetParam() = (0, 4, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/103, where GetParam() = (0, 4, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/104, where GetParam() = (0, 4, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/105, where GetParam() = (0, 4, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/106, where GetParam() = (0, 4, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/107, where GetParam() = (0, 4, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/108, where GetParam() = (0, 4, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/109, where GetParam() = (0, 4, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/110, where GetParam() = (0, 4, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/111, where GetParam() = (0, 4, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/112, where GetParam() = (0, 4, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/113, where GetParam() = (0, 4, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/114, where GetParam() = (0, 4, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/115, where GetParam() = (0, 4, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/116, where GetParam() = (0, 4, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/117, where GetParam() = (0, 4, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/118, where GetParam() = (0, 4, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/119, where GetParam() = (0, 4, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/120, where GetParam() = (2, 1, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/121, where GetParam() = (2, 1, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/122, where GetParam() = (2, 1, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/123, where GetParam() = (2, 1, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/124, where GetParam() = (2, 1, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/125, where GetParam() = (2, 1, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/126, where GetParam() = (2, 1, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/127, where GetParam() = (2, 1, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/128, where GetParam() = (2, 1, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/129, where GetParam() = (2, 1, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/130, where GetParam() = (2, 1, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/131, where GetParam() = (2, 1, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/132, where GetParam() = (2, 1, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/133, where GetParam() = (2, 1, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/134, where GetParam() = (2, 1, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/135, where GetParam() = (2, 1, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/136, where GetParam() = (2, 1, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/137, where GetParam() = (2, 1, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/138, where GetParam() = (2, 1, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/139, where GetParam() = (2, 1, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/140, where GetParam() = (2, 1, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/141, where GetParam() = (2, 1, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/142, where GetParam() = (2, 1, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/143, where GetParam() = (2, 1, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/144, where GetParam() = (2, 1, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/145, where GetParam() = (2, 1, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/146, where GetParam() = (2, 1, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/147, where GetParam() = (2, 1, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/148, where GetParam() = (2, 1, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/149, where GetParam() = (2, 1, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/150, where GetParam() = (2, 1, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/151, where GetParam() = (2, 1, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/152, where GetParam() = (2, 1, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/153, where GetParam() = (2, 1, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/154, where GetParam() = (2, 1, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/155, where GetParam() = (2, 1, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/156, where GetParam() = (2, 1, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/157, where GetParam() = (2, 1, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/158, where GetParam() = (2, 1, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/159, where GetParam() = (2, 1, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/160, where GetParam() = (2, 3, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/161, where GetParam() = (2, 3, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/162, where GetParam() = (2, 3, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/163, where GetParam() = (2, 3, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/164, where GetParam() = (2, 3, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/165, where GetParam() = (2, 3, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/166, where GetParam() = (2, 3, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/167, where GetParam() = (2, 3, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/168, where GetParam() = (2, 3, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/169, where GetParam() = (2, 3, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/170, where GetParam() = (2, 3, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/171, where GetParam() = (2, 3, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/172, where GetParam() = (2, 3, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/173, where GetParam() = (2, 3, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/174, where GetParam() = (2, 3, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/175, where GetParam() = (2, 3, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/176, where GetParam() = (2, 3, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/177, where GetParam() = (2, 3, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/178, where GetParam() = (2, 3, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/179, where GetParam() = (2, 3, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/180, where GetParam() = (2, 3, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/181, where GetParam() = (2, 3, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/182, where GetParam() = (2, 3, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/183, where GetParam() = (2, 3, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/184, where GetParam() = (2, 3, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/185, where GetParam() = (2, 3, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/186, where GetParam() = (2, 3, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/187, where GetParam() = (2, 3, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/188, where GetParam() = (2, 3, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/189, where GetParam() = (2, 3, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/190, where GetParam() = (2, 3, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/191, where GetParam() = (2, 3, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/192, where GetParam() = (2, 3, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/193, where GetParam() = (2, 3, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/194, where GetParam() = (2, 3, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/195, where GetParam() = (2, 3, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/196, where GetParam() = (2, 3, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/197, where GetParam() = (2, 3, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/198, where GetParam() = (2, 3, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/199, where GetParam() = (2, 3, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/200, where GetParam() = (2, 4, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/201, where GetParam() = (2, 4, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/202, where GetParam() = (2, 4, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/203, where GetParam() = (2, 4, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/204, where GetParam() = (2, 4, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/205, where GetParam() = (2, 4, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/206, where GetParam() = (2, 4, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/207, where GetParam() = (2, 4, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/208, where GetParam() = (2, 4, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/209, where GetParam() = (2, 4, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/210, where GetParam() = (2, 4, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/211, where GetParam() = (2, 4, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/212, where GetParam() = (2, 4, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/213, where GetParam() = (2, 4, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/214, where GetParam() = (2, 4, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/215, where GetParam() = (2, 4, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/216, where GetParam() = (2, 4, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/217, where GetParam() = (2, 4, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/218, where GetParam() = (2, 4, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/219, where GetParam() = (2, 4, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/220, where GetParam() = (2, 4, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/221, where GetParam() = (2, 4, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/222, where GetParam() = (2, 4, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/223, where GetParam() = (2, 4, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/224, where GetParam() = (2, 4, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/225, where GetParam() = (2, 4, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/226, where GetParam() = (2, 4, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/227, where GetParam() = (2, 4, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/228, where GetParam() = (2, 4, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/229, where GetParam() = (2, 4, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/230, where GetParam() = (2, 4, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/231, where GetParam() = (2, 4, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/232, where GetParam() = (2, 4, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/233, where GetParam() = (2, 4, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/234, where GetParam() = (2, 4, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/235, where GetParam() = (2, 4, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/236, where GetParam() = (2, 4, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/237, where GetParam() = (2, 4, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/238, where GetParam() = (2, 4, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/239, where GetParam() = (2, 4, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/240, where GetParam() = (5, 1, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/241, where GetParam() = (5, 1, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/242, where GetParam() = (5, 1, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/243, where GetParam() = (5, 1, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/244, where GetParam() = (5, 1, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/245, where GetParam() = (5, 1, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/246, where GetParam() = (5, 1, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/247, where GetParam() = (5, 1, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/248, where GetParam() = (5, 1, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/249, where GetParam() = (5, 1, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/250, where GetParam() = (5, 1, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/251, where GetParam() = (5, 1, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/252, where GetParam() = (5, 1, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/253, where GetParam() = (5, 1, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/254, where GetParam() = (5, 1, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/255, where GetParam() = (5, 1, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/256, where GetParam() = (5, 1, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/257, where GetParam() = (5, 1, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/258, where GetParam() = (5, 1, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/259, where GetParam() = (5, 1, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/260, where GetParam() = (5, 1, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/261, where GetParam() = (5, 1, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/262, where GetParam() = (5, 1, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/263, where GetParam() = (5, 1, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/264, where GetParam() = (5, 1, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/265, where GetParam() = (5, 1, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/266, where GetParam() = (5, 1, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/267, where GetParam() = (5, 1, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/268, where GetParam() = (5, 1, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/269, where GetParam() = (5, 1, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/270, where GetParam() = (5, 1, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/271, where GetParam() = (5, 1, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/272, where GetParam() = (5, 1, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/273, where GetParam() = (5, 1, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/274, where GetParam() = (5, 1, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/275, where GetParam() = (5, 1, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/276, where GetParam() = (5, 1, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/277, where GetParam() = (5, 1, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/278, where GetParam() = (5, 1, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/279, where GetParam() = (5, 1, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/280, where GetParam() = (5, 3, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/281, where GetParam() = (5, 3, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/282, where GetParam() = (5, 3, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/283, where GetParam() = (5, 3, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/284, where GetParam() = (5, 3, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/285, where GetParam() = (5, 3, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/286, where GetParam() = (5, 3, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/287, where GetParam() = (5, 3, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/288, where GetParam() = (5, 3, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/289, where GetParam() = (5, 3, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/290, where GetParam() = (5, 3, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/291, where GetParam() = (5, 3, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/292, where GetParam() = (5, 3, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/293, where GetParam() = (5, 3, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/294, where GetParam() = (5, 3, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/295, where GetParam() = (5, 3, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/296, where GetParam() = (5, 3, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/297, where GetParam() = (5, 3, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/298, where GetParam() = (5, 3, 1, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/299, where GetParam() = (5, 3, 1, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/300, where GetParam() = (5, 3, 2, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/301, where GetParam() = (5, 3, 2, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/302, where GetParam() = (5, 3, 2, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/303, where GetParam() = (5, 3, 2, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/304, where GetParam() = (5, 3, 2, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/305, where GetParam() = (5, 3, 2, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/306, where GetParam() = (5, 3, 2, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/307, where GetParam() = (5, 3, 2, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/308, where GetParam() = (5, 3, 2, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/309, where GetParam() = (5, 3, 2, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/310, where GetParam() = (5, 3, 4, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/311, where GetParam() = (5, 3, 4, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/312, where GetParam() = (5, 3, 4, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/313, where GetParam() = (5, 3, 4, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/314, where GetParam() = (5, 3, 4, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/315, where GetParam() = (5, 3, 4, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/316, where GetParam() = (5, 3, 4, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/317, where GetParam() = (5, 3, 4, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/318, where GetParam() = (5, 3, 4, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/319, where GetParam() = (5, 3, 4, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/320, where GetParam() = (5, 4, 0, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/321, where GetParam() = (5, 4, 0, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/322, where GetParam() = (5, 4, 0, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/323, where GetParam() = (5, 4, 0, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/324, where GetParam() = (5, 4, 0, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/325, where GetParam() = (5, 4, 0, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/326, where GetParam() = (5, 4, 0, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/327, where GetParam() = (5, 4, 0, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/328, where GetParam() = (5, 4, 0, 4, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/329, where GetParam() = (5, 4, 0, 4, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/330, where GetParam() = (5, 4, 1, 0, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/331, where GetParam() = (5, 4, 1, 0, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/332, where GetParam() = (5, 4, 1, 1, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/333, where GetParam() = (5, 4, 1, 1, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/334, where GetParam() = (5, 4, 1, 3, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/335, where GetParam() = (5, 4, 1, 3, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/336, where GetParam() = (5, 4, 1, 2, false)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/337, where GetParam() = (5, 4, 1, 2, true)` | PASS |
| `ImgProc/Imgproc_RemapRelative.validity/338, where GetParam() = (5, 4, 1, 4, false)` | PASS |
