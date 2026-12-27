# opencv_test_dnn · riscv64 · 1–1100

1,100 passed

```sh
/usr/bin/opencv_test_dnn
```

| Case | Result |
|---|---|
| `Tokenizer_BPE.Tokenizer_GPT2_Tokens` | PASS |
| `Tokenizer_BPE.Tokenizer_LoadFromDirectory` | PASS |
| `Tokenizer_BPE.Tokenizer_GPT4` | PASS |
| `Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit` | PASS |
| `Tokenizer_BPE.Tokenizer_GPT2` | PASS |
| `Tokenizer_BPE.SimpleRepeated_GPT2` | PASS |
| `Tokenizer_BPE.CatastrophicallyRepetitive_GPT2` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_English` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_Chinese` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_Code` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_Numbers` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_SpecialTokens` | PASS |
| `Tokenizer_BPE.Tokenizer_Qwen2_5_Roundtrip` | PASS |
| `Tokenizer_BPE.Tokenizer_Utf8BoundaryRoundtrip` | PASS |
| `Tokenizer_BPE.Tokenizer_EncodeChunks_Unsupported` | PASS |
| `Tokenizer_BPE.Tokenizer_MalformedUtf8DoesNotRaise` | PASS |
| `Tokenizer_BPE.Tokenizer_Utf8Strictness` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_English` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_Phrase` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_Mixed` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_Numbers` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_SpecialTokens` | PASS |
| `Tokenizer_Gemma.Tokenizer_Gemma3_Roundtrip` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_Gemma2_English` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_Gemma2_Phrase` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_Gemma2_Mixed` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_Gemma2_Numbers` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_Gemma2_Roundtrip` | PASS |
| `Tokenizer_SentencePiece.Tokenizer_EncodeChunks` | PASS |
| `Tokenizer_VLM.Tokenizer_PaddleOcrVl_RealModel` | PASS |
| `Tokenizer_VLM.Tokenizer_PaddleOcrVl_HfTestData` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_BasicEncode` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_Numbers` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_Whitespace` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_UnicodeNormalization` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_UnknownChars` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_Roundtrip` | PASS |
| `Tokenizer_Unigram.Tokenizer_EncodeChunks` | PASS |
| `Tokenizer_Unigram.Tokenizer_Albert_EncodeChunks` | PASS |
| `Tokenizer_Unigram.Tokenizer_MalformedUtf8` | PASS |
| `Tokenizer_Unigram.Tokenizer_T5_NormalizerKeepsCase` | PASS |
| `Tokenizer_Unigram.Tokenizer_Albert_SequenceNormalizer` | PASS |
| `Tokenizer_Unigram.Tokenizer_Albert_GroundTruth` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_BasicEncode` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_Numbers` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_Whitespace` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_CaseAndSubword` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_NonAsciiStripping` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_Roundtrip` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_EncodeChunks` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_StripAccentsNullFollowsLowercase` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_MalformedUtf8` | PASS |
| `Tokenizer_WordPiece.Tokenizer_Bert_StripAccentsKeepsNonMarkDecompositions` | PASS |
| `Test_TFLite_Importer.reject_out_of_range_tensor_index` | PASS |
| `Test_ONNX_importer.parse_resize_too_few_inputs` | PASS |
| `Test_ONNX_importer.parse_qconv_bias_scale_mismatch` | PASS |
| `Test_ONNX_importer.parse_qconv_empty_x_scale` | PASS |
| `Test_ONNX_importer.parse_bool_tensor_int32` | PASS |
| `Test_ONNX_importer.read_bool_tensor_int32_graph` | PASS |
| `NMS.Accuracy` | PASS |
| `NMS.ZeroDetections_Reshape` | PASS |
| `BatchedNMS.Accuracy` | PASS |
| `SoftNMS.Accuracy` | PASS |
| `blobRectToImageRect.DNN_PMODE_NULL` | PASS |
| `blobRectToImageRect.DNN_PMODE_CROP_CENTER` | PASS |
| `blobRectToImageRect.DNN_PMODE_LETTERBOX` | PASS |
| `blobRectToImageRect.no_resize` | PASS |
| `blobFromImage_4ch.Regression` | PASS |
| `blobFromImage.allocated` | PASS |
| `imagesFromBlob.Regression` | PASS |
| `blobFromImageWithParams_4ch.NHWC_scalar_scale` | PASS |
| `blobFromImageWithParams_4ch.letter_box` | PASS |
| `blobFromImageWithParams_CustomPadding.letter_box` | PASS |
| `blobFromImagesWithParams_4ch.multi_image` | PASS |
| `readNet.Regression` | PASS |
| `readNet.do_not_call_setInput` | PASS |
| `Net.empty_forward_18392` | PASS |
| `Net.forwardAndRetrieve` | PASS |
| `Net.ShapeUtils_total_no_int32_overflow` | PASS |
| `LayerFactory.custom_layers` | PASS |
| `Layer_NaryElemwise_Mod_Test.signed_int_min_by_minus_one` | PASS |
| `Layer_Reshape_Test.Accuracy_1D` | PASS |
| `Layer_Einsum.DynamicLeadingDimensionReusesLayer` | PASS |
| `Layer_TopK2.ZeroK` | PASS |
| `Layer_Test_Reshape.Accuracy` | PASS |
| `Layer_Test_Reshape2.legacy_shape_spec` | PASS |
| `Layer_LSTM_Test.get_set_test` | PASS |
| `Layer_LSTM_Test_Accuracy_with_.CaffeRecurrent` | PASS |
| `Layer_LSTM_Test_Accuracy_with_.HiddenParams` | PASS |
| `Layer_LSTM2_Test_Accuracy_.BatchOneBidirectionalParallel` | PASS |
| `Layer_LSTM2_Test_Accuracy_.BatchOneReverseParallel` | PASS |
| `Layer_GRU_Test_Accuracy_with_.Pytorch` | PASS |
| `Layer_GRU_Test_Accuracy_.SingleOutputIsSequenceY` | PASS |
| `Layer_GRU_Test_Accuracy_.ReverseDirection` | PASS |
| `Layer_GRU_Test_Accuracy_.ReverseWithTwoDirectionWeightsIsRejected` | PASS |
| `Layer_GRU_Test_Accuracy_.SequenceLens` | PASS |
| `Layer_GRU_Test_Accuracy_.ReverseSequenceLens` | PASS |
| `Layer_GRU_Test_Accuracy_.Clip` | PASS |
| `Layer_RNN_Test_Accuracy_with_.CaffeRecurrent` | PASS |
| `Layer_LSTM_Test_Accuracy_.Reverse` | PASS |
| `Layer_RNN_Test.get_set_test` | PASS |
| `Layer_MHARoPe_Test_Accuracy_with_.Pytorch` | PASS |
| `Layer_Attention.rank4_input_matches_rank3` | PASS |
| `Layer_Attention.groups_tokens_like_the_qkv_reshape` | PASS |
| `Layer_Test_PoolingIndices.Accuracy` | PASS |
| `Layer_Test_ReduceMean.accuracy_input_0` | PASS |
| `Layer_Test_Reduce.NonContiguousAxes` | PASS |
| `Layer_Test_Convolution.relu_fusion` | PASS |
| `Layer_LSTM.repeatedInference` | PASS |
| `Layer_If.resize` | PASS |
| `Layer_If.subgraph_name_scoping` | PASS |
| `Layer_Size.onnx_1d` | PASS |
| `Layer_Size.onnx_0d_scalar` | PASS |
| `Layer_GatherCast.preserves_float_cast` | PASS |
| `Layer_MulCast.preserves_float_cast` | PASS |
| `ConvolutionWinograd.Accuracy` | PASS |
| `Layer_Test_GeluApprox.NoNaN_LargeInput` | PASS |
| `Layer_Test_TanH.NoNaN_LargeInput` | PASS |
| `Layer_Test_Softmax.Coerced2dReducesFlattenedTail` | PASS |
| `Layer_Test_Softmax.NoNaN_AllNegInf` | PASS |
| `Test_Gemm.FastGemmBlockedTails` | PASS |
| `Test_Gemm.FastGemmDynamicTransposeAlphaBeta` | PASS |
| `Test_Gemm.Rank1AFromMatMulRewrite` | PASS |
| `Test_MatMul.FastGemmBatchDynamicAndPackedBroadcast` | PASS |
| `Test_MatMul.ConstantRank1WeightPacking` | PASS |
| `Test_MatMul.PackedBroadcastMultipleSlices` | PASS |
| `Test_MatMul.EmptyDimsDoNotCrash` | PASS |
| `Test_MatMul.EmptyKDimAppliesBetaToBias` | PASS |
| `Test_MatMul.NoBiasIgnoresOutputContents` | PASS |
| `Test_SoftmaxCrossEntropyLoss.RejectMismatchedWeightsAndLabels` | PASS |
| `Test_GatherND.EmptyIndicesDoNotCrash` | PASS |
| `Layer_Test_CropAndResize.BoxOutsideImageAndBoxCount` | PASS |
| `Layer_Test_CropAndResize.SingletonCrop` | PASS |
| `Test_Compress.AllFalse_WithAxis` | PASS |
| `Test_Compress.AllFalse_WithoutAxis` | PASS |
| `GroupQueryAttentionLayer.Guard_AcceptsWellFormedNode` | PASS |
| `GroupQueryAttentionLayer.Guard_RejectsKeyShorterThanQuery` | PASS |
| `GroupQueryAttentionLayer.Guard_RejectsWrongPastHeadCount` | PASS |
| `GroupQueryAttentionLayer.Guard_RejectsWrongPastHeadSize` | PASS |
| `GroupQueryAttentionLayer.Guard_RejectsSeqlensSmallerThanQuery` | PASS |
| `AttentionOnnxAiLayer.Guard_AcceptsBroadcastableMask` | PASS |
| `AttentionOnnxAiLayer.Guard_RejectsNonBroadcastableMask` | PASS |
| `Test_Graph_Simplifier.GeluSubGraph` | PASS |
| `Test_Graph_Simplifier.GeluApproximationSubGraph` | PASS |
| `Test_Graph_Simplifier.LayerNormSubGraph` | PASS |
| `Test_Graph_Simplifier.LayerNormNoFusionSubGraph` | PASS |
| `Test_Graph_Simplifier.ResizeSubgraph` | PASS |
| `Test_Graph_Simplifier.SoftmaxSubgraph` | PASS |
| `Test_Graph_Simplifier.HardSwishSubgraph` | PASS |
| `Test_Graph_Simplifier.CeluSubgraph` | PASS |
| `Test_Graph_Simplifier.NormalizeSubgraph` | PASS |
| `Test_Graph_Simplifier.BatchNormalizationSubgraph` | PASS |
| `Test_Graph_Simplifier.ExpandSubgraph` | PASS |
| `Test_Graph_Simplifier.MishSubgraph` | PASS |
| `Test_Graph_Simplifier.AttentionSubgraph` | PASS |
| `Test_Graph_Simplifier.BiasedMatMulSubgraph` | PASS |
| `Test_GetFLOPS.Convolution` | PASS |
| `Test_GetFLOPS.FullyConnected` | PASS |
| `Test_GetFLOPS.MaxPooling` | PASS |
| `Test_GetFLOPS.BatchNorm` | PASS |
| `Test_GetFLOPS.Softmax` | PASS |
| `Test_GetFLOPS.Scale` | PASS |
| `Test_GetFLOPS.MultiLayerNetwork` | PASS |
| `Test_GetFLOPS.EmptyNet` | PASS |
| `Test_GetFLOPS.PerLayerFLOPS` | PASS |
| `Test_GetFLOPS.MatMulLayer` | PASS |
| `Test_GetFLOPS.MatMulLayerTranspose` | PASS |
| `Test_GetFLOPS.GemmLayer` | PASS |
| `Test_GetFLOPS.AttentionLayer` | PASS |
| `Test_GetFLOPS.AttentionOnnxAiLayer` | PASS |
| `Test_GetFLOPS.EinsumLayer` | PASS |
| `Test_GetFLOPS.EinsumLayerTranspose` | PASS |
| `Test_GetFLOPS.ZeroFlopsLayers` | PASS |
| `Fusion.IdenticalMathCollapsesToTheSameNode` | PASS |
| `Fusion.ConeIsBoundedIndependentlyOfArenaSize` | PASS |
| `Fusion.ExtractionYieldsAStandaloneGraph` | PASS |
| `Fusion.OverLimitConeIsRefusedNotEvaluated` | PASS |
| `Fusion.MathMatchesClosedForm` | PASS |
| `Fusion.DeclaredMathMatchesTheActivation` | PASS |
| `Fusion.CeluWithNegativeAlphaIsRefused` | PASS |
| `Fusion.EmptyMathIsRefused` | PASS |
| `Fusion.ReversedSubIsRefused` | PASS |
| `Fusion.VariadicNaryIsRefused` | PASS |
| `Fusion.ClipWithOneDynamicBoundIsRefused` | PASS |
| `Fusion.LayersDeclareTheirOwnKernel` | PASS |
| `Fusion.NonElementwiseLayersDeclareToo` | PASS |
| `Fusion.SubclassOfElementWiseLayerIsRegistered` | PASS |
| `Fusion.ApplyTakesKernelPathThenAffinePath` | PASS |
| `Fusion.ExpressionWithoutKernelOrAffineFormIsRefused` | PASS |
| `Fusion.PerChannelConstIndexesTheLastAxis` | PASS |
| `Fusion.PerChannelBufferIsRefusedByTheInterpreter` | PASS |
| `Fusion.SharedRootKeepsEachChainsOwnBuffers` | PASS |
| `Fusion.AffineWithScaleAndShiftBuffers` | PASS |
| `Fusion.AffineFoldsSubAndShiftBeforeScale` | PASS |
| `Fusion.ShapeOfStaticInputFoldsToConstant` | PASS |
| `Fusion.FoldedShapeRejectsOtherInputShape` | PASS |
| `Fusion.ShapeOfUnpinnedInputStaysDynamic` | PASS |
| `Fusion.ConvTakesTheResidualAdd` | PASS |
| `Fusion.SharedProjectionsCollapseToOneGemm` | PASS |
| `Fusion.AttentionWithoutProjectionBias` | PASS |
| `Fusion.AttentionWithoutKeyBias` | PASS |
| `Fusion.ClipAttentionWithoutKeyBias` | PASS |
| `Fusion.CombinedQKVAttentionWithoutBias` | PASS |
| `Fusion.AttentionWithWrongLengthBiasIsNotFused` | PASS |
| `Fusion.AttentionQKVGroupingSeqMerge` | PASS |
| `Fusion.AttentionQKVGroupingBatchMerge` | PASS |
| `Fusion.BatchNormFoldsIntoDenseConv` | PASS |
| `Fusion.BatchNormFoldsIntoDepthwiseConv` | PASS |
| `Fusion.BatchNormFoldsIntoGroupedConv` | PASS |
| `Fusion.BatchNormFoldsIntoPrepacked1x1Conv` | PASS |
| `Fusion.BatchNormFoldsIntoSmallCinConv` | PASS |
| `Fusion.BatchNormAbsorbsFollowingMulAdd` | PASS |
| `Fusion.BatchNormKeepsPerRowMul` | PASS |
| `Fusion.TransformLayoutAddFusedMatchesUnfusedComputation` | PASS |
| `Fusion.TransformLayoutAddPartialChannelBlockMatchesUnfused` | PASS |
| `Fusion.TransformLayoutAddBroadcastResidualMatchesUnfused` | PASS |
| `Fusion.AveragePoolKeepsPlainInput` | PASS |
| `Fusion.ScalarMulKeepsBlockLayout` | PASS |
| `Fusion.GlobalPoolingKeepsBlockLayout` | PASS |
| `Fusion.GlobalPoolingKeepsBlockLayoutPartialBlock` | PASS |
| `Fusion.ConversionToPlainMovesAboveElementwiseOps` | PASS |
| `Fusion.ChannelSliceKeepsBlockLayout` | PASS |
| `Fusion.ChannelSliceKeepsBlockLayoutUnaligned` | PASS |
| `Fusion.ChannelSliceConstantUnalignedStaysPlain` | PASS |
| `Fusion.LayerScaleFoldsIntoGemmWeights` | PASS |
| `Fusion.OnlyPatchEmbeddingConvSkipsBlockLayout` | PASS |
| `Fusion.PatchEmbeddingConvMatchesReference` | PASS |
| `Fusion.NineTapAndStrided3x3Conv` | PASS |
| `Fusion.SplitKeepsBlockLayout` | PASS |
| `Fusion.SplitAndConcatInBlockLayoutWithZeroBatch` | PASS |
| `DNN_NaryEltwiseCore.float_ops` | PASS |
| `DNN_NaryEltwiseCore.nary_ops` | PASS |
| `DNN_NaryEltwiseCore.comparisons` | PASS |
| `DNN_NaryEltwiseCore.where_logic_bitwise` | PASS |
| `DNN_NaryEltwiseCore.int_add_wraps` | PASS |
| `DNN_ActivationCore.accuracy` | PASS |
| `Test_YOLO.read_yolov4_onnx` | PASS |
| `Reproducibility_SSD.Accuracy` | PASS |
| `Test_Caffe.multiple_inputs` | PASS |
| `Test_TFLite.face_landmark/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.face_detection_short_range/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.selfie_segmentation/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.max_unpooling/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.EfficientDet_int8/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.replicate_by_pack/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.split/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.fully_connected/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.permute/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.global_average_pooling_2d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.global_max_pooling_2d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.leakyRelu/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.StridedSlice/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.StridedSliceShrink/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.Slice/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.Sign/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.BatchMatMul/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.Select/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.TopK/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.Less/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.NotEqual/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.LogicalAnd/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.face_blendshapes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.maximum/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.minimum/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.multi_output_names/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.yolov8n/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.yolov5nu/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.yolo26n/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.yolo26n_seg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.resnet18/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.mobilenet_v2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.squeezenet1_1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.yunet/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.hand_landmark/0, where GetParam() = OCV/CPU` | PASS |
| `Test_TFLite.pose_landmark/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.InstanceNorm/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling_2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling_int8/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling_double/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution_variable_weight/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution_variable_weight_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gather/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gather_Scalar/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.GatherMulti/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gather_shared_indices/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Two_resizes_with_shared_subgraphs/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution3D_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Convolution3D_depthwise_sigmoid/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Two_convolution/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution_empty/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution3D_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution3D_pad/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Deconvolution3D_adjpad/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Dropout/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Linear/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReLU/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PReLU/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Clip/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Clip_init/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Shape/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceMean/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceSum/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceMax/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceMax_axis_0/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceMax_axis_1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Min/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ArgLayer/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Scale/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Scale_broadcast/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Scale_broadcast_mid/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceMean3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling_Sigmoid/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Cast/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Power/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Exp/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_Ceil/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_Floor/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_Log/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_Round/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_Sqrt/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Elementwise_not/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Compare_EQ/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Compare_GT/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Compare_LT/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Compare_GTorEQ/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Compare_LEorEQ/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CompareSameDims_EQ/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CompareSameDims_GT/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CompareSameDims_LT/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Concatenation/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CumSumExclusiveInplace/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.RangeFloat/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.RangeInt32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.RangeInt64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Eltwise3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.AveragePooling/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPooling3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.AvePooling3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PoolConv3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.BatchNormalization/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Colorization/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.BatchNormalization3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.BatchNormalizationUnfused/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.BatchNormalizationSubgraph/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.NormalizeFusionSubgraph/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Transpose/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Multiplication/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_2d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_3d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_4d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_2d_init/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_3d_init/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_4d_init/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_init_2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_init_bcast/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_bcast_3dx2d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_batch_bcast_repeated_forward/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Shape_repeated_forward/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Shape_reshape_dynamic_repeated_forward/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_int32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_int64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_uint32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_uint64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMul_double/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMulAdd/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ExpandIdentity/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ExpandBatch/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ExpandChannels/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ExpandNegBatch/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ExpandHW/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Constant/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Padding/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Resize/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ResizeUnfused/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ResizeUnfusedTwoInputs/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultyInputs/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Broadcast/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicResize/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Resize_HumanSeg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Resample/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Div/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicReshape/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Reshape/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Unsqueeze_Neg_Axes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Squeeze/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceL2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Split/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Split_sizes_0d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Steps_2DInput/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Steps_3DInput/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Steps_4DInput/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Steps_5DInput/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Nonseq_Axes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Slice_Neg_Axes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Softmax/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Split_EltwiseMax/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_neg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_one_row/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_one_row1D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_out_neg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_out_pos/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_pos/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_square/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_tril_square_neg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_one_row/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_out_neg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_out_pos/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_pos/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_square/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.trilu_triu_square_neg/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_Activations/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_bidirectional/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_hidden/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_hidden_bidirectional/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.GRU/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.gru_cell_batchsize_50_seqlen_1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.gru_cell_batchsize_5_seqlen_5/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.gru_cell_batchsize_1_seqlen_50/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.GRU_bidirectional/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_forward/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_bidirectional/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_with_peepholes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_batchsize_50_seqlen_1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_batchsize_1_seqlen_50/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_cell_batchsize_5_seqlen_5/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_init_h0_c0/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_layout_seq/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LSTM_layout_batch/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_1D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_2D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_2D_Ellipses/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_3D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_4D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_5D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_InnerProduct/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_HadamardProduct/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_Batch_Diagonal/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_Sum/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_transpose/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Einsum_const_inputs/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceSum_Consts/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Pad2d_Unfused/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LinearWithConstant/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatmulWithTwoInputs/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ResizeOpset11_Torch1_6/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Mish/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CalculatePads/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Conv1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Conv1d_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Conv1d_variable_weight/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Conv1d_variable_weight_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.GatherMultiOutput/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_squeeze_and_conv/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_unsqueeze_and_conv/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_gather/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_gather_scalar/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_slice/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_slice_opset_11/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_resize_opset11_torch16/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_average_pooling/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_maxpooling_sigmoid/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DynamicAxes_dynamic_batch/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPool1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPoolSigmoid1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MaxPool1d_Twise/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.AvePool1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PoolConv1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ConvResizePool1d/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DepthWiseAdd/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DepthStride2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.SubFromConst/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.DivConst/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_double/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Convolution/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ConvInteger/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMulInteger/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_MatMul/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Gemm/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_External_Data/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LayerNorm_External_Data/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LayerNorm_External_Data_Unaligned/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LayerNorm_External_Data_Truncated/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LayerNorm_External_Data_MappingDisabled/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_MatMul_Variable_Weights/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Eltwise/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Eltwise_Scalar/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Eltwise_Broadcast/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_BatchNorm_Mul_Add/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_LeakyReLU/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Sigmoid/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_MaxPool/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_AvgPool/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Split/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Pad/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Reshape/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Transpose/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Squeeze/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Unsqueeze/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Resize/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Concat/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Quantized_Constant/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.OutputRegistration/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.QLinearSoftmax/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PriorBox_ONNX/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CumSum/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.CumSum_int64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ReduceSumInt64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ScatterInt32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ScatterInt64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.TileInt32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.TileInt64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.EmptyConstantInt64/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Tile/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gelu/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.OpenAI_CLIP_head/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.where_node/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_all_attributes/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_3inputs_scalar_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_3inputs_matrix_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_3inputs_single_elem_vector_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_3inputs_vector_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_alpha/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_beta/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_matrix_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_no_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_scalar_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_single_elem_vector_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_vector_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_default_zero_bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_transposeA/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Gemm_transposeB/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_dim_changed/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_dim_unchanged/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_shape_model1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_shape_model2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_shape_model3/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Expand_shape_model4/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Attention/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.AttentionSingleHead/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PyTorchAttentionSingleHead/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.AttentionSharedShapeReshape/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_Bias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_KeyPaddingMask/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_BiasAndKeyPaddingMask/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_BiasProjected/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_KeyPaddingMaskFp16/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_BiasConst/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_KeyPaddingMaskInGraph/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MultiHeadAttention_KeyPaddingMaskAndAttentionBias/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.SDPA_MultiHead/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.SDPA_CrossAttention/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.PyTorchUnflatten/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.LayerNormNoFusion/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.SimplifiedLayerNormalization/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.Resize1D/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMulAddFusion/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.MatMulNBits/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ClipDivSharedConstant/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ConsecutiveTransposeIdentity/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ConsecutiveTransposeDefaultPerm/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.ConsecutiveTransposeNonIdentity/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.TopK/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.RandomNormalLike_basic/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.RandomNormalLike_complex/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_layers.getUnconnectedOutLayers/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Alexnet/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.RAFT/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Googlenet/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ZFNet/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ResNet18v1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ResNet50v1/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ResNet50_Int8/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ResNet101_DUC_HDC/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.TinyYolov2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.CNN_MNIST/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.MobileNet_v2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.MobileNet_v2_FP16/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.MobileNet_v4/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.LResNet100E_IR/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Emotion_ferplus/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Inception_v2/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.DenseNet121/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Shufflenet/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.Resnet34_kinetics/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv10/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv9/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOX/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLONas/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv8/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv7/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv6/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.YOLOv5n/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.ViT_B_32/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_nets.VitTrack/0, where GetParam() = OCV/CPU` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/0, where GetParam() = "multi_head_attention_bias"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/1, where GetParam() = "multi_head_attention_key_padding_mask"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/2, where GetParam() = "multi_head_attention_bias_key_padding_mask"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/3, where GetParam() = "multi_head_attention_bias_projected"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/4, where GetParam() = "multi_head_attention_key_padding_mask_fp16"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/5, where GetParam() = "multi_head_attention_bias_const"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/6, where GetParam() = "multi_head_attention_key_padding_mask_in_graph"` | PASS |
| `Test_ONNX_MHA_Lowering.lowers_to_one_layer/7, where GetParam() = "multi_head_attention_key_padding_mask_attention_bias"` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_abs_OCV_CPU, where GetParam() = (test_abs, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_acos_OCV_CPU, where GetParam() = (test_acos, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_acos_example_OCV_CPU, where GetParam() = (test_acos_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_acosh_OCV_CPU, where GetParam() = (test_acosh, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_acosh_example_OCV_CPU, where GetParam() = (test_acosh_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_adagrad_OCV_CPU, where GetParam() = (test_adagrad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_adagrad_multiple_OCV_CPU, where GetParam() = (test_adagrad_multiple, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_adam_OCV_CPU, where GetParam() = (test_adam, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_adam_multiple_OCV_CPU, where GetParam() = (test_adam_multiple, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_add_OCV_CPU, where GetParam() = (test_add, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_add_bcast_OCV_CPU, where GetParam() = (test_add_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_add_uint8_OCV_CPU, where GetParam() = (test_add_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and2d_OCV_CPU, where GetParam() = (test_and2d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and3d_OCV_CPU, where GetParam() = (test_and3d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and4d_OCV_CPU, where GetParam() = (test_and4d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and_bcast3v1d_OCV_CPU, where GetParam() = (test_and_bcast3v1d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and_bcast3v2d_OCV_CPU, where GetParam() = (test_and_bcast3v2d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and_bcast4v2d_OCV_CPU, where GetParam() = (test_and_bcast4v2d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and_bcast4v3d_OCV_CPU, where GetParam() = (test_and_bcast4v3d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_and_bcast4v4d_OCV_CPU, where GetParam() = (test_and_bcast4v4d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_default_axis_example_OCV_CPU, where GetParam() = (test_argmax_default_axis_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_default_axis_example_select_last_index_OCV_CPU, where GetParam() = (test_argmax_default_axis_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_default_axis_random_OCV_CPU, where GetParam() = (test_argmax_default_axis_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_default_axis_random_select_last_index_OCV_CPU, where GetParam() = (test_argmax_default_axis_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_keepdims_example_OCV_CPU, where GetParam() = (test_argmax_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmax_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_keepdims_random_OCV_CPU, where GetParam() = (test_argmax_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmax_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_negative_axis_keepdims_example_OCV_CPU, where GetParam() = (test_argmax_negative_axis_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_negative_axis_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmax_negative_axis_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_negative_axis_keepdims_random_OCV_CPU, where GetParam() = (test_argmax_negative_axis_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_negative_axis_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmax_negative_axis_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_no_keepdims_example_OCV_CPU, where GetParam() = (test_argmax_no_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_no_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmax_no_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_no_keepdims_random_OCV_CPU, where GetParam() = (test_argmax_no_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmax_no_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmax_no_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_default_axis_example_OCV_CPU, where GetParam() = (test_argmin_default_axis_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_default_axis_example_select_last_index_OCV_CPU, where GetParam() = (test_argmin_default_axis_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_default_axis_random_OCV_CPU, where GetParam() = (test_argmin_default_axis_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_default_axis_random_select_last_index_OCV_CPU, where GetParam() = (test_argmin_default_axis_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_keepdims_example_OCV_CPU, where GetParam() = (test_argmin_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmin_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_keepdims_random_OCV_CPU, where GetParam() = (test_argmin_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmin_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_negative_axis_keepdims_example_OCV_CPU, where GetParam() = (test_argmin_negative_axis_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_negative_axis_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmin_negative_axis_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_negative_axis_keepdims_random_OCV_CPU, where GetParam() = (test_argmin_negative_axis_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_negative_axis_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmin_negative_axis_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_no_keepdims_example_OCV_CPU, where GetParam() = (test_argmin_no_keepdims_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_no_keepdims_example_select_last_index_OCV_CPU, where GetParam() = (test_argmin_no_keepdims_example_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_no_keepdims_random_OCV_CPU, where GetParam() = (test_argmin_no_keepdims_random, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_argmin_no_keepdims_random_select_last_index_OCV_CPU, where GetParam() = (test_argmin_no_keepdims_random_select_last_index, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_asin_OCV_CPU, where GetParam() = (test_asin, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_asin_example_OCV_CPU, where GetParam() = (test_asin_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_asinh_OCV_CPU, where GetParam() = (test_asinh, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_asinh_example_OCV_CPU, where GetParam() = (test_asinh_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_atan_OCV_CPU, where GetParam() = (test_atan, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_atan_example_OCV_CPU, where GetParam() = (test_atan_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_atanh_OCV_CPU, where GetParam() = (test_atanh, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_atanh_example_OCV_CPU, where GetParam() = (test_atanh_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_1d_default_OCV_CPU, where GetParam() = (test_averagepool_1d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_ceil_OCV_CPU, where GetParam() = (test_averagepool_2d_ceil, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_default_OCV_CPU, where GetParam() = (test_averagepool_2d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_pads_OCV_CPU, where GetParam() = (test_averagepool_2d_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_pads_count_include_pad_OCV_CPU, where GetParam() = (test_averagepool_2d_pads_count_include_pad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_precomputed_pads_OCV_CPU, where GetParam() = (test_averagepool_2d_precomputed_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_precomputed_pads_count_include_pad_OCV_CPU, where GetParam() = (test_averagepool_2d_precomputed_pads_count_include_pad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_precomputed_same_upper_OCV_CPU, where GetParam() = (test_averagepool_2d_precomputed_same_upper, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_precomputed_strides_OCV_CPU, where GetParam() = (test_averagepool_2d_precomputed_strides, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_same_lower_OCV_CPU, where GetParam() = (test_averagepool_2d_same_lower, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_same_upper_OCV_CPU, where GetParam() = (test_averagepool_2d_same_upper, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_2d_strides_OCV_CPU, where GetParam() = (test_averagepool_2d_strides, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_averagepool_3d_default_OCV_CPU, where GetParam() = (test_averagepool_3d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_basic_conv_with_padding_OCV_CPU, where GetParam() = (test_basic_conv_with_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_basic_conv_without_padding_OCV_CPU, where GetParam() = (test_basic_conv_without_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_basic_convinteger_OCV_CPU, where GetParam() = (test_basic_convinteger, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_batchnorm_epsilon_OCV_CPU, where GetParam() = (test_batchnorm_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_batchnorm_epsilon_training_mode_OCV_CPU, where GetParam() = (test_batchnorm_epsilon_training_mode, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_batchnorm_example_OCV_CPU, where GetParam() = (test_batchnorm_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_batchnorm_example_training_mode_OCV_CPU, where GetParam() = (test_batchnorm_example_training_mode, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_OCV_CPU, where GetParam() = (test_bernoulli, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_double_OCV_CPU, where GetParam() = (test_bernoulli_double, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_double_expanded_OCV_CPU, where GetParam() = (test_bernoulli_double_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_expanded_OCV_CPU, where GetParam() = (test_bernoulli_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_seed_OCV_CPU, where GetParam() = (test_bernoulli_seed, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bernoulli_seed_expanded_OCV_CPU, where GetParam() = (test_bernoulli_seed_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_left_uint16_OCV_CPU, where GetParam() = (test_bitshift_left_uint16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_left_uint32_OCV_CPU, where GetParam() = (test_bitshift_left_uint32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_left_uint64_OCV_CPU, where GetParam() = (test_bitshift_left_uint64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_left_uint8_OCV_CPU, where GetParam() = (test_bitshift_left_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_right_uint16_OCV_CPU, where GetParam() = (test_bitshift_right_uint16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_right_uint32_OCV_CPU, where GetParam() = (test_bitshift_right_uint32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_right_uint64_OCV_CPU, where GetParam() = (test_bitshift_right_uint64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_bitshift_right_uint8_OCV_CPU, where GetParam() = (test_bitshift_right_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_BFLOAT16_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_BFLOAT16_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_DOUBLE_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_DOUBLE_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_DOUBLE_to_FLOAT16_OCV_CPU, where GetParam() = (test_cast_DOUBLE_to_FLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT16_to_DOUBLE_OCV_CPU, where GetParam() = (test_cast_FLOAT16_to_DOUBLE, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT16_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_FLOAT16_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT_to_BFLOAT16_OCV_CPU, where GetParam() = (test_cast_FLOAT_to_BFLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT_to_DOUBLE_OCV_CPU, where GetParam() = (test_cast_FLOAT_to_DOUBLE, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT_to_FLOAT16_OCV_CPU, where GetParam() = (test_cast_FLOAT_to_FLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_FLOAT_to_STRING_OCV_CPU, where GetParam() = (test_cast_FLOAT_to_STRING, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cast_STRING_to_FLOAT_OCV_CPU, where GetParam() = (test_cast_STRING_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_BFLOAT16_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_BFLOAT16_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_BFLOAT16_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_BFLOAT16_to_FLOAT_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_DOUBLE_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_DOUBLE_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_DOUBLE_to_FLOAT16_OCV_CPU, where GetParam() = (test_castlike_DOUBLE_to_FLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_DOUBLE_to_FLOAT16_expanded_OCV_CPU, where GetParam() = (test_castlike_DOUBLE_to_FLOAT16_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_DOUBLE_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_DOUBLE_to_FLOAT_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT16_to_DOUBLE_OCV_CPU, where GetParam() = (test_castlike_FLOAT16_to_DOUBLE, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT16_to_DOUBLE_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT16_to_DOUBLE_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT16_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_FLOAT16_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT16_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT16_to_FLOAT_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_BFLOAT16_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_BFLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_BFLOAT16_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_BFLOAT16_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_DOUBLE_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_DOUBLE, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_DOUBLE_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_DOUBLE_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_FLOAT16_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_FLOAT16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_FLOAT16_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_FLOAT16_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_STRING_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_STRING, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_FLOAT_to_STRING_expanded_OCV_CPU, where GetParam() = (test_castlike_FLOAT_to_STRING_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_STRING_to_FLOAT_OCV_CPU, where GetParam() = (test_castlike_STRING_to_FLOAT, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_castlike_STRING_to_FLOAT_expanded_OCV_CPU, where GetParam() = (test_castlike_STRING_to_FLOAT_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_ceil_OCV_CPU, where GetParam() = (test_ceil, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_ceil_example_OCV_CPU, where GetParam() = (test_ceil_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_celu_OCV_CPU, where GetParam() = (test_celu, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_celu_expanded_OCV_CPU, where GetParam() = (test_celu_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_OCV_CPU, where GetParam() = (test_clip, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_inbounds_OCV_CPU, where GetParam() = (test_clip_default_inbounds, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_int8_inbounds_OCV_CPU, where GetParam() = (test_clip_default_int8_inbounds, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_int8_max_OCV_CPU, where GetParam() = (test_clip_default_int8_max, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_int8_min_OCV_CPU, where GetParam() = (test_clip_default_int8_min, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_max_OCV_CPU, where GetParam() = (test_clip_default_max, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_default_min_OCV_CPU, where GetParam() = (test_clip_default_min, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_example_OCV_CPU, where GetParam() = (test_clip_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_inbounds_OCV_CPU, where GetParam() = (test_clip_inbounds, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_outbounds_OCV_CPU, where GetParam() = (test_clip_outbounds, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_clip_splitbounds_OCV_CPU, where GetParam() = (test_clip_splitbounds, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_compress_0_OCV_CPU, where GetParam() = (test_compress_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_compress_1_OCV_CPU, where GetParam() = (test_compress_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_compress_default_axis_OCV_CPU, where GetParam() = (test_compress_default_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_compress_negative_axis_OCV_CPU, where GetParam() = (test_compress_negative_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_1d_axis_0_OCV_CPU, where GetParam() = (test_concat_1d_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_1d_axis_negative_1_OCV_CPU, where GetParam() = (test_concat_1d_axis_negative_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_2d_axis_0_OCV_CPU, where GetParam() = (test_concat_2d_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_2d_axis_1_OCV_CPU, where GetParam() = (test_concat_2d_axis_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_2d_axis_negative_1_OCV_CPU, where GetParam() = (test_concat_2d_axis_negative_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_2d_axis_negative_2_OCV_CPU, where GetParam() = (test_concat_2d_axis_negative_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_0_OCV_CPU, where GetParam() = (test_concat_3d_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_1_OCV_CPU, where GetParam() = (test_concat_3d_axis_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_2_OCV_CPU, where GetParam() = (test_concat_3d_axis_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_negative_1_OCV_CPU, where GetParam() = (test_concat_3d_axis_negative_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_negative_2_OCV_CPU, where GetParam() = (test_concat_3d_axis_negative_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_concat_3d_axis_negative_3_OCV_CPU, where GetParam() = (test_concat_3d_axis_negative_3, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_constant_OCV_CPU, where GetParam() = (test_constant, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_constant_pad_OCV_CPU, where GetParam() = (test_constant_pad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_constantofshape_float_ones_OCV_CPU, where GetParam() = (test_constantofshape_float_ones, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_constantofshape_int_shape_zero_OCV_CPU, where GetParam() = (test_constantofshape_int_shape_zero, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_constantofshape_int_zeros_OCV_CPU, where GetParam() = (test_constantofshape_int_zeros, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_conv_with_autopad_same_OCV_CPU, where GetParam() = (test_conv_with_autopad_same, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_conv_with_strides_and_asymmetric_padding_OCV_CPU, where GetParam() = (test_conv_with_strides_and_asymmetric_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_conv_with_strides_no_padding_OCV_CPU, where GetParam() = (test_conv_with_strides_no_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_conv_with_strides_padding_OCV_CPU, where GetParam() = (test_conv_with_strides_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convinteger_with_padding_OCV_CPU, where GetParam() = (test_convinteger_with_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convinteger_without_padding_OCV_CPU, where GetParam() = (test_convinteger_without_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_OCV_CPU, where GetParam() = (test_convtranspose, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_1d_OCV_CPU, where GetParam() = (test_convtranspose_1d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_3d_OCV_CPU, where GetParam() = (test_convtranspose_3d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_autopad_same_OCV_CPU, where GetParam() = (test_convtranspose_autopad_same, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_dilations_OCV_CPU, where GetParam() = (test_convtranspose_dilations, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_kernel_shape_OCV_CPU, where GetParam() = (test_convtranspose_kernel_shape, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_output_shape_OCV_CPU, where GetParam() = (test_convtranspose_output_shape, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_pad_OCV_CPU, where GetParam() = (test_convtranspose_pad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_pads_OCV_CPU, where GetParam() = (test_convtranspose_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_convtranspose_with_kernel_OCV_CPU, where GetParam() = (test_convtranspose_with_kernel, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cos_OCV_CPU, where GetParam() = (test_cos, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cos_example_OCV_CPU, where GetParam() = (test_cos_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cosh_OCV_CPU, where GetParam() = (test_cosh, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cosh_example_OCV_CPU, where GetParam() = (test_cosh_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_1d_OCV_CPU, where GetParam() = (test_cumsum_1d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_1d_exclusive_OCV_CPU, where GetParam() = (test_cumsum_1d_exclusive, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_1d_reverse_OCV_CPU, where GetParam() = (test_cumsum_1d_reverse, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_1d_reverse_exclusive_OCV_CPU, where GetParam() = (test_cumsum_1d_reverse_exclusive, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_2d_axis_0_OCV_CPU, where GetParam() = (test_cumsum_2d_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_2d_axis_1_OCV_CPU, where GetParam() = (test_cumsum_2d_axis_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_cumsum_2d_negative_axis_OCV_CPU, where GetParam() = (test_cumsum_2d_negative_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_depthtospace_crd_mode_OCV_CPU, where GetParam() = (test_depthtospace_crd_mode, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_depthtospace_crd_mode_example_OCV_CPU, where GetParam() = (test_depthtospace_crd_mode_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_depthtospace_dcr_mode_OCV_CPU, where GetParam() = (test_depthtospace_dcr_mode, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_depthtospace_example_OCV_CPU, where GetParam() = (test_depthtospace_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dequantizelinear_OCV_CPU, where GetParam() = (test_dequantizelinear, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dequantizelinear_axis_OCV_CPU, where GetParam() = (test_dequantizelinear_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dequantizelinear_blocked_OCV_CPU, where GetParam() = (test_dequantizelinear_blocked, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_det_2d_OCV_CPU, where GetParam() = (test_det_2d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_det_nd_OCV_CPU, where GetParam() = (test_det_nd, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_div_OCV_CPU, where GetParam() = (test_div, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_div_bcast_OCV_CPU, where GetParam() = (test_div_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_div_example_OCV_CPU, where GetParam() = (test_div_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_div_uint8_OCV_CPU, where GetParam() = (test_div_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_default_OCV_CPU, where GetParam() = (test_dropout_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_default_mask_OCV_CPU, where GetParam() = (test_dropout_default_mask, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_default_mask_ratio_OCV_CPU, where GetParam() = (test_dropout_default_mask_ratio, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_default_old_OCV_CPU, where GetParam() = (test_dropout_default_old, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_default_ratio_OCV_CPU, where GetParam() = (test_dropout_default_ratio, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dropout_random_old_OCV_CPU, where GetParam() = (test_dropout_random_old, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_OCV_CPU, where GetParam() = (test_dynamicquantizelinear, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_expanded_OCV_CPU, where GetParam() = (test_dynamicquantizelinear_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_max_adjusted_OCV_CPU, where GetParam() = (test_dynamicquantizelinear_max_adjusted, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_max_adjusted_expanded_OCV_CPU, where GetParam() = (test_dynamicquantizelinear_max_adjusted_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_min_adjusted_OCV_CPU, where GetParam() = (test_dynamicquantizelinear_min_adjusted, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_dynamicquantizelinear_min_adjusted_expanded_OCV_CPU, where GetParam() = (test_dynamicquantizelinear_min_adjusted_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_edge_pad_OCV_CPU, where GetParam() = (test_edge_pad, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_einsum_batch_diagonal_OCV_CPU, where GetParam() = (test_einsum_batch_diagonal, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_einsum_batch_matmul_OCV_CPU, where GetParam() = (test_einsum_batch_matmul, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_einsum_inner_prod_OCV_CPU, where GetParam() = (test_einsum_inner_prod, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_einsum_sum_OCV_CPU, where GetParam() = (test_einsum_sum, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_einsum_transpose_OCV_CPU, where GetParam() = (test_einsum_transpose, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_OCV_CPU, where GetParam() = (test_elu, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_default_OCV_CPU, where GetParam() = (test_elu_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_default_expanded_ver18_OCV_CPU, where GetParam() = (test_elu_default_expanded_ver18, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_example_OCV_CPU, where GetParam() = (test_elu_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_example_expanded_ver18_OCV_CPU, where GetParam() = (test_elu_example_expanded_ver18, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_elu_expanded_ver18_OCV_CPU, where GetParam() = (test_elu_expanded_ver18, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_equal_OCV_CPU, where GetParam() = (test_equal, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_equal_bcast_OCV_CPU, where GetParam() = (test_equal_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_erf_OCV_CPU, where GetParam() = (test_erf, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_exp_OCV_CPU, where GetParam() = (test_exp, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_exp_example_OCV_CPU, where GetParam() = (test_exp_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_expand_dim_changed_OCV_CPU, where GetParam() = (test_expand_dim_changed, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_expand_dim_unchanged_OCV_CPU, where GetParam() = (test_expand_dim_unchanged, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_eyelike_populate_off_main_diagonal_OCV_CPU, where GetParam() = (test_eyelike_populate_off_main_diagonal, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_eyelike_with_dtype_OCV_CPU, where GetParam() = (test_eyelike_with_dtype, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_eyelike_without_dtype_OCV_CPU, where GetParam() = (test_eyelike_without_dtype, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_axis0_OCV_CPU, where GetParam() = (test_flatten_axis0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_axis1_OCV_CPU, where GetParam() = (test_flatten_axis1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_axis2_OCV_CPU, where GetParam() = (test_flatten_axis2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_axis3_OCV_CPU, where GetParam() = (test_flatten_axis3, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_default_axis_OCV_CPU, where GetParam() = (test_flatten_default_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_negative_axis1_OCV_CPU, where GetParam() = (test_flatten_negative_axis1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_negative_axis2_OCV_CPU, where GetParam() = (test_flatten_negative_axis2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_negative_axis3_OCV_CPU, where GetParam() = (test_flatten_negative_axis3, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_flatten_negative_axis4_OCV_CPU, where GetParam() = (test_flatten_negative_axis4, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_floor_OCV_CPU, where GetParam() = (test_floor, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_floor_example_OCV_CPU, where GetParam() = (test_floor_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_0_OCV_CPU, where GetParam() = (test_gather_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_1_OCV_CPU, where GetParam() = (test_gather_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_2d_indices_OCV_CPU, where GetParam() = (test_gather_2d_indices, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_elements_0_OCV_CPU, where GetParam() = (test_gather_elements_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_elements_1_OCV_CPU, where GetParam() = (test_gather_elements_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_elements_negative_indices_OCV_CPU, where GetParam() = (test_gather_elements_negative_indices, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gather_negative_indices_OCV_CPU, where GetParam() = (test_gather_negative_indices, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gathernd_example_float32_OCV_CPU, where GetParam() = (test_gathernd_example_float32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gathernd_example_int32_OCV_CPU, where GetParam() = (test_gathernd_example_int32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gathernd_example_int32_batch_dim1_OCV_CPU, where GetParam() = (test_gathernd_example_int32_batch_dim1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_default_1_OCV_CPU, where GetParam() = (test_gelu_default_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_default_1_expanded_OCV_CPU, where GetParam() = (test_gelu_default_1_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_default_2_OCV_CPU, where GetParam() = (test_gelu_default_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_default_2_expanded_OCV_CPU, where GetParam() = (test_gelu_default_2_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_tanh_1_OCV_CPU, where GetParam() = (test_gelu_tanh_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_tanh_1_expanded_OCV_CPU, where GetParam() = (test_gelu_tanh_1_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_tanh_2_OCV_CPU, where GetParam() = (test_gelu_tanh_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gelu_tanh_2_expanded_OCV_CPU, where GetParam() = (test_gelu_tanh_2_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_all_attributes_OCV_CPU, where GetParam() = (test_gemm_all_attributes, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_alpha_OCV_CPU, where GetParam() = (test_gemm_alpha, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_beta_OCV_CPU, where GetParam() = (test_gemm_beta, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_matrix_bias_OCV_CPU, where GetParam() = (test_gemm_default_matrix_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_no_bias_OCV_CPU, where GetParam() = (test_gemm_default_no_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_scalar_bias_OCV_CPU, where GetParam() = (test_gemm_default_scalar_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_single_elem_vector_bias_OCV_CPU, where GetParam() = (test_gemm_default_single_elem_vector_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_vector_bias_OCV_CPU, where GetParam() = (test_gemm_default_vector_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_default_zero_bias_OCV_CPU, where GetParam() = (test_gemm_default_zero_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_transposeA_OCV_CPU, where GetParam() = (test_gemm_transposeA, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gemm_transposeB_OCV_CPU, where GetParam() = (test_gemm_transposeB, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_globalaveragepool_OCV_CPU, where GetParam() = (test_globalaveragepool, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_globalaveragepool_precomputed_OCV_CPU, where GetParam() = (test_globalaveragepool_precomputed, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_globalmaxpool_OCV_CPU, where GetParam() = (test_globalmaxpool, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_globalmaxpool_precomputed_OCV_CPU, where GetParam() = (test_globalmaxpool_precomputed, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_OCV_CPU, where GetParam() = (test_greater, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_bcast_OCV_CPU, where GetParam() = (test_greater_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_equal_OCV_CPU, where GetParam() = (test_greater_equal, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_equal_bcast_OCV_CPU, where GetParam() = (test_greater_equal_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_equal_bcast_expanded_OCV_CPU, where GetParam() = (test_greater_equal_bcast_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_greater_equal_expanded_OCV_CPU, where GetParam() = (test_greater_equal_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_OCV_CPU, where GetParam() = (test_gridsample, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_aligncorners_true_OCV_CPU, where GetParam() = (test_gridsample_aligncorners_true, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_bicubic_OCV_CPU, where GetParam() = (test_gridsample_bicubic, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_bilinear_OCV_CPU, where GetParam() = (test_gridsample_bilinear, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_border_padding_OCV_CPU, where GetParam() = (test_gridsample_border_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_nearest_OCV_CPU, where GetParam() = (test_gridsample_nearest, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_reflection_padding_OCV_CPU, where GetParam() = (test_gridsample_reflection_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gridsample_zeros_padding_OCV_CPU, where GetParam() = (test_gridsample_zeros_padding, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_group_normalization_epsilon_OCV_CPU, where GetParam() = (test_group_normalization_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_group_normalization_example_OCV_CPU, where GetParam() = (test_group_normalization_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gru_batchwise_OCV_CPU, where GetParam() = (test_gru_batchwise, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gru_defaults_OCV_CPU, where GetParam() = (test_gru_defaults, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gru_seq_length_OCV_CPU, where GetParam() = (test_gru_seq_length, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_gru_with_initial_bias_OCV_CPU, where GetParam() = (test_gru_with_initial_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_axis_0_OCV_CPU, where GetParam() = (test_hardmax_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_axis_1_OCV_CPU, where GetParam() = (test_hardmax_axis_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_axis_2_OCV_CPU, where GetParam() = (test_hardmax_axis_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_default_axis_OCV_CPU, where GetParam() = (test_hardmax_default_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_example_OCV_CPU, where GetParam() = (test_hardmax_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_negative_axis_OCV_CPU, where GetParam() = (test_hardmax_negative_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardmax_one_hot_OCV_CPU, where GetParam() = (test_hardmax_one_hot, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardsigmoid_OCV_CPU, where GetParam() = (test_hardsigmoid, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardsigmoid_default_OCV_CPU, where GetParam() = (test_hardsigmoid_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardsigmoid_example_OCV_CPU, where GetParam() = (test_hardsigmoid_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardswish_OCV_CPU, where GetParam() = (test_hardswish, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_hardswish_expanded_OCV_CPU, where GetParam() = (test_hardswish_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_identity_OCV_CPU, where GetParam() = (test_identity, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_identity_opt_OCV_CPU, where GetParam() = (test_identity_opt, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_identity_sequence_OCV_CPU, where GetParam() = (test_identity_sequence, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_if_OCV_CPU, where GetParam() = (test_if, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_if_opt_OCV_CPU, where GetParam() = (test_if_opt, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_if_seq_OCV_CPU, where GetParam() = (test_if_seq, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_instancenorm_epsilon_OCV_CPU, where GetParam() = (test_instancenorm_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_instancenorm_example_OCV_CPU, where GetParam() = (test_instancenorm_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_isinf_OCV_CPU, where GetParam() = (test_isinf, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_isinf_negative_OCV_CPU, where GetParam() = (test_isinf_negative, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_isinf_positive_OCV_CPU, where GetParam() = (test_isinf_positive, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_isnan_OCV_CPU, where GetParam() = (test_isnan, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_2d_axis0_OCV_CPU, where GetParam() = (test_layer_normalization_2d_axis0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_2d_axis1_OCV_CPU, where GetParam() = (test_layer_normalization_2d_axis1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_2d_axis_negative_1_OCV_CPU, where GetParam() = (test_layer_normalization_2d_axis_negative_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_2d_axis_negative_2_OCV_CPU, where GetParam() = (test_layer_normalization_2d_axis_negative_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis0_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis0_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis1_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis1_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis2_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis2_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis_negative_1_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis_negative_1_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis_negative_2_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis_negative_2_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_3d_axis_negative_3_epsilon_OCV_CPU, where GetParam() = (test_layer_normalization_3d_axis_negative_3_epsilon, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis0_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis1_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis2_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis3_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis3, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis_negative_1_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis_negative_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis_negative_2_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis_negative_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis_negative_3_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis_negative_3, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_4d_axis_negative_4_OCV_CPU, where GetParam() = (test_layer_normalization_4d_axis_negative_4, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_layer_normalization_default_axis_OCV_CPU, where GetParam() = (test_layer_normalization_default_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_leakyrelu_OCV_CPU, where GetParam() = (test_leakyrelu, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_leakyrelu_default_OCV_CPU, where GetParam() = (test_leakyrelu_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_leakyrelu_example_OCV_CPU, where GetParam() = (test_leakyrelu_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_OCV_CPU, where GetParam() = (test_less, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_bcast_OCV_CPU, where GetParam() = (test_less_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_equal_OCV_CPU, where GetParam() = (test_less_equal, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_equal_bcast_OCV_CPU, where GetParam() = (test_less_equal_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_equal_bcast_expanded_OCV_CPU, where GetParam() = (test_less_equal_bcast_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_less_equal_expanded_OCV_CPU, where GetParam() = (test_less_equal_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_log_OCV_CPU, where GetParam() = (test_log, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_log_example_OCV_CPU, where GetParam() = (test_log_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_0_OCV_CPU, where GetParam() = (test_logsoftmax_axis_0, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_0_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_axis_0_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_1_OCV_CPU, where GetParam() = (test_logsoftmax_axis_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_1_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_axis_1_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_2_OCV_CPU, where GetParam() = (test_logsoftmax_axis_2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_axis_2_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_axis_2_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_default_axis_OCV_CPU, where GetParam() = (test_logsoftmax_default_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_default_axis_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_default_axis_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_example_1_OCV_CPU, where GetParam() = (test_logsoftmax_example_1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_example_1_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_example_1_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_large_number_OCV_CPU, where GetParam() = (test_logsoftmax_large_number, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_large_number_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_large_number_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_negative_axis_OCV_CPU, where GetParam() = (test_logsoftmax_negative_axis, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_logsoftmax_negative_axis_expanded_OCV_CPU, where GetParam() = (test_logsoftmax_negative_axis_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_loop11_OCV_CPU, where GetParam() = (test_loop11, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_loop13_seq_OCV_CPU, where GetParam() = (test_loop13_seq, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_loop16_seq_none_OCV_CPU, where GetParam() = (test_loop16_seq_none, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lrn_OCV_CPU, where GetParam() = (test_lrn, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lrn_default_OCV_CPU, where GetParam() = (test_lrn_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lstm_batchwise_OCV_CPU, where GetParam() = (test_lstm_batchwise, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lstm_defaults_OCV_CPU, where GetParam() = (test_lstm_defaults, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lstm_with_initial_bias_OCV_CPU, where GetParam() = (test_lstm_with_initial_bias, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_lstm_with_peepholes_OCV_CPU, where GetParam() = (test_lstm_with_peepholes, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_matmul_2d_OCV_CPU, where GetParam() = (test_matmul_2d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_matmul_3d_OCV_CPU, where GetParam() = (test_matmul_3d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_matmul_4d_OCV_CPU, where GetParam() = (test_matmul_4d, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_matmulinteger_OCV_CPU, where GetParam() = (test_matmulinteger, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_example_OCV_CPU, where GetParam() = (test_max_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_float16_OCV_CPU, where GetParam() = (test_max_float16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_float32_OCV_CPU, where GetParam() = (test_max_float32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_float64_OCV_CPU, where GetParam() = (test_max_float64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_int16_OCV_CPU, where GetParam() = (test_max_int16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_int32_OCV_CPU, where GetParam() = (test_max_int32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_int64_OCV_CPU, where GetParam() = (test_max_int64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_int8_OCV_CPU, where GetParam() = (test_max_int8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_one_input_OCV_CPU, where GetParam() = (test_max_one_input, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_two_inputs_OCV_CPU, where GetParam() = (test_max_two_inputs, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_uint16_OCV_CPU, where GetParam() = (test_max_uint16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_uint32_OCV_CPU, where GetParam() = (test_max_uint32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_uint64_OCV_CPU, where GetParam() = (test_max_uint64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_max_uint8_OCV_CPU, where GetParam() = (test_max_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_1d_default_OCV_CPU, where GetParam() = (test_maxpool_1d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_ceil_OCV_CPU, where GetParam() = (test_maxpool_2d_ceil, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_default_OCV_CPU, where GetParam() = (test_maxpool_2d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_dilations_OCV_CPU, where GetParam() = (test_maxpool_2d_dilations, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_pads_OCV_CPU, where GetParam() = (test_maxpool_2d_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_precomputed_pads_OCV_CPU, where GetParam() = (test_maxpool_2d_precomputed_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_precomputed_same_upper_OCV_CPU, where GetParam() = (test_maxpool_2d_precomputed_same_upper, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_precomputed_strides_OCV_CPU, where GetParam() = (test_maxpool_2d_precomputed_strides, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_same_lower_OCV_CPU, where GetParam() = (test_maxpool_2d_same_lower, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_same_upper_OCV_CPU, where GetParam() = (test_maxpool_2d_same_upper, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_strides_OCV_CPU, where GetParam() = (test_maxpool_2d_strides, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_2d_uint8_OCV_CPU, where GetParam() = (test_maxpool_2d_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_3d_default_OCV_CPU, where GetParam() = (test_maxpool_3d_default, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_with_argmax_2d_precomputed_pads_OCV_CPU, where GetParam() = (test_maxpool_with_argmax_2d_precomputed_pads, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxpool_with_argmax_2d_precomputed_strides_OCV_CPU, where GetParam() = (test_maxpool_with_argmax_2d_precomputed_strides, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxunpool_export_with_output_shape_OCV_CPU, where GetParam() = (test_maxunpool_export_with_output_shape, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_maxunpool_export_without_output_shape_OCV_CPU, where GetParam() = (test_maxunpool_export_without_output_shape, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mean_example_OCV_CPU, where GetParam() = (test_mean_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mean_one_input_OCV_CPU, where GetParam() = (test_mean_one_input, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mean_two_inputs_OCV_CPU, where GetParam() = (test_mean_two_inputs, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_example_OCV_CPU, where GetParam() = (test_min_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_float16_OCV_CPU, where GetParam() = (test_min_float16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_float32_OCV_CPU, where GetParam() = (test_min_float32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_float64_OCV_CPU, where GetParam() = (test_min_float64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_int16_OCV_CPU, where GetParam() = (test_min_int16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_int32_OCV_CPU, where GetParam() = (test_min_int32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_int64_OCV_CPU, where GetParam() = (test_min_int64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_int8_OCV_CPU, where GetParam() = (test_min_int8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_one_input_OCV_CPU, where GetParam() = (test_min_one_input, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_two_inputs_OCV_CPU, where GetParam() = (test_min_two_inputs, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_uint16_OCV_CPU, where GetParam() = (test_min_uint16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_uint32_OCV_CPU, where GetParam() = (test_min_uint32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_uint64_OCV_CPU, where GetParam() = (test_min_uint64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_min_uint8_OCV_CPU, where GetParam() = (test_min_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mish_OCV_CPU, where GetParam() = (test_mish, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mish_expanded_OCV_CPU, where GetParam() = (test_mish_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_broadcast_OCV_CPU, where GetParam() = (test_mod_broadcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_int64_fmod_OCV_CPU, where GetParam() = (test_mod_int64_fmod, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_float16_OCV_CPU, where GetParam() = (test_mod_mixed_sign_float16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_float32_OCV_CPU, where GetParam() = (test_mod_mixed_sign_float32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_float64_OCV_CPU, where GetParam() = (test_mod_mixed_sign_float64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_int16_OCV_CPU, where GetParam() = (test_mod_mixed_sign_int16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_int32_OCV_CPU, where GetParam() = (test_mod_mixed_sign_int32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_int64_OCV_CPU, where GetParam() = (test_mod_mixed_sign_int64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_mixed_sign_int8_OCV_CPU, where GetParam() = (test_mod_mixed_sign_int8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_uint16_OCV_CPU, where GetParam() = (test_mod_uint16, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_uint32_OCV_CPU, where GetParam() = (test_mod_uint32, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_uint64_OCV_CPU, where GetParam() = (test_mod_uint64, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mod_uint8_OCV_CPU, where GetParam() = (test_mod_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_momentum_OCV_CPU, where GetParam() = (test_momentum, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_momentum_multiple_OCV_CPU, where GetParam() = (test_momentum_multiple, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mul_OCV_CPU, where GetParam() = (test_mul, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mul_bcast_OCV_CPU, where GetParam() = (test_mul_bcast, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mul_example_OCV_CPU, where GetParam() = (test_mul_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mul_uint8_OCV_CPU, where GetParam() = (test_mul_uint8, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mvn_OCV_CPU, where GetParam() = (test_mvn, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_mvn_expanded_OCV_CPU, where GetParam() = (test_mvn_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_neg_OCV_CPU, where GetParam() = (test_neg, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_neg_example_OCV_CPU, where GetParam() = (test_neg_example, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nesterov_momentum_OCV_CPU, where GetParam() = (test_nesterov_momentum, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NC_OCV_CPU, where GetParam() = (test_nllloss_NC, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NC_expanded_OCV_CPU, where GetParam() = (test_nllloss_NC_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_OCV_CPU, where GetParam() = (test_nllloss_NCd1, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_mean_weight_negative_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1_mean_weight_negative_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_mean_weight_negative_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1_mean_weight_negative_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_weight_OCV_CPU, where GetParam() = (test_nllloss_NCd1_weight, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_weight_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1_weight_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_weight_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1_weight_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1_weight_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1_weight_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_no_weight_reduction_mean_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_no_weight_reduction_mean_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_no_weight_reduction_mean_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_no_weight_reduction_mean_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_reduction_mean_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_reduction_mean, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_reduction_mean_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_reduction_mean_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_reduction_sum_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_reduction_sum, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_reduction_sum_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_reduction_sum_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_mean_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_mean, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_mean_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_mean_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_sum_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_sum, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_sum_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_sum_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_sum_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_sum_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2_with_weight_reduction_sum_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2_with_weight_reduction_sum_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2d3_none_no_weight_negative_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2d3_none_no_weight_negative_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2d3_none_no_weight_negative_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2d3_none_no_weight_negative_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2d3_sum_weight_high_ii_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2d3_sum_weight_high_ii, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2d3_sum_weight_high_ii_expanded_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2d3_sum_weight_high_ii_expanded, OCV/CPU)` | PASS |
| `Test_ONNX_conformance.Layer_Test/test_nllloss_NCd1d2d3d4d5_mean_weight_OCV_CPU, where GetParam() = (test_nllloss_NCd1d2d3d4d5_mean_weight, OCV/CPU)` | PASS |
