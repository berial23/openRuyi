# opencv_test_objdetect · 1–230

[Back to the test item](../riscv64-commands-and-output.md#on-10)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/bin/opencv_test_objdetect
```

230 passed.

| Case | Result |
|---|---|
| <code>Objdetect_QRCode_Encode_Decode.regression</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode.regression_issue22029</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode.auto_version_pick</code> | PASS |
| <code>Objdetect_QRCode_Encode_Kanji.regression</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode_Structured_Append.regression</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode_Long_Text.regression_issue27183</code> | PASS |
| <code>Objdetect_QRCode_decodeMulti.decode_regression_16491</code> | PASS |
| <code>Objdetect_QRCode_detect.detect_regression_20882</code> | PASS |
| <code>Objdetect_QRCode_detect.detect_regression_21287</code> | PASS |
| <code>Objdetect_QRCode_detect.detect_regression_24450</code> | PASS |
| <code>Objdetect_QRCode_detect.detect_regression_22892</code> | PASS |
| <code>Objdetect_QRCode_detect.detect_regression_27783</code> | PASS |
| <code>Objdetect_QRCode_basic.not_found_qrcode</code> | PASS |
| <code>Objdetect_QRCode_detect_flipped.regression_23249</code> | PASS |
| <code>Objdetect_QRCode_decode.decode_regression_21929</code> | PASS |
| <code>Objdetect_QRCode_decode.decode_regression_version_25</code> | PASS |
| <code>Objdetect_QRCode_decode.decode_alphanumeric_out_of_range</code> | PASS |
| <code>Objdetect_QRCode_decode.unsupported_mode_returns_empty</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecode.utf8_output</code> | PASS |
| <code>CV_mccRunCCheckerDetectorBasic.accuracy_SG140</code> | PASS |
| <code>CV_mccRunCCheckerDetectorBasic.accuracy_MCC24</code> | PASS |
| <code>CV_mccRunCCheckerDetectorBasic.accuracy_VINYL18</code> | PASS |
| <code>CV_mccRunCCheckerDetectorBasic.default_chart_type</code> | PASS |
| <code>Objdetect_face_detection.regression</code> | PASS |
| <code>Objdetect_face_recognition.regression</code> | PASS |
| <code>Calib3d_ChessboardSubPixDetector.accuracy</code> | PASS |
| <code>Calib3d_CornerSubPix.regression_7204</code> | PASS |
| <code>Calib3d_ChessboardDetector.badarg</code> | PASS |
| <code>Calib3d_ChessboardDetector.drawChessboardCorners_badarg</code> | PASS |
| <code>Calib3d_ChessboardDetector.accuracy</code> | PASS |
| <code>Calib3d_ChessboardDetector2.accuracy</code> | PASS |
| <code>Calib3d_ChessboardDetector3.accuracy</code> | PASS |
| <code>Calib3d_CirclesPatternDetector.accuracy</code> | PASS |
| <code>Calib3d_AsymmetricCirclesPatternDetector.accuracy</code> | PASS |
| <code>Calib3d_AsymmetricCirclesPatternDetector.regression_18713</code> | PASS |
| <code>Calib3d_AsymmetricCirclesPatternDetector.regression_19498</code> | PASS |
| <code>Calib3d_AsymmetricCirclesPatternDetectorWithClustering.accuracy</code> | PASS |
| <code>Calib3d_ChessboardWithMarkers.regression_25806_white</code> | PASS |
| <code>Calib3d_ChessboardWithMarkers.regression_25806_black</code> | PASS |
| <code>Calib3d_CirclesPatternDetectorWithClustering.accuracy</code> | PASS |
| <code>Calib3d_RotatedCirclesPatternDetector.issue_24964</code> | PASS |
| <code>Calib3d_CornerOrdering.issue_26830</code> | PASS |
| <code>Calib3d_CheckChessboard.accuracy</code> | PASS |
| <code>CV_CharucoDetection.accuracy</code> | PASS |
| <code>CV_CharucoDetection.accuracy_legacyPattern</code> | PASS |
| <code>CV_CharucoPoseEstimation.accuracy</code> | PASS |
| <code>CV_CharucoPoseEstimation.accuracy_legacyPattern</code> | PASS |
| <code>CV_CharucoDiamondDetection.accuracy</code> | PASS |
| <code>CV_CharucoBoardCreation.accuracy</code> | PASS |
| <code>Charuco.testCharucoCornersCollinear_true</code> | PASS |
| <code>Charuco.testCharucoCornersCollinear_false</code> | PASS |
| <code>Charuco.testBoardSubpixelCoords</code> | PASS |
| <code>Charuco.issue_14014</code> | PASS |
| <code>Charuco.testmatchImagePoints</code> | PASS |
| <code>Charuco.detectDiamondsClearsOutputsWithLessThanFourMarkers</code> | PASS |
| <code>Charuco.testSeveralBoardsWithCustomIds</code> | PASS |
| <code>CV_ArucoBoardPose.accuracy</code> | PASS |
| <code>CV_ArucoBoardPose.CheckNegativeZ</code> | PASS |
| <code>CV_Aruco3BoardPose.accuracy</code> | PASS |
| <code>CV_ArucoRefine.accuracy</code> | PASS |
| <code>CV_Aruco3Refine.accuracy</code> | PASS |
| <code>CV_ArucoRefineValidBitIdThreshold.strictThresholdKeepsMarkerRejected</code> | PASS |
| <code>CV_ArucoRefineValidBitIdThreshold.relaxedThresholdRecoversMarker</code> | PASS |
| <code>CV_ArucoGenerateBoard.regression_1226</code> | PASS |
| <code>CV_ArucoDictionary.extendDictionary</code> | PASS |
| <code>CV_ArucoDictionary.getDistanceToIdCellPixelRatio</code> | PASS |
| <code>CV_ArucoDictionary.getDistanceToIdCellPixelRatioPartialByte</code> | PASS |
| <code>CV_ArucoDictionary.identifyBitMask</code> | PASS |
| <code>CV_ArucoBoardGenerateImage_RotationTest.HandlesRotatedMarkersWithoutBoundingBoxError</code> | PASS |
| <code>BarcodeDetector_base.invalid</code> | PASS |
| <code>BarcodeDetector_parameters.regression</code> | PASS |
| <code>BarcodeDetector_parameters.invalid</code> | PASS |
| <code>BarcodeDetector_super_resolution.accuracy</code> | PASS |
| <code>CV_InvertedArucoDetectionPerspective.algorithmic</code> | PASS |
| <code>CV_AprilTagDetectionPerspective.algorithmic</code> | PASS |
| <code>CV_Aruco3DetectionPerspective.algorithmic</code> | PASS |
| <code>CV_ArucoDetectionSimple.algorithmic</code> | PASS |
| <code>CV_ArucoDetectionPerspective.algorithmic</code> | PASS |
| <code>CV_ArucoDetectionMarkerSize.algorithmic</code> | PASS |
| <code>CV_ArucoBitCorrection.algorithmic</code> | PASS |
| <code>CV_ArucoDetectionConfidence.algorithmic</code> | PASS |
| <code>CV_InvertedArucoDetectionConfidence.algorithmic</code> | PASS |
| <code>CV_InvertedFlagArucoDetectionConfidence.algorithmic</code> | PASS |
| <code>CV_ArucoDetectionThreshold.algorithmic</code> | PASS |
| <code>CV_InvertedArucoDetectionThreshold.algorithmic</code> | PASS |
| <code>CV_ArucoDetectMarkers.regression_3192</code> | PASS |
| <code>CV_ArucoDetectMarkers.regression_2492</code> | PASS |
| <code>CV_ArucoDetectMarkers.regression_contour_24220</code> | PASS |
| <code>CV_ArucoDetectMarkers.regression_26922</code> | PASS |
| <code>CV_ArucoMultiDict.setGetDictionaries</code> | PASS |
| <code>CV_ArucoMultiDict.noDict</code> | PASS |
| <code>CV_ArucoMultiDict.multiMarkerDetection</code> | PASS |
| <code>CV_ArucoMultiDict.multiMarkerDoubleDetection</code> | PASS |
| <code>CV_ArucoMultiDict.serialization</code> | PASS |
| <code>ArucoDictionary.getByteListFromBits_invalid</code> | PASS |
| <code>CV_ArucoTutorial.can_find_singlemarkersoriginal</code> | PASS |
| <code>CV_ArucoTutorial.can_find_gboriginal</code> | PASS |
| <code>CV_ArucoTutorial.can_find_choriginal</code> | PASS |
| <code>CV_ArucoTutorial.can_find_chocclusion</code> | PASS |
| <code>CV_ArucoTutorial.can_find_diamondmarkers</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/0, where GetParam() = "version1_mode1.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/1, where GetParam() = "version1_mode2.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/2, where GetParam() = "version1_mode4.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/3, where GetParam() = "version2_mode1.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/4, where GetParam() = "version2_mode2.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/5, where GetParam() = "version2_mode4.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/6, where GetParam() = "version3_mode2.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/7, where GetParam() = "version3_mode4.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode.regression/8, where GetParam() = "version4_mode4.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_ECI.regression/0, where GetParam() = "version1_mode7.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_ECI.regression/1, where GetParam() = "version2_mode7.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_ECI.regression/2, where GetParam() = "version3_mode7.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_ECI.regression/3, where GetParam() = "version4_mode7.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_ECI.regression/4, where GetParam() = "version5_mode7.png"</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/0, where GetParam() = QRCodeEncoder::EncodeMode::MODE_NUMERIC</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/1, where GetParam() = QRCodeEncoder::EncodeMode::MODE_ALPHANUMERIC</code> | PASS |
| <code>Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/2, where GetParam() = QRCodeEncoder::EncodeMode::MODE_BYTE</code> | PASS |
| <code>Objdetect_QRCode_decoding.error_correction/0, where GetParam() = ("err_correct_1M.png", "New")</code> | PASS |
| <code>Objdetect_QRCode_decoding.error_correction/1, where GetParam() = ("err_correct_2L.png", "Version 2 QR Code Test Image")</code> | PASS |
| <code>Objdetect_QRCode.regression/0, where GetParam() = "version_1_down.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/1, where GetParam() = "version_1_left.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/2, where GetParam() = "version_1_right.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/3, where GetParam() = "version_1_up.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/4, where GetParam() = "version_1_top.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/5, where GetParam() = "version_2_down.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/6, where GetParam() = "version_2_left.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/7, where GetParam() = "version_2_right.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/8, where GetParam() = "version_2_up.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/9, where GetParam() = "version_2_top.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/10, where GetParam() = "version_3_down.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/11, where GetParam() = "version_3_left.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/12, where GetParam() = "version_3_right.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/13, where GetParam() = "version_3_up.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/14, where GetParam() = "version_3_top.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/15, where GetParam() = "version_4_down.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/16, where GetParam() = "version_4_left.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/17, where GetParam() = "version_4_right.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/18, where GetParam() = "version_4_up.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/19, where GetParam() = "version_4_top.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/20, where GetParam() = "version_5_down.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/21, where GetParam() = "version_5_left.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/22, where GetParam() = "version_5_up.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/23, where GetParam() = "version_5_top.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/24, where GetParam() = "russian.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/25, where GetParam() = "kanji.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/26, where GetParam() = "link_github_ocv.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/27, where GetParam() = "link_ocv.jpg"</code> | PASS |
| <code>Objdetect_QRCode.regression/28, where GetParam() = "link_wiki_cv.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Close.regression/0, where GetParam() = "close_1.png"</code> | PASS |
| <code>Objdetect_QRCode_Close.regression/1, where GetParam() = "close_2.png"</code> | PASS |
| <code>Objdetect_QRCode_Close.regression/2, where GetParam() = "close_3.png"</code> | PASS |
| <code>Objdetect_QRCode_Close.regression/3, where GetParam() = "close_4.png"</code> | PASS |
| <code>Objdetect_QRCode_Monitor.regression/0, where GetParam() = "monitor_1.png"</code> | PASS |
| <code>Objdetect_QRCode_Monitor.regression/1, where GetParam() = "monitor_2.png"</code> | PASS |
| <code>Objdetect_QRCode_Monitor.regression/2, where GetParam() = "monitor_3.png"</code> | PASS |
| <code>Objdetect_QRCode_Monitor.regression/3, where GetParam() = "monitor_4.png"</code> | PASS |
| <code>Objdetect_QRCode_Monitor.regression/4, where GetParam() = "monitor_5.png"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/0, where GetParam() = "curved_1.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/1, where GetParam() = "curved_2.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/2, where GetParam() = "curved_3.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/3, where GetParam() = "curved_5.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/4, where GetParam() = "curved_7.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Curved.regression/5, where GetParam() = "curved_8.jpg"</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/0, where GetParam() = ("2_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/1, where GetParam() = ("2_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/2, where GetParam() = ("3_close_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/3, where GetParam() = ("3_close_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/4, where GetParam() = ("3_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/5, where GetParam() = ("3_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/6, where GetParam() = ("4_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/7, where GetParam() = ("4_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/8, where GetParam() = ("5_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/9, where GetParam() = ("5_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/10, where GetParam() = ("6_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/11, where GetParam() = ("6_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/12, where GetParam() = ("7_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/13, where GetParam() = ("7_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/14, where GetParam() = ("8_close_qrcodes.png", "contours_based")</code> | PASS |
| <code>Objdetect_QRCode_Multi.regression/15, where GetParam() = ("8_close_qrcodes.png", "aruco_based")</code> | PASS |
| <code>Objdetect_QRCode_detectMulti.detect_regression_16961/0, where GetParam() = "contours_based"</code> | PASS |
| <code>Objdetect_QRCode_detectMulti.detect_regression_16961/1, where GetParam() = "aruco_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/0, where GetParam() = "contours_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/1, where GetParam() = "aruco_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/0, where GetParam() = "contours_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/1, where GetParam() = "aruco_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/0, where GetParam() = "contours_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/1, where GetParam() = "aruco_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/0, where GetParam() = "contours_based"</code> | PASS |
| <code>Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/1, where GetParam() = "aruco_based"</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Symmetric.synthetic/0, where GetParam() = 4x4</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Symmetric.synthetic/1, where GetParam() = 6x5</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Symmetric.synthetic/2, where GetParam() = 8x6</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Symmetric.synthetic/3, where GetParam() = 10x8</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/0, where GetParam() = 4x6</code> | PASS |
| <code>Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/1, where GetParam() = 5x8</code> | PASS |
| <code>CharucoDraw.testDrawDetected/0, where GetParam() = 32</code> | PASS |
| <code>CharucoDraw.testDrawDetected/1, where GetParam() = 33</code> | PASS |
| <code>CharucoDraw.testDrawDetected/2, where GetParam() = 34</code> | PASS |
| <code>CharucoDraw.testDrawDetected/3, where GetParam() = 35</code> | PASS |
| <code>CharucoDraw.testDrawDetected/4, where GetParam() = 36</code> | PASS |
| <code>CharucoDraw.testDrawDetected/5, where GetParam() = 37</code> | PASS |
| <code>CharucoDraw.testDrawDetected/6, where GetParam() = 38</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/0, where GetParam() = 3x2</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/1, where GetParam() = 3x2</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/2, where GetParam() = 6x2</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/3, where GetParam() = 2x6</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/4, where GetParam() = 3x4</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/5, where GetParam() = 4x3</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/6, where GetParam() = 7x3</code> | PASS |
| <code>CharucoBoard.testWrongSizeDetection/7, where GetParam() = 3x7</code> | PASS |
| <code>CharucoBoardGenerate.issue_24806/0, where GetParam() = (7x4, 13, 400x300, 24)</code> | PASS |
| <code>CharucoBoardGenerate.issue_24806/1, where GetParam() = (12x2, 13, 200x150, 1)</code> | PASS |
| <code>CharucoBoardGenerate.issue_24806/2, where GetParam() = (12x2, 13.1, 400x300, 1)</code> | PASS |
| <code>BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"</code> | PASS |
| <code>BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"</code> | PASS |
| <code>BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"</code> | PASS |
| <code>BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)</code> | PASS |
| <code>BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)</code> | PASS |
| <code>CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0</code> | PASS |
| <code>CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1</code> | PASS |
| <code>CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2</code> | PASS |
| <code>CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3</code> | PASS |
