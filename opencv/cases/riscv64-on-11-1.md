# opencv_test_photo · 1–109

[Back to the test item](../riscv64-commands-and-output.md#on-11)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/opencv_test_photo
```

109 passed.

| Case | Result |
|---|---|
| <code>Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression</code> | PASS |
| <code>Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression</code> | PASS |
| <code>Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614</code> | PASS |
| <code>Photo_NPR_DetailEnhance.regression</code> | PASS |
| <code>Photo_NPR_PencilSketch.regression</code> | PASS |
| <code>Photo_NPR_Stylization.regression</code> | PASS |
| <code>Photo_NPR_Stylization.degenerate_dimension_29614</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.rect</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.lines</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.circles</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.circles_gradient</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.grayscale</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_zerro_crossing_with_limit</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_canny</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.check_features_grayscale_0_1_0</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.check_features_grayscale_0_0_1</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color_canny</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color_custom_features_invalid</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color_custom_features_edge</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color_custom_features_all</code> | PASS |
| <code>Imgproc_IntelligentScissorsMB.color_custom_features_edge_magnitude</code> | PASS |
| <code>Photo_Inpaint.regression</code> | PASS |
| <code>Photo_InpaintBorders.regression</code> | PASS |
| <code>Photo_Tonemap.regression</code> | PASS |
| <code>Photo_AlignMTB.regression</code> | PASS |
| <code>Photo_MergeMertens.regression</code> | PASS |
| <code>Photo_MergeDebevec.regression</code> | PASS |
| <code>Photo_MergeDebevec.regression_depth_consistency</code> | PASS |
| <code>Photo_MergeRobertson.regression</code> | PASS |
| <code>Photo_MergeRobertson.regression_depth_consistency</code> | PASS |
| <code>Photo_CalibrateDebevec.regression</code> | PASS |
| <code>Photo_CalibrateDebevec.bug_24966</code> | PASS |
| <code>Photo_CalibrateRobertson.regression</code> | PASS |
| <code>Photo_CalibrateRobertson.bug_18180</code> | PASS |
| <code>Photo_DenoisingGrayscale.regression</code> | PASS |
| <code>Photo_DenoisingColored.regression</code> | PASS |
| <code>Photo_DenoisingGrayscaleMulti.regression</code> | PASS |
| <code>Photo_DenoisingColoredMulti.regression</code> | PASS |
| <code>Photo_White.issue_2646</code> | PASS |
| <code>Photo_DenoisingGrayscaleMulti16bitL1.regression</code> | PASS |
| <code>Optim_denoise_tvl1.regression_basic</code> | PASS |
| <code>Photo_Decolor.regression</code> | PASS |
| <code>Photo_SeamlessClone_normal.regression</code> | PASS |
| <code>Photo_SeamlessClone_mixed.regression</code> | PASS |
| <code>Photo_SeamlessClone_featureExchange.regression</code> | PASS |
| <code>Photo_SeamlessClone_colorChange.regression</code> | PASS |
| <code>Photo_SeamlessClone_illuminationChange.regression</code> | PASS |
| <code>Photo_SeamlessClone_textureFlattening.regression</code> | PASS |
| <code>ChromaticAberrationTest.LoadCalibAndCorrectImage</code> | PASS |
| <code>ChromaticAberrationTest.YAMLContentsAsExpected</code> | PASS |
| <code>ChromaticAberrationTest.InvalidSingleChannel</code> | PASS |
| <code>ChromaticAberrationTest.EmptyCoeffMat</code> | PASS |
| <code>ChromaticAberrationTest.MismatchedImageSize</code> | PASS |
| <code>ChromaticAberrationTest.WrongCoeffType</code> | PASS |
| <code>ChromaticAberrationTest.DegreeDoesNotMatchCoeffCols</code> | PASS |
| <code>Photo_ColorCorrection.test_model</code> | PASS |
| <code>Photo_ColorCorrection.test_model_with_color_patches_mask</code> | PASS |
| <code>Photo_ColorCorrection.test_masks_weights_1</code> | PASS |
| <code>Photo_ColorCorrection.test_masks_weights_2</code> | PASS |
| <code>Photo_ColorCorrection.compute_color_correction_matrix</code> | PASS |
| <code>Photo_ColorCorrection.correct_image</code> | PASS |
| <code>Photo_ColorCorrection.serialization</code> | PASS |
| <code>Photo_Inpaint/formats.basic/0, where GetParam() = (32FC1)</code> | PASS |
| <code>Photo_Inpaint/formats.basic/1, where GetParam() = (16UC1)</code> | PASS |
| <code>Photo_Inpaint/formats.basic/2, where GetParam() = (8UC1)</code> | PASS |
| <code>Photo_Inpaint/formats.basic/3, where GetParam() = (8UC3)</code> | PASS |
| <code>Photo_InpaintSmallBorders.regression/0, where GetParam() = (8UC1)</code> | PASS |
| <code>Photo_InpaintSmallBorders.regression/1, where GetParam() = (8UC3)</code> | PASS |
| <code>Photo_InpaintBoolMask.accepts_bool_mask/0, where GetParam() = (8UC1, cv::INPAINT_NS)</code> | PASS |
| <code>Photo_InpaintBoolMask.accepts_bool_mask/1, where GetParam() = (8UC1, cv::INPAINT_TELEA)</code> | PASS |
| <code>Photo_InpaintBoolMask.accepts_bool_mask/2, where GetParam() = (8UC3, cv::INPAINT_NS)</code> | PASS |
| <code>Photo_InpaintBoolMask.accepts_bool_mask/3, where GetParam() = (8UC3, cv::INPAINT_TELEA)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/0, where GetParam() = (Channels(1), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/1, where GetParam() = (Channels(1), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/2, where GetParam() = (Channels(1), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/3, where GetParam() = (Channels(1), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/4, where GetParam() = (Channels(2), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/5, where GetParam() = (Channels(2), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/6, where GetParam() = (Channels(2), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/7, where GetParam() = (Channels(2), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/8, where GetParam() = (Channels(3), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/9, where GetParam() = (Channels(3), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/10, where GetParam() = (Channels(3), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/11, where GetParam() = (Channels(3), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/12, where GetParam() = (Channels(4), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/13, where GetParam() = (Channels(4), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/14, where GetParam() = (Channels(4), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising.Mat/15, where GetParam() = (Channels(4), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)</code> | PASS |
| <code>OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)</code> | PASS |
