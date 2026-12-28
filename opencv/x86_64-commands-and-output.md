# opencv · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With the switch on, `-DBUILD_TESTS=ON` builds the 16 `opencv_test_*` programs and `-DINSTALL_TESTS=ON` installs them.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed | Timed out | Incomplete |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – | – | – |
| x86_64 | 1 (on) | 16 | 46,934 | 46,878 | 0 | 56 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – | – | – |
| riscv64 | 1 (on) | 16 | 24,614 | 24,552 | 0 | 59 | 1 | 2 |

On x86_64, 14 programs passed and 2 failed. On riscv64, 10 passed, 5 failed and 1 timed out.

Both architectures reported 15 image codec failures and 41 video I/O failures. On riscv64, three ONNX conversions also failed, the core suite timed out, and the image processing and stereo suites aborted.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "DISPLAY": ":99",
    "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata",
    "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples"
  }
}
```

</details>

<a id="on-1"></a>

## 1. opencv_test_calib · 51 passed

Camera calibration.

```sh
/usr/bin/opencv_test_calib
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 51 tests from 19 test cases.
[----------] Global test environment set-up.
[----------] 1 test from multiview_calibration
[ RUN      ] multiview_calibration.accuracy
[       OK ] multiview_calibration.accuracy (291 ms)
[----------] 1 test from multiview_calibration (291 ms total)

[----------] 4 tests from MultiViewTest
[ RUN      ] MultiViewTest.OneLine
[       OK ] MultiViewTest.OneLine (996 ms)
[ RUN      ] MultiViewTest.OneLineInitialGuess
[       OK ] MultiViewTest.OneLineInitialGuess (1482 ms)
[ RUN      ] MultiViewTest.CamsToFloor
[       OK ] MultiViewTest.CamsToFloor (2005 ms)
[ RUN      ] MultiViewTest.Hetero
[       OK ] MultiViewTest.Hetero (7627 ms)
[----------] 4 tests from MultiViewTest (12111 ms total)

[----------] 2 tests from RegisterCamerasTest
[ RUN      ] RegisterCamerasTest.hetero1
[       OK ] RegisterCamerasTest.hetero1 (13089 ms)
[ RUN      ] RegisterCamerasTest.hetero2
[       OK ] RegisterCamerasTest.hetero2 (12569 ms)
[----------] 2 tests from RegisterCamerasTest (25658 ms total)

[----------] 16 tests from fisheyeTest
[ RUN      ] fisheyeTest.CalibrationIsInvariantToPointLayout
[       OK ] fisheyeTest.CalibrationIsInvariantToPointLayout (15 ms)
[ RUN      ] fisheyeTest.CalibrationHandlesTranslatedObjectPoints
[       OK ] fisheyeTest.CalibrationHandlesTranslatedObjectPoints (1 ms)
[ RUN      ] fisheyeTest.CalibrationRefinesNearCollinearView
[       OK ] fisheyeTest.CalibrationRefinesNearCollinearView (14 ms)
[ RUN      ] fisheyeTest.CalibrationCheckCondRejectsNearCollinearView
[       OK ] fisheyeTest.CalibrationCheckCondRejectsNearCollinearView (4 ms)
[ RUN      ] fisheyeTest.Calibration
[       OK ] fisheyeTest.Calibration (348 ms)
[ RUN      ] fisheyeTest.CalibrationWithFixedFocalLength
[       OK ] fisheyeTest.CalibrationWithFixedFocalLength (278 ms)
[ RUN      ] fisheyeTest.Homography
[       OK ] fisheyeTest.Homography (2 ms)
[ RUN      ] fisheyeTest.InitExtrinsicsIgnoresPointsThatCannotBeUndistorted
[       OK ] fisheyeTest.InitExtrinsicsIgnoresPointsThatCannotBeUndistorted (0 ms)
[ RUN      ] fisheyeTest.EstimateUncertainties
[       OK ] fisheyeTest.EstimateUncertainties (410 ms)
[ RUN      ] fisheyeTest.stereoCalibrate
[       OK ] fisheyeTest.stereoCalibrate (1373 ms)
[ RUN      ] fisheyeTest.stereoCalibrateFixIntrinsic
[       OK ] fisheyeTest.stereoCalibrateFixIntrinsic (574 ms)
[ RUN      ] fisheyeTest.CalibrationWithDifferentPointsNumber
[       OK ] fisheyeTest.CalibrationWithDifferentPointsNumber (3 ms)
[ RUN      ] fisheyeTest.NormalMatrixSingularity
[       OK ] fisheyeTest.NormalMatrixSingularity (0 ms)
[ RUN      ] fisheyeTest.stereoCalibrateWithPerViewTransformations
[       OK ] fisheyeTest.stereoCalibrateWithPerViewTransformations (1254 ms)
[ RUN      ] fisheyeTest.multiview_calibration
[       OK ] fisheyeTest.multiview_calibration (3490 ms)
[ RUN      ] fisheyeTest.cameraRegistrationWithPerViewTransformations
[       OK ] fisheyeTest.cameraRegistrationWithPerViewTransformations (1278 ms)
[----------] 16 tests from fisheyeTest (9049 ms total)

[----------] 1 test from cameraCalibrationTiltTest
[ RUN      ] cameraCalibrationTiltTest.calibrateCamera
[       OK ] cameraCalibrationTiltTest.calibrateCamera (513 ms)
[----------] 1 test from cameraCalibrationTiltTest (513 ms total)

[----------] 4 tests from Calib3d_CalibrateCamera_CPP
[ RUN      ] Calib3d_CalibrateCamera_CPP.badarg
[       OK ] Calib3d_CalibrateCamera_CPP.badarg (9 ms)
[ RUN      ] Calib3d_CalibrateCamera_CPP.accuracy_on_artificial_data
[       OK ] Calib3d_CalibrateCamera_CPP.accuracy_on_artificial_data (4009 ms)
[ RUN      ] Calib3d_CalibrateCamera_CPP.regression
[       OK ] Calib3d_CalibrateCamera_CPP.regression (2029 ms)
[ RUN      ] Calib3d_CalibrateCamera_CPP.nonContinuousPointVectors
[       OK ] Calib3d_CalibrateCamera_CPP.nonContinuousPointVectors (19 ms)
[----------] 4 tests from Calib3d_CalibrateCamera_CPP (6066 ms total)

[----------] 1 test from Calib3d_Rodrigues_CPP
[ RUN      ] Calib3d_Rodrigues_CPP.badarg
[       OK ] Calib3d_Rodrigues_CPP.badarg (0 ms)
[----------] 1 test from Calib3d_Rodrigues_CPP (0 ms total)

[----------] 1 test from Calib3d_ProjectPoints_CPP
[ RUN      ] Calib3d_ProjectPoints_CPP.badarg
[       OK ] Calib3d_ProjectPoints_CPP.badarg (0 ms)
[----------] 1 test from Calib3d_ProjectPoints_CPP (0 ms total)

[----------] 1 test from Calib3d_CameraRegistration_CPP
[ RUN      ] Calib3d_CameraRegistration_CPP.regression
[       OK ] Calib3d_CameraRegistration_CPP.regression (428 ms)
[----------] 1 test from Calib3d_CameraRegistration_CPP (428 ms total)

[----------] 2 tests from Calib3d_StereoCalibrate_CPP
[ RUN      ] Calib3d_StereoCalibrate_CPP.regression
[       OK ] Calib3d_StereoCalibrate_CPP.regression (433 ms)
[ RUN      ] Calib3d_StereoCalibrate_CPP.extended
[       OK ] Calib3d_StereoCalibrate_CPP.extended (46 ms)
[----------] 2 tests from Calib3d_StereoCalibrate_CPP (479 ms total)

[----------] 1 test from Calib3d_MultiviewCalibrate_CPP
[ RUN      ] Calib3d_MultiviewCalibrate_CPP.regression
[       OK ] Calib3d_MultiviewCalibrate_CPP.regression (412 ms)
[----------] 1 test from Calib3d_MultiviewCalibrate_CPP (412 ms total)

[----------] 2 tests from Calib_StereoCalibrate
[ RUN      ] Calib_StereoCalibrate.regression_22421
[       OK ] Calib_StereoCalibrate.regression_22421 (34 ms)
[ RUN      ] Calib_StereoCalibrate.float64Points
[       OK ] Calib_StereoCalibrate.float64Points (4 ms)
[----------] 2 tests from Calib_StereoCalibrate (39 ms total)

[----------] 4 tests from Calib_CalibrateCamera
[ RUN      ] Calib_CalibrateCamera.size4DistortionCoeffs
[       OK ] Calib_CalibrateCamera.size4DistortionCoeffs (14 ms)
[ RUN      ] Calib_CalibrateCamera.float64Points
[       OK ] Calib_CalibrateCamera.float64Points (12 ms)
[ RUN      ] Calib_CalibrateCamera.dims3PointArrays
[       OK ] Calib_CalibrateCamera.dims3PointArrays (9 ms)
[ RUN      ] Calib_CalibrateCamera.deterministic_across_threads
[       OK ] Calib_CalibrateCamera.deterministic_across_threads (12875 ms)
[----------] 4 tests from Calib_CalibrateCamera (12910 ms total)

[----------] 1 test from Calib_CalibrateCameraRO
[ RUN      ] Calib_CalibrateCameraRO.float64Points
[       OK ] Calib_CalibrateCameraRO.float64Points (4605 ms)
[----------] 1 test from Calib_CalibrateCameraRO (4605 ms total)

[----------] 1 test from Calib_InitCameraMatrix2D
[ RUN      ] Calib_InitCameraMatrix2D.float64Points
[       OK ] Calib_InitCameraMatrix2D.float64Points (1 ms)
[----------] 1 test from Calib_InitCameraMatrix2D (1 ms total)

[----------] 1 test from Calib_RegisterCameras
[ RUN      ] Calib_RegisterCameras.float64Points
[       OK ] Calib_RegisterCameras.float64Points (5 ms)
[----------] 1 test from Calib_RegisterCameras (5 ms total)

[----------] 4 tests from Calib3d_CalibrateHandEye
[ RUN      ] Calib3d_CalibrateHandEye.regression_eye_in_hand

Method Tsai:
Max rvec error: 1.72228e-15, Mean rvec error: 4.56087e-16, Std rvec error: 3.27759e-16
Max tvec error: 5.26978e-15, Mean tvec error: 1.21856e-15, Std tvec error: 6.68616e-16
Method (noise) Tsai:
Max rvec error: 0.00809123, Mean rvec error: 0.00303171, Std rvec error: 0.0014869
Max tvec error: 0.0504282, Mean tvec error: 0.0129911, Std tvec error: 0.00778294

Method Park:
Max rvec error: 2.39972e-15, Mean rvec error: 5.69186e-16, Std rvec error: 3.90786e-16
Max tvec error: 3.65227e-14, Mean tvec error: 3.78562e-15, Std tvec error: 6.10289e-15
Method (noise) Park:
Max rvec error: 0.00816913, Mean rvec error: 0.0030271, Std rvec error: 0.00148328
Max tvec error: 0.053842, Mean tvec error: 0.0126138, Std tvec error: 0.0076798

Method Horaud:
Max rvec error: 1.70234e-15, Mean rvec error: 4.75917e-16, Std rvec error: 3.44134e-16
Max tvec error: 3.83027e-15, Mean tvec error: 1.20199e-15, Std tvec error: 6.61919e-16
Method (noise) Horaud:
Max rvec error: 0.00819348, Mean rvec error: 0.00302653, Std rvec error: 0.00148137
Max tvec error: 0.0538068, Mean tvec error: 0.0126171, Std tvec error: 0.00767777

Method Andreff:
Max rvec error: 7.97712e-15, Mean rvec error: 9.89508e-16, Std rvec error: 1.03303e-15
Max tvec error: 8.32714e-15, Mean tvec error: 1.85321e-15, Std tvec error: 1.11727e-15
Method (noise) Andreff:
Max rvec error: 0.00798341, Mean rvec error: 0.00270896, Std rvec error: 0.0012459
Max tvec error: 0.0488079, Mean tvec error: 0.0131569, Std tvec error: 0.00787503

Method Daniilidis:
Max rvec error: 1.47566e-15, Mean rvec error: 4.49284e-16, Std rvec error: 2.95921e-16
Max tvec error: 3.43452e-15, Mean tvec error: 1.05706e-15, Std tvec error: 6.03893e-16
Method (noise) Daniilidis:
Max rvec error: 0.00729373, Mean rvec error: 0.00282738, Std rvec error: 0.00132308
Max tvec error: 0.0460099, Mean tvec error: 0.0126107, Std tvec error: 0.0072734
[       OK ] Calib3d_CalibrateHandEye.regression_eye_in_hand (1088 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_eye_to_hand

Method Tsai:
Max rvec error: 1.69707e-15, Mean rvec error: 4.9546e-16, Std rvec error: 3.13539e-16
Max tvec error: 1.25887e-14, Mean tvec error: 2.45454e-15, Std tvec error: 1.53987e-15
Method (noise) Tsai:
Max rvec error: 0.010882, Mean rvec error: 0.00341948, Std rvec error: 0.00163417
Max tvec error: 0.0684472, Mean tvec error: 0.0166683, Std tvec error: 0.0102411

Method Park:
Max rvec error: 2.6336e-15, Mean rvec error: 5.99839e-16, Std rvec error: 4.25999e-16
Max tvec error: 3.28566e-14, Mean tvec error: 5.65772e-15, Std tvec error: 5.56449e-15
Method (noise) Park:
Max rvec error: 0.0107451, Mean rvec error: 0.00343434, Std rvec error: 0.00164697
Max tvec error: 0.0572677, Mean tvec error: 0.0165802, Std tvec error: 0.00998904

Method Horaud:
Max rvec error: 1.69728e-15, Mean rvec error: 5.10215e-16, Std rvec error: 3.33577e-16
Max tvec error: 2.78257e-14, Mean tvec error: 3.05509e-15, Std tvec error: 3.68773e-15
Method (noise) Horaud:
Max rvec error: 0.0107447, Mean rvec error: 0.00343451, Std rvec error: 0.00164983
Max tvec error: 0.0572277, Mean tvec error: 0.0165813, Std tvec error: 0.0099992

Method Andreff:
Max rvec error: 1.01683e-14, Mean rvec error: 1.37783e-15, Std rvec error: 1.47546e-15
Max tvec error: 5.10084e-14, Mean tvec error: 5.25129e-15, Std tvec error: 6.45321e-15
Method (noise) Andreff:
Max rvec error: 0.00613841, Mean rvec error: 0.00277172, Std rvec error: 0.00119752
Max tvec error: 0.0546187, Mean tvec error: 0.0186135, Std tvec error: 0.00957502

Method Daniilidis:
Max rvec error: 2.9894e-15, Mean rvec error: 1.08652e-15, Std rvec error: 5.41631e-16
Max tvec error: 8.8261e-15, Mean tvec error: 2.76171e-15, Std tvec error: 1.53207e-15
Method (noise) Daniilidis:
Max rvec error: 0.00513476, Mean rvec error: 0.00239134, Std rvec error: 0.00100505
Max tvec error: 0.0351865, Mean tvec error: 0.0121831, Std tvec error: 0.00647153
[       OK ] Calib3d_CalibrateHandEye.regression_eye_to_hand (1096 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_17986
[       OK ] Calib3d_CalibrateHandEye.regression_17986 (406 ms)
[ RUN      ] Calib3d_CalibrateHandEye.regression_24871
[       OK ] Calib3d_CalibrateHandEye.regression_24871 (1 ms)
[----------] 4 tests from Calib3d_CalibrateHandEye (2591 ms total)

[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye
[ RUN      ] Calib3d_CalibrateRobotWorldHandEye.regression
[       OK ] Calib3d_CalibrateRobotWorldHandEye.regression (10 ms)
[----------] 1 test from Calib3d_CalibrateRobotWorldHandEye (10 ms total)

[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1 (3 ms)
[ RUN      ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308
[       OK ] Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2 (2 ms)
[----------] 3 tests from Fisheye/FisheyeExtrinsicRefinementScaleTest (8 ms total)

[----------] Global test environment tear-down
[==========] 51 tests from 19 test cases ran. (75177 ms total)
[  PASSED  ] 51 tests.
```

</details>

| Case | Result |
|---|---|
| `multiview_calibration.accuracy` | PASS |
| `MultiViewTest.OneLine` | PASS |
| `MultiViewTest.OneLineInitialGuess` | PASS |
| `MultiViewTest.CamsToFloor` | PASS |
| `MultiViewTest.Hetero` | PASS |
| `RegisterCamerasTest.hetero1` | PASS |
| `RegisterCamerasTest.hetero2` | PASS |
| `fisheyeTest.CalibrationIsInvariantToPointLayout` | PASS |
| `fisheyeTest.CalibrationHandlesTranslatedObjectPoints` | PASS |
| `fisheyeTest.CalibrationRefinesNearCollinearView` | PASS |
| `fisheyeTest.CalibrationCheckCondRejectsNearCollinearView` | PASS |
| `fisheyeTest.Calibration` | PASS |
| `fisheyeTest.CalibrationWithFixedFocalLength` | PASS |
| `fisheyeTest.Homography` | PASS |
| `fisheyeTest.InitExtrinsicsIgnoresPointsThatCannotBeUndistorted` | PASS |
| `fisheyeTest.EstimateUncertainties` | PASS |
| `fisheyeTest.stereoCalibrate` | PASS |
| `fisheyeTest.stereoCalibrateFixIntrinsic` | PASS |
| `fisheyeTest.CalibrationWithDifferentPointsNumber` | PASS |
| `fisheyeTest.NormalMatrixSingularity` | PASS |
| `fisheyeTest.stereoCalibrateWithPerViewTransformations` | PASS |
| `fisheyeTest.multiview_calibration` | PASS |
| `fisheyeTest.cameraRegistrationWithPerViewTransformations` | PASS |
| `cameraCalibrationTiltTest.calibrateCamera` | PASS |
| `Calib3d_CalibrateCamera_CPP.badarg` | PASS |
| `Calib3d_CalibrateCamera_CPP.accuracy_on_artificial_data` | PASS |
| `Calib3d_CalibrateCamera_CPP.regression` | PASS |
| `Calib3d_CalibrateCamera_CPP.nonContinuousPointVectors` | PASS |
| `Calib3d_Rodrigues_CPP.badarg` | PASS |
| `Calib3d_ProjectPoints_CPP.badarg` | PASS |
| `Calib3d_CameraRegistration_CPP.regression` | PASS |
| `Calib3d_StereoCalibrate_CPP.regression` | PASS |
| `Calib3d_StereoCalibrate_CPP.extended` | PASS |
| `Calib3d_MultiviewCalibrate_CPP.regression` | PASS |
| `Calib_StereoCalibrate.regression_22421` | PASS |
| `Calib_StereoCalibrate.float64Points` | PASS |
| `Calib_CalibrateCamera.size4DistortionCoeffs` | PASS |
| `Calib_CalibrateCamera.float64Points` | PASS |
| `Calib_CalibrateCamera.dims3PointArrays` | PASS |
| `Calib_CalibrateCamera.deterministic_across_threads` | PASS |
| `Calib_CalibrateCameraRO.float64Points` | PASS |
| `Calib_InitCameraMatrix2D.float64Points` | PASS |
| `Calib_RegisterCameras.float64Points` | PASS |
| `Calib3d_CalibrateHandEye.regression_eye_in_hand` | PASS |
| `Calib3d_CalibrateHandEye.regression_eye_to_hand` | PASS |
| `Calib3d_CalibrateHandEye.regression_17986` | PASS |
| `Calib3d_CalibrateHandEye.regression_24871` | PASS |
| `Calib3d_CalibrateRobotWorldHandEye.regression` | PASS |
| `Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1` | PASS |
| `Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07` | PASS |
| `Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308` | PASS |

<a id="on-2"></a>

## 2. opencv_test_core · 25,735 passed

Core arrays and arithmetic.

```sh
/usr/bin/opencv_test_core
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-2.log.gz)

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 25735 tests from 383 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Core_TLS
[ RUN      ] Core_TLS.HandleThreadTermination
[       OK ] Core_TLS.HandleThreadTermination (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_detachData
[       OK ] Core_TLS.AccumulatorHoldData_detachData (1 ms)
[ RUN      ] Core_TLS.AccumulatorHoldData_gather
[       OK ] Core_TLS.AccumulatorHoldData_gather (1 ms)
[----------] 3 tests from Core_TLS (3 ms total)

[----------] 18 tests from CommandLineParser
[ RUN      ] CommandLineParser.testFailure
[       OK ] CommandLineParser.testFailure (2 ms)
[ RUN      ] CommandLineParser.testHas_noValues
[       OK ] CommandLineParser.testHas_noValues (0 ms)
[ RUN      ] CommandLineParser.testHas_TrueValues
[       OK ] CommandLineParser.testHas_TrueValues (0 ms)
[ RUN      ] CommandLineParser.testHas_TrueValues1
[       OK ] CommandLineParser.testHas_TrueValues1 (0 ms)
[ RUN      ] CommandLineParser.testHas_FalseValues0
[       OK ] CommandLineParser.testHas_FalseValues0 (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_noArgs
[       OK ] CommandLineParser.testBoolOption_noArgs (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_noValues
[       OK ] CommandLineParser.testBoolOption_noValues (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_TrueValues
[       OK ] CommandLineParser.testBoolOption_TrueValues (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_FalseValues
[       OK ] CommandLineParser.testBoolOption_FalseValues (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_InvalidValue
[       OK ] CommandLineParser.testBoolOption_InvalidValue (0 ms)
[ RUN      ] CommandLineParser.testBoolOption_InvalidNumericValue
[       OK ] CommandLineParser.testBoolOption_InvalidNumericValue (0 ms)
[ RUN      ] CommandLineParser.testPositional_noArgs
[       OK ] CommandLineParser.testPositional_noArgs (0 ms)
[ RUN      ] CommandLineParser.testPositional_default
[       OK ] CommandLineParser.testPositional_default (0 ms)
[ RUN      ] CommandLineParser.testPositional_withFlagsBefore
[       OK ] CommandLineParser.testPositional_withFlagsBefore (0 ms)
[ RUN      ] CommandLineParser.testPositional_withFlagsAfter
[       OK ] CommandLineParser.testPositional_withFlagsAfter (0 ms)
[ RUN      ] CommandLineParser.testEmptyStringValue
[       OK ] CommandLineParser.testEmptyStringValue (0 ms)
[ RUN      ] CommandLineParser.positional_regression_5074_equal_sign
[       OK ] CommandLineParser.positional_regression_5074_equal_sign (0 ms)
[ RUN      ] CommandLineParser.testScalar
[       OK ] CommandLineParser.testScalar (0 ms)
[----------] 18 tests from CommandLineParser (2 ms total)

[----------] 1 test from AutoBuffer
[ RUN      ] AutoBuffer.allocate_test
[       OK ] AutoBuffer.allocate_test (0 ms)
[----------] 1 test from AutoBuffer (0 ms total)

[----------] 2 tests from Samples
[ RUN      ] Samples.findFile
[DEBUG:0@0.146] global samples.cpp:54 findFile cv::samples::findFile('HappyFish.jpg', false)

[... output omitted ...]

[ RUN      ] OCL_Arithm/ReduceAvg.Mat/159, where GetParam() = ((CV_64F, CV_64F), Channels(4), 1, true)
[       OK ] OCL_Arithm/ReduceAvg.Mat/159 (0 ms)
[----------] 160 tests from OCL_Arithm/ReduceAvg (17 ms total)

[----------] 4 tests from OCL_Arithm/BitwiseNoOclType
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/0, where GetParam() = (CV_16BF)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/1, where GetParam() = (CV_Bool)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/2, where GetParam() = (CV_8F_E4M3FN)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/BitwiseNoOclType.Accuracy/3, where GetParam() = (CV_8F_E4M3FNUZ)
[       OK ] OCL_Arithm/BitwiseNoOclType.Accuracy/3 (1 ms)
[----------] 4 tests from OCL_Arithm/BitwiseNoOclType (1 ms total)

[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0, where GetParam() = (CV_32U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/0 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1, where GetParam() = (CV_32U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/1 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2, where GetParam() = (CV_32U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/2 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3, where GetParam() = (CV_32U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/3 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/4, where GetParam() = (CV_64U, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/4 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/5, where GetParam() = (CV_64U, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/5 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/6, where GetParam() = (CV_64U, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/6 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/7, where GetParam() = (CV_64U, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/7 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/8, where GetParam() = (CV_64S, 2.5)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/8 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9, where GetParam() = (CV_64S, -1)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/9 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10, where GetParam() = (CV_64S, 1e+12)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/10 (0 ms)
[ RUN      ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11, where GetParam() = (CV_64S, 3)
[       OK ] OCL_Arithm/CompareScalarNewIntDepths.Accuracy/11 (0 ms)
[----------] 12 tests from OCL_Arithm/CompareScalarNewIntDepths (1 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 123 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 2 tests
[ SKIPSTAT ] TAG='verylong' skip 2 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 118 tests
[==========] 25735 tests from 383 test cases ran. (245029 ms total)
[  PASSED  ] 25735 tests.

  YOU HAVE 14 DISABLED TESTS

```

</details>

Case results · [1–1100](details/x86_64-on-2-cases-1.md) · [1101–2200](details/x86_64-on-2-cases-2.md) · [2201–3300](details/x86_64-on-2-cases-3.md) · [3301–4400](details/x86_64-on-2-cases-4.md) · [4401–5500](details/x86_64-on-2-cases-5.md) · [5501–6600](details/x86_64-on-2-cases-6.md) · [6601–7700](details/x86_64-on-2-cases-7.md) · [7701–8800](details/x86_64-on-2-cases-8.md) · [8801–9900](details/x86_64-on-2-cases-9.md) · [9901–11000](details/x86_64-on-2-cases-10.md) · [11001–12100](details/x86_64-on-2-cases-11.md) · [12101–13200](details/x86_64-on-2-cases-12.md) · [13201–14300](details/x86_64-on-2-cases-13.md) · [14301–15400](details/x86_64-on-2-cases-14.md) · [15401–16500](details/x86_64-on-2-cases-15.md) · [16501–17600](details/x86_64-on-2-cases-16.md) · [17601–18700](details/x86_64-on-2-cases-17.md) · [18701–19800](details/x86_64-on-2-cases-18.md) · [19801–20900](details/x86_64-on-2-cases-19.md) · [20901–22000](details/x86_64-on-2-cases-20.md) · [22001–23100](details/x86_64-on-2-cases-21.md) · [23101–24200](details/x86_64-on-2-cases-22.md) · [24201–25300](details/x86_64-on-2-cases-23.md) · [25301–25735](details/x86_64-on-2-cases-24.md)

<a id="on-3"></a>

## 3. opencv_test_dnn · 5,642 passed

Neural network operators.

```sh
/usr/bin/opencv_test_dnn
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-3.log.gz)

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong', 'dnn_skip_opencv_backend', 'dnn_skip_cpu', 'dnn_skip_cpu_fp16', 'dnn_skip_ocl', 'dnn_skip_ocl_fp16', 'dnn_skip_onnx_conformance', 'dnn_skip_parser'
[==========] Running 5642 tests from 176 test cases.
[----------] Global test environment set-up.
[----------] 17 tests from Tokenizer_BPE
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2_Tokens
[       OK ] Tokenizer_BPE.Tokenizer_GPT2_Tokens (230 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_LoadFromDirectory
[       OK ] Tokenizer_BPE.Tokenizer_LoadFromDirectory (262 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4
[       OK ] Tokenizer_BPE.Tokenizer_GPT4 (403 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit
[       OK ] Tokenizer_BPE.Tokenizer_GPT4_WhitespaceSplit (339 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_GPT2
31373 995 
长字符
[       OK ] Tokenizer_BPE.Tokenizer_GPT2 (130 ms)
[ RUN      ] Tokenizer_BPE.SimpleRepeated_GPT2
[       OK ] Tokenizer_BPE.SimpleRepeated_GPT2 (132 ms)
[ RUN      ] Tokenizer_BPE.CatastrophicallyRepetitive_GPT2
[       OK ] Tokenizer_BPE.CatastrophicallyRepetitive_GPT2 (1345 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_English
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_English (604 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_Chinese
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_Chinese (532 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_Code
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_Code (565 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_Numbers
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_Numbers (537 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_SpecialTokens
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_SpecialTokens (547 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Qwen2_5_Roundtrip
[       OK ] Tokenizer_BPE.Tokenizer_Qwen2_5_Roundtrip (541 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Utf8BoundaryRoundtrip
[       OK ] Tokenizer_BPE.Tokenizer_Utf8BoundaryRoundtrip (137 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_EncodeChunks_Unsupported
[       OK ] Tokenizer_BPE.Tokenizer_EncodeChunks_Unsupported (456 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_MalformedUtf8DoesNotRaise
[       OK ] Tokenizer_BPE.Tokenizer_MalformedUtf8DoesNotRaise (137 ms)
[ RUN      ] Tokenizer_BPE.Tokenizer_Utf8Strictness
[       OK ] Tokenizer_BPE.Tokenizer_Utf8Strictness (132 ms)
[----------] 17 tests from Tokenizer_BPE (7032 ms total)

[----------] 6 tests from Tokenizer_Gemma
[ RUN      ] Tokenizer_Gemma.Tokenizer_Gemma3_English
[       OK ] Tokenizer_Gemma.Tokenizer_Gemma3_English (2179 ms)
[ RUN      ] Tokenizer_Gemma.Tokenizer_Gemma3_Phrase
[       OK ] Tokenizer_Gemma.Tokenizer_Gemma3_Phrase (2027 ms)
[ RUN      ] Tokenizer_Gemma.Tokenizer_Gemma3_Mixed
[       OK ] Tokenizer_Gemma.Tokenizer_Gemma3_Mixed (2016 ms)
[ RUN      ] Tokenizer_Gemma.Tokenizer_Gemma3_Numbers
[       OK ] Tokenizer_Gemma.Tokenizer_Gemma3_Numbers (2061 ms)
[ RUN      ] Tokenizer_Gemma.Tokenizer_Gemma3_SpecialTokens
[       OK ] Tokenizer_Gemma.Tokenizer_Gemma3_SpecialTokens (2051 ms)

[... output omitted ...]

[       OK ] Layer_Test_Backends/Eltwise.Accuracy/55 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/56, where GetParam() = ([2, 8, 6], "min", 2, false, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/56 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/57, where GetParam() = ([2, 8, 6], "min", 2, true, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/57 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/58, where GetParam() = ([2, 8, 6], "min", 3, false, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/58 (0 ms)
[ RUN      ] Layer_Test_Backends/Eltwise.Accuracy/59, where GetParam() = ([2, 8, 6], "min", 3, true, OCV/CPU)
[       OK ] Layer_Test_Backends/Eltwise.Accuracy/59 (0 ms)
[----------] 60 tests from Layer_Test_Backends/Eltwise (7 ms total)

[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat
[ RUN      ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0, where GetParam() = ({ 1, 4, 84 }, OCV/CPU)
[       OK ] Layer_Test_Backends/NaryEltwiseConcat.Accuracy/0 (0 ms)
[----------] 1 test from Layer_Test_Backends/NaryEltwiseConcat (0 ms total)

[----------] 8 tests from Layer_AttentionWorkspace
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/0, where GetParam() = (false, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/0 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/1, where GetParam() = (false, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/1 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/2, where GetParam() = (false, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/2 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/3, where GetParam() = (false, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/3 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/4, where GetParam() = (true, false, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/4 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/5, where GetParam() = (true, false, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/5 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/6, where GetParam() = (true, true, false)
[       OK ] Layer_AttentionWorkspace.memoryPlan/6 (0 ms)
[ RUN      ] Layer_AttentionWorkspace.memoryPlan/7, where GetParam() = (true, true, true)
[       OK ] Layer_AttentionWorkspace.memoryPlan/7 (0 ms)
[----------] 8 tests from Layer_AttentionWorkspace (0 ms total)

[----------] 2 tests from Layer_AttentionWorkspaceShapes
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/0, where GetParam() = false
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/0 (1 ms)
[ RUN      ] Layer_AttentionWorkspaceShapes.changingInputShape/1, where GetParam() = true
[       OK ] Layer_AttentionWorkspaceShapes.changingInputShape/1 (1 ms)
[----------] 2 tests from Layer_AttentionWorkspaceShapes (2 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 522 tests skipped
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='dnn_skip_onnx_conformance' skip 6 tests (163 times in extra skip list)
[ SKIPSTAT ] TAG='dnn_skip_parser' skip 163 tests
[ SKIPSTAT ] TAG='skip_other' skip 352 tests
[==========] 5642 tests from 176 test cases ran. (36452 ms total)
[  PASSED  ] 5642 tests.

  YOU HAVE 1 DISABLED TEST

```

</details>

Case results · [1–1100](details/x86_64-on-3-cases-1.md) · [1101–2200](details/x86_64-on-3-cases-2.md) · [2201–3300](details/x86_64-on-3-cases-3.md) · [3301–4400](details/x86_64-on-3-cases-4.md) · [4401–5500](details/x86_64-on-3-cases-5.md) · [5501–5642](details/x86_64-on-3-cases-6.md)

<a id="on-4"></a>

## 4. opencv_test_features · 164 passed

Image features and matching.

```sh
/usr/bin/opencv_test_features
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 164 tests from 59 test cases.
[----------] Global test environment set-up.
[----------] 7 tests from Features2d_XFeat
[ RUN      ] Features2d_XFeat.regression_box
[ WARN:0@0.051] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box (153 ms)
[ RUN      ] Features2d_XFeat.regression_box_in_scene
[ WARN:0@0.182] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.regression_box_in_scene (82 ms)
[ RUN      ] Features2d_XFeat.Basic
[ WARN:0@0.264] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.Basic (79 ms)
[ RUN      ] Features2d_XFeat.ParametersAndMask
[ WARN:0@0.345] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.ParametersAndMask (117 ms)
[ RUN      ] Features2d_XFeat.letterbox_inverse_mapping_vertical_pad
[ WARN:0@0.460] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.letterbox_inverse_mapping_vertical_pad (129 ms)
[ RUN      ] Features2d_XFeat.letterbox_inverse_mapping_horizontal_pad
[ WARN:0@0.593] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.letterbox_inverse_mapping_horizontal_pad (126 ms)
[ RUN      ] Features2d_XFeat.InvalidInputSize
[ WARN:0@0.717] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] Features2d_XFeat.InvalidInputSize (26 ms)
[----------] 7 tests from Features2d_XFeat (714 ms total)

[----------] 1 test from Features2D_KeypointUtils
[ RUN      ] Features2D_KeypointUtils.retainBest_issue_12594
[       OK ] Features2D_KeypointUtils.retainBest_issue_12594 (0 ms)
[----------] 1 test from Features2D_KeypointUtils (1 ms total)

[----------] 2 tests from Features2d_SIFT
[ RUN      ] Features2d_SIFT.descriptor_type
[       OK ] Features2d_SIFT.descriptor_type (54 ms)
[ RUN      ] Features2d_SIFT.regression_26139
[       OK ] Features2d_SIFT.regression_26139 (3 ms)
[----------] 2 tests from Features2d_SIFT (58 ms total)

[----------] 5 tests from Features2D_ORB
[ RUN      ] Features2D_ORB._1996
[       OK ] Features2D_ORB._1996 (19 ms)
[ RUN      ] Features2D_ORB.crash_5031
[       OK ] Features2D_ORB.crash_5031 (4 ms)
[ RUN      ] Features2D_ORB.regression_16197
[       OK ] Features2D_ORB.regression_16197 (1 ms)
[ RUN      ] Features2D_ORB.MaskValue
[       OK ] Features2D_ORB.MaskValue (12 ms)
[ RUN      ] Features2D_ORB.invalidCreateParameters
[       OK ] Features2D_ORB.invalidCreateParameters (0 ms)
[----------] 5 tests from Features2D_ORB (37 ms total)

[----------] 1 test from BigData_Features2D_ORB
[ RUN      ] BigData_Features2D_ORB.regression_opencv_python_537
[     SKIP ] BigData tests are disabled
[       OK ] BigData_Features2D_ORB.regression_opencv_python_537 (0 ms)
[----------] 1 test from BigData_Features2D_ORB (0 ms total)

[----------] 1 test from Features2d_FLANN_Linear
[ RUN      ] Features2d_FLANN_Linear.regression
[       OK ] Features2d_FLANN_Linear.regression (69 ms)
[----------] 1 test from Features2d_FLANN_Linear (69 ms total)

[----------] 1 test from Features2d_FLANN_KMeans
[ RUN      ] Features2d_FLANN_KMeans.regression
[       OK ] Features2d_FLANN_KMeans.regression (39 ms)
[----------] 1 test from Features2d_FLANN_KMeans (39 ms total)

[----------] 1 test from Features2d_FLANN_KDTree
[ RUN      ] Features2d_FLANN_KDTree.regression
[       OK ] Features2d_FLANN_KDTree.regression (25 ms)
[----------] 1 test from Features2d_FLANN_KDTree (25 ms total)

[----------] 1 test from Features2d_FLANN_Composite
[ RUN      ] Features2d_FLANN_Composite.regression
[       OK ] Features2d_FLANN_Composite.regression (80 ms)
[----------] 1 test from Features2d_FLANN_Composite (81 ms total)

[----------] 1 test from Features2d_FLANN_Auto
[ RUN      ] Features2d_FLANN_Auto.regression
[       OK ] Features2d_FLANN_Auto.regression (48786 ms)
[----------] 1 test from Features2d_FLANN_Auto (48786 ms total)

[----------] 1 test from Features2d_FLANN_Saved
[ RUN      ] Features2d_FLANN_Saved.regression
[       OK ] Features2d_FLANN_Saved.regression (50 ms)
[----------] 1 test from Features2d_FLANN_Saved (50 ms total)

[----------] 1 test from Features2d_ANNIndex
[ RUN      ] Features2d_ANNIndex.regression
[       OK ] Features2d_ANNIndex.regression (15 ms)
[----------] 1 test from Features2d_ANNIndex (15 ms total)

[----------] 3 tests from Features2d_MSER
[ RUN      ] Features2d_MSER.cases
[       OK ] Features2d_MSER.cases (1915 ms)
[ RUN      ] Features2d_MSER.history_update_regression
[       OK ] Features2d_MSER.history_update_regression (233 ms)
[ RUN      ] Features2d_MSER.default_params_regression_29652
[       OK ] Features2d_MSER.default_params_regression_29652 (1 ms)
[----------] 3 tests from Features2d_MSER (2149 ms total)

[----------] 1 test from Features2d_DescriptorMatcher_BruteForce
[ RUN      ] Features2d_DescriptorMatcher_BruteForce.regression
[       OK ] Features2d_DescriptorMatcher_BruteForce.regression (77 ms)
[----------] 1 test from Features2d_DescriptorMatcher_BruteForce (77 ms total)

[----------] 1 test from Features2d_DescriptorMatcher_FlannBased
[ RUN      ] Features2d_DescriptorMatcher_FlannBased.regression
[       OK ] Features2d_DescriptorMatcher_FlannBased.regression (109 ms)
[----------] 1 test from Features2d_DescriptorMatcher_FlannBased (109 ms total)

[----------] 3 tests from Features2d_DMatch
[ RUN      ] Features2d_DMatch.read_write
[       OK ] Features2d_DMatch.read_write (1 ms)
[ RUN      ] Features2d_DMatch.issue_11855
[       OK ] Features2d_DMatch.issue_11855 (0 ms)
[ RUN      ] Features2d_DMatch.issue_17771
[       OK ] Features2d_DMatch.issue_17771 (0 ms)
[----------] 3 tests from Features2d_DMatch (1 ms total)

[----------] 1 test from Features2d_FlannBasedMatcher
[ RUN      ] Features2d_FlannBasedMatcher.read_write
[       OK ] Features2d_FlannBasedMatcher.read_write (0 ms)
[----------] 1 test from Features2d_FlannBasedMatcher (0 ms total)

[----------] 3 tests from Features2d_BFMatcher_CrossCheck
[ RUN      ] Features2d_BFMatcher_CrossCheck.ocl_matches_cpu
[       OK ] Features2d_BFMatcher_CrossCheck.ocl_matches_cpu (2 ms)
[ RUN      ] Features2d_BFMatcher_CrossCheck.issue_22093_mask
[       OK ] Features2d_BFMatcher_CrossCheck.issue_22093_mask (30 ms)
[ RUN      ] Features2d_BFMatcher_CrossCheck.issue_22093_mask_ocl
[       OK ] Features2d_BFMatcher_CrossCheck.issue_22093_mask_ocl (280 ms)
[----------] 3 tests from Features2d_BFMatcher_CrossCheck (313 ms total)

[----------] 1 test from Features2d_LightGlue_PairInfo
[ RUN      ] Features2d_LightGlue_PairInfo.InvalidModelType
[       OK ] Features2d_LightGlue_PairInfo.InvalidModelType (1 ms)
[----------] 1 test from Features2d_LightGlue_PairInfo (1 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_FAST
[ RUN      ] Features2d_Detector_Keypoints_FAST.validation
[       OK ] Features2d_Detector_Keypoints_FAST.validation (3 ms)
[----------] 1 test from Features2d_Detector_Keypoints_FAST (3 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_HARRIS
[ RUN      ] Features2d_Detector_Keypoints_HARRIS.validation
[       OK ] Features2d_Detector_Keypoints_HARRIS.validation (7 ms)
[----------] 1 test from Features2d_Detector_Keypoints_HARRIS (7 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_GFTT
[ RUN      ] Features2d_Detector_Keypoints_GFTT.validation
[       OK ] Features2d_Detector_Keypoints_GFTT.validation (5 ms)
[----------] 1 test from Features2d_Detector_Keypoints_GFTT (5 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_MSER
[ RUN      ] Features2d_Detector_Keypoints_MSER.validation
[       OK ] Features2d_Detector_Keypoints_MSER.validation (77 ms)
[----------] 1 test from Features2d_Detector_Keypoints_MSER (77 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_ORB
[ RUN      ] Features2d_Detector_Keypoints_ORB.validation
[       OK ] Features2d_Detector_Keypoints_ORB.validation (6 ms)
[----------] 1 test from Features2d_Detector_Keypoints_ORB (6 ms total)

[----------] 1 test from Features2d_Detector_Keypoints_SIFT
[ RUN      ] Features2d_Detector_Keypoints_SIFT.validation
[       OK ] Features2d_Detector_Keypoints_SIFT.validation (16 ms)
[----------] 1 test from Features2d_Detector_Keypoints_SIFT (16 ms total)

[----------] 2 tests from Imgproc_GoodFeatureToT
[ RUN      ] Imgproc_GoodFeatureToT.accuracy
[       OK ] Imgproc_GoodFeatureToT.accuracy (119 ms)
[ RUN      ] Imgproc_GoodFeatureToT.mask
[       OK ] Imgproc_GoodFeatureToT.mask (37 ms)
[----------] 2 tests from Imgproc_GoodFeatureToT (156 ms total)

[----------] 3 tests from Features2d_FAST
[ RUN      ] Features2d_FAST.regression
[       OK ] Features2d_FAST.regression (109 ms)
[ RUN      ] Features2d_FAST.noNMS
[       OK ] Features2d_FAST.noNMS (6 ms)
[ RUN      ] Features2d_FAST.invalidDetectorType
[       OK ] Features2d_FAST.invalidDetectorType (1 ms)
[----------] 3 tests from Features2d_FAST (116 ms total)

[----------] 1 test from Features2d_LightGlue_DISK
[ RUN      ] Features2d_LightGlue_DISK.Regression
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_LightGlue_DISK.Regression (0 ms)
[----------] 1 test from Features2d_LightGlue_DISK (0 ms total)

[----------] 5 tests from Features2d_DISK
[ RUN      ] Features2d_DISK.regression_default
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_DISK.regression_default (0 ms)
[ RUN      ] Features2d_DISK.regression_512x384
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_DISK.regression_512x384 (0 ms)
[ RUN      ] Features2d_DISK.MaxKeypointsAndThreshold
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_DISK.MaxKeypointsAndThreshold (0 ms)
[ RUN      ] Features2d_DISK.MaskSupport
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_DISK.MaskSupport (0 ms)
[ RUN      ] Features2d_DISK.InvalidImageSize
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Features2d_DISK.InvalidImageSize (0 ms)
[----------] 5 tests from Features2d_DISK (1 ms total)

[----------] 1 test from Features2d_Detector_SIFT
[ RUN      ] Features2d_Detector_SIFT.regression
[       OK ] Features2d_Detector_SIFT.regression (24 ms)
[----------] 1 test from Features2d_Detector_SIFT (24 ms total)

[----------] 1 test from Features2d_Detector_FAST
[ RUN      ] Features2d_Detector_FAST.regression
[       OK ] Features2d_Detector_FAST.regression (29 ms)
[----------] 1 test from Features2d_Detector_FAST (29 ms total)

[----------] 1 test from Features2d_Detector_GFTT
[ RUN      ] Features2d_Detector_GFTT.regression
[       OK ] Features2d_Detector_GFTT.regression (14 ms)
[----------] 1 test from Features2d_Detector_GFTT (14 ms total)

[----------] 1 test from Features2d_Detector_Harris
[ RUN      ] Features2d_Detector_Harris.regression
[       OK ] Features2d_Detector_Harris.regression (8 ms)
[----------] 1 test from Features2d_Detector_Harris (9 ms total)

[----------] 1 test from Features2d_Detector_MSER
[ RUN      ] Features2d_Detector_MSER.regression
[       OK ] Features2d_Detector_MSER.regression (64 ms)
[----------] 1 test from Features2d_Detector_MSER (64 ms total)

[----------] 1 test from Features2d_Detector_ORB
[ RUN      ] Features2d_Detector_ORB.regression
[       OK ] Features2d_Detector_ORB.regression (8 ms)
[----------] 1 test from Features2d_Detector_ORB (8 ms total)

[----------] 1 test from Features2d_DescriptorExtractor_SIFT
[ RUN      ] Features2d_DescriptorExtractor_SIFT.regression
Exact count (dist == 0): 546 (80%)
Failed count (dist > 1): 2 (0%)
Max distance between valid and computed descriptors ([128 x 676]): 4
[       OK ] Features2d_DescriptorExtractor_SIFT.regression (52 ms)
[----------] 1 test from Features2d_DescriptorExtractor_SIFT (52 ms total)

[----------] 1 test from Features2d_DescriptorExtractor_ORB
[ RUN      ] Features2d_DescriptorExtractor_ORB.regression
Exact count (dist == 0): 131 (21%)
Failed count (dist > 12): 1 (0%)
Max distance between valid and computed descriptors ([32 x 615]): 14
[       OK ] Features2d_DescriptorExtractor_ORB.regression (8 ms)
[----------] 1 test from Features2d_DescriptorExtractor_ORB (8 ms total)

[----------] 2 tests from Features2d_DescriptorExtractor
[ RUN      ] Features2d_DescriptorExtractor.batch_ORB
[       OK ] Features2d_DescriptorExtractor.batch_ORB (155 ms)
[ RUN      ] Features2d_DescriptorExtractor.batch_SIFT
[       OK ] Features2d_DescriptorExtractor.batch_SIFT (820 ms)
[----------] 2 tests from Features2d_DescriptorExtractor (975 ms total)

[----------] 2 tests from Features2d_BlobDetector
[ RUN      ] Features2d_BlobDetector.bug_6667
[       OK ] Features2d_BlobDetector.bug_6667 (0 ms)
[ RUN      ] Features2d_BlobDetector.withContours
[       OK ] Features2d_BlobDetector.withContours (0 ms)
[----------] 2 tests from Features2d_BlobDetector (0 ms total)

[----------] 1 test from Features2d_ALIKED
[ RUN      ] Features2d_ALIKED.Regression
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/aliked-n16rot-top1k-640.onnx
[       OK ] Features2d_ALIKED.Regression (0 ms)
[----------] 1 test from Features2d_ALIKED (0 ms total)

[----------] 1 test from Features2d_LightGlue_ALIKED
[ RUN      ] Features2d_LightGlue_ALIKED.Regression
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/aliked-n16rot-top1k-640.onnx
[       OK ] Features2d_LightGlue_ALIKED.Regression (0 ms)
[----------] 1 test from Features2d_LightGlue_ALIKED (0 ms total)

[----------] 2 tests from Features2d_AFFINE_FEATURE
[ RUN      ] Features2d_AFFINE_FEATURE.regression
badKeypointsRatio: 0
badDescriptorRatio: 0.00139159
[       OK ] Features2d_AFFINE_FEATURE.regression (253 ms)
[ RUN      ] Features2d_AFFINE_FEATURE.mask
[       OK ] Features2d_AFFINE_FEATURE.mask (91 ms)
[----------] 2 tests from Features2d_AFFINE_FEATURE (344 ms total)

[----------] 4 tests from OCL_SIFT
[ RUN      ] OCL_SIFT.NonDefaultNOctaveLayers
[       OK ] OCL_SIFT.NonDefaultNOctaveLayers (838 ms)
[ RUN      ] OCL_SIFT.DescriptorType
[       OK ] OCL_SIFT.DescriptorType (54 ms)
[ RUN      ] OCL_SIFT.Regression_26139
[       OK ] OCL_SIFT.Regression_26139 (2 ms)
[ RUN      ] OCL_SIFT.Batch
[       OK ] OCL_SIFT.Batch (811 ms)
[----------] 4 tests from OCL_SIFT (1706 ms total)

[----------] 6 tests from Models/Features2d_LightGlue_PairInfo
[ RUN      ] Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/0, where GetParam() = 0
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/aliked-n16rot-top1k-640.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/0 (0 ms)
[ RUN      ] Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/1, where GetParam() = 1
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/1 (0 ms)
[ RUN      ] Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/0, where GetParam() = 0
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/aliked-n16rot-top1k-640.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/0 (0 ms)
[ RUN      ] Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/1, where GetParam() = 1
[     SKIP ] OpenCV tests: Can't find data file: dnn/disk.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/1 (0 ms)
[ RUN      ] Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/0, where GetParam() = 0
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/aliked_lightglue.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/0 (0 ms)
[ RUN      ] Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/1, where GetParam() = 1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/disk_lightglue.onnx
[       OK ] Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/1 (0 ms)
[----------] 6 tests from Models/Features2d_LightGlue_PairInfo (0 ms total)

[----------] 1 test from FAST/Features2d_Detector_Keypoints_BoolMask
[ RUN      ] FAST/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0, where GetParam() = 0x55c14e823a10
[       OK ] FAST/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0 (4 ms)
[----------] 1 test from FAST/Features2d_Detector_Keypoints_BoolMask (4 ms total)

[----------] 1 test from SIFT/Features2d_Detector_Keypoints_BoolMask
[ RUN      ] SIFT/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0, where GetParam() = 0x55c14e823a70
[       OK ] SIFT/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0 (40 ms)
[----------] 1 test from SIFT/Features2d_Detector_Keypoints_BoolMask (40 ms total)

[----------] 3 tests from Features2D_drawKeypoints
[ RUN      ] Features2D_drawKeypoints.Accuracy/0, where GetParam() = 8UC1
[       OK ] Features2D_drawKeypoints.Accuracy/0 (0 ms)
[ RUN      ] Features2D_drawKeypoints.Accuracy/1, where GetParam() = 8UC3
[       OK ] Features2D_drawKeypoints.Accuracy/1 (0 ms)
[ RUN      ] Features2D_drawKeypoints.Accuracy/2, where GetParam() = 8UC4
[       OK ] Features2D_drawKeypoints.Accuracy/2 (0 ms)
[----------] 3 tests from Features2D_drawKeypoints (0 ms total)

[----------] 9 tests from Features2D_drawMatches
[ RUN      ] Features2D_drawMatches.Accuracy/0, where GetParam() = (8UC1, 8UC1)
[       OK ] Features2D_drawMatches.Accuracy/0 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/1, where GetParam() = (8UC1, 8UC3)
[       OK ] Features2D_drawMatches.Accuracy/1 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/2, where GetParam() = (8UC1, 8UC4)
[       OK ] Features2D_drawMatches.Accuracy/2 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/3, where GetParam() = (8UC3, 8UC1)
[       OK ] Features2D_drawMatches.Accuracy/3 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/4, where GetParam() = (8UC3, 8UC3)
[       OK ] Features2D_drawMatches.Accuracy/4 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/5, where GetParam() = (8UC3, 8UC4)
[       OK ] Features2D_drawMatches.Accuracy/5 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/6, where GetParam() = (8UC4, 8UC1)
[       OK ] Features2D_drawMatches.Accuracy/6 (0 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/7, where GetParam() = (8UC4, 8UC3)
[       OK ] Features2D_drawMatches.Accuracy/7 (1 ms)
[ RUN      ] Features2D_drawMatches.Accuracy/8, where GetParam() = (8UC4, 8UC4)
[       OK ] Features2D_drawMatches.Accuracy/8 (0 ms)
[----------] 9 tests from Features2D_drawMatches (1 ms total)

[----------] 1 test from SIFT/DetectorRotationInvariance
[ RUN      ] SIFT/DetectorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.45, 0.7)
angle = 0, keypoints = 626, keyPointMatchesRatio = 0.988746, angleInliersRatio = 0.848781
angle = 15, keypoints = 723, keyPointMatchesRatio = 0.76045, angleInliersRatio = 0.809725
angle = 30, keypoints = 730, keyPointMatchesRatio = 0.790997, angleInliersRatio = 0.813008
angle = 45, keypoints = 737, keyPointMatchesRatio = 0.782958, angleInliersRatio = 0.809035
angle = 60, keypoints = 716, keyPointMatchesRatio = 0.762058, angleInliersRatio = 0.810127
angle = 75, keypoints = 719, keyPointMatchesRatio = 0.726688, angleInliersRatio = 0.811947
angle = 90, keypoints = 634, keyPointMatchesRatio = 0.903537, angleInliersRatio = 0.836299
angle = 105, keypoints = 741, keyPointMatchesRatio = 0.651125, angleInliersRatio = 0.8
angle = 120, keypoints = 725, keyPointMatchesRatio = 0.630225, angleInliersRatio = 0.82398
angle = 135, keypoints = 738, keyPointMatchesRatio = 0.604502, angleInliersRatio = 0.797872
angle = 150, keypoints = 719, keyPointMatchesRatio = 0.551447, angleInliersRatio = 0.804665
angle = 165, keypoints = 713, keyPointMatchesRatio = 0.528939, angleInliersRatio = 0.805471
angle = 180, keypoints = 634, keyPointMatchesRatio = 0.530547, angleInliersRatio = 0.80303
angle = 195, keypoints = 747, keyPointMatchesRatio = 0.551447, angleInliersRatio = 0.778426
angle = 210, keypoints = 730, keyPointMatchesRatio = 0.569132, angleInliersRatio = 0.788136
angle = 225, keypoints = 751, keyPointMatchesRatio = 0.62701, angleInliersRatio = 0.792308
angle = 240, keypoints = 727, keyPointMatchesRatio = 0.630225, angleInliersRatio = 0.798469
angle = 255, keypoints = 711, keyPointMatchesRatio = 0.639871, angleInliersRatio = 0.806533
angle = 270, keypoints = 604, keyPointMatchesRatio = 0.860129, angleInliersRatio = 0.833645
angle = 285, keypoints = 741, keyPointMatchesRatio = 0.76045, angleInliersRatio = 0.801269
angle = 300, keypoints = 731, keyPointMatchesRatio = 0.768489, angleInliersRatio = 0.803347
angle = 315, keypoints = 734, keyPointMatchesRatio = 0.802251, angleInliersRatio = 0.817635
angle = 330, keypoints = 714, keyPointMatchesRatio = 0.797428, angleInliersRatio = 0.798387
angle = 345, keypoints = 725, keyPointMatchesRatio = 0.745981, angleInliersRatio = 0.825431
[       OK ] SIFT/DetectorRotationInvariance.rotation/0 (1075 ms)
[----------] 1 test from SIFT/DetectorRotationInvariance (1075 ms total)

[----------] 1 test from ORB/DetectorRotationInvariance
[ RUN      ] ORB/DetectorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.5, 0.76)
angle = 0, keypoints = 500, keyPointMatchesRatio = 0.979879, angleInliersRatio = 0.897331
angle = 15, keypoints = 500, keyPointMatchesRatio = 0.957747, angleInliersRatio = 0.878151
angle = 30, keypoints = 500, keyPointMatchesRatio = 0.967807, angleInliersRatio = 0.862786
angle = 45, keypoints = 500, keyPointMatchesRatio = 0.955734, angleInliersRatio = 0.871579
angle = 60, keypoints = 500, keyPointMatchesRatio = 0.959759, angleInliersRatio = 0.865828
angle = 75, keypoints = 500, keyPointMatchesRatio = 0.965795, angleInliersRatio = 0.870833
angle = 90, keypoints = 500, keyPointMatchesRatio = 0.977867, angleInliersRatio = 0.907407
angle = 105, keypoints = 500, keyPointMatchesRatio = 0.963783, angleInliersRatio = 0.864301
angle = 120, keypoints = 500, keyPointMatchesRatio = 0.949698, angleInliersRatio = 0.894068
angle = 135, keypoints = 500, keyPointMatchesRatio = 0.967807, angleInliersRatio = 0.873181
angle = 150, keypoints = 500, keyPointMatchesRatio = 0.957747, angleInliersRatio = 0.882353
angle = 165, keypoints = 500, keyPointMatchesRatio = 0.953722, angleInliersRatio = 0.860759
angle = 180, keypoints = 500, keyPointMatchesRatio = 0.979879, angleInliersRatio = 0.880903
angle = 195, keypoints = 500, keyPointMatchesRatio = 0.969819, angleInliersRatio = 0.850622
angle = 210, keypoints = 500, keyPointMatchesRatio = 0.957747, angleInliersRatio = 0.85084
angle = 225, keypoints = 500, keyPointMatchesRatio = 0.969819, angleInliersRatio = 0.873444
angle = 240, keypoints = 500, keyPointMatchesRatio = 0.971831, angleInliersRatio = 0.871636
angle = 255, keypoints = 500, keyPointMatchesRatio = 0.965795, angleInliersRatio = 0.875
angle = 270, keypoints = 500, keyPointMatchesRatio = 0.967807, angleInliersRatio = 0.902287
angle = 285, keypoints = 500, keyPointMatchesRatio = 0.961771, angleInliersRatio = 0.866109
angle = 300, keypoints = 500, keyPointMatchesRatio = 0.95171, angleInliersRatio = 0.862579
angle = 315, keypoints = 500, keyPointMatchesRatio = 0.959759, angleInliersRatio = 0.874214
angle = 330, keypoints = 500, keyPointMatchesRatio = 0.969819, angleInliersRatio = 0.865145
angle = 345, keypoints = 500, keyPointMatchesRatio = 0.965795, angleInliersRatio = 0.870833
[       OK ] ORB/DetectorRotationInvariance.rotation/0 (292 ms)
[----------] 1 test from ORB/DetectorRotationInvariance (292 ms total)

[----------] 1 test from SIFT/DetectorScaleInvariance
[ RUN      ] SIFT/DetectorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.6, 0.98)
scale = 1.5, keyPointMatchesRatio = 0.784504, scaleInliersRatio = 0.993827
scale = 2, keyPointMatchesRatio = 0.82397, scaleInliersRatio = 0.995455
scale = 2.5, keyPointMatchesRatio = 0.691964, scaleInliersRatio = 1
[       OK ] SIFT/DetectorScaleInvariance.scale/0 (193 ms)
[----------] 1 test from SIFT/DetectorScaleInvariance (193 ms total)

[----------] 1 test from ORB/DetectorScaleInvariance
[ RUN      ] ORB/DetectorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.08, 0.49)
scale = 1.5, keyPointMatchesRatio = 0.848, scaleInliersRatio = 0.849057
scale = 2, keyPointMatchesRatio = 0.746, scaleInliersRatio = 0.882038
scale = 2.5, keyPointMatchesRatio = 0.506098, scaleInliersRatio = 1
[       OK ] ORB/DetectorScaleInvariance.scale/0 (49 ms)
[----------] 1 test from ORB/DetectorScaleInvariance (49 ms total)

[----------] 8 tests from Features2d/DescriptorImage
[ RUN      ] Features2d/DescriptorImage.no_crash/0, where GetParam() = "shared/lena.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/lena.png:
	512x512
	ORB
			(3850 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/0 (19 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/1, where GetParam() = "shared/box*.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/box.png:
	324x223
	ORB
			(3141 keypoints, descriptor size = 32)
1. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/box_in_scene.png:
	512x384
	ORB
			(4362 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/1 (28 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/2, where GetParam() = "shared/fruits*.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/fruits.png:
	512x480
	ORB
			(3471 keypoints, descriptor size = 32)
1. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/fruits_ecc.png:
	216x216
	ORB
			(730 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/2 (21 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/3, where GetParam() = "shared/airplane.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/airplane.png:
	512x512
	ORB
			(4706 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/3 (27 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/4, where GetParam() = "shared/graffiti.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/graffiti.png:
	400x320
	ORB
			(4089 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/4 (15 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/5, where GetParam() = "shared/1_itseez-0001*.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/1_itseez-0001238.png:
	640x480
	ORB
			(4197 keypoints, descriptor size = 32)
1. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/1_itseez-0001438.png:
	640x480
	ORB
			(3521 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/5 (42 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/6, where GetParam() = "shared/pic*.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic1.png:
	400x300
	ORB
			(557 keypoints, descriptor size = 32)
1. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic2.png:
	400x300
	ORB
			(3892 keypoints, descriptor size = 32)
2. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic3.png:
	400x300
	ORB
			(424 keypoints, descriptor size = 32)
3. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic4.png:
	400x300
	ORB
			(2296 keypoints, descriptor size = 32)
4. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic5.png:
	400x300
	ORB
			(597 keypoints, descriptor size = 32)
5. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/pic6.png:
	400x300
	ORB
			(48 keypoints, descriptor size = 32)
[       OK ] Features2d/DescriptorImage.no_crash/6 (47 ms)
[ RUN      ] Features2d/DescriptorImage.no_crash/7, where GetParam() = "shared/templ.png"
0. image: /tmp/opencv-fixtures/opencv-extra/testdata/cv/shared/templ.png:
	100x130
	ORB
			(0 keypoints, descriptor size = 0)
[       OK ] Features2d/DescriptorImage.no_crash/7 (1 ms)
[----------] 8 tests from Features2d/DescriptorImage (200 ms total)

[----------] 1 test from SIFT/DescriptorRotationInvariance
[ RUN      ] SIFT/DescriptorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.98)
Keypoints: 622
angle = 0, inliers = 615, descInliersRatio = 0.988746
angle = 15, inliers = 613, descInliersRatio = 0.985531
angle = 30, inliers = 614, descInliersRatio = 0.987138
angle = 45, inliers = 613, descInliersRatio = 0.985531
angle = 60, inliers = 615, descInliersRatio = 0.988746
angle = 75, inliers = 613, descInliersRatio = 0.985531
angle = 90, inliers = 616, descInliersRatio = 0.990354
angle = 105, inliers = 614, descInliersRatio = 0.987138
angle = 120, inliers = 614, descInliersRatio = 0.987138
angle = 135, inliers = 613, descInliersRatio = 0.985531
angle = 150, inliers = 615, descInliersRatio = 0.988746
angle = 165, inliers = 614, descInliersRatio = 0.987138
angle = 180, inliers = 616, descInliersRatio = 0.990354
angle = 195, inliers = 615, descInliersRatio = 0.988746
angle = 210, inliers = 615, descInliersRatio = 0.988746
angle = 225, inliers = 615, descInliersRatio = 0.988746
angle = 240, inliers = 615, descInliersRatio = 0.988746
angle = 255, inliers = 614, descInliersRatio = 0.987138
angle = 270, inliers = 616, descInliersRatio = 0.990354
angle = 285, inliers = 615, descInliersRatio = 0.988746
angle = 300, inliers = 615, descInliersRatio = 0.988746
angle = 315, inliers = 614, descInliersRatio = 0.987138
angle = 330, inliers = 615, descInliersRatio = 0.988746
angle = 345, inliers = 614, descInliersRatio = 0.987138
[       OK ] SIFT/DescriptorRotationInvariance.rotation/0 (1094 ms)
[----------] 1 test from SIFT/DescriptorRotationInvariance (1094 ms total)

[----------] 1 test from ORB/DescriptorRotationInvariance
[ RUN      ] ORB/DescriptorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.99)
Keypoints: 497
angle = 0, inliers = 497, descInliersRatio = 1
angle = 15, inliers = 497, descInliersRatio = 1
angle = 30, inliers = 497, descInliersRatio = 1
angle = 45, inliers = 497, descInliersRatio = 1
angle = 60, inliers = 497, descInliersRatio = 1
angle = 75, inliers = 497, descInliersRatio = 1
angle = 90, inliers = 497, descInliersRatio = 1
angle = 105, inliers = 497, descInliersRatio = 1
angle = 120, inliers = 497, descInliersRatio = 1
angle = 135, inliers = 497, descInliersRatio = 1
angle = 150, inliers = 497, descInliersRatio = 1
angle = 165, inliers = 497, descInliersRatio = 1
angle = 180, inliers = 497, descInliersRatio = 1
angle = 195, inliers = 497, descInliersRatio = 1
angle = 210, inliers = 497, descInliersRatio = 1
angle = 225, inliers = 497, descInliersRatio = 1
angle = 240, inliers = 497, descInliersRatio = 1
angle = 255, inliers = 497, descInliersRatio = 1
angle = 270, inliers = 497, descInliersRatio = 1
angle = 285, inliers = 497, descInliersRatio = 1
angle = 300, inliers = 497, descInliersRatio = 1
angle = 315, inliers = 497, descInliersRatio = 1
angle = 330, inliers = 497, descInliersRatio = 1
angle = 345, inliers = 497, descInliersRatio = 1
[       OK ] ORB/DescriptorRotationInvariance.rotation/0 (114 ms)
[----------] 1 test from ORB/DescriptorRotationInvariance (114 ms total)

[----------] 1 test from SIFT/DescriptorScaleInvariance
[ RUN      ] SIFT/DescriptorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.78)
Keypoints: 728
scale = 1.5, inliers = 720, descInliersRatio = 0.989011
scale = 2, inliers = 678, descInliersRatio = 0.931319
scale = 2.5, inliers = 594, descInliersRatio = 0.815934
[       OK ] SIFT/DescriptorScaleInvariance.scale/0 (222 ms)
[----------] 1 test from SIFT/DescriptorScaleInvariance (222 ms total)

[----------] 8 tests from OCL_Imgproc/GoodFeaturesToTrack
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/0, where GetParam() = (0, false)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/0 (18 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/1, where GetParam() = (0, true)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/1 (17 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/2, where GetParam() = (3, false)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/2 (17 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/3, where GetParam() = (3, true)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.Accuracy/3 (16 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/0, where GetParam() = (0, false)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/0 (9 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/1, where GetParam() = (0, true)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/1 (10 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/2, where GetParam() = (3, false)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/2 (10 ms)
[ RUN      ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/3, where GetParam() = (3, true)
[       OK ] OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/3 (9 ms)
[----------] 8 tests from OCL_Imgproc/GoodFeaturesToTrack (108 ms total)

[----------] 6 tests from OCL_SIFT/Feature2DFixture
[ RUN      ] OCL_SIFT/Feature2DFixture.KeypointsSame/0, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "detectors_descriptors_evaluation/images_datasets/leuven/img1.png", 2)
[       OK ] OCL_SIFT/Feature2DFixture.KeypointsSame/0 (266 ms)
[ RUN      ] OCL_SIFT/Feature2DFixture.KeypointsSame/1, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/a3.png", 2)
[       OK ] OCL_SIFT/Feature2DFixture.KeypointsSame/1 (273 ms)
[ RUN      ] OCL_SIFT/Feature2DFixture.KeypointsSame/2, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/s2.jpg", 2)
[       OK ] OCL_SIFT/Feature2DFixture.KeypointsSame/2 (574 ms)
[ RUN      ] OCL_SIFT/Feature2DFixture.DescriptorsSame/0, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "detectors_descriptors_evaluation/images_datasets/leuven/img1.png", 2)
[       OK ] OCL_SIFT/Feature2DFixture.DescriptorsSame/0 (276 ms)
[ RUN      ] OCL_SIFT/Feature2DFixture.DescriptorsSame/1, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/a3.png", 2)
[       OK ] OCL_SIFT/Feature2DFixture.DescriptorsSame/1 (274 ms)
[ RUN      ] OCL_SIFT/Feature2DFixture.DescriptorsSame/2, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/s2.jpg", 2)
[       OK ] OCL_SIFT/Feature2DFixture.DescriptorsSame/2 (591 ms)
[----------] 6 tests from OCL_SIFT/Feature2DFixture (2254 ms total)

[----------] 42 tests from OCL_Matcher/BruteForceMatcher
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/0 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/1 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/2 (7 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/3 (13 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/4 (17 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/5 (29 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/6 (35 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/7 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/8 (1 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/9 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/10 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/11 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/12 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.Match_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.Match_Single/13 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/0 (4 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/1 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/2 (7 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/3 (10 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/4 (18 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/5 (28 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/6 (35 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/7 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12 (5 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0 (4 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2 (8 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3 (14 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4 (21 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5 (30 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6 (34 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8 (1 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9 (2 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11 (3 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12 (6 ms)
[ RUN      ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)
[       OK ] OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13 (6 ms)
[----------] 42 tests from OCL_Matcher/BruteForceMatcher (416 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_bigdata' skip 1 tests
[ SKIPSTAT ] TAG='skip_other' skip 14 tests
[==========] 164 tests from 59 test cases ran. (62209 ms total)
[  PASSED  ] 164 tests.
```

</details>

| Case | Result |
|---|---|
| `Features2d_XFeat.regression_box` | PASS |
| `Features2d_XFeat.regression_box_in_scene` | PASS |
| `Features2d_XFeat.Basic` | PASS |
| `Features2d_XFeat.ParametersAndMask` | PASS |
| `Features2d_XFeat.letterbox_inverse_mapping_vertical_pad` | PASS |
| `Features2d_XFeat.letterbox_inverse_mapping_horizontal_pad` | PASS |
| `Features2d_XFeat.InvalidInputSize` | PASS |
| `Features2D_KeypointUtils.retainBest_issue_12594` | PASS |
| `Features2d_SIFT.descriptor_type` | PASS |
| `Features2d_SIFT.regression_26139` | PASS |
| `Features2D_ORB._1996` | PASS |
| `Features2D_ORB.crash_5031` | PASS |
| `Features2D_ORB.regression_16197` | PASS |
| `Features2D_ORB.MaskValue` | PASS |
| `Features2D_ORB.invalidCreateParameters` | PASS |
| `BigData_Features2D_ORB.regression_opencv_python_537` | PASS |
| `Features2d_FLANN_Linear.regression` | PASS |
| `Features2d_FLANN_KMeans.regression` | PASS |
| `Features2d_FLANN_KDTree.regression` | PASS |
| `Features2d_FLANN_Composite.regression` | PASS |
| `Features2d_FLANN_Auto.regression` | PASS |
| `Features2d_FLANN_Saved.regression` | PASS |
| `Features2d_ANNIndex.regression` | PASS |
| `Features2d_MSER.cases` | PASS |
| `Features2d_MSER.history_update_regression` | PASS |
| `Features2d_MSER.default_params_regression_29652` | PASS |
| `Features2d_DescriptorMatcher_BruteForce.regression` | PASS |
| `Features2d_DescriptorMatcher_FlannBased.regression` | PASS |
| `Features2d_DMatch.read_write` | PASS |
| `Features2d_DMatch.issue_11855` | PASS |
| `Features2d_DMatch.issue_17771` | PASS |
| `Features2d_FlannBasedMatcher.read_write` | PASS |
| `Features2d_BFMatcher_CrossCheck.ocl_matches_cpu` | PASS |
| `Features2d_BFMatcher_CrossCheck.issue_22093_mask` | PASS |
| `Features2d_BFMatcher_CrossCheck.issue_22093_mask_ocl` | PASS |
| `Features2d_LightGlue_PairInfo.InvalidModelType` | PASS |
| `Features2d_Detector_Keypoints_FAST.validation` | PASS |
| `Features2d_Detector_Keypoints_HARRIS.validation` | PASS |
| `Features2d_Detector_Keypoints_GFTT.validation` | PASS |
| `Features2d_Detector_Keypoints_MSER.validation` | PASS |
| `Features2d_Detector_Keypoints_ORB.validation` | PASS |
| `Features2d_Detector_Keypoints_SIFT.validation` | PASS |
| `Imgproc_GoodFeatureToT.accuracy` | PASS |
| `Imgproc_GoodFeatureToT.mask` | PASS |
| `Features2d_FAST.regression` | PASS |
| `Features2d_FAST.noNMS` | PASS |
| `Features2d_FAST.invalidDetectorType` | PASS |
| `Features2d_LightGlue_DISK.Regression` | PASS |
| `Features2d_DISK.regression_default` | PASS |
| `Features2d_DISK.regression_512x384` | PASS |
| `Features2d_DISK.MaxKeypointsAndThreshold` | PASS |
| `Features2d_DISK.MaskSupport` | PASS |
| `Features2d_DISK.InvalidImageSize` | PASS |
| `Features2d_Detector_SIFT.regression` | PASS |
| `Features2d_Detector_FAST.regression` | PASS |
| `Features2d_Detector_GFTT.regression` | PASS |
| `Features2d_Detector_Harris.regression` | PASS |
| `Features2d_Detector_MSER.regression` | PASS |
| `Features2d_Detector_ORB.regression` | PASS |
| `Features2d_DescriptorExtractor_SIFT.regression` | PASS |
| `Features2d_DescriptorExtractor_ORB.regression` | PASS |
| `Features2d_DescriptorExtractor.batch_ORB` | PASS |
| `Features2d_DescriptorExtractor.batch_SIFT` | PASS |
| `Features2d_BlobDetector.bug_6667` | PASS |
| `Features2d_BlobDetector.withContours` | PASS |
| `Features2d_ALIKED.Regression` | PASS |
| `Features2d_LightGlue_ALIKED.Regression` | PASS |
| `Features2d_AFFINE_FEATURE.regression` | PASS |
| `Features2d_AFFINE_FEATURE.mask` | PASS |
| `OCL_SIFT.NonDefaultNOctaveLayers` | PASS |
| `OCL_SIFT.DescriptorType` | PASS |
| `OCL_SIFT.Regression_26139` | PASS |
| `OCL_SIFT.Batch` | PASS |
| `Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/0, where GetParam() = 0` | PASS |
| `Models/Features2d_LightGlue_PairInfo.PixelAndCachedCoordinates/1, where GetParam() = 1` | PASS |
| `Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/0, where GetParam() = 0` | PASS |
| `Models/Features2d_LightGlue_PairInfo.MaxSideNormalization/1, where GetParam() = 1` | PASS |
| `Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/0, where GetParam() = 0` | PASS |
| `Models/Features2d_LightGlue_PairInfo.EmptyTrainDescriptors/1, where GetParam() = 1` | PASS |
| `FAST/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0, where GetParam() = 0x55c14e823a10` | PASS |
| `SIFT/Features2d_Detector_Keypoints_BoolMask.matches_uchar_mask/0, where GetParam() = 0x55c14e823a70` | PASS |
| `Features2D_drawKeypoints.Accuracy/0, where GetParam() = 8UC1` | PASS |
| `Features2D_drawKeypoints.Accuracy/1, where GetParam() = 8UC3` | PASS |
| `Features2D_drawKeypoints.Accuracy/2, where GetParam() = 8UC4` | PASS |
| `Features2D_drawMatches.Accuracy/0, where GetParam() = (8UC1, 8UC1)` | PASS |
| `Features2D_drawMatches.Accuracy/1, where GetParam() = (8UC1, 8UC3)` | PASS |
| `Features2D_drawMatches.Accuracy/2, where GetParam() = (8UC1, 8UC4)` | PASS |
| `Features2D_drawMatches.Accuracy/3, where GetParam() = (8UC3, 8UC1)` | PASS |
| `Features2D_drawMatches.Accuracy/4, where GetParam() = (8UC3, 8UC3)` | PASS |
| `Features2D_drawMatches.Accuracy/5, where GetParam() = (8UC3, 8UC4)` | PASS |
| `Features2D_drawMatches.Accuracy/6, where GetParam() = (8UC4, 8UC1)` | PASS |
| `Features2D_drawMatches.Accuracy/7, where GetParam() = (8UC4, 8UC3)` | PASS |
| `Features2D_drawMatches.Accuracy/8, where GetParam() = (8UC4, 8UC4)` | PASS |
| `SIFT/DetectorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.45, 0.7)` | PASS |
| `ORB/DetectorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.5, 0.76)` | PASS |
| `SIFT/DetectorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.6, 0.98)` | PASS |
| `ORB/DetectorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.08, 0.49)` | PASS |
| `Features2d/DescriptorImage.no_crash/0, where GetParam() = "shared/lena.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/1, where GetParam() = "shared/box*.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/2, where GetParam() = "shared/fruits*.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/3, where GetParam() = "shared/airplane.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/4, where GetParam() = "shared/graffiti.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/5, where GetParam() = "shared/1_itseez-0001*.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/6, where GetParam() = "shared/pic*.png"` | PASS |
| `Features2d/DescriptorImage.no_crash/7, where GetParam() = "shared/templ.png"` | PASS |
| `SIFT/DescriptorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.98)` | PASS |
| `ORB/DescriptorRotationInvariance.rotation/0, where GetParam() = ("features2d/tsukuba.png", 0.99)` | PASS |
| `SIFT/DescriptorScaleInvariance.scale/0, where GetParam() = ("detectors_descriptors_evaluation/images_datasets/bikes/img1.png", 0.78)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.Accuracy/0, where GetParam() = (0, false)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.Accuracy/1, where GetParam() = (0, true)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.Accuracy/2, where GetParam() = (3, false)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.Accuracy/3, where GetParam() = (3, true)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/0, where GetParam() = (0, false)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/1, where GetParam() = (0, true)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/2, where GetParam() = (3, false)` | PASS |
| `OCL_Imgproc/GoodFeaturesToTrack.EmptyCorners/3, where GetParam() = (3, true)` | PASS |
| `OCL_SIFT/Feature2DFixture.KeypointsSame/0, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "detectors_descriptors_evaluation/images_datasets/leuven/img1.png", 2)` | PASS |
| `OCL_SIFT/Feature2DFixture.KeypointsSame/1, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/a3.png", 2)` | PASS |
| `OCL_SIFT/Feature2DFixture.KeypointsSame/2, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/s2.jpg", 2)` | PASS |
| `OCL_SIFT/Feature2DFixture.DescriptorsSame/0, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "detectors_descriptors_evaluation/images_datasets/leuven/img1.png", 2)` | PASS |
| `OCL_SIFT/Feature2DFixture.DescriptorsSame/1, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/a3.png", 2)` | PASS |
| `OCL_SIFT/Feature2DFixture.DescriptorsSame/2, where GetParam() = (32-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 00-00 B0-DC 7C-4E C1-55 00-00 F0-EC 7C-4E C1-55 00-00>, "../stitching/s2.jpg", 2)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/0, where GetParam() = (2, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/1, where GetParam() = (2, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/2, where GetParam() = (2, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/3, where GetParam() = (2, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/4, where GetParam() = (2, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/5, where GetParam() = (2, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/6, where GetParam() = (2, 304)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/7, where GetParam() = (4, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/8, where GetParam() = (4, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/9, where GetParam() = (4, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/10, where GetParam() = (4, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/11, where GetParam() = (4, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/12, where GetParam() = (4, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.Match_Single/13, where GetParam() = (4, 304)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/0, where GetParam() = (2, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/1, where GetParam() = (2, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/2, where GetParam() = (2, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/3, where GetParam() = (2, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/4, where GetParam() = (2, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/5, where GetParam() = (2, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/6, where GetParam() = (2, 304)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/7, where GetParam() = (4, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/8, where GetParam() = (4, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/9, where GetParam() = (4, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/10, where GetParam() = (4, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/11, where GetParam() = (4, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/12, where GetParam() = (4, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.KnnMatch_2_Single/13, where GetParam() = (4, 304)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/0, where GetParam() = (2, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/1, where GetParam() = (2, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/2, where GetParam() = (2, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/3, where GetParam() = (2, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/4, where GetParam() = (2, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/5, where GetParam() = (2, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/6, where GetParam() = (2, 304)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/7, where GetParam() = (4, 57)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/8, where GetParam() = (4, 64)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/9, where GetParam() = (4, 83)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/10, where GetParam() = (4, 128)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/11, where GetParam() = (4, 179)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/12, where GetParam() = (4, 256)` | PASS |
| `OCL_Matcher/BruteForceMatcher.RadiusMatch_Single/13, where GetParam() = (4, 304)` | PASS |

<a id="on-5"></a>

## 5. opencv_test_flann · 11 passed

Nearest-neighbor searches.

```sh
/usr/bin/opencv_test_flann
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 11 tests from 5 test cases.
[----------] Global test environment set-up.
[----------] 2 tests from Flann_Index
[ RUN      ] Flann_Index.radiusSearch_output_size_matches_returned_count
[       OK ] Flann_Index.radiusSearch_output_size_matches_returned_count (2 ms)
[ RUN      ] Flann_Index.empty_data_build_and_search
[       OK ] Flann_Index.empty_data_build_and_search (0 ms)
[----------] 2 tests from Flann_Index (2 ms total)

[----------] 1 test from Flann_GenericIndex
[ RUN      ] Flann_GenericIndex.empty_data_kdtree
[       OK ] Flann_GenericIndex.empty_data_kdtree (0 ms)
[----------] 1 test from Flann_GenericIndex (0 ms total)

[----------] 2 tests from Flann_LshTable
[ RUN      ] Flann_LshTable.badarg
[       OK ] Flann_LshTable.badarg (0 ms)
[ RUN      ] Flann_LshTable.bad_any_cast
[       OK ] Flann_LshTable.bad_any_cast (2 ms)
[----------] 2 tests from Flann_LshTable (2 ms total)

[----------] 3 tests from Flann_KMeansIndex
[ RUN      ] Flann_KMeansIndex.load_more_trees_than_default
[       OK ] Flann_KMeansIndex.load_more_trees_than_default (1 ms)
[ RUN      ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees
[       OK ] Flann_KMeansIndex.load_rejects_bad_branching_and_trees (0 ms)
[ RUN      ] Flann_KMeansIndex.destroy_after_truncated_load
[       OK ] Flann_KMeansIndex.destroy_after_truncated_load (406 ms)
[----------] 3 tests from Flann_KMeansIndex (408 ms total)

[----------] 3 tests from Flann_Heap
[ RUN      ] Flann_Heap.popMin_returns_sorted
[       OK ] Flann_Heap.popMin_returns_sorted (0 ms)
[ RUN      ] Flann_Heap.insert_respects_capacity
[       OK ] Flann_Heap.insert_respects_capacity (0 ms)
[ RUN      ] Flann_Heap.getPooledInstance_concurrent_usage
[       OK ] Flann_Heap.getPooledInstance_concurrent_usage (2 ms)
[----------] 3 tests from Flann_Heap (2 ms total)

[----------] Global test environment tear-down
[==========] 11 tests from 5 test cases ran. (414 ms total)
[  PASSED  ] 11 tests.
```

</details>

| Case | Result |
|---|---|
| `Flann_Index.radiusSearch_output_size_matches_returned_count` | PASS |
| `Flann_Index.empty_data_build_and_search` | PASS |
| `Flann_GenericIndex.empty_data_kdtree` | PASS |
| `Flann_LshTable.badarg` | PASS |
| `Flann_LshTable.bad_any_cast` | PASS |
| `Flann_KMeansIndex.load_more_trees_than_default` | PASS |
| `Flann_KMeansIndex.load_rejects_bad_branching_and_trees` | PASS |
| `Flann_KMeansIndex.destroy_after_truncated_load` | PASS |
| `Flann_Heap.popMin_returns_sorted` | PASS |
| `Flann_Heap.insert_respects_capacity` | PASS |
| `Flann_Heap.getPooledInstance_concurrent_usage` | PASS |

<a id="on-6"></a>

## 6. opencv_test_geometry · 331 passed

Geometric operations.

```sh
/usr/bin/opencv_test_geometry
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 331 tests from 108 test cases.
[----------] Global test environment set-up.
[----------] 1 test from usac_Homography
[ RUN      ] usac_Homography.accuracy
[       OK ] usac_Homography.accuracy (213 ms)
[----------] 1 test from usac_Homography (213 ms total)

[----------] 2 tests from usac_Fundamental
[ RUN      ] usac_Fundamental.accuracy
[       OK ] usac_Fundamental.accuracy (1181 ms)
[ RUN      ] usac_Fundamental.regression_19639
[       OK ] usac_Fundamental.regression_19639 (1 ms)
[----------] 2 tests from usac_Fundamental (1182 ms total)

[----------] 1 test from usac_P3P
[ RUN      ] usac_P3P.accuracy
[       OK ] usac_P3P.accuracy (892 ms)
[----------] 1 test from usac_P3P (892 ms total)

[----------] 1 test from usac_Affine2D
[ RUN      ] usac_Affine2D.accuracy
[       OK ] usac_Affine2D.accuracy (221 ms)
[----------] 1 test from usac_Affine2D (221 ms total)

[----------] 1 test from usac_testUsacParams
[ RUN      ] usac_testUsacParams.accuracy
[       OK ] usac_testUsacParams.accuracy (148 ms)
[----------] 1 test from usac_testUsacParams (148 ms total)

[----------] 1 test from usac_solvePnPRansac
[ RUN      ] usac_solvePnPRansac.regression_21105
[       OK ] usac_solvePnPRansac.regression_21105 (50 ms)
[----------] 1 test from usac_solvePnPRansac (50 ms total)

[----------] 5 tests from UndistortPointsTest
[ RUN      ] UndistortPointsTest.accuracy
[       OK ] UndistortPointsTest.accuracy (0 ms)
[ RUN      ] UndistortPointsTest.undistortImagePointsAccuracy
[       OK ] UndistortPointsTest.undistortImagePointsAccuracy (0 ms)
[ RUN      ] UndistortPointsTest.stop_criteria
[       OK ] UndistortPointsTest.stop_criteria (0 ms)
[ RUN      ] UndistortPointsTest.regression_14583
[       OK ] UndistortPointsTest.regression_14583 (0 ms)
[ RUN      ] UndistortPointsTest.regression_27916
[       OK ] UndistortPointsTest.regression_27916 (1 ms)
[----------] 5 tests from UndistortPointsTest (2 ms total)

[----------] 3 tests from Calib3d_UndistortPoints
[ RUN      ] Calib3d_UndistortPoints.badarg
[       OK ] Calib3d_UndistortPoints.badarg (1 ms)
[ RUN      ] Calib3d_UndistortPoints.inputShape
[       OK ] Calib3d_UndistortPoints.inputShape (0 ms)
[ RUN      ] Calib3d_UndistortPoints.outputShape
[       OK ] Calib3d_UndistortPoints.outputShape (0 ms)
[----------] 3 tests from Calib3d_UndistortPoints (1 ms total)

[----------] 1 test from Calib3d_InitUndistortRectifyMap
[ RUN      ] Calib3d_InitUndistortRectifyMap.badarg
[       OK ] Calib3d_InitUndistortRectifyMap.badarg (3 ms)
[----------] 1 test from Calib3d_InitUndistortRectifyMap (3 ms total)

[----------] 1 test from Calib3d_Undistort
[ RUN      ] Calib3d_Undistort.badarg
[       OK ] Calib3d_Undistort.badarg (1 ms)
[----------] 1 test from Calib3d_Undistort (1 ms total)

[----------] 1 test from Calib3d_DefaultNewCameraMatrix
[ RUN      ] Calib3d_DefaultNewCameraMatrix.accuracy
[       OK ] Calib3d_DefaultNewCameraMatrix.accuracy (2 ms)
[----------] 1 test from Calib3d_DefaultNewCameraMatrix (2 ms total)

[----------] 1 test from Calib3d_GetOptimalNewCameraMatrixNoDistortion
[ RUN      ] Calib3d_GetOptimalNewCameraMatrixNoDistortion.accuracy
[       OK ] Calib3d_GetOptimalNewCameraMatrixNoDistortion.accuracy (4 ms)
[----------] 1 test from Calib3d_GetOptimalNewCameraMatrixNoDistortion (4 ms total)

[----------] 1 test from Calib3d_UndistortImgproc
[ RUN      ] Calib3d_UndistortImgproc.accuracy
[       OK ] Calib3d_UndistortImgproc.accuracy (299 ms)
[----------] 1 test from Calib3d_UndistortImgproc (299 ms total)

[----------] 1 test from Calib3d_InitUndistortMap
[ RUN      ] Calib3d_InitUndistortMap.accuracy
[       OK ] Calib3d_InitUndistortMap.accuracy (143 ms)
[----------] 1 test from Calib3d_InitUndistortMap (143 ms total)

[----------] 1 test from Imgproc_undistort
[ RUN      ] Imgproc_undistort.regression_15286
[       OK ] Imgproc_undistort.regression_15286 (2 ms)
[----------] 1 test from Imgproc_undistort (2 ms total)

[----------] 1 test from Calib3d_initUndistortRectifyMap
[ RUN      ] Calib3d_initUndistortRectifyMap.regression_14467
[       OK ] Calib3d_initUndistortRectifyMap.regression_14467 (38 ms)
[----------] 1 test from Calib3d_initUndistortRectifyMap (38 ms total)

[----------] 1 test from Calib3d_initInverseRectificationMap
[ RUN      ] Calib3d_initInverseRectificationMap.regression_20165
[       OK ] Calib3d_initInverseRectificationMap.regression_20165 (296 ms)
[----------] 1 test from Calib3d_initInverseRectificationMap (296 ms total)

[----------] 2 tests from Calib3d_EstimateTranslation3D
[ RUN      ] Calib3d_EstimateTranslation3D.test4Points
[       OK ] Calib3d_EstimateTranslation3D.test4Points (0 ms)
[ RUN      ] Calib3d_EstimateTranslation3D.testNPoints
[       OK ] Calib3d_EstimateTranslation3D.testNPoints (0 ms)
[----------] 2 tests from Calib3d_EstimateTranslation3D (0 ms total)

[----------] 1 test from EstimateTranslation2D
[ RUN      ] EstimateTranslation2D.dont_change_inputs
[       OK ] EstimateTranslation2D.dont_change_inputs (0 ms)
[----------] 1 test from EstimateTranslation2D (0 ms total)

[----------] 1 test from Imgproc_Subdiv2D_getTriangleList
[ RUN      ] Imgproc_Subdiv2D_getTriangleList.regression_5788
[       OK ] Imgproc_Subdiv2D_getTriangleList.regression_5788 (0 ms)
[----------] 1 test from Imgproc_Subdiv2D_getTriangleList (0 ms total)

[----------] 3 tests from Imgproc_Subdiv2D
[ RUN      ] Imgproc_Subdiv2D.issue_25696
[       OK ] Imgproc_Subdiv2D.issue_25696 (0 ms)
[ RUN      ] Imgproc_Subdiv2D.rect2f_constructor_and_init
[       OK ] Imgproc_Subdiv2D.rect2f_constructor_and_init (0 ms)
[ RUN      ] Imgproc_Subdiv2D.rect2f_edge_cases
[       OK ] Imgproc_Subdiv2D.rect2f_edge_cases (0 ms)
[----------] 3 tests from Imgproc_Subdiv2D (0 ms total)

[----------] 1 test from Calib3d_SolveP3P
[ RUN      ] Calib3d_SolveP3P.accuracy
mode: no distortion, method: SOLVEPNP_P3P -> 93.7% (maxErrT: 0, maxErrR: 0, meanErrT: 0, meanErrR: 0, medErrT: 0, medErrR: 0)
approximate translation threshold for 0.7: 0, approximate rotation threshold for 0.7: 0
mode: no distortion, method: SOLVEPNP_AP3P -> 91.9% (maxErrT: 0, maxErrR: 0, meanErrT: 0, meanErrR: 0, medErrT: 0, medErrR: 0)
approximate translation threshold for 0.7: 0, approximate rotation threshold for 0.7: 0
mode: distorsion, method: SOLVEPNP_P3P -> 90.6% (maxErrT: 0, maxErrR: 0, meanErrT: 0, meanErrR: 0, medErrT: 0, medErrR: 0)
approximate translation threshold for 0.7: 0, approximate rotation threshold for 0.7: 0
mode: distorsion, method: SOLVEPNP_AP3P -> 92.7% (maxErrT: 0, maxErrR: 0, meanErrT: 0, meanErrR: 0, medErrT: 0, medErrR: 0)
approximate translation threshold for 0.7: 0, approximate rotation threshold for 0.7: 0
[       OK ] Calib3d_SolveP3P.accuracy (2449 ms)
[----------] 1 test from Calib3d_SolveP3P (2449 ms total)

[----------] 9 tests from Calib3d_SolvePnPRansac
[ RUN      ] Calib3d_SolvePnPRansac.accuracy
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 98.5% (maxErrT: 0.132075, maxErrR: 0.00723526, meanErrT: 0.000788792, meanErrR: 9.11842e-05, medErrT: 9.25611e-08, medErrR: 1.46991e-08)
approximate translation threshold for 0.7: 1.65806e-07, approximate rotation threshold for 0.7: 3.45612e-08
mode: no distortion, method: SOLVEPNP_EPNP -> 96.8% (maxErrT: 0.225888, maxErrR: 0.0312736, meanErrT: 0.00160052, meanErrR: 0.00021281, medErrT: 1.08324e-07, medErrR: 1.56384e-08)
approximate translation threshold for 0.7: 2.19234e-07, approximate rotation threshold for 0.7: 3.91644e-08
mode: no distortion, method: SOLVEPNP_P3P -> 96.8% (maxErrT: 0.225888, maxErrR: 0.0312736, meanErrT: 0.00160018, meanErrR: 0.000212809, medErrT: 1.08324e-07, medErrR: 1.56384e-08)
approximate translation threshold for 0.7: 2.19234e-07, approximate rotation threshold for 0.7: 3.91644e-08
mode: no distortion, method: SOLVEPNP_AP3P -> 96.8% (maxErrT: 0.225888, maxErrR: 0.0312736, meanErrT: 0.00160018, meanErrR: 0.000212809, medErrT: 1.08324e-07, medErrR: 1.56384e-08)
approximate translation threshold for 0.7: 2.19234e-07, approximate rotation threshold for 0.7: 3.91644e-08
mode: no distortion, method: SOLVEPNP_IPPE -> Skip for non-planar object
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: no distortion, method: SOLVEPNP_SQPNP -> 96.9% (maxErrT: 0.199028, maxErrR: 0.0117593, meanErrT: 0.00153169, meanErrR: 0.000142404, medErrT: 3.11926e-07, medErrR: 9.29665e-08)
approximate translation threshold for 0.7: 6.60183e-07, approximate rotation threshold for 0.7: 4.77647e-08

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 99.1% (maxErrT: 0.0512748, maxErrR: 0.00844748, meanErrT: 0.000467346, meanErrR: 6.21088e-05, medErrT: 9.80851e-08, medErrR: 1.45141e-08)
approximate translation threshold for 0.7: 1.74361e-07, approximate rotation threshold for 0.7: 1.78629e-08
mode: distorsion, method: SOLVEPNP_EPNP -> 97.7% (maxErrT: 0.346245, maxErrR: 0.0781367, meanErrT: 0.00131872, meanErrR: 0.00025771, medErrT: 1.1006e-07, medErrR: 1.58399e-08)
approximate translation threshold for 0.7: 2.36508e-07, approximate rotation threshold for 0.7: 4.94733e-08
mode: distorsion, method: SOLVEPNP_P3P -> 97.7% (maxErrT: 0.346245, maxErrR: 0.0781367, meanErrT: 0.00131872, meanErrR: 0.00025771, medErrT: 1.1006e-07, medErrR: 1.58399e-08)
approximate translation threshold for 0.7: 2.36508e-07, approximate rotation threshold for 0.7: 4.94733e-08
mode: distorsion, method: SOLVEPNP_AP3P -> 97.7% (maxErrT: 0.346245, maxErrR: 0.0781367, meanErrT: 0.00131872, meanErrR: 0.00025771, medErrT: 1.1006e-07, medErrR: 1.58399e-08)
approximate translation threshold for 0.7: 2.36508e-07, approximate rotation threshold for 0.7: 4.94733e-08
mode: distorsion, method: SOLVEPNP_IPPE -> Skip for non-planar object
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: distorsion, method: SOLVEPNP_SQPNP -> 97.8% (maxErrT: 0.140888, maxErrR: 0.00673647, meanErrT: 0.000941758, meanErrR: 9.8027e-05, medErrT: 3.61285e-07, medErrR: 9.90303e-08)
approximate translation threshold for 0.7: 7.55821e-07, approximate rotation threshold for 0.7: 1.68848e-07

[       OK ] Calib3d_SolvePnPRansac.accuracy (10327 ms)
[ RUN      ] Calib3d_SolvePnPRansac.accuracy_planar
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 99% (maxErrT: 0.000108399, maxErrR: 9.07659e-05, meanErrT: 3.86947e-07, meanErrR: 3.6709e-07, medErrT: 4.76339e-08, medErrR: 4.56318e-08)
approximate translation threshold for 0.7: 1.07131e-07, approximate rotation threshold for 0.7: 2.89836e-08
mode: no distortion, method: SOLVEPNP_EPNP -> 88.6% (maxErrT: 1.6991, maxErrR: 3.43635, meanErrT: 0.150196, meanErrR: 0.236758, medErrT: 7.11712e-08, medErrR: 5.05429e-08)
approximate translation threshold for 0.7: 7.05235e-08, approximate rotation threshold for 0.7: 1.61037e-07
mode: no distortion, method: SOLVEPNP_P3P -> 88.8% (maxErrT: 1.6991, maxErrR: 3.43635, meanErrT: 0.150177, meanErrR: 0.236758, medErrT: 7.13688e-08, medErrR: 5.05429e-08)
approximate translation threshold for 0.7: 1.72744e-07, approximate rotation threshold for 0.7: 2.09176e-08
mode: no distortion, method: SOLVEPNP_AP3P -> 88.8% (maxErrT: 1.6991, maxErrR: 3.43635, meanErrT: 0.150177, meanErrR: 0.236758, medErrT: 7.13688e-08, medErrR: 5.05429e-08)
approximate translation threshold for 0.7: 1.72744e-07, approximate rotation threshold for 0.7: 2.09176e-08
mode: no distortion, method: SOLVEPNP_IPPE -> 99% (maxErrT: 2.98303e-05, maxErrR: 3.89645e-05, meanErrT: 2.81311e-07, meanErrR: 3.06953e-07, medErrT: 7.44395e-08, medErrR: 8.90931e-08)
approximate translation threshold for 0.7: 1.25363e-07, approximate rotation threshold for 0.7: 1.18073e-07
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: no distortion, method: SOLVEPNP_SQPNP -> 99% (maxErrT: 2.62398e-05, maxErrR: 3.00058e-05, meanErrT: 1.36268e-07, meanErrR: 1.36782e-07, medErrT: 3.49979e-08, medErrR: 3.43731e-08)
approximate translation threshold for 0.7: 6.05495e-08, approximate rotation threshold for 0.7: 5.81039e-08

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 95.6% (maxErrT: 0.000186517, maxErrR: 4.3719e-05, meanErrT: 4.3396e-07, meanErrR: 2.66524e-07, medErrT: 4.81097e-08, medErrR: 4.28363e-08)
approximate translation threshold for 0.7: 7.99365e-08, approximate rotation threshold for 0.7: 7.03584e-08
mode: distorsion, method: SOLVEPNP_EPNP -> 81.7% (maxErrT: 2.06621, maxErrR: 3.45382, meanErrT: 0.176629, meanErrR: 0.279389, medErrT: 8.74594e-08, medErrR: 5.63877e-08)
approximate translation threshold for 0.7: 1.91657e-07, approximate rotation threshold for 0.7: 1.69496e-07
mode: distorsion, method: SOLVEPNP_P3P -> 82.1% (maxErrT: 2.06621, maxErrR: 3.45382, meanErrT: 0.178769, meanErrR: 0.282082, medErrT: 8.88954e-08, medErrR: 5.67319e-08)
approximate translation threshold for 0.7: 2.32802e-07, approximate rotation threshold for 0.7: 1.27349e-07
mode: distorsion, method: SOLVEPNP_AP3P -> 82.1% (maxErrT: 2.06621, maxErrR: 3.45382, meanErrT: 0.178769, meanErrR: 0.282082, medErrT: 8.88954e-08, medErrR: 5.67319e-08)
approximate translation threshold for 0.7: 2.32802e-07, approximate rotation threshold for 0.7: 1.27349e-07
mode: distorsion, method: SOLVEPNP_IPPE -> 91.4% (maxErrT: 2.04399, maxErrR: 2.49228, meanErrT: 0.0280801, meanErrR: 0.0316665, medErrT: 8.16137e-08, medErrR: 9.47273e-08)
approximate translation threshold for 0.7: 1.31079e-07, approximate rotation threshold for 0.7: 1.72895e-07
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: distorsion, method: SOLVEPNP_SQPNP -> 91.3% (maxErrT: 0.541955, maxErrR: 0.607042, meanErrT: 0.00634778, meanErrR: 0.00638285, medErrT: 4.35342e-08, medErrR: 4.16422e-08)
approximate translation threshold for 0.7: 9.17519e-08, approximate rotation threshold for 0.7: 8.13496e-08

[       OK ] Calib3d_SolvePnPRansac.accuracy_planar (3652 ms)
[ RUN      ] Calib3d_SolvePnPRansac.accuracy_planar_tag
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_EPNP -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_P3P -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_AP3P -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_IPPE -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_SQPNP -> 100% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_EPNP -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_P3P -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_AP3P -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_IPPE -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_SQPNP -> 97.4% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07

[       OK ] Calib3d_SolvePnPRansac.accuracy_planar_tag (435 ms)
[ RUN      ] Calib3d_SolvePnPRansac.concurrency
[       OK ] Calib3d_SolvePnPRansac.concurrency (2 ms)
[ RUN      ] Calib3d_SolvePnPRansac.input_type
[       OK ] Calib3d_SolvePnPRansac.input_type (3 ms)
[ RUN      ] Calib3d_SolvePnPRansac.double_support
[       OK ] Calib3d_SolvePnPRansac.double_support (0 ms)
[ RUN      ] Calib3d_SolvePnPRansac.bad_input_points_19253
[       OK ] Calib3d_SolvePnPRansac.bad_input_points_19253 (1 ms)
[ RUN      ] Calib3d_SolvePnPRansac.minPoints
[       OK ] Calib3d_SolvePnPRansac.minPoints (0 ms)
[ RUN      ] Calib3d_SolvePnPRansac.inputShape
[       OK ] Calib3d_SolvePnPRansac.inputShape (1 ms)
[----------] 9 tests from Calib3d_SolvePnPRansac (14421 ms total)

[----------] 12 tests from Calib3d_SolvePnP
[ RUN      ] Calib3d_SolvePnP.accuracy
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 97% (maxErrT: 5.62951e-05, maxErrR: 7.67023e-06, meanErrT: 2.89654e-07, meanErrR: 3.87656e-08, medErrT: 8.49541e-08, medErrR: 1.32944e-08)
approximate translation threshold for 0.7: 1.32781e-07, approximate rotation threshold for 0.7: 1.91942e-08
mode: no distortion, method: SOLVEPNP_EPNP -> 94.9% (maxErrT: 4.36376e-05, maxErrR: 1.84281e-06, meanErrT: 3.05791e-07, meanErrR: 3.88407e-08, medErrT: 1.11986e-07, medErrR: 1.70078e-08)
approximate translation threshold for 0.7: 2.00136e-07, approximate rotation threshold for 0.7: 1.97634e-08
mode: no distortion, method: SOLVEPNP_P3P -> 93.7% (maxErrT: 0.0592926, maxErrR: 0.00704324, meanErrT: 0.000104391, meanErrR: 1.26711e-05, medErrT: 1.36619e-05, medErrR: 1.65419e-06)
approximate translation threshold for 0.7: 2.3206e-05, approximate rotation threshold for 0.7: 2.8078e-06
mode: no distortion, method: SOLVEPNP_AP3P -> 93.7% (maxErrT: 0.0592926, maxErrR: 0.00704324, meanErrT: 0.000104391, meanErrR: 1.26711e-05, medErrT: 1.36619e-05, medErrR: 1.65419e-06)
approximate translation threshold for 0.7: 2.3206e-05, approximate rotation threshold for 0.7: 2.8078e-06
mode: no distortion, method: SOLVEPNP_IPPE -> Skip for non-planar object
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: no distortion, method: SOLVEPNP_SQPNP -> 86.1% (maxErrT: 8.75248e-05, maxErrR: 3.02627e-05, meanErrT: 9.41274e-07, meanErrR: 2.6639e-07, medErrT: 3.15096e-07, medErrR: 9.05074e-08)
approximate translation threshold for 0.7: 5.7702e-07, approximate rotation threshold for 0.7: 6.90766e-08

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 95.1% (maxErrT: 5.08343e-05, maxErrR: 7.4217e-06, meanErrT: 4.45092e-07, meanErrR: 6.44567e-08, medErrT: 9.51858e-08, medErrR: 1.39675e-08)
approximate translation threshold for 0.7: 1.43472e-07, approximate rotation threshold for 0.7: 2.37174e-08
mode: distorsion, method: SOLVEPNP_EPNP -> 94.3% (maxErrT: 0.00164872, maxErrR: 0.000328164, meanErrT: 1.98585e-06, meanErrR: 3.7083e-07, medErrT: 1.29158e-07, medErrR: 1.85702e-08)
approximate translation threshold for 0.7: 2.46446e-07, approximate rotation threshold for 0.7: 3.9434e-08
mode: distorsion, method: SOLVEPNP_P3P -> 90.6% (maxErrT: 0.0123806, maxErrR: 0.0015516, meanErrT: 7.49074e-05, meanErrR: 9.25383e-06, medErrT: 1.57865e-05, medErrR: 1.92379e-06)
approximate translation threshold for 0.7: 2.80643e-05, approximate rotation threshold for 0.7: 3.63697e-06
mode: distorsion, method: SOLVEPNP_AP3P -> 90.6% (maxErrT: 0.0123806, maxErrR: 0.0015516, meanErrT: 7.49074e-05, meanErrR: 9.25383e-06, medErrT: 1.57865e-05, medErrR: 1.92379e-06)
approximate translation threshold for 0.7: 2.80643e-05, approximate rotation threshold for 0.7: 3.63697e-06
mode: distorsion, method: SOLVEPNP_IPPE -> Skip for non-planar object
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: distorsion, method: SOLVEPNP_SQPNP -> 80.8% (maxErrT: 0.00048777, maxErrR: 3.46558e-05, meanErrT: 1.93058e-06, meanErrR: 4.32442e-07, medErrT: 3.42534e-07, medErrR: 1.01288e-07)
approximate translation threshold for 0.7: 6.50135e-07, approximate rotation threshold for 0.7: 9.52174e-08

[       OK ] Calib3d_SolvePnP.accuracy (7632 ms)
[ RUN      ] Calib3d_SolvePnP.accuracy_planar
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 98.4% (maxErrT: 7.76499e-06, maxErrR: 5.5414e-06, meanErrT: 1.29613e-07, meanErrR: 1.0598e-07, medErrT: 5.00021e-08, medErrR: 4.69391e-08)
approximate translation threshold for 0.7: 9.21648e-08, approximate rotation threshold for 0.7: 7.43541e-08
mode: no distortion, method: SOLVEPNP_EPNP -> 88.5% (maxErrT: 1.68116, maxErrR: 3.34269, meanErrT: 0.166819, meanErrR: 0.264442, medErrT: 8.26438e-08, medErrR: 5.69933e-08)
approximate translation threshold for 0.7: 1.99328e-07, approximate rotation threshold for 0.7: 3.1082e-08
mode: no distortion, method: SOLVEPNP_P3P -> 98.5% (maxErrT: 0.0078898, maxErrR: 0.00932353, meanErrT: 1.5733e-05, meanErrR: 1.9097e-05, medErrT: 8.43488e-07, medErrR: 1.07604e-06)
approximate translation threshold for 0.7: 1.57632e-06, approximate rotation threshold for 0.7: 2.60644e-06
mode: no distortion, method: SOLVEPNP_AP3P -> 98.5% (maxErrT: 0.0078898, maxErrR: 0.00932353, meanErrT: 1.5733e-05, meanErrR: 1.9097e-05, medErrT: 8.43488e-07, medErrR: 1.07604e-06)
approximate translation threshold for 0.7: 1.57632e-06, approximate rotation threshold for 0.7: 2.60644e-06
mode: no distortion, method: SOLVEPNP_IPPE -> 95.4% (maxErrT: 4.95259e-05, maxErrR: 5.36004e-05, meanErrT: 3.25933e-07, meanErrR: 3.69581e-07, medErrT: 7.86656e-08, medErrR: 9.10478e-08)
approximate translation threshold for 0.7: 1.27131e-07, approximate rotation threshold for 0.7: 1.35767e-07
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: no distortion, method: SOLVEPNP_SQPNP -> 97.6% (maxErrT: 2.35319e-05, maxErrR: 2.97748e-05, meanErrT: 1.72338e-07, meanErrR: 1.9116e-07, medErrT: 3.88413e-08, medErrR: 3.97733e-08)
approximate translation threshold for 0.7: 7.39251e-08, approximate rotation threshold for 0.7: 6.01455e-08

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 91% (maxErrT: 2.48573e+11, maxErrR: 8.95864e+09, meanErrT: 2.48574e+08, meanErrR: 8.96034e+06, medErrT: 4.65335e-08, medErrR: 4.43928e-08)
approximate translation threshold for 0.7: 8.28239e-08, approximate rotation threshold for 0.7: 7.7519e-08
mode: distorsion, method: SOLVEPNP_EPNP -> 81.6% (maxErrT: 998480, maxErrR: 3.28328, meanErrT: 1001.54, meanErrR: 0.299667, medErrT: 9.32491e-08, medErrR: 6.73522e-08)
approximate translation threshold for 0.7: 2.44955e-07, approximate rotation threshold for 0.7: 1.7104e-07
mode: distorsion, method: SOLVEPNP_P3P -> 99.1% (maxErrT: 0.488882, maxErrR: 0.607553, meanErrT: 0.000843091, meanErrR: 0.00104864, medErrT: 6.47744e-07, medErrR: 8.52438e-07)
approximate translation threshold for 0.7: 1.23155e-06, approximate rotation threshold for 0.7: 1.73771e-06
mode: distorsion, method: SOLVEPNP_AP3P -> 99.1% (maxErrT: 0.488882, maxErrR: 0.607553, meanErrT: 0.000843091, meanErrR: 0.00104864, medErrT: 6.47744e-07, medErrR: 8.52437e-07)
approximate translation threshold for 0.7: 1.23155e-06, approximate rotation threshold for 0.7: 1.73771e-06
mode: distorsion, method: SOLVEPNP_IPPE -> 89.7% (maxErrT: 1.94802, maxErrR: 3.30752, meanErrT: 0.0543902, meanErrR: 0.0652856, medErrT: 8.19591e-08, medErrR: 9.39488e-08)
approximate translation threshold for 0.7: 4.57159e-08, approximate rotation threshold for 0.7: 2.14212e-07
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> Skip for non-planar tag object
mode: distorsion, method: SOLVEPNP_SQPNP -> 85.7% (maxErrT: 1.1184, maxErrR: 1.35116, meanErrT: 0.0159049, meanErrR: 0.0159125, medErrT: 4.54133e-08, medErrR: 4.39013e-08)
approximate translation threshold for 0.7: 9.84396e-08, approximate rotation threshold for 0.7: 9.07836e-08

[       OK ] Calib3d_SolvePnP.accuracy_planar (1524 ms)
[ RUN      ] Calib3d_SolvePnP.accuracy_planar_tag
mode: no distortion, method: SOLVEPNP_ITERATIVE -> 79% (maxErrT: 0.00038185, maxErrR: 0.00106158, meanErrT: 2.20556e-06, meanErrR: 5.30514e-06, medErrT: 1.15577e-07, medErrR: 2.76269e-07)
approximate translation threshold for 0.7: 4.46791e-07, approximate rotation threshold for 0.7: 5.74513e-07
mode: no distortion, method: SOLVEPNP_EPNP -> 79% (maxErrT: 8.79176e+85, maxErrR: 3.64223, meanErrT: 8.79176e+82, meanErrR: 0.331912, medErrT: 1.51276e-05, medErrR: 2.86451e-06)
approximate translation threshold for 0.7: 0.000683826, approximate rotation threshold for 0.7: 2.17806e-06
mode: no distortion, method: SOLVEPNP_P3P -> 99.6% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_AP3P -> 99.6% (maxErrT: 4.40714e-05, maxErrR: 0.000657175, meanErrT: 6.14393e-07, meanErrR: 2.90417e-06, medErrT: 1.30751e-07, medErrR: 4.25884e-07)
approximate translation threshold for 0.7: 7.14069e-08, approximate rotation threshold for 0.7: 8.93715e-07
mode: no distortion, method: SOLVEPNP_IPPE -> 82.8% (maxErrT: 9.85242e-05, maxErrR: 0.000207779, meanErrT: 4.42897e-07, meanErrR: 1.47451e-06, medErrT: 9.29713e-08, medErrR: 2.94952e-07)
approximate translation threshold for 0.7: 4.80441e-08, approximate rotation threshold for 0.7: 5.96497e-07
mode: no distortion, method: SOLVEPNP_IPPE_SQUARE -> 82.8% (maxErrT: 9.85242e-05, maxErrR: 0.000207779, meanErrT: 4.42897e-07, meanErrR: 1.47451e-06, medErrT: 9.29714e-08, medErrR: 2.94952e-07)
approximate translation threshold for 0.7: 4.80441e-08, approximate rotation threshold for 0.7: 5.96497e-07
mode: no distortion, method: SOLVEPNP_SQPNP -> 84.5% (maxErrT: 0.000349342, maxErrR: 3.29931, meanErrT: 1.20212e-06, meanErrR: 0.00330268, medErrT: 9.21404e-08, medErrR: 2.80399e-07)
approximate translation threshold for 0.7: 4.09381e-07, approximate rotation threshold for 0.7: 4.07614e-07

mode: distorsion, method: SOLVEPNP_ITERATIVE -> 96.1% (maxErrT: 1.33455e+12, maxErrR: 1.13468e+13, meanErrT: 1.33472e+09, meanErrR: 1.13474e+10, medErrT: 1.08874e-07, medErrR: 3.0828e-07)
approximate translation threshold for 0.7: 7.67482e-07, approximate rotation threshold for 0.7: 3.82237e-07
mode: distorsion, method: SOLVEPNP_EPNP -> 76.7% (maxErrT: 1.60176e+83, maxErrR: 3.82323, meanErrT: 1.60176e+80, meanErrR: 0.407623, medErrT: 1.14965e-05, medErrR: 2.94725e-06)
approximate translation threshold for 0.7: 0.000866707, approximate rotation threshold for 0.7: 5.39385e-06
mode: distorsion, method: SOLVEPNP_P3P -> 96% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_AP3P -> 96% (maxErrT: 1.15719, maxErrR: 3.16031, meanErrT: 0.0150719, meanErrR: 0.0577386, medErrT: 1.4085e-07, medErrR: 4.46072e-07)
approximate translation threshold for 0.7: 3.00418e-07, approximate rotation threshold for 0.7: 9.38886e-07
mode: distorsion, method: SOLVEPNP_IPPE -> 96.1% (maxErrT: 1.45685, maxErrR: 3.1141, meanErrT: 0.018248, meanErrR: 0.0437797, medErrT: 1.06516e-07, medErrR: 3.2176e-07)
approximate translation threshold for 0.7: 3.05658e-07, approximate rotation threshold for 0.7: 6.13779e-07
mode: distorsion, method: SOLVEPNP_IPPE_SQUARE -> 96.1% (maxErrT: 1.45685, maxErrR: 3.1141, meanErrT: 0.018248, meanErrR: 0.0437797, medErrT: 1.06516e-07, medErrR: 3.2176e-07)
approximate translation threshold for 0.7: 3.05658e-07, approximate rotation threshold for 0.7: 6.13779e-07
mode: distorsion, method: SOLVEPNP_SQPNP -> 79.8% (maxErrT: 1.14284, maxErrR: 3.69024, meanErrT: 0.0186967, meanErrR: 0.0443596, medErrT: 1.07117e-07, medErrR: 3.08241e-07)
approximate translation threshold for 0.7: 1.23624e-07, approximate rotation threshold for 0.7: 6.45498e-07

[       OK ] Calib3d_SolvePnP.accuracy_planar_tag (810 ms)
[ RUN      ] Calib3d_SolvePnP.input_type
[       OK ] Calib3d_SolvePnP.input_type (5 ms)
[ RUN      ] Calib3d_SolvePnP.translation
[       OK ] Calib3d_SolvePnP.translation (1 ms)
[ RUN      ] Calib3d_SolvePnP.iterativeInitialGuess3pts
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999999716588352, -0.1999999201529902, 0.7500000077575514]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1500000041565106, -0.2000000060793622, 1.500000044434576]
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.7499997, 0.4000001, 0.33999979]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000002, 0.35000005, 1.5800003]
[       OK ] Calib3d_SolvePnP.iterativeInitialGuess3pts (1 ms)
[ RUN      ] Calib3d_SolvePnP.iterativeInitialGuess
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999999875537066, -0.199999981476208, 0.7499999974204727]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499999977095031, -0.1999999967129779, 1.499999991688749]
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.74999988, 0.39999974, 0.34]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000004, 0.35000005, 1.5800003]
[       OK ] Calib3d_SolvePnP.iterativeInitialGuess (0 ms)
[ RUN      ] Calib3d_SolvePnP.generic
[       OK ] Calib3d_SolvePnP.generic (6 ms)
[ RUN      ] Calib3d_SolvePnP.refine3pts

method: Levenberg-Marquardt
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999999716588352, -0.1999999201529902, 0.7500000077575514]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1500000041565106, -0.2000000060793622, 1.500000044434576]

method: Virtual Visual Servoing
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.3000000000000019, -0.1999999999999999, 0.75]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499999999999999, -0.1999999999999999, 1.5]

method: Levenberg-Marquardt
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.7499997, 0.4000001, 0.33999979]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000002, 0.35000005, 1.5800003]

method: Virtual Visual Servoing
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.7499997, 0.40000004, 0.33999982]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000002, 0.35000008, 1.5800004]
[       OK ] Calib3d_SolvePnP.refine3pts (0 ms)
[ RUN      ] Calib3d_SolvePnP.refine

method: Levenberg-Marquardt (C API)
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999999875537066, -0.199999981476208, 0.7499999974204727]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499999977095031, -0.1999999967129779, 1.499999991688749]

method: Levenberg-Marquardt (C++ API)
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999999875537066, -0.199999981476208, 0.7499999974204727]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499999977095031, -0.1999999967129779, 1.499999991688749]

method: Virtual Visual Servoing
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.3000000000000003, -0.2000000000000001, 0.7500000000000003]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.15, -0.2000000000000001, 1.5]

method: Levenberg-Marquardt (C API)
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.74999988, 0.39999974, 0.34]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000004, 0.35000005, 1.5800003]

method: Levenberg-Marquardt (C++ API)
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.74999988, 0.39999974, 0.34]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000004, 0.35000005, 1.5800003]

method: Virtual Visual Servoing
rvec_ground_truth: [-0.75, 0.40000001, 0.34]
rvec_est: [-0.74999994, 0.39999977, 0.34]
tvec_ground_truth: [-0.15000001, 0.34999999, 1.58]
tvec_est: [-0.15000004, 0.35000005, 1.5800003]

method: Levenberg-Marquardt (C API)
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est (EPnP): [0.2999446155498325, -0.2027353997338752, 0.7498066827408479]
rvec_est_refine: [0.3003364338228532, -0.2008763555285709, 0.7499818283035762]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est (EPnP): [0.1499982809450631, -0.2000995263210173, 1.500208329272847]
tvec_est_refine: [0.1499495923220765, -0.2000513377398031, 1.49983500657603]

method: Levenberg-Marquardt (C++ API)
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999446155498325, -0.2027353997338752, 0.7498066827408479]
rvec_est_refine: [0.3003364338228532, -0.2008763555285709, 0.7499818283035762]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499982809450631, -0.2000995263210173, 1.500208329272847]
tvec_est_refine: [0.1499495923220765, -0.2000513377398031, 1.49983500657603]

method: Virtual Visual Servoing
rvec_ground_truth: [0.3, -0.2, 0.75]
rvec_est: [0.2999446155498325, -0.2027353997338752, 0.7498066827408479]
rvec_est_refine: [0.3003325173178572, -0.2008676284556288, 0.7499844485827287]
tvec_ground_truth: [0.15, -0.2, 1.5]
tvec_est: [0.1499982809450631, -0.2000995263210173, 1.500208329272847]
tvec_est_refine: [0.1499499395641654, -0.2000524019584374, 1.499842110992068]
[       OK ] Calib3d_SolvePnP.refine (2 ms)
[ RUN      ] Calib3d_SolvePnP.inputShape
[       OK ] Calib3d_SolvePnP.inputShape (2 ms)
[ RUN      ] Calib3d_SolvePnP.regression_30402
[       OK ] Calib3d_SolvePnP.regression_30402 (0 ms)
[----------] 12 tests from Calib3d_SolvePnP (9984 ms total)

[----------] 1 test from AP3P
[ RUN      ] AP3P.ctheta1p_nan_23607
[       OK ] AP3P.ctheta1p_nan_23607 (0 ms)
[----------] 1 test from AP3P (0 ms total)

[----------] 4 tests from SamplingTest
[ RUN      ] SamplingTest.VoxelGridFilterSampling
[       OK ] SamplingTest.VoxelGridFilterSampling (0 ms)
[ RUN      ] SamplingTest.RandomSampling
[       OK ] SamplingTest.RandomSampling (0 ms)
[ RUN      ] SamplingTest.FarthestPointSampling
[       OK ] SamplingTest.FarthestPointSampling (0 ms)
[ RUN      ] SamplingTest.FarthestPointSamplingDoublePtCloud
[       OK ] SamplingTest.FarthestPointSamplingDoublePtCloud (0 ms)
[----------] 4 tests from SamplingTest (0 ms total)

[----------] 2 tests from SacSegmentationTest
[ RUN      ] SacSegmentationTest.PlaneSacSegmentation
[       OK ] SacSegmentationTest.PlaneSacSegmentation (27 ms)
[ RUN      ] SacSegmentationTest.SphereSacSegmentation
[       OK ] SacSegmentationTest.SphereSacSegmentation (175 ms)
[----------] 2 tests from SacSegmentationTest (202 ms total)

[----------] 3 tests from NormalEstimationTest
[ RUN      ] NormalEstimationTest.PlaneNormalEstimation
[       OK ] NormalEstimationTest.PlaneNormalEstimation (15 ms)
[ RUN      ] NormalEstimationTest.InternalKnnMatchesExternal
[       OK ] NormalEstimationTest.InternalKnnMatchesExternal (18 ms)
[ RUN      ] NormalEstimationTest.EmptyAndInvalidInputs
[       OK ] NormalEstimationTest.EmptyAndInvalidInputs (1 ms)
[----------] 3 tests from NormalEstimationTest (34 ms total)

[----------] 1 test from MSTStress
[ RUN      ] MSTStress.largeGraph
[       OK ] MSTStress.largeGraph (71 ms)
[----------] 1 test from MSTStress (71 ms total)

[----------] 1 test from Imgproc_ContourMoment
[ RUN      ] Imgproc_ContourMoment.small
[       OK ] Imgproc_ContourMoment.small (0 ms)
[----------] 1 test from Imgproc_ContourMoment (0 ms total)

[----------] 1 test from Imgproc_Moments
[ RUN      ] Imgproc_Moments.degenerateContours
[       OK ] Imgproc_Moments.degenerateContours (0 ms)
[----------] 1 test from Imgproc_Moments (0 ms total)

[----------] 20 tests from Imgproc_RotatedRectangleIntersection
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_1
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_1 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_2
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_2 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_3
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_3 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_4
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_4 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_5
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_5 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_6
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_6 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_7
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_7 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_8
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_8 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_9
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_9 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_10
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_10 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_11
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_11 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_12
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_12 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_13
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_13 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_14
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_14 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.regression_12221_1
[       OK ] Imgproc_RotatedRectangleIntersection.regression_12221_1 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.regression_12221_2
[       OK ] Imgproc_RotatedRectangleIntersection.regression_12221_2 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_21659
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_21659 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.regression_18520
[       OK ] Imgproc_RotatedRectangleIntersection.regression_18520 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.regression_19824
[       OK ] Imgproc_RotatedRectangleIntersection.regression_19824 (0 ms)
[ RUN      ] Imgproc_RotatedRectangleIntersection.accuracy_23546
[       OK ] Imgproc_RotatedRectangleIntersection.accuracy_23546 (0 ms)
[----------] 20 tests from Imgproc_RotatedRectangleIntersection (0 ms total)

[----------] 11 tests from Imgproc_IntersectConvexConvex
[ RUN      ] Imgproc_IntersectConvexConvex.no_intersection
[       OK ] Imgproc_IntersectConvexConvex.no_intersection (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_1
[       OK ] Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_1 (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_2
[       OK ] Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_2 (1 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_with_1_vertex_on_edge
[       OK ] Imgproc_IntersectConvexConvex.intersection_with_1_vertex_on_edge (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_with_2_vertices_on_edge
[       OK ] Imgproc_IntersectConvexConvex.intersection_with_2_vertices_on_edge (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_1
[       OK ] Imgproc_IntersectConvexConvex.intersection_1 (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_2
[       OK ] Imgproc_IntersectConvexConvex.intersection_2 (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_3
[       OK ] Imgproc_IntersectConvexConvex.intersection_3 (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_4
[       OK ] Imgproc_IntersectConvexConvex.intersection_4 (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.not_convex
[       OK ] Imgproc_IntersectConvexConvex.not_convex (0 ms)
[ RUN      ] Imgproc_IntersectConvexConvex.intersection_at_line_transition
[       OK ] Imgproc_IntersectConvexConvex.intersection_at_line_transition (0 ms)
[----------] 11 tests from Imgproc_IntersectConvexConvex (1 ms total)

[----------] 2 tests from Calib3d_DecomposeHomography
[ RUN      ] Calib3d_DecomposeHomography.regression
[       OK ] Calib3d_DecomposeHomography.regression (0 ms)
[ RUN      ] Calib3d_DecomposeHomography.issue_4978
[       OK ] Calib3d_DecomposeHomography.issue_4978 (0 ms)
[----------] 2 tests from Calib3d_DecomposeHomography (0 ms total)

[----------] 6 tests from Calib3d_Homography
[ RUN      ] Calib3d_Homography.accuracy
[       OK ] Calib3d_Homography.accuracy (3644 ms)
[ RUN      ] Calib3d_Homography.EKcase
ninliers: 10, inliers err: 0.0027
[       OK ] Calib3d_Homography.EKcase (4 ms)
[ RUN      ] Calib3d_Homography.fromImages
[       OK ] Calib3d_Homography.fromImages (10 ms)
[ RUN      ] Calib3d_Homography.minPoints
npoints = 2
[       OK ] Calib3d_Homography.minPoints (0 ms)
[ RUN      ] Calib3d_Homography.not_normalized
[       OK ] Calib3d_Homography.not_normalized (1 ms)
[ RUN      ] Calib3d_Homography.Refine
[       OK ] Calib3d_Homography.Refine (1 ms)
[----------] 6 tests from Calib3d_Homography (3660 ms total)

[----------] 1 test from Calib3d_ConvertHomogeneoous
[ RUN      ] Calib3d_ConvertHomogeneoous.accuracy
[       OK ] Calib3d_ConvertHomogeneoous.accuracy (11 ms)
[----------] 1 test from Calib3d_ConvertHomogeneoous (11 ms total)

[----------] 1 test from Calib3d_ComputeEpilines
[ RUN      ] Calib3d_ComputeEpilines.accuracy
[       OK ] Calib3d_ComputeEpilines.accuracy (4 ms)
[----------] 1 test from Calib3d_ComputeEpilines (5 ms total)

[----------] 2 tests from Calib3d_FindFundamentalMat
[ RUN      ] Calib3d_FindFundamentalMat.correctMatches
[       OK ] Calib3d_FindFundamentalMat.correctMatches (0 ms)
[ RUN      ] Calib3d_FindFundamentalMat.Crash
[       OK ] Calib3d_FindFundamentalMat.Crash (0 ms)
[----------] 2 tests from Calib3d_FindFundamentalMat (0 ms total)

[----------] 1 test from Geometry_SampsonDistance
[ RUN      ] Geometry_SampsonDistance.invalid_inputs
[       OK ] Geometry_SampsonDistance.invalid_inputs (0 ms)
[----------] 1 test from Geometry_SampsonDistance (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_1
[ RUN      ] Imgproc_FitEllipseDirect_Issue_1.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_1.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_1 (1 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_2
[ RUN      ] Imgproc_FitEllipseDirect_Issue_2.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_2.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_2 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_3
[ RUN      ] Imgproc_FitEllipseDirect_Issue_3.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_3.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_3 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_4
[ RUN      ] Imgproc_FitEllipseDirect_Issue_4.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_4.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_4 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_5
[ RUN      ] Imgproc_FitEllipseDirect_Issue_5.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_5.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_5 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_6
[ RUN      ] Imgproc_FitEllipseDirect_Issue_6.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_6.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_6 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_Issue_7
[ RUN      ] Imgproc_FitEllipseDirect_Issue_7.accuracy
[       OK ] Imgproc_FitEllipseDirect_Issue_7.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_Issue_7 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_NearCircular
[ RUN      ] Imgproc_FitEllipseDirect_NearCircular.accuracy
[       OK ] Imgproc_FitEllipseDirect_NearCircular.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_NearCircular (0 ms total)

[----------] 1 test from Imgproc_FitEllipseDirect_HorizontalLine
[ RUN      ] Imgproc_FitEllipseDirect_HorizontalLine.accuracy
[       OK ] Imgproc_FitEllipseDirect_HorizontalLine.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseDirect_HorizontalLine (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_1
[ RUN      ] Imgproc_FitEllipseAMS_Issue_1.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_1.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_1 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_2
[ RUN      ] Imgproc_FitEllipseAMS_Issue_2.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_2.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_2 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_3
[ RUN      ] Imgproc_FitEllipseAMS_Issue_3.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_3.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_3 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_4
[ RUN      ] Imgproc_FitEllipseAMS_Issue_4.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_4.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_4 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_5
[ RUN      ] Imgproc_FitEllipseAMS_Issue_5.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_5.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_5 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_6
[ RUN      ] Imgproc_FitEllipseAMS_Issue_6.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_6.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_6 (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_Issue_7
[ RUN      ] Imgproc_FitEllipseAMS_Issue_7.accuracy
[       OK ] Imgproc_FitEllipseAMS_Issue_7.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_Issue_7 (1 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_NearCircular
[ RUN      ] Imgproc_FitEllipseAMS_NearCircular.accuracy
[       OK ] Imgproc_FitEllipseAMS_NearCircular.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_NearCircular (0 ms total)

[----------] 1 test from Imgproc_FitEllipseAMS_HorizontalLine
[ RUN      ] Imgproc_FitEllipseAMS_HorizontalLine.accuracy
[       OK ] Imgproc_FitEllipseAMS_HorizontalLine.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipseAMS_HorizontalLine (0 ms total)

[----------] 1 test from Imgproc_FitEllipse_Issue_4515
[ RUN      ] Imgproc_FitEllipse_Issue_4515.accuracy
[       OK ] Imgproc_FitEllipse_Issue_4515.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipse_Issue_4515 (0 ms total)

[----------] 1 test from Imgproc_FitEllipse_Issue_6544
[ RUN      ] Imgproc_FitEllipse_Issue_6544.accuracy
[       OK ] Imgproc_FitEllipse_Issue_6544.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipse_Issue_6544 (0 ms total)

[----------] 1 test from Imgproc_FitEllipse_Issue_10270
[ RUN      ] Imgproc_FitEllipse_Issue_10270.accuracy
[       OK ] Imgproc_FitEllipse_Issue_10270.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipse_Issue_10270 (0 ms total)

[----------] 1 test from Imgproc_FitEllipse_JavaCase
[ RUN      ] Imgproc_FitEllipse_JavaCase.accuracy
[       OK ] Imgproc_FitEllipse_JavaCase.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipse_JavaCase (0 ms total)

[----------] 1 test from Imgproc_FitEllipse_HorizontalLine
[ RUN      ] Imgproc_FitEllipse_HorizontalLine.accuracy
[       OK ] Imgproc_FitEllipse_HorizontalLine.accuracy (0 ms)
[----------] 1 test from Imgproc_FitEllipse_HorizontalLine (0 ms total)

[----------] 5 tests from Imgproc_getClosestEllipsePoints
[ RUN      ] Imgproc_getClosestEllipsePoints.ellipse_mse
[       OK ] Imgproc_getClosestEllipsePoints.ellipse_mse (0 ms)
[ RUN      ] Imgproc_getClosestEllipsePoints.circle_center
[       OK ] Imgproc_getClosestEllipsePoints.circle_center (0 ms)
[ RUN      ] Imgproc_getClosestEllipsePoints.near_center
[       OK ] Imgproc_getClosestEllipsePoints.near_center (0 ms)
[ RUN      ] Imgproc_getClosestEllipsePoints.near_center_nonzero_center
[       OK ] Imgproc_getClosestEllipsePoints.near_center_nonzero_center (0 ms)
[ RUN      ] Imgproc_getClosestEllipsePoints.ellipse_mse_2
[       OK ] Imgproc_getClosestEllipsePoints.ellipse_mse_2 (0 ms)
[----------] 5 tests from Imgproc_getClosestEllipsePoints (0 ms total)

[----------] 11 tests from fisheyeTest
[ RUN      ] fisheyeTest.projectPoints
[       OK ] fisheyeTest.projectPoints (1 ms)
[ RUN      ] fisheyeTest.distortUndistortPoints
[       OK ] fisheyeTest.distortUndistortPoints (0 ms)
[ RUN      ] fisheyeTest.distortUndistortPointsNewCameraFixed
[       OK ] fisheyeTest.distortUndistortPointsNewCameraFixed (0 ms)
[ RUN      ] fisheyeTest.distortUndistortPointsNewCameraRandom
[       OK ] fisheyeTest.distortUndistortPointsNewCameraRandom (1 ms)
[ RUN      ] fisheyeTest.undistortPointsFastPathMatchesScalar
[       OK ] fisheyeTest.undistortPointsFastPathMatchesScalar (7 ms)
[ RUN      ] fisheyeTest.undistortPointsSentinelMatchesScalar
[       OK ] fisheyeTest.undistortPointsSentinelMatchesScalar (0 ms)
[ RUN      ] fisheyeTest.solvePnP
[       OK ] fisheyeTest.solvePnP (0 ms)
[ RUN      ] fisheyeTest.solvePnPRansac
[       OK ] fisheyeTest.solvePnPRansac (1 ms)
[ RUN      ] fisheyeTest.undistortImage
[       OK ] fisheyeTest.undistortImage (150 ms)
[ RUN      ] fisheyeTest.undistortAndDistortImage
[       OK ] fisheyeTest.undistortAndDistortImage (254 ms)
[ RUN      ] fisheyeTest.jacobians
[       OK ] fisheyeTest.jacobians (1 ms)
[----------] 11 tests from fisheyeTest (415 ms total)

[----------] 1 test from Calib3d_FilterDecomposeHomography
[ RUN      ] Calib3d_FilterDecomposeHomography.regression
[       OK ] Calib3d_FilterDecomposeHomography.regression (0 ms)
[----------] 1 test from Calib3d_FilterDecomposeHomography (0 ms total)

[----------] 3 tests from Calib3d_DecomposeProjectionMatrix
[ RUN      ] Calib3d_DecomposeProjectionMatrix.accuracy
[       OK ] Calib3d_DecomposeProjectionMatrix.accuracy (0 ms)
[ RUN      ] Calib3d_DecomposeProjectionMatrix.degenerate_cases
[       OK ] Calib3d_DecomposeProjectionMatrix.degenerate_cases (0 ms)
[ RUN      ] Calib3d_DecomposeProjectionMatrix.bug_23733
[       OK ] Calib3d_DecomposeProjectionMatrix.bug_23733 (0 ms)
[----------] 3 tests from Calib3d_DecomposeProjectionMatrix (0 ms total)

[----------] 2 tests from minEnclosingCircle
[ RUN      ] minEnclosingCircle.basic_test
[       OK ] minEnclosingCircle.basic_test (1 ms)
[ RUN      ] minEnclosingCircle.three_points
[       OK ] minEnclosingCircle.three_points (0 ms)
[----------] 2 tests from minEnclosingCircle (1 ms total)

[----------] 2 tests from Imgproc_minEnclosingCircle
[ RUN      ] Imgproc_minEnclosingCircle.regression_16051
[       OK ] Imgproc_minEnclosingCircle.regression_16051 (0 ms)
[ RUN      ] Imgproc_minEnclosingCircle.regression_27891
[       OK ] Imgproc_minEnclosingCircle.regression_27891 (0 ms)
[----------] 2 tests from Imgproc_minEnclosingCircle (0 ms total)

[----------] 2 tests from Imgproc_FitLine
[ RUN      ] Imgproc_FitLine.regression_15083
[       OK ] Imgproc_FitLine.regression_15083 (1 ms)
[ RUN      ] Imgproc_FitLine.regression_4903
[       OK ] Imgproc_FitLine.regression_4903 (0 ms)
[----------] 2 tests from Imgproc_FitLine (1 ms total)

[----------] 1 test from Imgproc_ConvexityDefects
[ RUN      ] Imgproc_ConvexityDefects.ordering_4539
[       OK ] Imgproc_ConvexityDefects.ordering_4539 (8 ms)
[----------] 1 test from Imgproc_ConvexityDefects (9 ms total)

[----------] 1 test from Imgproc_ConvexHull
[ RUN      ] Imgproc_ConvexHull.overflow
[       OK ] Imgproc_ConvexHull.overflow (0 ms)
[----------] 1 test from Imgproc_ConvexHull (0 ms total)

[----------] 6 tests from Imgproc_minAreaRect
[ RUN      ] Imgproc_minAreaRect.reproducer_18157
[       OK ] Imgproc_minAreaRect.reproducer_18157 (0 ms)
[ RUN      ] Imgproc_minAreaRect.reproducer_19769_lightweight
[       OK ] Imgproc_minAreaRect.reproducer_19769_lightweight (0 ms)
[ RUN      ] Imgproc_minAreaRect.reproducer_19769
[       OK ] Imgproc_minAreaRect.reproducer_19769 (0 ms)
[ RUN      ] Imgproc_minAreaRect.roundtrip_accuracy
[       OK ] Imgproc_minAreaRect.roundtrip_accuracy (0 ms)
[ RUN      ] Imgproc_minAreaRect.reproducer_21482
[       OK ] Imgproc_minAreaRect.reproducer_21482 (0 ms)
[ RUN      ] Imgproc_minAreaRect.reproducer_21482_small_values
[       OK ] Imgproc_minAreaRect.reproducer_21482_small_values (0 ms)
[----------] 6 tests from Imgproc_minAreaRect (0 ms total)

[----------] 1 test from Imgproc_PointPolygonTest
[ RUN      ] Imgproc_PointPolygonTest.regression_10222
[       OK ] Imgproc_PointPolygonTest.regression_10222 (0 ms)
[----------] 1 test from Imgproc_PointPolygonTest (0 ms total)

[----------] 3 tests from Imgproc_minEnclosingTriangle
[ RUN      ] Imgproc_minEnclosingTriangle.regression_17585
[       OK ] Imgproc_minEnclosingTriangle.regression_17585 (0 ms)
[ RUN      ] Imgproc_minEnclosingTriangle.regression_20890
[       OK ] Imgproc_minEnclosingTriangle.regression_20890 (0 ms)
[ RUN      ] Imgproc_minEnclosingTriangle.regression_mat_with_diff_channels
[       OK ] Imgproc_minEnclosingTriangle.regression_mat_with_diff_channels (0 ms)
[----------] 3 tests from Imgproc_minEnclosingTriangle (0 ms total)

[----------] 1 test from fitEllipse
[ RUN      ] fitEllipse.small
[       OK ] fitEllipse.small (0 ms)
[----------] 1 test from fitEllipse (0 ms total)

[----------] 5 tests from minEnclosingPolygon
[ RUN      ] minEnclosingPolygon.input_errors
[       OK ] minEnclosingPolygon.input_errors (0 ms)
[ RUN      ] minEnclosingPolygon.input_corner_cases
[ WARN:0@34.766] global min_enclosing_convex_polygon.cpp:1034 minEnclosingConvexPolygon convex hull of size 2 must have equal or more different points than k = 3
[ WARN:0@34.766] global min_enclosing_convex_polygon.cpp:1034 minEnclosingConvexPolygon convex hull of size 2 must have equal or more different points than k = 3
[       OK ] minEnclosingPolygon.input_corner_cases (0 ms)
[ RUN      ] minEnclosingPolygon.unit_circle
[       OK ] minEnclosingPolygon.unit_circle (10 ms)
[ RUN      ] minEnclosingPolygon.random_points
[       OK ] minEnclosingPolygon.random_points (0 ms)
[ RUN      ] minEnclosingPolygon.pentagon
[       OK ] minEnclosingPolygon.pentagon (0 ms)
[----------] 5 tests from minEnclosingPolygon (10 ms total)

[----------] 1 test from Calib3d_ComposeRT
[ RUN      ] Calib3d_ComposeRT.accuracy
[       OK ] Calib3d_ComposeRT.accuracy (0 ms)
[----------] 1 test from Calib3d_ComposeRT (0 ms total)

[----------] 3 tests from Calib3d_ProjectPoints_CPP
[ RUN      ] Calib3d_ProjectPoints_CPP.regression
[       OK ] Calib3d_ProjectPoints_CPP.regression (1 ms)
[ RUN      ] Calib3d_ProjectPoints_CPP.inputShape
[       OK ] Calib3d_ProjectPoints_CPP.inputShape (0 ms)
[ RUN      ] Calib3d_ProjectPoints_CPP.outputShape
[       OK ] Calib3d_ProjectPoints_CPP.outputShape (0 ms)
[----------] 3 tests from Calib3d_ProjectPoints_CPP (1 ms total)

[----------] 2 tests from cameraCalibrationTiltTest
[ RUN      ] cameraCalibrationTiltTest.projectPoints
[       OK ] cameraCalibrationTiltTest.projectPoints (10 ms)
[ RUN      ] cameraCalibrationTiltTest.undistortPoints
[       OK ] cameraCalibrationTiltTest.undistortPoints (1 ms)
[----------] 2 tests from cameraCalibrationTiltTest (11 ms total)

[----------] 1 test from Calib3d_Triangulate
[ RUN      ] Calib3d_Triangulate.accuracy
[1]:
	res0: [0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333]
	res: [5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357]
[1]:
	res0: [0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333;
 0, -5, 8.333333]
	res: [5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357;
 5.8309156e-06, -4.9832892, 8.3332357]
[2]:
	res0: [-81.04953, -215.7028, 2401.6455]
	res: [-81.051872, -215.76671, 2402.363]
[       OK ] Calib3d_Triangulate.accuracy (0 ms)
[----------] 1 test from Calib3d_Triangulate (0 ms total)

[----------] 1 test from CV_RecoverPoseTest
[ RUN      ] CV_RecoverPoseTest.regression_15341
[       OK ] CV_RecoverPoseTest.regression_15341 (77 ms)
[----------] 1 test from CV_RecoverPoseTest (77 ms total)

[----------] 1 test from Calib3d_CalibrationMatrixValues_CPP
[ RUN      ] Calib3d_CalibrationMatrixValues_CPP.accuracy
[       OK ] Calib3d_CalibrationMatrixValues_CPP.accuracy (0 ms)
[----------] 1 test from Calib3d_CalibrationMatrixValues_CPP (0 ms total)

[----------] 3 tests from Imgproc_BoundingRect
[ RUN      ] Imgproc_BoundingRect.bug_24217
[       OK ] Imgproc_BoundingRect.bug_24217 (0 ms)
[ RUN      ] Imgproc_BoundingRect.bool_mask_29578
[       OK ] Imgproc_BoundingRect.bool_mask_29578 (0 ms)
[ RUN      ] Imgproc_BoundingRect.out_of_int_range_29837
[       OK ] Imgproc_BoundingRect.out_of_int_range_29837 (0 ms)
[----------] 3 tests from Imgproc_BoundingRect (0 ms total)

[----------] 1 test from Geometry_MinEnclosingTriangle
[ RUN      ] Geometry_MinEnclosingTriangle.empty_and_collinear
[       OK ] Geometry_MinEnclosingTriangle.empty_and_collinear (0 ms)
[----------] 1 test from Geometry_MinEnclosingTriangle (0 ms total)

[----------] 1 test from Geometry_ArcLength
[ RUN      ] Geometry_ArcLength.simple_square
[       OK ] Geometry_ArcLength.simple_square (0 ms)
[----------] 1 test from Geometry_ArcLength (0 ms total)

[----------] 3 tests from Geometry_ApproxPoly
[ RUN      ] Geometry_ApproxPoly.accuracy
[       OK ] Geometry_ApproxPoly.accuracy (2 ms)
[ RUN      ] Geometry_ApproxPoly.bad_epsilon
[       OK ] Geometry_ApproxPoly.bad_epsilon (0 ms)
[ RUN      ] Geometry_ApproxPoly.distance_between_point_and_segment
[       OK ] Geometry_ApproxPoly.distance_between_point_and_segment (0 ms)
[----------] 3 tests from Geometry_ApproxPoly (2 ms total)

[----------] 3 tests from ApproxPolyN
[ RUN      ] ApproxPolyN.accuracyInt
[       OK ] ApproxPolyN.accuracyInt (1 ms)
[ RUN      ] ApproxPolyN.accuracyFloat
[       OK ] ApproxPolyN.accuracyFloat (0 ms)
[ RUN      ] ApproxPolyN.bad_args
[       OK ] ApproxPolyN.bad_args (1 ms)
[----------] 3 tests from ApproxPolyN (2 ms total)

[----------] 1 test from EstimateAffinePartial2D
[ RUN      ] EstimateAffinePartial2D.issue_14259_dont_change_inputs
[       OK ] EstimateAffinePartial2D.issue_14259_dont_change_inputs (0 ms)
[----------] 1 test from EstimateAffinePartial2D (0 ms total)

[----------] 3 tests from Calib3d_EstimateAffine3D
[ RUN      ] Calib3d_EstimateAffine3D.accuracy
[       OK ] Calib3d_EstimateAffine3D.accuracy (0 ms)
[ RUN      ] Calib3d_EstimateAffine3D.regression_16007
[       OK ] Calib3d_EstimateAffine3D.regression_16007 (0 ms)
[ RUN      ] Calib3d_EstimateAffine3D.umeyama_3_pt
[       OK ] Calib3d_EstimateAffine3D.umeyama_3_pt (0 ms)
[----------] 3 tests from Calib3d_EstimateAffine3D (0 ms total)

[----------] 2 tests from Calib3d_Affine3f
[ RUN      ] Calib3d_Affine3f.accuracy
[       OK ] Calib3d_Affine3f.accuracy (0 ms)
[ RUN      ] Calib3d_Affine3f.accuracy_rvec
[       OK ] Calib3d_Affine3f.accuracy_rvec (1 ms)
[----------] 2 tests from Calib3d_Affine3f (1 ms total)

[----------] 1 test from EstimateAffine2D
[ RUN      ] EstimateAffine2D.issue_14259_dont_change_inputs
[       OK ] EstimateAffine2D.issue_14259_dont_change_inputs (0 ms)
[----------] 1 test from EstimateAffine2D (0 ms total)

[----------] 10 tests from Calib3d/usac_Essential
[ RUN      ] Calib3d/usac_Essential.accuracy/0, where GetParam() = USAC_DEFAULT
[       OK ] Calib3d/usac_Essential.accuracy/0 (43 ms)
[ RUN      ] Calib3d/usac_Essential.accuracy/1, where GetParam() = USAC_ACCURATE
[       OK ] Calib3d/usac_Essential.accuracy/1 (48 ms)
[ RUN      ] Calib3d/usac_Essential.accuracy/2, where GetParam() = USAC_PROSAC
[       OK ] Calib3d/usac_Essential.accuracy/2 (20 ms)
[ RUN      ] Calib3d/usac_Essential.accuracy/3, where GetParam() = USAC_FAST
[       OK ] Calib3d/usac_Essential.accuracy/3 (42 ms)
[ RUN      ] Calib3d/usac_Essential.accuracy/4, where GetParam() = USAC_MAGSAC
[       OK ] Calib3d/usac_Essential.accuracy/4 (56 ms)
[ RUN      ] Calib3d/usac_Essential.maxiters/0, where GetParam() = USAC_DEFAULT
[       OK ] Calib3d/usac_Essential.maxiters/0 (7 ms)
[ RUN      ] Calib3d/usac_Essential.maxiters/1, where GetParam() = USAC_ACCURATE
[       OK ] Calib3d/usac_Essential.maxiters/1 (7 ms)
[ RUN      ] Calib3d/usac_Essential.maxiters/2, where GetParam() = USAC_PROSAC
[       OK ] Calib3d/usac_Essential.maxiters/2 (18 ms)
[ RUN      ] Calib3d/usac_Essential.maxiters/3, where GetParam() = USAC_FAST
[       OK ] Calib3d/usac_Essential.maxiters/3 (9 ms)
[ RUN      ] Calib3d/usac_Essential.maxiters/4, where GetParam() = USAC_MAGSAC
[       OK ] Calib3d/usac_Essential.maxiters/4 (31 ms)
[----------] 10 tests from Calib3d/usac_Essential (282 ms total)

[----------] 6 tests from Calib3d/EstimateTranslation2D
[ RUN      ] Calib3d/EstimateTranslation2D.test1Point/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateTranslation2D.test1Point/0 (1 ms)
[ RUN      ] Calib3d/EstimateTranslation2D.test1Point/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateTranslation2D.test1Point/1 (2 ms)
[ RUN      ] Calib3d/EstimateTranslation2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateTranslation2D.testNPoints/0 (6 ms)
[ RUN      ] Calib3d/EstimateTranslation2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateTranslation2D.testNPoints/1 (6 ms)
[ RUN      ] Calib3d/EstimateTranslation2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateTranslation2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateTranslation2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateTranslation2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateTranslation2D (15 ms total)

[----------] 16 tests from MST
[ RUN      ] MST.checkCorrectness/TestCase_0_Prim_Nodes_4_Edges_5_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MST.checkCorrectness/TestCase_0_Prim_Nodes_4_Edges_5_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_1_Kruskal_Nodes_4_Edges_5_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MST.checkCorrectness/TestCase_1_Kruskal_Nodes_4_Edges_5_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_2_Prim_Nodes_2_Edges_1_ExpectedEdges_1, where GetParam() = (0, 2, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> })
[       OK ] MST.checkCorrectness/TestCase_2_Prim_Nodes_2_Edges_1_ExpectedEdges_1 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_3_Kruskal_Nodes_2_Edges_1_ExpectedEdges_1, where GetParam() = (1, 2, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> })
[       OK ] MST.checkCorrectness/TestCase_3_Kruskal_Nodes_2_Edges_1_ExpectedEdges_1 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_4_Prim_Nodes_4_Edges_6_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <00-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F> })
[       OK ] MST.checkCorrectness/TestCase_4_Prim_Nodes_4_Edges_6_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_5_Kruskal_Nodes_4_Edges_6_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <00-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F> })
[       OK ] MST.checkCorrectness/TestCase_5_Kruskal_Nodes_4_Edges_6_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_6_Prim_Nodes_4_Edges_3_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> })
[       OK ] MST.checkCorrectness/TestCase_6_Prim_Nodes_4_Edges_3_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_7_Kruskal_Nodes_4_Edges_3_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> })
[       OK ] MST.checkCorrectness/TestCase_7_Kruskal_Nodes_4_Edges_3_ExpectedEdges_3 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_8_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 22-6E 4E-25 03-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F> })
[       OK ] MST.checkCorrectness/TestCase_8_Prim_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_9_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 22-6E 4E-25 03-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F> })
[       OK ] MST.checkCorrectness/TestCase_9_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_10_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E> })
[       OK ] MST.checkCorrectness/TestCase_10_Prim_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_11_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E> })
[       OK ] MST.checkCorrectness/TestCase_11_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_12_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> })
[       OK ] MST.checkCorrectness/TestCase_12_Prim_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_13_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> })
[       OK ] MST.checkCorrectness/TestCase_13_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_14_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-BF>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> }, { 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> })
[       OK ] MST.checkCorrectness/TestCase_14_Prim_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[ RUN      ] MST.checkCorrectness/TestCase_15_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-BF>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> }, { 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0> })
[       OK ] MST.checkCorrectness/TestCase_15_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2 (0 ms)
[----------] 16 tests from MST (1 ms total)

[----------] 9 tests from MSTNegative
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_0_Nodes_5_Edges_3, where GetParam() = (5, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <03-00 00-00 04-00 00-00 00-00 00-00 00-00 08-40> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_0_Nodes_5_Edges_3 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_1_Nodes_8_Edges_6, where GetParam() = (8, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 10-40>, 16-byte object <05-00 00-00 06-00 00-00 00-00 00-00 00-00 14-40>, 16-byte object <06-00 00-00 07-00 00-00 00-00 00-00 00-00 18-40> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_1_Nodes_8_Edges_6 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_2_Nodes_4_Edges_6, where GetParam() = (4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <03-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_2_Nodes_4_Edges_6 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_3_Nodes_6_Edges_3, where GetParam() = (6, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_3_Nodes_6_Edges_3 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_4_Nodes_9_Edges_6, where GetParam() = (9, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <05-00 00-00 06-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <07-00 00-00 08-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_4_Nodes_9_Edges_6 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_5_Nodes_8_Edges_5, where GetParam() = (8, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <03-00 00-00 04-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <06-00 00-00 07-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_5_Nodes_8_Edges_5 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_6_Nodes_4_Edges_2, where GetParam() = (4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_6_Nodes_4_Edges_2 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_7_Nodes_5_Edges_2, where GetParam() = (5, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> })
[       OK ] MSTNegative.disconnectedGraphs/TestCase_7_Nodes_5_Edges_2 (0 ms)
[ RUN      ] MSTNegative.disconnectedGraphs/TestCase_8_Nodes_3_Edges_0, where GetParam() = (3, {})
[       OK ] MSTNegative.disconnectedGraphs/TestCase_8_Nodes_3_Edges_0 (0 ms)
[----------] 9 tests from MSTNegative (0 ms total)

[----------] 22 tests from Imgproc/ConvexityDefects_regression_5908
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/0, where GetParam() = (false, 0)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/0 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/1, where GetParam() = (false, 1)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/1 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/2, where GetParam() = (false, 2)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/2 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/3, where GetParam() = (false, 3)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/3 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/4, where GetParam() = (false, 4)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/4 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/5, where GetParam() = (false, 5)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/5 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/6, where GetParam() = (false, 6)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/6 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/7, where GetParam() = (false, 7)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/7 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/8, where GetParam() = (false, 8)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/8 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/9, where GetParam() = (false, 9)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/9 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/10, where GetParam() = (false, 10)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/10 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/11, where GetParam() = (true, 0)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/11 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/12, where GetParam() = (true, 1)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/12 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/13, where GetParam() = (true, 2)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/13 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/14, where GetParam() = (true, 3)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/14 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/15, where GetParam() = (true, 4)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/15 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/16, where GetParam() = (true, 5)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/16 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/17, where GetParam() = (true, 6)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/17 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/18, where GetParam() = (true, 7)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/18 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/19, where GetParam() = (true, 8)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/19 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/20, where GetParam() = (true, 9)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/20 (0 ms)
[ RUN      ] Imgproc/ConvexityDefects_regression_5908.simple/21, where GetParam() = (true, 10)
[       OK ] Imgproc/ConvexityDefects_regression_5908.simple/21 (0 ms)
[----------] 22 tests from Imgproc/ConvexityDefects_regression_5908 (1 ms total)

[----------] 24 tests from fitLine_Modes
[ RUN      ] fitLine_Modes.accuracy/0, where GetParam() = (37, 1)
[       OK ] fitLine_Modes.accuracy/0 (8 ms)
[ RUN      ] fitLine_Modes.accuracy/1, where GetParam() = (37, 2)
[       OK ] fitLine_Modes.accuracy/1 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/2, where GetParam() = (37, 4)
[       OK ] fitLine_Modes.accuracy/2 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/3, where GetParam() = (37, 5)
[       OK ] fitLine_Modes.accuracy/3 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/4, where GetParam() = (37, 6)
[       OK ] fitLine_Modes.accuracy/4 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/5, where GetParam() = (37, 7)
[       OK ] fitLine_Modes.accuracy/5 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/6, where GetParam() = (69, 1)
[       OK ] fitLine_Modes.accuracy/6 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/7, where GetParam() = (69, 2)
[       OK ] fitLine_Modes.accuracy/7 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/8, where GetParam() = (69, 4)
[       OK ] fitLine_Modes.accuracy/8 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/9, where GetParam() = (69, 5)
[       OK ] fitLine_Modes.accuracy/9 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/10, where GetParam() = (69, 6)
[       OK ] fitLine_Modes.accuracy/10 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/11, where GetParam() = (69, 7)
[       OK ] fitLine_Modes.accuracy/11 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/12, where GetParam() = (36, 1)
[       OK ] fitLine_Modes.accuracy/12 (7 ms)
[ RUN      ] fitLine_Modes.accuracy/13, where GetParam() = (36, 2)
[       OK ] fitLine_Modes.accuracy/13 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/14, where GetParam() = (36, 4)
[       OK ] fitLine_Modes.accuracy/14 (1 ms)
[ RUN      ] fitLine_Modes.accuracy/15, where GetParam() = (36, 5)
[       OK ] fitLine_Modes.accuracy/15 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/16, where GetParam() = (36, 6)
[       OK ] fitLine_Modes.accuracy/16 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/17, where GetParam() = (36, 7)
[       OK ] fitLine_Modes.accuracy/17 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/18, where GetParam() = (68, 1)
[       OK ] fitLine_Modes.accuracy/18 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/19, where GetParam() = (68, 2)
[       OK ] fitLine_Modes.accuracy/19 (2 ms)
[ RUN      ] fitLine_Modes.accuracy/20, where GetParam() = (68, 4)
[       OK ] fitLine_Modes.accuracy/20 (5 ms)
[ RUN      ] fitLine_Modes.accuracy/21, where GetParam() = (68, 5)
[       OK ] fitLine_Modes.accuracy/21 (3 ms)
[ RUN      ] fitLine_Modes.accuracy/22, where GetParam() = (68, 6)
[       OK ] fitLine_Modes.accuracy/22 (4 ms)
[ RUN      ] fitLine_Modes.accuracy/23, where GetParam() = (68, 7)
[       OK ] fitLine_Modes.accuracy/23 (3 ms)
[----------] 24 tests from fitLine_Modes (85 ms total)

[----------] 2 tests from fitEllipse_Modes
[ RUN      ] fitEllipse_Modes.accuracy/0, where GetParam() = 37
[       OK ] fitEllipse_Modes.accuracy/0 (2 ms)
[ RUN      ] fitEllipse_Modes.accuracy/1, where GetParam() = 36
[       OK ] fitEllipse_Modes.accuracy/1 (1 ms)
[----------] 2 tests from fitEllipse_Modes (3 ms total)

[----------] 2 tests from convexHull_Modes
[ RUN      ] convexHull_Modes.accuracy/0, where GetParam() = CV_32F
[       OK ] convexHull_Modes.accuracy/0 (20 ms)
[ RUN      ] convexHull_Modes.accuracy/1, where GetParam() = CV_32S
[       OK ] convexHull_Modes.accuracy/1 (20 ms)
[----------] 2 tests from convexHull_Modes (41 ms total)

[----------] 2 tests from minAreaRect_Modes
[ RUN      ] minAreaRect_Modes.accuracy/0, where GetParam() = CV_32F
[       OK ] minAreaRect_Modes.accuracy/0 (8 ms)
[ RUN      ] minAreaRect_Modes.accuracy/1, where GetParam() = CV_32S
[       OK ] minAreaRect_Modes.accuracy/1 (9 ms)
[----------] 2 tests from minAreaRect_Modes (17 ms total)

[----------] 2 tests from minEnclosingTriangle_Modes
[ RUN      ] minEnclosingTriangle_Modes.accuracy/0, where GetParam() = CV_32F
[       OK ] minEnclosingTriangle_Modes.accuracy/0 (8 ms)
[ RUN      ] minEnclosingTriangle_Modes.accuracy/1, where GetParam() = CV_32S
[       OK ] minEnclosingTriangle_Modes.accuracy/1 (9 ms)
[----------] 2 tests from minEnclosingTriangle_Modes (17 ms total)

[----------] 2 tests from minEnclosingCircle_Modes
[ RUN      ] minEnclosingCircle_Modes.accuracy/0, where GetParam() = CV_32F
[       OK ] minEnclosingCircle_Modes.accuracy/0 (0 ms)
[ RUN      ] minEnclosingCircle_Modes.accuracy/1, where GetParam() = CV_32S
[       OK ] minEnclosingCircle_Modes.accuracy/1 (0 ms)
[----------] 2 tests from minEnclosingCircle_Modes (0 ms total)

[----------] 4 tests from Imgproc/minAreaRect_of_line
[ RUN      ] Imgproc/minAreaRect_of_line.accuracy/0, where GetParam() = ([10, 15], [10, 25], [10, 20], [10 x 0], -90)
[       OK ] Imgproc/minAreaRect_of_line.accuracy/0 (0 ms)
[ RUN      ] Imgproc/minAreaRect_of_line.accuracy/1, where GetParam() = ([450, 500], [508, 500], [479, 500], [0 x 58], -90)
[       OK ] Imgproc/minAreaRect_of_line.accuracy/1 (0 ms)
[ RUN      ] Imgproc/minAreaRect_of_line.accuracy/2, where GetParam() = ([10, 20], [13, 16], [11.5, 18], [5 x 0], -53.1301)
[       OK ] Imgproc/minAreaRect_of_line.accuracy/2 (0 ms)
[ RUN      ] Imgproc/minAreaRect_of_line.accuracy/3, where GetParam() = ([9, 19], [4, 7], [6.5, 13], [0 x 13], -22.6199)
[       OK ] Imgproc/minAreaRect_of_line.accuracy/3 (0 ms)
[----------] 4 tests from Imgproc/minAreaRect_of_line (0 ms total)

[----------] 6 tests from Imgproc/convexHull_monotonous
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/0, where GetParam() = (({ [3, 2], [3, 4], [2, 5], [1, 5], [2, 5], [3, 4], [6, 4], [6, 2] }, [0;
 3;
 4;
 6;
 7]), false)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/0 (0 ms)
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/1, where GetParam() = (({ [3, 2], [3, 4], [2, 5], [1, 5], [2, 5], [3, 4], [6, 4], [6, 2] }, [0;
 3;
 4;
 6;
 7]), true)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/1 (0 ms)
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/2, where GetParam() = (({ [3, -2], [3, -4], [2, -5], [1, -5], [2, -5], [3, -4], [6, -4], [6, -2] }, [3;
 0;
 7;
 6;
 4]), false)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/2 (0 ms)
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/3, where GetParam() = (({ [3, -2], [3, -4], [2, -5], [1, -5], [2, -5], [3, -4], [6, -4], [6, -2] }, [3;
 0;
 7;
 6;
 4]), true)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/3 (0 ms)
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/4, where GetParam() = (({ [1, 1], [1, 0], [0, 0], [1, 0], [0, 1] }, [0;
 1;
 2;
 4]), false)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/4 (0 ms)
[ RUN      ] Imgproc/convexHull_monotonous.self_intersecting_contour/5, where GetParam() = (({ [1, 1], [1, 0], [0, 0], [1, 0], [0, 1] }, [0;
 1;
 2;
 4]), true)
[       OK ] Imgproc/convexHull_monotonous.self_intersecting_contour/5 (0 ms)
[----------] 6 tests from Imgproc/convexHull_monotonous (0 ms total)

[----------] 4 tests from Imgproc_BoundingRect_Types
[ RUN      ] Imgproc_BoundingRect_Types.accuracy/0, where GetParam() = 4
[       OK ] Imgproc_BoundingRect_Types.accuracy/0 (45 ms)
[ RUN      ] Imgproc_BoundingRect_Types.accuracy/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.accuracy/1 (42 ms)
[ RUN      ] Imgproc_BoundingRect_Types.alignment/0, where GetParam() = 4
[       OK ] Imgproc_BoundingRect_Types.alignment/0 (0 ms)
[ RUN      ] Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5
[       OK ] Imgproc_BoundingRect_Types.alignment/1 (0 ms)
[----------] 4 tests from Imgproc_BoundingRect_Types (87 ms total)

[----------] 4 tests from Geometry/Geometry_ArcLength
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_float/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_float/1 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/0, where GetParam() = false
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/0 (0 ms)
[ RUN      ] Geometry/Geometry_ArcLength.accuracy_int/1, where GetParam() = true
[       OK ] Geometry/Geometry_ArcLength.accuracy_int/1 (0 ms)
[----------] 4 tests from Geometry/Geometry_ArcLength (0 ms total)

[----------] 6 tests from Calib3d/EstimateAffinePartial2D
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.test2Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/0 (40 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testNPoints/1 (34 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffinePartial2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffinePartial2D (78 ms total)

[----------] 6 tests from Calib3d/EstimateAffine2D
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.test3Points/0 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.test3Points/1 (2 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testNPoints/0 (44 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testNPoints/1 (45 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC
[       OK ] Calib3d/EstimateAffine2D.testConversion/0 (0 ms)
[ RUN      ] Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS
[       OK ] Calib3d/EstimateAffine2D.testConversion/1 (0 ms)
[----------] 6 tests from Calib3d/EstimateAffine2D (93 ms total)

[----------] Global test environment tear-down
[==========] 331 tests from 108 test cases ran. (35587 ms total)
[  PASSED  ] 331 tests.
```

</details>

| Case | Result |
|---|---|
| `usac_Homography.accuracy` | PASS |
| `usac_Fundamental.accuracy` | PASS |
| `usac_Fundamental.regression_19639` | PASS |
| `usac_P3P.accuracy` | PASS |
| `usac_Affine2D.accuracy` | PASS |
| `usac_testUsacParams.accuracy` | PASS |
| `usac_solvePnPRansac.regression_21105` | PASS |
| `UndistortPointsTest.accuracy` | PASS |
| `UndistortPointsTest.undistortImagePointsAccuracy` | PASS |
| `UndistortPointsTest.stop_criteria` | PASS |
| `UndistortPointsTest.regression_14583` | PASS |
| `UndistortPointsTest.regression_27916` | PASS |
| `Calib3d_UndistortPoints.badarg` | PASS |
| `Calib3d_UndistortPoints.inputShape` | PASS |
| `Calib3d_UndistortPoints.outputShape` | PASS |
| `Calib3d_InitUndistortRectifyMap.badarg` | PASS |
| `Calib3d_Undistort.badarg` | PASS |
| `Calib3d_DefaultNewCameraMatrix.accuracy` | PASS |
| `Calib3d_GetOptimalNewCameraMatrixNoDistortion.accuracy` | PASS |
| `Calib3d_UndistortImgproc.accuracy` | PASS |
| `Calib3d_InitUndistortMap.accuracy` | PASS |
| `Imgproc_undistort.regression_15286` | PASS |
| `Calib3d_initUndistortRectifyMap.regression_14467` | PASS |
| `Calib3d_initInverseRectificationMap.regression_20165` | PASS |
| `Calib3d_EstimateTranslation3D.test4Points` | PASS |
| `Calib3d_EstimateTranslation3D.testNPoints` | PASS |
| `EstimateTranslation2D.dont_change_inputs` | PASS |
| `Imgproc_Subdiv2D_getTriangleList.regression_5788` | PASS |
| `Imgproc_Subdiv2D.issue_25696` | PASS |
| `Imgproc_Subdiv2D.rect2f_constructor_and_init` | PASS |
| `Imgproc_Subdiv2D.rect2f_edge_cases` | PASS |
| `Calib3d_SolveP3P.accuracy` | PASS |
| `Calib3d_SolvePnPRansac.accuracy` | PASS |
| `Calib3d_SolvePnPRansac.accuracy_planar` | PASS |
| `Calib3d_SolvePnPRansac.accuracy_planar_tag` | PASS |
| `Calib3d_SolvePnPRansac.concurrency` | PASS |
| `Calib3d_SolvePnPRansac.input_type` | PASS |
| `Calib3d_SolvePnPRansac.double_support` | PASS |
| `Calib3d_SolvePnPRansac.bad_input_points_19253` | PASS |
| `Calib3d_SolvePnPRansac.minPoints` | PASS |
| `Calib3d_SolvePnPRansac.inputShape` | PASS |
| `Calib3d_SolvePnP.accuracy` | PASS |
| `Calib3d_SolvePnP.accuracy_planar` | PASS |
| `Calib3d_SolvePnP.accuracy_planar_tag` | PASS |
| `Calib3d_SolvePnP.input_type` | PASS |
| `Calib3d_SolvePnP.translation` | PASS |
| `Calib3d_SolvePnP.iterativeInitialGuess3pts` | PASS |
| `Calib3d_SolvePnP.iterativeInitialGuess` | PASS |
| `Calib3d_SolvePnP.generic` | PASS |
| `Calib3d_SolvePnP.refine3pts` | PASS |
| `Calib3d_SolvePnP.refine` | PASS |
| `Calib3d_SolvePnP.inputShape` | PASS |
| `Calib3d_SolvePnP.regression_30402` | PASS |
| `AP3P.ctheta1p_nan_23607` | PASS |
| `SamplingTest.VoxelGridFilterSampling` | PASS |
| `SamplingTest.RandomSampling` | PASS |
| `SamplingTest.FarthestPointSampling` | PASS |
| `SamplingTest.FarthestPointSamplingDoublePtCloud` | PASS |
| `SacSegmentationTest.PlaneSacSegmentation` | PASS |
| `SacSegmentationTest.SphereSacSegmentation` | PASS |
| `NormalEstimationTest.PlaneNormalEstimation` | PASS |
| `NormalEstimationTest.InternalKnnMatchesExternal` | PASS |
| `NormalEstimationTest.EmptyAndInvalidInputs` | PASS |
| `MSTStress.largeGraph` | PASS |
| `Imgproc_ContourMoment.small` | PASS |
| `Imgproc_Moments.degenerateContours` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_1` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_2` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_3` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_4` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_5` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_6` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_7` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_8` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_9` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_10` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_11` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_12` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_13` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_14` | PASS |
| `Imgproc_RotatedRectangleIntersection.regression_12221_1` | PASS |
| `Imgproc_RotatedRectangleIntersection.regression_12221_2` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_21659` | PASS |
| `Imgproc_RotatedRectangleIntersection.regression_18520` | PASS |
| `Imgproc_RotatedRectangleIntersection.regression_19824` | PASS |
| `Imgproc_RotatedRectangleIntersection.accuracy_23546` | PASS |
| `Imgproc_IntersectConvexConvex.no_intersection` | PASS |
| `Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_1` | PASS |
| `Imgproc_IntersectConvexConvex.no_intersection_with_1_vertex_on_edge_2` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_with_1_vertex_on_edge` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_with_2_vertices_on_edge` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_1` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_2` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_3` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_4` | PASS |
| `Imgproc_IntersectConvexConvex.not_convex` | PASS |
| `Imgproc_IntersectConvexConvex.intersection_at_line_transition` | PASS |
| `Calib3d_DecomposeHomography.regression` | PASS |
| `Calib3d_DecomposeHomography.issue_4978` | PASS |
| `Calib3d_Homography.accuracy` | PASS |
| `Calib3d_Homography.EKcase` | PASS |
| `Calib3d_Homography.fromImages` | PASS |
| `Calib3d_Homography.minPoints` | PASS |
| `Calib3d_Homography.not_normalized` | PASS |
| `Calib3d_Homography.Refine` | PASS |
| `Calib3d_ConvertHomogeneoous.accuracy` | PASS |
| `Calib3d_ComputeEpilines.accuracy` | PASS |
| `Calib3d_FindFundamentalMat.correctMatches` | PASS |
| `Calib3d_FindFundamentalMat.Crash` | PASS |
| `Geometry_SampsonDistance.invalid_inputs` | PASS |
| `Imgproc_FitEllipseDirect_Issue_1.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_2.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_3.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_4.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_5.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_6.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_Issue_7.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_NearCircular.accuracy` | PASS |
| `Imgproc_FitEllipseDirect_HorizontalLine.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_1.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_2.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_3.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_4.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_5.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_6.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_Issue_7.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_NearCircular.accuracy` | PASS |
| `Imgproc_FitEllipseAMS_HorizontalLine.accuracy` | PASS |
| `Imgproc_FitEllipse_Issue_4515.accuracy` | PASS |
| `Imgproc_FitEllipse_Issue_6544.accuracy` | PASS |
| `Imgproc_FitEllipse_Issue_10270.accuracy` | PASS |
| `Imgproc_FitEllipse_JavaCase.accuracy` | PASS |
| `Imgproc_FitEllipse_HorizontalLine.accuracy` | PASS |
| `Imgproc_getClosestEllipsePoints.ellipse_mse` | PASS |
| `Imgproc_getClosestEllipsePoints.circle_center` | PASS |
| `Imgproc_getClosestEllipsePoints.near_center` | PASS |
| `Imgproc_getClosestEllipsePoints.near_center_nonzero_center` | PASS |
| `Imgproc_getClosestEllipsePoints.ellipse_mse_2` | PASS |
| `fisheyeTest.projectPoints` | PASS |
| `fisheyeTest.distortUndistortPoints` | PASS |
| `fisheyeTest.distortUndistortPointsNewCameraFixed` | PASS |
| `fisheyeTest.distortUndistortPointsNewCameraRandom` | PASS |
| `fisheyeTest.undistortPointsFastPathMatchesScalar` | PASS |
| `fisheyeTest.undistortPointsSentinelMatchesScalar` | PASS |
| `fisheyeTest.solvePnP` | PASS |
| `fisheyeTest.solvePnPRansac` | PASS |
| `fisheyeTest.undistortImage` | PASS |
| `fisheyeTest.undistortAndDistortImage` | PASS |
| `fisheyeTest.jacobians` | PASS |
| `Calib3d_FilterDecomposeHomography.regression` | PASS |
| `Calib3d_DecomposeProjectionMatrix.accuracy` | PASS |
| `Calib3d_DecomposeProjectionMatrix.degenerate_cases` | PASS |
| `Calib3d_DecomposeProjectionMatrix.bug_23733` | PASS |
| `minEnclosingCircle.basic_test` | PASS |
| `minEnclosingCircle.three_points` | PASS |
| `Imgproc_minEnclosingCircle.regression_16051` | PASS |
| `Imgproc_minEnclosingCircle.regression_27891` | PASS |
| `Imgproc_FitLine.regression_15083` | PASS |
| `Imgproc_FitLine.regression_4903` | PASS |
| `Imgproc_ConvexityDefects.ordering_4539` | PASS |
| `Imgproc_ConvexHull.overflow` | PASS |
| `Imgproc_minAreaRect.reproducer_18157` | PASS |
| `Imgproc_minAreaRect.reproducer_19769_lightweight` | PASS |
| `Imgproc_minAreaRect.reproducer_19769` | PASS |
| `Imgproc_minAreaRect.roundtrip_accuracy` | PASS |
| `Imgproc_minAreaRect.reproducer_21482` | PASS |
| `Imgproc_minAreaRect.reproducer_21482_small_values` | PASS |
| `Imgproc_PointPolygonTest.regression_10222` | PASS |
| `Imgproc_minEnclosingTriangle.regression_17585` | PASS |
| `Imgproc_minEnclosingTriangle.regression_20890` | PASS |
| `Imgproc_minEnclosingTriangle.regression_mat_with_diff_channels` | PASS |
| `fitEllipse.small` | PASS |
| `minEnclosingPolygon.input_errors` | PASS |
| `minEnclosingPolygon.input_corner_cases` | PASS |
| `minEnclosingPolygon.unit_circle` | PASS |
| `minEnclosingPolygon.random_points` | PASS |
| `minEnclosingPolygon.pentagon` | PASS |
| `Calib3d_ComposeRT.accuracy` | PASS |
| `Calib3d_ProjectPoints_CPP.regression` | PASS |
| `Calib3d_ProjectPoints_CPP.inputShape` | PASS |
| `Calib3d_ProjectPoints_CPP.outputShape` | PASS |
| `cameraCalibrationTiltTest.projectPoints` | PASS |
| `cameraCalibrationTiltTest.undistortPoints` | PASS |
| `Calib3d_Triangulate.accuracy` | PASS |
| `CV_RecoverPoseTest.regression_15341` | PASS |
| `Calib3d_CalibrationMatrixValues_CPP.accuracy` | PASS |
| `Imgproc_BoundingRect.bug_24217` | PASS |
| `Imgproc_BoundingRect.bool_mask_29578` | PASS |
| `Imgproc_BoundingRect.out_of_int_range_29837` | PASS |
| `Geometry_MinEnclosingTriangle.empty_and_collinear` | PASS |
| `Geometry_ArcLength.simple_square` | PASS |
| `Geometry_ApproxPoly.accuracy` | PASS |
| `Geometry_ApproxPoly.bad_epsilon` | PASS |
| `Geometry_ApproxPoly.distance_between_point_and_segment` | PASS |
| `ApproxPolyN.accuracyInt` | PASS |
| `ApproxPolyN.accuracyFloat` | PASS |
| `ApproxPolyN.bad_args` | PASS |
| `EstimateAffinePartial2D.issue_14259_dont_change_inputs` | PASS |
| `Calib3d_EstimateAffine3D.accuracy` | PASS |
| `Calib3d_EstimateAffine3D.regression_16007` | PASS |
| `Calib3d_EstimateAffine3D.umeyama_3_pt` | PASS |
| `Calib3d_Affine3f.accuracy` | PASS |
| `Calib3d_Affine3f.accuracy_rvec` | PASS |
| `EstimateAffine2D.issue_14259_dont_change_inputs` | PASS |
| `Calib3d/usac_Essential.accuracy/0, where GetParam() = USAC_DEFAULT` | PASS |
| `Calib3d/usac_Essential.accuracy/1, where GetParam() = USAC_ACCURATE` | PASS |
| `Calib3d/usac_Essential.accuracy/2, where GetParam() = USAC_PROSAC` | PASS |
| `Calib3d/usac_Essential.accuracy/3, where GetParam() = USAC_FAST` | PASS |
| `Calib3d/usac_Essential.accuracy/4, where GetParam() = USAC_MAGSAC` | PASS |
| `Calib3d/usac_Essential.maxiters/0, where GetParam() = USAC_DEFAULT` | PASS |
| `Calib3d/usac_Essential.maxiters/1, where GetParam() = USAC_ACCURATE` | PASS |
| `Calib3d/usac_Essential.maxiters/2, where GetParam() = USAC_PROSAC` | PASS |
| `Calib3d/usac_Essential.maxiters/3, where GetParam() = USAC_FAST` | PASS |
| `Calib3d/usac_Essential.maxiters/4, where GetParam() = USAC_MAGSAC` | PASS |
| `Calib3d/EstimateTranslation2D.test1Point/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateTranslation2D.test1Point/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateTranslation2D.testNPoints/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateTranslation2D.testNPoints/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateTranslation2D.testConversion/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateTranslation2D.testConversion/1, where GetParam() = LMEDS` | PASS |
| `MST.checkCorrectness/TestCase_0_Prim_Nodes_4_Edges_5_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_1_Kruskal_Nodes_4_Edges_5_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_2_Prim_Nodes_2_Edges_1_ExpectedEdges_1, where GetParam() = (0, 2, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> })` | PASS |
| `MST.checkCorrectness/TestCase_3_Kruskal_Nodes_2_Edges_1_ExpectedEdges_1, where GetParam() = (1, 2, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 45-40> })` | PASS |
| `MST.checkCorrectness/TestCase_4_Prim_Nodes_4_Edges_6_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <00-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_5_Kruskal_Nodes_4_Edges_6_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <00-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 04-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F8-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_6_Prim_Nodes_4_Edges_3_ExpectedEdges_3, where GetParam() = (0, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> })` | PASS |
| `MST.checkCorrectness/TestCase_7_Kruskal_Nodes_4_Edges_3_ExpectedEdges_3, where GetParam() = (1, 4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <01-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40> })` | PASS |
| `MST.checkCorrectness/TestCase_8_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 22-6E 4E-25 03-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_9_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F>, 16-byte object <00-00 00-00 02-00 00-00 22-6E 4E-25 03-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 0B-7A 6F-0C 01-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 17-F4 DE-18 02-00 F0-3F> })` | PASS |
| `MST.checkCorrectness/TestCase_10_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E> })` | PASS |
| `MST.checkCorrectness/TestCase_11_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 00-00>, 16-byte object <01-00 00-00 02-00 00-00 95-D6 26-E8 0B-2E 11-3E> })` | PASS |
| `MST.checkCorrectness/TestCase_12_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> })` | PASS |
| `MST.checkCorrectness/TestCase_13_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> }, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40> })` | PASS |
| `MST.checkCorrectness/TestCase_14_Prim_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (0, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-BF>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> }, { 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> })` | PASS |
| `MST.checkCorrectness/TestCase_15_Kruskal_Nodes_3_Edges_3_ExpectedEdges_2, where GetParam() = (1, 3, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-BF>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0>, 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0> }, { 16-byte object <00-00 00-00 02-00 00-00 00-00 00-00 00-00 08-C0>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-C0> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_0_Nodes_5_Edges_3, where GetParam() = (5, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <03-00 00-00 04-00 00-00 00-00 00-00 00-00 08-40> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_1_Nodes_8_Edges_6, where GetParam() = (8, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 00-40>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 08-40>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 10-40>, 16-byte object <05-00 00-00 06-00 00-00 00-00 00-00 00-00 14-40>, 16-byte object <06-00 00-00 07-00 00-00 00-00 00-00 00-00 18-40> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_2_Nodes_4_Edges_6, where GetParam() = (4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <00-00 00-00 00-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <03-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_3_Nodes_6_Edges_3, where GetParam() = (6, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_4_Nodes_9_Edges_6, where GetParam() = (9, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <02-00 00-00 03-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <05-00 00-00 06-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <07-00 00-00 08-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_5_Nodes_8_Edges_5, where GetParam() = (8, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <03-00 00-00 04-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <04-00 00-00 05-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <06-00 00-00 07-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_6_Nodes_4_Edges_2, where GetParam() = (4, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_7_Nodes_5_Edges_2, where GetParam() = (5, { 16-byte object <00-00 00-00 01-00 00-00 00-00 00-00 00-00 F0-3F>, 16-byte object <01-00 00-00 02-00 00-00 00-00 00-00 00-00 F0-3F> })` | PASS |
| `MSTNegative.disconnectedGraphs/TestCase_8_Nodes_3_Edges_0, where GetParam() = (3, {})` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/0, where GetParam() = (false, 0)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/1, where GetParam() = (false, 1)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/2, where GetParam() = (false, 2)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/3, where GetParam() = (false, 3)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/4, where GetParam() = (false, 4)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/5, where GetParam() = (false, 5)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/6, where GetParam() = (false, 6)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/7, where GetParam() = (false, 7)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/8, where GetParam() = (false, 8)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/9, where GetParam() = (false, 9)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/10, where GetParam() = (false, 10)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/11, where GetParam() = (true, 0)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/12, where GetParam() = (true, 1)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/13, where GetParam() = (true, 2)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/14, where GetParam() = (true, 3)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/15, where GetParam() = (true, 4)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/16, where GetParam() = (true, 5)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/17, where GetParam() = (true, 6)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/18, where GetParam() = (true, 7)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/19, where GetParam() = (true, 8)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/20, where GetParam() = (true, 9)` | PASS |
| `Imgproc/ConvexityDefects_regression_5908.simple/21, where GetParam() = (true, 10)` | PASS |
| `fitLine_Modes.accuracy/0, where GetParam() = (37, 1)` | PASS |
| `fitLine_Modes.accuracy/1, where GetParam() = (37, 2)` | PASS |
| `fitLine_Modes.accuracy/2, where GetParam() = (37, 4)` | PASS |
| `fitLine_Modes.accuracy/3, where GetParam() = (37, 5)` | PASS |
| `fitLine_Modes.accuracy/4, where GetParam() = (37, 6)` | PASS |
| `fitLine_Modes.accuracy/5, where GetParam() = (37, 7)` | PASS |
| `fitLine_Modes.accuracy/6, where GetParam() = (69, 1)` | PASS |
| `fitLine_Modes.accuracy/7, where GetParam() = (69, 2)` | PASS |
| `fitLine_Modes.accuracy/8, where GetParam() = (69, 4)` | PASS |
| `fitLine_Modes.accuracy/9, where GetParam() = (69, 5)` | PASS |
| `fitLine_Modes.accuracy/10, where GetParam() = (69, 6)` | PASS |
| `fitLine_Modes.accuracy/11, where GetParam() = (69, 7)` | PASS |
| `fitLine_Modes.accuracy/12, where GetParam() = (36, 1)` | PASS |
| `fitLine_Modes.accuracy/13, where GetParam() = (36, 2)` | PASS |
| `fitLine_Modes.accuracy/14, where GetParam() = (36, 4)` | PASS |
| `fitLine_Modes.accuracy/15, where GetParam() = (36, 5)` | PASS |
| `fitLine_Modes.accuracy/16, where GetParam() = (36, 6)` | PASS |
| `fitLine_Modes.accuracy/17, where GetParam() = (36, 7)` | PASS |
| `fitLine_Modes.accuracy/18, where GetParam() = (68, 1)` | PASS |
| `fitLine_Modes.accuracy/19, where GetParam() = (68, 2)` | PASS |
| `fitLine_Modes.accuracy/20, where GetParam() = (68, 4)` | PASS |
| `fitLine_Modes.accuracy/21, where GetParam() = (68, 5)` | PASS |
| `fitLine_Modes.accuracy/22, where GetParam() = (68, 6)` | PASS |
| `fitLine_Modes.accuracy/23, where GetParam() = (68, 7)` | PASS |
| `fitEllipse_Modes.accuracy/0, where GetParam() = 37` | PASS |
| `fitEllipse_Modes.accuracy/1, where GetParam() = 36` | PASS |
| `convexHull_Modes.accuracy/0, where GetParam() = CV_32F` | PASS |
| `convexHull_Modes.accuracy/1, where GetParam() = CV_32S` | PASS |
| `minAreaRect_Modes.accuracy/0, where GetParam() = CV_32F` | PASS |
| `minAreaRect_Modes.accuracy/1, where GetParam() = CV_32S` | PASS |
| `minEnclosingTriangle_Modes.accuracy/0, where GetParam() = CV_32F` | PASS |
| `minEnclosingTriangle_Modes.accuracy/1, where GetParam() = CV_32S` | PASS |
| `minEnclosingCircle_Modes.accuracy/0, where GetParam() = CV_32F` | PASS |
| `minEnclosingCircle_Modes.accuracy/1, where GetParam() = CV_32S` | PASS |
| `Imgproc/minAreaRect_of_line.accuracy/0, where GetParam() = ([10, 15], [10, 25], [10, 20], [10 x 0], -90)` | PASS |
| `Imgproc/minAreaRect_of_line.accuracy/1, where GetParam() = ([450, 500], [508, 500], [479, 500], [0 x 58], -90)` | PASS |
| `Imgproc/minAreaRect_of_line.accuracy/2, where GetParam() = ([10, 20], [13, 16], [11.5, 18], [5 x 0], -53.1301)` | PASS |
| `Imgproc/minAreaRect_of_line.accuracy/3, where GetParam() = ([9, 19], [4, 7], [6.5, 13], [0 x 13], -22.6199)` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/0, where GetParam() = (({ [3, 2], [3, 4], [2, 5], [1, 5], [2, 5], [3, 4], [6, 4], [6, 2] }, [0;` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/1, where GetParam() = (({ [3, 2], [3, 4], [2, 5], [1, 5], [2, 5], [3, 4], [6, 4], [6, 2] }, [0;` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/2, where GetParam() = (({ [3, -2], [3, -4], [2, -5], [1, -5], [2, -5], [3, -4], [6, -4], [6, -2] }, [3;` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/3, where GetParam() = (({ [3, -2], [3, -4], [2, -5], [1, -5], [2, -5], [3, -4], [6, -4], [6, -2] }, [3;` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/4, where GetParam() = (({ [1, 1], [1, 0], [0, 0], [1, 0], [0, 1] }, [0;` | PASS |
| `Imgproc/convexHull_monotonous.self_intersecting_contour/5, where GetParam() = (({ [1, 1], [1, 0], [0, 0], [1, 0], [0, 1] }, [0;` | PASS |
| `Imgproc_BoundingRect_Types.accuracy/0, where GetParam() = 4` | PASS |
| `Imgproc_BoundingRect_Types.accuracy/1, where GetParam() = 5` | PASS |
| `Imgproc_BoundingRect_Types.alignment/0, where GetParam() = 4` | PASS |
| `Imgproc_BoundingRect_Types.alignment/1, where GetParam() = 5` | PASS |
| `Geometry/Geometry_ArcLength.accuracy_float/0, where GetParam() = false` | PASS |
| `Geometry/Geometry_ArcLength.accuracy_float/1, where GetParam() = true` | PASS |
| `Geometry/Geometry_ArcLength.accuracy_int/0, where GetParam() = false` | PASS |
| `Geometry/Geometry_ArcLength.accuracy_int/1, where GetParam() = true` | PASS |
| `Calib3d/EstimateAffinePartial2D.test2Points/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffinePartial2D.test2Points/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateAffinePartial2D.testNPoints/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffinePartial2D.testNPoints/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateAffinePartial2D.testConversion/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffinePartial2D.testConversion/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateAffine2D.test3Points/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffine2D.test3Points/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateAffine2D.testNPoints/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffine2D.testNPoints/1, where GetParam() = LMEDS` | PASS |
| `Calib3d/EstimateAffine2D.testConversion/0, where GetParam() = RANSAC` | PASS |
| `Calib3d/EstimateAffine2D.testConversion/1, where GetParam() = LMEDS` | PASS |

<a id="on-7"></a>

## 7. opencv_test_highgui · 7 passed

High-level user interface.

```sh
/usr/bin/opencv_test_highgui
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 7 tests from 3 test cases.
[----------] Global test environment set-up.
[----------] 1 test from OpenGL_Buffer
[ RUN      ] OpenGL_Buffer.resize_keeps_id

(process:182): Gtk-WARNING **: 17:29:10.602: Locale not supported by C library.
	Using the fallback 'C' locale.
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Buffer.resize_keeps_id (70 ms)
[----------] 1 test from OpenGL_Buffer (70 ms total)

[----------] 1 test from OpenGL_Shader
[ RUN      ] OpenGL_Shader.compile_and_type
[     SKIP ] OpenGL/display not available
[       OK ] OpenGL_Shader.compile_and_type (1 ms)
[----------] 1 test from OpenGL_Shader (1 ms total)

[----------] 5 tests from Highgui_GUI
[ RUN      ] Highgui_GUI.regression
[       OK ] Highgui_GUI.regression (7508 ms)
[ RUN      ] Highgui_GUI.trackbar_unsafe
[ WARN:0@7.587] global window.cpp:679 createTrackbar UI/Trackbar(trackbar@trackbar_test_window): Using 'value' pointer is unsafe and deprecated. Use NULL as value pointer. To fetch trackbar value setup callback.
[       OK ] Highgui_GUI.trackbar_unsafe (6 ms)
[ RUN      ] Highgui_GUI.trackbar
[       OK ] Highgui_GUI.trackbar (7 ms)
[ RUN      ] Highgui_GUI.small_width_image
[       OK ] Highgui_GUI.small_width_image (14 ms)
[ RUN      ] Highgui_GUI.currentUIFramework
UI framework: "GTK3"
[       OK ] Highgui_GUI.currentUIFramework (0 ms)
[----------] 5 tests from Highgui_GUI (7535 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 2 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 2 tests
[==========] 7 tests from 3 test cases ran. (7607 ms total)
[  PASSED  ] 7 tests.
```

</details>

| Case | Result |
|---|---|
| `OpenGL_Buffer.resize_keeps_id` | PASS |
| `OpenGL_Shader.compile_and_type` | PASS |
| `Highgui_GUI.regression` | PASS |
| `Highgui_GUI.trackbar_unsafe` | PASS |
| `Highgui_GUI.trackbar` | PASS |
| `Highgui_GUI.small_width_image` | PASS |
| `Highgui_GUI.currentUIFramework` | PASS |

<a id="on-8"></a>

## 8. opencv_test_imgcodecs · 790 cases · 775 passed, 15 failed

Thirteen PNG encoding and write-option checks and two TIFF compression checks failed.

[Command, output and results](details/x86_64-on-8.md)

<a id="on-9"></a>

## 9. opencv_test_imgproc · 12,380 passed

Pixel processing and transformations.

```sh
/usr/bin/opencv_test_imgproc
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-9.log.gz)

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 12380 tests from 211 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Imgproc_Watershed
[ RUN      ] Imgproc_Watershed.regression
[       OK ] Imgproc_Watershed.regression (489 ms)
[----------] 1 test from Imgproc_Watershed (489 ms total)

[----------] 1 test from BigData_Imgproc_Threshold
[ RUN      ] BigData_Imgproc_Threshold.huge
[     SKIP ] BigData tests are disabled
[       OK ] BigData_Imgproc_Threshold.huge (0 ms)
[----------] 1 test from BigData_Imgproc_Threshold (0 ms total)

[----------] 5 tests from Imgproc_Threshold
[ RUN      ] Imgproc_Threshold.threshold_dryrun
[       OK ] Imgproc_Threshold.threshold_dryrun (1 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_16085 (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258 (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Min
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Min (0 ms)
[ RUN      ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Max
[       OK ] Imgproc_Threshold.regression_THRESH_TOZERO_IPP_21258_Max (0 ms)
[----------] 5 tests from Imgproc_Threshold (1 ms total)

[----------] 4 tests from Imgproc_AdaptiveThreshold
[ RUN      ] Imgproc_AdaptiveThreshold.mean
[       OK ] Imgproc_AdaptiveThreshold.mean (9 ms)
[ RUN      ] Imgproc_AdaptiveThreshold.mean_inv
[       OK ] Imgproc_AdaptiveThreshold.mean_inv (8 ms)
[ RUN      ] Imgproc_AdaptiveThreshold.gauss
[       OK ] Imgproc_AdaptiveThreshold.gauss (10 ms)
[ RUN      ] Imgproc_AdaptiveThreshold.gauss_inv
[       OK ] Imgproc_AdaptiveThreshold.gauss_inv (9 ms)
[----------] 4 tests from Imgproc_AdaptiveThreshold (36 ms total)

[----------] 1 test from Imgproc_MatchTemplateWithMask
[ RUN      ] Imgproc_MatchTemplateWithMask.bug_26389
[       OK ] Imgproc_MatchTemplateWithMask.bug_26389 (1 ms)
[----------] 1 test from Imgproc_MatchTemplateWithMask (1 ms total)

[----------] 2 tests from Imgproc_MatchTemplate
[ RUN      ] Imgproc_MatchTemplate.bug_9597
[       OK ] Imgproc_MatchTemplate.bug_9597 (1 ms)
[ RUN      ] Imgproc_MatchTemplate.bug_21786
[       OK ] Imgproc_MatchTemplate.bug_21786 (1 ms)
[----------] 2 tests from Imgproc_MatchTemplate (2 ms total)

[----------] 1 test from MorphShapes
[ RUN      ] MorphShapes.getStructuringElementDiamond
[       OK ] MorphShapes.getStructuringElementDiamond (0 ms)
[----------] 1 test from MorphShapes (0 ms total)

[----------] 1 test from Imgproc_StackBlur
[ RUN      ] Imgproc_StackBlur.regression_28233
[       OK ] Imgproc_StackBlur.regression_28233 (0 ms)
[----------] 1 test from Imgproc_StackBlur (0 ms total)

[----------] 6 tests from GaussianBlur_Bitexact
[ RUN      ] GaussianBlur_Bitexact.Linear8U
[       OK ] GaussianBlur_Bitexact.Linear8U (287 ms)
[ RUN      ] GaussianBlur_Bitexact.Linear16U
[       OK ] GaussianBlur_Bitexact.Linear16U (190 ms)

[... output omitted ...]

[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/38 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/39, where GetParam() = ((CV_16U, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/39 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/40, where GetParam() = ((CV_32F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/40 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/41, where GetParam() = ((CV_32F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/41 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/42, where GetParam() = ((CV_32F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/42 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/43, where GetParam() = ((CV_32F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/43 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/44, where GetParam() = ((CV_32F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/44 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/45, where GetParam() = ((CV_32F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/45 (1 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/46, where GetParam() = ((CV_32F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/46 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/47, where GetParam() = ((CV_32F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/47 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/48, where GetParam() = ((CV_64F, CV_64F), Channels(1), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/48 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/49, where GetParam() = ((CV_64F, CV_64F), Channels(1), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/49 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/50, where GetParam() = ((CV_64F, CV_64F), Channels(2), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/50 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/51, where GetParam() = ((CV_64F, CV_64F), Channels(2), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/51 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/52, where GetParam() = ((CV_64F, CV_64F), Channels(3), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/52 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/53, where GetParam() = ((CV_64F, CV_64F), Channels(3), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/53 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/54, where GetParam() = ((CV_64F, CV_64F), Channels(4), false)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/54 (0 ms)
[ RUN      ] OCL_ImgProc/AccumulateWeighted.Mask/55, where GetParam() = ((CV_64F, CV_64F), Channels(4), true)
[       OK ] OCL_ImgProc/AccumulateWeighted.Mask/55 (1 ms)
[----------] 112 tests from OCL_ImgProc/AccumulateWeighted (13 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 18 tests skipped
[ SKIPSTAT ] TAG='mem_6gb' skip 1 tests
[ SKIPSTAT ] TAG='verylong' skip 1 tests
[ SKIPSTAT ] TAG='skip_bigdata' skip 5 tests
[ SKIPSTAT ] TAG='skip_other' skip 11 tests
[==========] 12380 tests from 211 test cases ran. (89774 ms total)
[  PASSED  ] 12380 tests.

  YOU HAVE 3 DISABLED TESTS

```

</details>

Case results · [1–1100](details/x86_64-on-9-cases-1.md) · [1101–2200](details/x86_64-on-9-cases-2.md) · [2201–3300](details/x86_64-on-9-cases-3.md) · [3301–4400](details/x86_64-on-9-cases-4.md) · [4401–5500](details/x86_64-on-9-cases-5.md) · [5501–6600](details/x86_64-on-9-cases-6.md) · [6601–7700](details/x86_64-on-9-cases-7.md) · [7701–8800](details/x86_64-on-9-cases-8.md) · [8801–9900](details/x86_64-on-9-cases-9.md) · [9901–11000](details/x86_64-on-9-cases-10.md) · [11001–12100](details/x86_64-on-9-cases-11.md) · [12101–12380](details/x86_64-on-9-cases-12.md)

<a id="on-10"></a>

## 10. opencv_test_objdetect · 230 passed

Object detection.

```sh
/usr/bin/opencv_test_objdetect
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 230 tests from 77 test cases.
[----------] Global test environment set-up.
[----------] 3 tests from Objdetect_QRCode_Encode_Decode
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression
[       OK ] Objdetect_QRCode_Encode_Decode.regression (1149 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.regression_issue22029
[       OK ] Objdetect_QRCode_Encode_Decode.regression_issue22029 (12443 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode.auto_version_pick
[       OK ] Objdetect_QRCode_Encode_Decode.auto_version_pick (122 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode (13714 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Kanji
[ RUN      ] Objdetect_QRCode_Encode_Kanji.regression
[       OK ] Objdetect_QRCode_Encode_Kanji.regression (39 ms)
[----------] 1 test from Objdetect_QRCode_Encode_Kanji (39 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Decode_Structured_Append
[ RUN      ] Objdetect_QRCode_Encode_Decode_Structured_Append.regression
[       OK ] Objdetect_QRCode_Encode_Decode_Structured_Append.regression (290 ms)
[----------] 1 test from Objdetect_QRCode_Encode_Decode_Structured_Append (290 ms total)

[----------] 1 test from Objdetect_QRCode_Encode_Decode_Long_Text
[ RUN      ] Objdetect_QRCode_Encode_Decode_Long_Text.regression_issue27183
[       OK ] Objdetect_QRCode_Encode_Decode_Long_Text.regression_issue27183 (48 ms)
[----------] 1 test from Objdetect_QRCode_Encode_Decode_Long_Text (48 ms total)

[----------] 1 test from Objdetect_QRCode_decodeMulti
[ RUN      ] Objdetect_QRCode_decodeMulti.decode_regression_16491
[       OK ] Objdetect_QRCode_decodeMulti.decode_regression_16491 (26 ms)
[----------] 1 test from Objdetect_QRCode_decodeMulti (26 ms total)

[----------] 5 tests from Objdetect_QRCode_detect
[ RUN      ] Objdetect_QRCode_detect.detect_regression_20882
[       OK ] Objdetect_QRCode_detect.detect_regression_20882 (16 ms)
[ RUN      ] Objdetect_QRCode_detect.detect_regression_21287
[       OK ] Objdetect_QRCode_detect.detect_regression_21287 (17 ms)
[ RUN      ] Objdetect_QRCode_detect.detect_regression_24450
[       OK ] Objdetect_QRCode_detect.detect_regression_24450 (81 ms)
[ RUN      ] Objdetect_QRCode_detect.detect_regression_22892
[       OK ] Objdetect_QRCode_detect.detect_regression_22892 (37 ms)
[ RUN      ] Objdetect_QRCode_detect.detect_regression_27783
[ WARN:1@14.572] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@14.584] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_detect.detect_regression_27783 (499 ms)
[----------] 5 tests from Objdetect_QRCode_detect (650 ms total)

[----------] 1 test from Objdetect_QRCode_basic
[ RUN      ] Objdetect_QRCode_basic.not_found_qrcode
[       OK ] Objdetect_QRCode_basic.not_found_qrcode (6 ms)
[----------] 1 test from Objdetect_QRCode_basic (6 ms total)

[----------] 1 test from Objdetect_QRCode_detect_flipped
[ RUN      ] Objdetect_QRCode_detect_flipped.regression_23249
[       OK ] Objdetect_QRCode_detect_flipped.regression_23249 (33 ms)
[----------] 1 test from Objdetect_QRCode_detect_flipped (33 ms total)

[----------] 4 tests from Objdetect_QRCode_decode
[ RUN      ] Objdetect_QRCode_decode.decode_regression_21929
[       OK ] Objdetect_QRCode_decode.decode_regression_21929 (64 ms)
[ RUN      ] Objdetect_QRCode_decode.decode_regression_version_25
[       OK ] Objdetect_QRCode_decode.decode_regression_version_25 (372 ms)
[ RUN      ] Objdetect_QRCode_decode.decode_alphanumeric_out_of_range
[       OK ] Objdetect_QRCode_decode.decode_alphanumeric_out_of_range (11 ms)
[ RUN      ] Objdetect_QRCode_decode.unsupported_mode_returns_empty
[ERROR:0@15.270] global qrcode_encoder.cpp:1778 decodeSymbols QRcode mode 13 is not supported!
[       OK ] Objdetect_QRCode_decode.unsupported_mode_returns_empty (12 ms)
[----------] 4 tests from Objdetect_QRCode_decode (459 ms total)

[----------] 1 test from Objdetect_QRCode_detectAndDecode
[ RUN      ] Objdetect_QRCode_detectAndDecode.utf8_output
[       OK ] Objdetect_QRCode_detectAndDecode.utf8_output (11 ms)
[----------] 1 test from Objdetect_QRCode_detectAndDecode (11 ms total)

[----------] 4 tests from CV_mccRunCCheckerDetectorBasic
[ RUN      ] CV_mccRunCCheckerDetectorBasic.accuracy_SG140
[       OK ] CV_mccRunCCheckerDetectorBasic.accuracy_SG140 (174 ms)
[ RUN      ] CV_mccRunCCheckerDetectorBasic.accuracy_MCC24
[       OK ] CV_mccRunCCheckerDetectorBasic.accuracy_MCC24 (64 ms)
[ RUN      ] CV_mccRunCCheckerDetectorBasic.accuracy_VINYL18
[       OK ] CV_mccRunCCheckerDetectorBasic.accuracy_VINYL18 (102 ms)
[ RUN      ] CV_mccRunCCheckerDetectorBasic.default_chart_type
[       OK ] CV_mccRunCCheckerDetectorBasic.default_chart_type (63 ms)
[----------] 4 tests from CV_mccRunCCheckerDetectorBasic (403 ms total)

[----------] 1 test from Objdetect_face_detection
[ RUN      ] Objdetect_face_detection.regression
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/yunet-202303.onnx
[       OK ] Objdetect_face_detection.regression (1 ms)
[----------] 1 test from Objdetect_face_detection (1 ms total)

[----------] 1 test from Objdetect_face_recognition
[ RUN      ] Objdetect_face_recognition.regression
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/yunet-202303.onnx
[       OK ] Objdetect_face_recognition.regression (2 ms)
[----------] 1 test from Objdetect_face_recognition (2 ms total)

[----------] 1 test from Calib3d_ChessboardSubPixDetector
[ RUN      ] Calib3d_ChessboardSubPixDetector.accuracy
[       OK ] Calib3d_ChessboardSubPixDetector.accuracy (484 ms)
[----------] 1 test from Calib3d_ChessboardSubPixDetector (484 ms total)

[----------] 1 test from Calib3d_CornerSubPix
[ RUN      ] Calib3d_CornerSubPix.regression_7204
[       OK ] Calib3d_CornerSubPix.regression_7204 (0 ms)
[----------] 1 test from Calib3d_CornerSubPix (0 ms total)

[----------] 3 tests from Calib3d_ChessboardDetector
[ RUN      ] Calib3d_ChessboardDetector.badarg
[       OK ] Calib3d_ChessboardDetector.badarg (6 ms)
[ RUN      ] Calib3d_ChessboardDetector.drawChessboardCorners_badarg
[       OK ] Calib3d_ChessboardDetector.drawChessboardCorners_badarg (0 ms)
[ RUN      ] Calib3d_ChessboardDetector.accuracy
[       OK ] Calib3d_ChessboardDetector.accuracy (967 ms)
[----------] 3 tests from Calib3d_ChessboardDetector (973 ms total)

[----------] 1 test from Calib3d_ChessboardDetector2
[ RUN      ] Calib3d_ChessboardDetector2.accuracy
[       OK ] Calib3d_ChessboardDetector2.accuracy (2144 ms)
[----------] 1 test from Calib3d_ChessboardDetector2 (2144 ms total)

[----------] 1 test from Calib3d_ChessboardDetector3
[ RUN      ] Calib3d_ChessboardDetector3.accuracy
[       OK ] Calib3d_ChessboardDetector3.accuracy (497 ms)
[----------] 1 test from Calib3d_ChessboardDetector3 (497 ms total)

[----------] 1 test from Calib3d_CirclesPatternDetector
[ RUN      ] Calib3d_CirclesPatternDetector.accuracy
[       OK ] Calib3d_CirclesPatternDetector.accuracy (425 ms)
[----------] 1 test from Calib3d_CirclesPatternDetector (425 ms total)

[----------] 3 tests from Calib3d_AsymmetricCirclesPatternDetector
[ RUN      ] Calib3d_AsymmetricCirclesPatternDetector.accuracy
[       OK ] Calib3d_AsymmetricCirclesPatternDetector.accuracy (150 ms)
[ RUN      ] Calib3d_AsymmetricCirclesPatternDetector.regression_18713
[       OK ] Calib3d_AsymmetricCirclesPatternDetector.regression_18713 (6 ms)
[ RUN      ] Calib3d_AsymmetricCirclesPatternDetector.regression_19498
[       OK ] Calib3d_AsymmetricCirclesPatternDetector.regression_19498 (10 ms)
[----------] 3 tests from Calib3d_AsymmetricCirclesPatternDetector (167 ms total)

[----------] 1 test from Calib3d_AsymmetricCirclesPatternDetectorWithClustering
[ RUN      ] Calib3d_AsymmetricCirclesPatternDetectorWithClustering.accuracy
[       OK ] Calib3d_AsymmetricCirclesPatternDetectorWithClustering.accuracy (105 ms)
[----------] 1 test from Calib3d_AsymmetricCirclesPatternDetectorWithClustering (105 ms total)

[----------] 2 tests from Calib3d_ChessboardWithMarkers
[ RUN      ] Calib3d_ChessboardWithMarkers.regression_25806_white
[       OK ] Calib3d_ChessboardWithMarkers.regression_25806_white (91 ms)
[ RUN      ] Calib3d_ChessboardWithMarkers.regression_25806_black
[       OK ] Calib3d_ChessboardWithMarkers.regression_25806_black (79 ms)
[----------] 2 tests from Calib3d_ChessboardWithMarkers (171 ms total)

[----------] 1 test from Calib3d_CirclesPatternDetectorWithClustering
[ RUN      ] Calib3d_CirclesPatternDetectorWithClustering.accuracy
[       OK ] Calib3d_CirclesPatternDetectorWithClustering.accuracy (11 ms)
[----------] 1 test from Calib3d_CirclesPatternDetectorWithClustering (11 ms total)

[----------] 1 test from Calib3d_RotatedCirclesPatternDetector
[ RUN      ] Calib3d_RotatedCirclesPatternDetector.issue_24964
[       OK ] Calib3d_RotatedCirclesPatternDetector.issue_24964 (52 ms)
[----------] 1 test from Calib3d_RotatedCirclesPatternDetector (52 ms total)

[----------] 1 test from Calib3d_CornerOrdering
[ RUN      ] Calib3d_CornerOrdering.issue_26830
[       OK ] Calib3d_CornerOrdering.issue_26830 (162 ms)
[----------] 1 test from Calib3d_CornerOrdering (162 ms total)

[----------] 1 test from Calib3d_CheckChessboard
[ RUN      ] Calib3d_CheckChessboard.accuracy
[       OK ] Calib3d_CheckChessboard.accuracy (197 ms)
[----------] 1 test from Calib3d_CheckChessboard (197 ms total)

[----------] 2 tests from CV_CharucoDetection
[ RUN      ] CV_CharucoDetection.accuracy
[       OK ] CV_CharucoDetection.accuracy (302 ms)
[ RUN      ] CV_CharucoDetection.accuracy_legacyPattern
[       OK ] CV_CharucoDetection.accuracy_legacyPattern (303 ms)
[----------] 2 tests from CV_CharucoDetection (606 ms total)

[----------] 2 tests from CV_CharucoPoseEstimation
[ RUN      ] CV_CharucoPoseEstimation.accuracy
[       OK ] CV_CharucoPoseEstimation.accuracy (600 ms)
[ RUN      ] CV_CharucoPoseEstimation.accuracy_legacyPattern
[       OK ] CV_CharucoPoseEstimation.accuracy_legacyPattern (598 ms)
[----------] 2 tests from CV_CharucoPoseEstimation (1198 ms total)

[----------] 1 test from CV_CharucoDiamondDetection
[ RUN      ] CV_CharucoDiamondDetection.accuracy
[       OK ] CV_CharucoDiamondDetection.accuracy (232 ms)
[----------] 1 test from CV_CharucoDiamondDetection (232 ms total)

[----------] 1 test from CV_CharucoBoardCreation
[ RUN      ] CV_CharucoBoardCreation.accuracy
[       OK ] CV_CharucoBoardCreation.accuracy (47 ms)
[----------] 1 test from CV_CharucoBoardCreation (47 ms total)

[----------] 7 tests from Charuco
[ RUN      ] Charuco.testCharucoCornersCollinear_true
[       OK ] Charuco.testCharucoCornersCollinear_true (2 ms)
[ RUN      ] Charuco.testCharucoCornersCollinear_false
[       OK ] Charuco.testCharucoCornersCollinear_false (1 ms)
[ RUN      ] Charuco.testBoardSubpixelCoords
[       OK ] Charuco.testBoardSubpixelCoords (7 ms)
[ RUN      ] Charuco.issue_14014
[       OK ] Charuco.issue_14014 (10 ms)
[ RUN      ] Charuco.testmatchImagePoints
[       OK ] Charuco.testmatchImagePoints (0 ms)
[ RUN      ] Charuco.detectDiamondsClearsOutputsWithLessThanFourMarkers
[       OK ] Charuco.detectDiamondsClearsOutputsWithLessThanFourMarkers (0 ms)
[ RUN      ] Charuco.testSeveralBoardsWithCustomIds
[       OK ] Charuco.testSeveralBoardsWithCustomIds (3 ms)
[----------] 7 tests from Charuco (23 ms total)

[----------] 2 tests from CV_ArucoBoardPose
[ RUN      ] CV_ArucoBoardPose.accuracy
[       OK ] CV_ArucoBoardPose.accuracy (232 ms)
[ RUN      ] CV_ArucoBoardPose.CheckNegativeZ
[       OK ] CV_ArucoBoardPose.CheckNegativeZ (1 ms)
[----------] 2 tests from CV_ArucoBoardPose (233 ms total)

[----------] 1 test from CV_Aruco3BoardPose
[ RUN      ] CV_Aruco3BoardPose.accuracy
[       OK ] CV_Aruco3BoardPose.accuracy (249 ms)
[----------] 1 test from CV_Aruco3BoardPose (249 ms total)

[----------] 1 test from CV_ArucoRefine
[ RUN      ] CV_ArucoRefine.accuracy
[       OK ] CV_ArucoRefine.accuracy (197 ms)
[----------] 1 test from CV_ArucoRefine (197 ms total)

[----------] 1 test from CV_Aruco3Refine
[ RUN      ] CV_Aruco3Refine.accuracy
[       OK ] CV_Aruco3Refine.accuracy (171 ms)
[----------] 1 test from CV_Aruco3Refine (171 ms total)

[----------] 2 tests from CV_ArucoRefineValidBitIdThreshold
[ RUN      ] CV_ArucoRefineValidBitIdThreshold.strictThresholdKeepsMarkerRejected
[       OK ] CV_ArucoRefineValidBitIdThreshold.strictThresholdKeepsMarkerRejected (5 ms)
[ RUN      ] CV_ArucoRefineValidBitIdThreshold.relaxedThresholdRecoversMarker
[       OK ] CV_ArucoRefineValidBitIdThreshold.relaxedThresholdRecoversMarker (3 ms)
[----------] 2 tests from CV_ArucoRefineValidBitIdThreshold (8 ms total)

[----------] 1 test from CV_ArucoGenerateBoard
[ RUN      ] CV_ArucoGenerateBoard.regression_1226
[       OK ] CV_ArucoGenerateBoard.regression_1226 (1 ms)
[----------] 1 test from CV_ArucoGenerateBoard (1 ms total)

[----------] 4 tests from CV_ArucoDictionary
[ RUN      ] CV_ArucoDictionary.extendDictionary
[       OK ] CV_ArucoDictionary.extendDictionary (4 ms)
[ RUN      ] CV_ArucoDictionary.getDistanceToIdCellPixelRatio
[       OK ] CV_ArucoDictionary.getDistanceToIdCellPixelRatio (0 ms)
[ RUN      ] CV_ArucoDictionary.getDistanceToIdCellPixelRatioPartialByte
[       OK ] CV_ArucoDictionary.getDistanceToIdCellPixelRatioPartialByte (0 ms)
[ RUN      ] CV_ArucoDictionary.identifyBitMask
[       OK ] CV_ArucoDictionary.identifyBitMask (0 ms)
[----------] 4 tests from CV_ArucoDictionary (4 ms total)

[----------] 1 test from CV_ArucoBoardGenerateImage_RotationTest
[ RUN      ] CV_ArucoBoardGenerateImage_RotationTest.HandlesRotatedMarkersWithoutBoundingBoxError
[       OK ] CV_ArucoBoardGenerateImage_RotationTest.HandlesRotatedMarkersWithoutBoundingBoxError (46 ms)
[----------] 1 test from CV_ArucoBoardGenerateImage_RotationTest (46 ms total)

[----------] 1 test from BarcodeDetector_base
[ RUN      ] BarcodeDetector_base.invalid
[       OK ] BarcodeDetector_base.invalid (2 ms)
[----------] 1 test from BarcodeDetector_base (2 ms total)

[----------] 2 tests from BarcodeDetector_parameters
[ RUN      ] BarcodeDetector_parameters.regression
[       OK ] BarcodeDetector_parameters.regression (0 ms)
[ RUN      ] BarcodeDetector_parameters.invalid
[       OK ] BarcodeDetector_parameters.invalid (0 ms)
[----------] 2 tests from BarcodeDetector_parameters (0 ms total)

[----------] 1 test from BarcodeDetector_super_resolution
[ RUN      ] BarcodeDetector_super_resolution.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/wechat_2021-01/sr.onnx
[       OK ] BarcodeDetector_super_resolution.accuracy (1 ms)
[----------] 1 test from BarcodeDetector_super_resolution (1 ms total)

[----------] 1 test from CV_InvertedArucoDetectionPerspective
[ RUN      ] CV_InvertedArucoDetectionPerspective.algorithmic
[       OK ] CV_InvertedArucoDetectionPerspective.algorithmic (31 ms)
[----------] 1 test from CV_InvertedArucoDetectionPerspective (31 ms total)

[----------] 1 test from CV_AprilTagDetectionPerspective
[ RUN      ] CV_AprilTagDetectionPerspective.algorithmic
[       OK ] CV_AprilTagDetectionPerspective.algorithmic (106 ms)
[----------] 1 test from CV_AprilTagDetectionPerspective (106 ms total)

[----------] 1 test from CV_Aruco3DetectionPerspective
[ RUN      ] CV_Aruco3DetectionPerspective.algorithmic
[       OK ] CV_Aruco3DetectionPerspective.algorithmic (30 ms)
[----------] 1 test from CV_Aruco3DetectionPerspective (30 ms total)

[----------] 1 test from CV_ArucoDetectionSimple
[ RUN      ] CV_ArucoDetectionSimple.algorithmic
[       OK ] CV_ArucoDetectionSimple.algorithmic (17 ms)
[----------] 1 test from CV_ArucoDetectionSimple (17 ms total)

[----------] 1 test from CV_ArucoDetectionPerspective
[ RUN      ] CV_ArucoDetectionPerspective.algorithmic
[       OK ] CV_ArucoDetectionPerspective.algorithmic (29 ms)
[----------] 1 test from CV_ArucoDetectionPerspective (29 ms total)

[----------] 1 test from CV_ArucoDetectionMarkerSize
[ RUN      ] CV_ArucoDetectionMarkerSize.algorithmic
[       OK ] CV_ArucoDetectionMarkerSize.algorithmic (6 ms)
[----------] 1 test from CV_ArucoDetectionMarkerSize (6 ms total)

[----------] 1 test from CV_ArucoBitCorrection
[ RUN      ] CV_ArucoBitCorrection.algorithmic
[       OK ] CV_ArucoBitCorrection.algorithmic (22 ms)
[----------] 1 test from CV_ArucoBitCorrection (22 ms total)

[----------] 1 test from CV_ArucoDetectionConfidence
[ RUN      ] CV_ArucoDetectionConfidence.algorithmic
[       OK ] CV_ArucoDetectionConfidence.algorithmic (424 ms)
[----------] 1 test from CV_ArucoDetectionConfidence (424 ms total)

[----------] 1 test from CV_InvertedArucoDetectionConfidence
[ RUN      ] CV_InvertedArucoDetectionConfidence.algorithmic
[       OK ] CV_InvertedArucoDetectionConfidence.algorithmic (352 ms)
[----------] 1 test from CV_InvertedArucoDetectionConfidence (352 ms total)

[----------] 1 test from CV_InvertedFlagArucoDetectionConfidence
[ RUN      ] CV_InvertedFlagArucoDetectionConfidence.algorithmic
[       OK ] CV_InvertedFlagArucoDetectionConfidence.algorithmic (13 ms)
[----------] 1 test from CV_InvertedFlagArucoDetectionConfidence (13 ms total)

[----------] 1 test from CV_ArucoDetectionThreshold
[ RUN      ] CV_ArucoDetectionThreshold.algorithmic
[       OK ] CV_ArucoDetectionThreshold.algorithmic (176 ms)
[----------] 1 test from CV_ArucoDetectionThreshold (177 ms total)

[----------] 1 test from CV_InvertedArucoDetectionThreshold
[ RUN      ] CV_InvertedArucoDetectionThreshold.algorithmic
[       OK ] CV_InvertedArucoDetectionThreshold.algorithmic (191 ms)
[----------] 1 test from CV_InvertedArucoDetectionThreshold (192 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers
[ RUN      ] CV_ArucoDetectMarkers.regression_3192
[       OK ] CV_ArucoDetectMarkers.regression_3192 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers.regression_2492
[       OK ] CV_ArucoDetectMarkers.regression_2492 (5 ms)
[ RUN      ] CV_ArucoDetectMarkers.regression_contour_24220
[       OK ] CV_ArucoDetectMarkers.regression_contour_24220 (3 ms)
[ RUN      ] CV_ArucoDetectMarkers.regression_26922
[       OK ] CV_ArucoDetectMarkers.regression_26922 (367 ms)
[----------] 4 tests from CV_ArucoDetectMarkers (378 ms total)

[----------] 5 tests from CV_ArucoMultiDict
[ RUN      ] CV_ArucoMultiDict.setGetDictionaries
[       OK ] CV_ArucoMultiDict.setGetDictionaries (0 ms)
[ RUN      ] CV_ArucoMultiDict.noDict
[       OK ] CV_ArucoMultiDict.noDict (0 ms)
[ RUN      ] CV_ArucoMultiDict.multiMarkerDetection
[       OK ] CV_ArucoMultiDict.multiMarkerDetection (2 ms)
[ RUN      ] CV_ArucoMultiDict.multiMarkerDoubleDetection
[       OK ] CV_ArucoMultiDict.multiMarkerDoubleDetection (0 ms)
[ RUN      ] CV_ArucoMultiDict.serialization
[       OK ] CV_ArucoMultiDict.serialization (1 ms)
[----------] 5 tests from CV_ArucoMultiDict (4 ms total)

[----------] 1 test from ArucoDictionary
[ RUN      ] ArucoDictionary.getByteListFromBits_invalid
[       OK ] ArucoDictionary.getByteListFromBits_invalid (0 ms)
[----------] 1 test from ArucoDictionary (0 ms total)

[----------] 5 tests from CV_ArucoTutorial
[ RUN      ] CV_ArucoTutorial.can_find_singlemarkersoriginal
[       OK ] CV_ArucoTutorial.can_find_singlemarkersoriginal (6 ms)
[ RUN      ] CV_ArucoTutorial.can_find_gboriginal
[       OK ] CV_ArucoTutorial.can_find_gboriginal (16 ms)
[ RUN      ] CV_ArucoTutorial.can_find_choriginal
[       OK ] CV_ArucoTutorial.can_find_choriginal (12 ms)
[ RUN      ] CV_ArucoTutorial.can_find_chocclusion
[       OK ] CV_ArucoTutorial.can_find_chocclusion (9 ms)
[ RUN      ] CV_ArucoTutorial.can_find_diamondmarkers
[       OK ] CV_ArucoTutorial.can_find_diamondmarkers (53 ms)
[----------] 5 tests from CV_ArucoTutorial (96 ms total)

[----------] 9 tests from Objdetect_QRCode_Encode
[ RUN      ] Objdetect_QRCode_Encode.regression/0, where GetParam() = "version1_mode1.png"
[       OK ] Objdetect_QRCode_Encode.regression/0 (9 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/1, where GetParam() = "version1_mode2.png"
[       OK ] Objdetect_QRCode_Encode.regression/1 (8 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/2, where GetParam() = "version1_mode4.png"
[       OK ] Objdetect_QRCode_Encode.regression/2 (7 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/3, where GetParam() = "version2_mode1.png"
[       OK ] Objdetect_QRCode_Encode.regression/3 (10 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/4, where GetParam() = "version2_mode2.png"
[       OK ] Objdetect_QRCode_Encode.regression/4 (11 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/5, where GetParam() = "version2_mode4.png"
[       OK ] Objdetect_QRCode_Encode.regression/5 (10 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/6, where GetParam() = "version3_mode2.png"
[       OK ] Objdetect_QRCode_Encode.regression/6 (16 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/7, where GetParam() = "version3_mode4.png"
[       OK ] Objdetect_QRCode_Encode.regression/7 (16 ms)
[ RUN      ] Objdetect_QRCode_Encode.regression/8, where GetParam() = "version4_mode4.png"
[       OK ] Objdetect_QRCode_Encode.regression/8 (21 ms)
[----------] 9 tests from Objdetect_QRCode_Encode (109 ms total)

[----------] 5 tests from Objdetect_QRCode_Encode_ECI
[ RUN      ] Objdetect_QRCode_Encode_ECI.regression/0, where GetParam() = "version1_mode7.png"
[       OK ] Objdetect_QRCode_Encode_ECI.regression/0 (9 ms)
[ RUN      ] Objdetect_QRCode_Encode_ECI.regression/1, where GetParam() = "version2_mode7.png"
[       OK ] Objdetect_QRCode_Encode_ECI.regression/1 (12 ms)
[ RUN      ] Objdetect_QRCode_Encode_ECI.regression/2, where GetParam() = "version3_mode7.png"
[       OK ] Objdetect_QRCode_Encode_ECI.regression/2 (15 ms)
[ RUN      ] Objdetect_QRCode_Encode_ECI.regression/3, where GetParam() = "version4_mode7.png"
[       OK ] Objdetect_QRCode_Encode_ECI.regression/3 (22 ms)
[ RUN      ] Objdetect_QRCode_Encode_ECI.regression/4, where GetParam() = "version5_mode7.png"
[       OK ] Objdetect_QRCode_Encode_ECI.regression/4 (27 ms)
[----------] 5 tests from Objdetect_QRCode_Encode_ECI (85 ms total)

[----------] 3 tests from Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized
[ RUN      ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/0, where GetParam() = QRCodeEncoder::EncodeMode::MODE_NUMERIC
[       OK ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/0 (66 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/1, where GetParam() = QRCodeEncoder::EncodeMode::MODE_ALPHANUMERIC
[       OK ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/1 (67 ms)
[ RUN      ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/2, where GetParam() = QRCodeEncoder::EncodeMode::MODE_BYTE
[       OK ] Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/2 (67 ms)
[----------] 3 tests from Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized (200 ms total)

[----------] 2 tests from Objdetect_QRCode_decoding
[ RUN      ] Objdetect_QRCode_decoding.error_correction/0, where GetParam() = ("err_correct_1M.png", "New")
[       OK ] Objdetect_QRCode_decoding.error_correction/0 (2 ms)
[ RUN      ] Objdetect_QRCode_decoding.error_correction/1, where GetParam() = ("err_correct_2L.png", "Version 2 QR Code Test Image")
[       OK ] Objdetect_QRCode_decoding.error_correction/1 (3 ms)
[----------] 2 tests from Objdetect_QRCode_decoding (5 ms total)

[----------] 29 tests from Objdetect_QRCode
[ RUN      ] Objdetect_QRCode.regression/0, where GetParam() = "version_1_down.jpg"
[       OK ] Objdetect_QRCode.regression/0 (21 ms)
[ RUN      ] Objdetect_QRCode.regression/1, where GetParam() = "version_1_left.jpg"
[       OK ] Objdetect_QRCode.regression/1 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/2, where GetParam() = "version_1_right.jpg"
[       OK ] Objdetect_QRCode.regression/2 (17 ms)
[ RUN      ] Objdetect_QRCode.regression/3, where GetParam() = "version_1_up.jpg"
[       OK ] Objdetect_QRCode.regression/3 (21 ms)
[ RUN      ] Objdetect_QRCode.regression/4, where GetParam() = "version_1_top.jpg"
[       OK ] Objdetect_QRCode.regression/4 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/5, where GetParam() = "version_2_down.jpg"
[       OK ] Objdetect_QRCode.regression/5 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/6, where GetParam() = "version_2_left.jpg"
[       OK ] Objdetect_QRCode.regression/6 (23 ms)
[ RUN      ] Objdetect_QRCode.regression/7, where GetParam() = "version_2_right.jpg"
[       OK ] Objdetect_QRCode.regression/7 (22 ms)
[ RUN      ] Objdetect_QRCode.regression/8, where GetParam() = "version_2_up.jpg"
[       OK ] Objdetect_QRCode.regression/8 (23 ms)
[ RUN      ] Objdetect_QRCode.regression/9, where GetParam() = "version_2_top.jpg"
[       OK ] Objdetect_QRCode.regression/9 (21 ms)
[ RUN      ] Objdetect_QRCode.regression/10, where GetParam() = "version_3_down.jpg"
[       OK ] Objdetect_QRCode.regression/10 (22 ms)
[ RUN      ] Objdetect_QRCode.regression/11, where GetParam() = "version_3_left.jpg"
[       OK ] Objdetect_QRCode.regression/11 (22 ms)
[ RUN      ] Objdetect_QRCode.regression/12, where GetParam() = "version_3_right.jpg"
[       OK ] Objdetect_QRCode.regression/12 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/13, where GetParam() = "version_3_up.jpg"
[       OK ] Objdetect_QRCode.regression/13 (19 ms)
[ RUN      ] Objdetect_QRCode.regression/14, where GetParam() = "version_3_top.jpg"
[       OK ] Objdetect_QRCode.regression/14 (17 ms)
[ RUN      ] Objdetect_QRCode.regression/15, where GetParam() = "version_4_down.jpg"
[       OK ] Objdetect_QRCode.regression/15 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/16, where GetParam() = "version_4_left.jpg"
[       OK ] Objdetect_QRCode.regression/16 (19 ms)
[ RUN      ] Objdetect_QRCode.regression/17, where GetParam() = "version_4_right.jpg"
[       OK ] Objdetect_QRCode.regression/17 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/18, where GetParam() = "version_4_up.jpg"
[       OK ] Objdetect_QRCode.regression/18 (19 ms)
[ RUN      ] Objdetect_QRCode.regression/19, where GetParam() = "version_4_top.jpg"
[       OK ] Objdetect_QRCode.regression/19 (18 ms)
[ RUN      ] Objdetect_QRCode.regression/20, where GetParam() = "version_5_down.jpg"
[       OK ] Objdetect_QRCode.regression/20 (19 ms)
[ RUN      ] Objdetect_QRCode.regression/21, where GetParam() = "version_5_left.jpg"
[       OK ] Objdetect_QRCode.regression/21 (18 ms)
[ RUN      ] Objdetect_QRCode.regression/22, where GetParam() = "version_5_up.jpg"
[       OK ] Objdetect_QRCode.regression/22 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/23, where GetParam() = "version_5_top.jpg"
[       OK ] Objdetect_QRCode.regression/23 (20 ms)
[ RUN      ] Objdetect_QRCode.regression/24, where GetParam() = "russian.jpg"
[       OK ] Objdetect_QRCode.regression/24 (18 ms)
[ RUN      ] Objdetect_QRCode.regression/25, where GetParam() = "kanji.jpg"
[       OK ] Objdetect_QRCode.regression/25 (19 ms)
[ RUN      ] Objdetect_QRCode.regression/26, where GetParam() = "link_github_ocv.jpg"
[       OK ] Objdetect_QRCode.regression/26 (18 ms)
[ RUN      ] Objdetect_QRCode.regression/27, where GetParam() = "link_ocv.jpg"
[       OK ] Objdetect_QRCode.regression/27 (18 ms)
[ RUN      ] Objdetect_QRCode.regression/28, where GetParam() = "link_wiki_cv.jpg"
[       OK ] Objdetect_QRCode.regression/28 (19 ms)
[----------] 29 tests from Objdetect_QRCode (574 ms total)

[----------] 4 tests from Objdetect_QRCode_Close
[ RUN      ] Objdetect_QRCode_Close.regression/0, where GetParam() = "close_1.png"
[ WARN:0@27.048] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Close.regression/0 (105 ms)
[ RUN      ] Objdetect_QRCode_Close.regression/1, where GetParam() = "close_2.png"
[ WARN:0@27.146] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Close.regression/1 (98 ms)
[ RUN      ] Objdetect_QRCode_Close.regression/2, where GetParam() = "close_3.png"
[ WARN:0@27.227] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Close.regression/2 (80 ms)
[ RUN      ] Objdetect_QRCode_Close.regression/3, where GetParam() = "close_4.png"
[       OK ] Objdetect_QRCode_Close.regression/3 (85 ms)
[----------] 4 tests from Objdetect_QRCode_Close (368 ms total)

[----------] 5 tests from Objdetect_QRCode_Monitor
[ RUN      ] Objdetect_QRCode_Monitor.regression/0, where GetParam() = "monitor_1.png"
[ WARN:0@27.373] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Monitor.regression/0 (62 ms)
[ RUN      ] Objdetect_QRCode_Monitor.regression/1, where GetParam() = "monitor_2.png"
[ WARN:0@27.473] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Monitor.regression/1 (100 ms)
[ RUN      ] Objdetect_QRCode_Monitor.regression/2, where GetParam() = "monitor_3.png"
[ WARN:0@27.557] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Monitor.regression/2 (84 ms)
[ RUN      ] Objdetect_QRCode_Monitor.regression/3, where GetParam() = "monitor_4.png"
[       OK ] Objdetect_QRCode_Monitor.regression/3 (86 ms)
[ RUN      ] Objdetect_QRCode_Monitor.regression/4, where GetParam() = "monitor_5.png"
[ WARN:0@27.742] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Monitor.regression/4 (98 ms)
[----------] 5 tests from Objdetect_QRCode_Monitor (430 ms total)

[----------] 6 tests from Objdetect_QRCode_Curved
[ RUN      ] Objdetect_QRCode_Curved.regression/0, where GetParam() = "curved_1.jpg"
[ WARN:0@27.771] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Curved.regression/0 (30 ms)
[ RUN      ] Objdetect_QRCode_Curved.regression/1, where GetParam() = "curved_2.jpg"
[       OK ] Objdetect_QRCode_Curved.regression/1 (15 ms)
[ RUN      ] Objdetect_QRCode_Curved.regression/2, where GetParam() = "curved_3.jpg"
[       OK ] Objdetect_QRCode_Curved.regression/2 (23 ms)
[ RUN      ] Objdetect_QRCode_Curved.regression/3, where GetParam() = "curved_5.jpg"
[       OK ] Objdetect_QRCode_Curved.regression/3 (15 ms)
[ RUN      ] Objdetect_QRCode_Curved.regression/4, where GetParam() = "curved_7.jpg"
[       OK ] Objdetect_QRCode_Curved.regression/4 (27 ms)
[ RUN      ] Objdetect_QRCode_Curved.regression/5, where GetParam() = "curved_8.jpg"
[       OK ] Objdetect_QRCode_Curved.regression/5 (27 ms)
[----------] 6 tests from Objdetect_QRCode_Curved (137 ms total)

[----------] 16 tests from Objdetect_QRCode_Multi
[ RUN      ] Objdetect_QRCode_Multi.regression/0, where GetParam() = ("2_qrcodes.png", "contours_based")
[ WARN:2@27.928] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@27.928] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/0 (50 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/1, where GetParam() = ("2_qrcodes.png", "aruco_based")
[ WARN:0@27.971] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@27.972] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/1 (43 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/2, where GetParam() = ("3_close_qrcodes.png", "contours_based")
[ WARN:2@28.001] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.002] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/2 (31 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/3, where GetParam() = ("3_close_qrcodes.png", "aruco_based")
[ WARN:0@28.018] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.019] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/3 (17 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/4, where GetParam() = ("3_qrcodes.png", "contours_based")
[ WARN:2@28.061] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.061] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.061] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/4 (42 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/5, where GetParam() = ("3_qrcodes.png", "aruco_based")
[ WARN:2@28.090] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.090] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.091] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/5 (30 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/6, where GetParam() = ("4_qrcodes.png", "contours_based")
[ WARN:3@28.121] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.122] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.122] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.123] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/6 (31 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/7, where GetParam() = ("4_qrcodes.png", "aruco_based")
[ WARN:2@28.136] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.136] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.137] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.137] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/7 (14 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/8, where GetParam() = ("5_qrcodes.png", "contours_based")
[ WARN:2@28.172] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.172] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.173] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.174] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.181] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/8 (45 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/9, where GetParam() = ("5_qrcodes.png", "aruco_based")
[     SKIP ] 5_qrcodes.png is disabled sample for method aruco_based
[       OK ] Objdetect_QRCode_Multi.regression/9 (2 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/10, where GetParam() = ("6_qrcodes.png", "contours_based")
[       OK ] Objdetect_QRCode_Multi.regression/10 (73 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/11, where GetParam() = ("6_qrcodes.png", "aruco_based")
[       OK ] Objdetect_QRCode_Multi.regression/11 (50 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/12, where GetParam() = ("7_qrcodes.png", "contours_based")
[ WARN:0@28.380] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.380] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.381] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.382] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.391] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.392] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.393] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/12 (86 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/13, where GetParam() = ("7_qrcodes.png", "aruco_based")
[ WARN:3@28.433] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.434] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.434] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.445] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.448] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.448] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.448] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/13 (56 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/14, where GetParam() = ("8_close_qrcodes.png", "contours_based")
[ WARN:0@28.613] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.613] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.617] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.620] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.664] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.669] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.670] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.671] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/14 (223 ms)
[ RUN      ] Objdetect_QRCode_Multi.regression/15, where GetParam() = ("8_close_qrcodes.png", "aruco_based")
[ WARN:1@28.791] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.794] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.794] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.795] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:1@28.844] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:2@28.847] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:0@28.848] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@28.849] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_Multi.regression/15 (177 ms)
[----------] 16 tests from Objdetect_QRCode_Multi (970 ms total)

[----------] 2 tests from Objdetect_QRCode_detectMulti
[ RUN      ] Objdetect_QRCode_detectMulti.detect_regression_16961/0, where GetParam() = "contours_based"
[       OK ] Objdetect_QRCode_detectMulti.detect_regression_16961/0 (135 ms)
[ RUN      ] Objdetect_QRCode_detectMulti.detect_regression_16961/1, where GetParam() = "aruco_based"
[       OK ] Objdetect_QRCode_detectMulti.detect_regression_16961/1 (71 ms)
[----------] 2 tests from Objdetect_QRCode_detectMulti (206 ms total)

[----------] 8 tests from Objdetect_QRCode_detectAndDecodeMulti
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/0, where GetParam() = "contours_based"
[ WARN:1@29.308] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[ WARN:3@29.311] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/0 (304 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/1, where GetParam() = "aruco_based"
[ WARN:0@29.546] global qrcode.cpp:2906 decodingProcess QR: ECI is not supported properly
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/1 (251 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/0, where GetParam() = "contours_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/0 (783 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/1, where GetParam() = "aruco_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/1 (587 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/0, where GetParam() = "contours_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/0 (615 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/1, where GetParam() = "aruco_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/1 (471 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/0, where GetParam() = "contours_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/0 (99 ms)
[ RUN      ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/1, where GetParam() = "aruco_based"
[       OK ] Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/1 (51 ms)
[----------] 8 tests from Objdetect_QRCode_detectAndDecodeMulti (3163 ms total)

[----------] 4 tests from Calib3d_CirclesGrid_RNG_Symmetric
[ RUN      ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/0, where GetParam() = 4x4
[       OK ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/0 (1 ms)
[ RUN      ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/1, where GetParam() = 6x5
[       OK ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/1 (1 ms)
[ RUN      ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/2, where GetParam() = 8x6
[       OK ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/2 (2 ms)
[ RUN      ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/3, where GetParam() = 10x8
[       OK ] Calib3d_CirclesGrid_RNG_Symmetric.synthetic/3 (5 ms)
[----------] 4 tests from Calib3d_CirclesGrid_RNG_Symmetric (10 ms total)

[----------] 2 tests from Calib3d_CirclesGrid_RNG_Asymmetric
[ RUN      ] Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/0, where GetParam() = 4x6
[       OK ] Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/0 (2 ms)
[ RUN      ] Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/1, where GetParam() = 5x8
[       OK ] Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/1 (3 ms)
[----------] 2 tests from Calib3d_CirclesGrid_RNG_Asymmetric (5 ms total)

[----------] 7 tests from CharucoDraw
[ RUN      ] CharucoDraw.testDrawDetected/0, where GetParam() = 32
[       OK ] CharucoDraw.testDrawDetected/0 (1 ms)
[ RUN      ] CharucoDraw.testDrawDetected/1, where GetParam() = 33
[       OK ] CharucoDraw.testDrawDetected/1 (0 ms)
[ RUN      ] CharucoDraw.testDrawDetected/2, where GetParam() = 34
[       OK ] CharucoDraw.testDrawDetected/2 (0 ms)
[ RUN      ] CharucoDraw.testDrawDetected/3, where GetParam() = 35
[       OK ] CharucoDraw.testDrawDetected/3 (0 ms)
[ RUN      ] CharucoDraw.testDrawDetected/4, where GetParam() = 36
[       OK ] CharucoDraw.testDrawDetected/4 (0 ms)
[ RUN      ] CharucoDraw.testDrawDetected/5, where GetParam() = 37
[       OK ] CharucoDraw.testDrawDetected/5 (0 ms)
[ RUN      ] CharucoDraw.testDrawDetected/6, where GetParam() = 38
[       OK ] CharucoDraw.testDrawDetected/6 (0 ms)
[----------] 7 tests from CharucoDraw (2 ms total)

[----------] 8 tests from CharucoBoard
[ RUN      ] CharucoBoard.testWrongSizeDetection/0, where GetParam() = 3x2
[       OK ] CharucoBoard.testWrongSizeDetection/0 (0 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/1, where GetParam() = 3x2
[       OK ] CharucoBoard.testWrongSizeDetection/1 (1 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/2, where GetParam() = 6x2
[       OK ] CharucoBoard.testWrongSizeDetection/2 (0 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/3, where GetParam() = 2x6
[       OK ] CharucoBoard.testWrongSizeDetection/3 (1 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/4, where GetParam() = 3x4
[       OK ] CharucoBoard.testWrongSizeDetection/4 (1 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/5, where GetParam() = 4x3
[       OK ] CharucoBoard.testWrongSizeDetection/5 (0 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/6, where GetParam() = 7x3
[       OK ] CharucoBoard.testWrongSizeDetection/6 (2 ms)
[ RUN      ] CharucoBoard.testWrongSizeDetection/7, where GetParam() = 3x7
[       OK ] CharucoBoard.testWrongSizeDetection/7 (1 ms)
[----------] 8 tests from CharucoBoard (6 ms total)

[----------] 3 tests from CharucoBoardGenerate
[ RUN      ] CharucoBoardGenerate.issue_24806/0, where GetParam() = (7x4, 13, 400x300, 24)
[       OK ] CharucoBoardGenerate.issue_24806/0 (0 ms)
[ RUN      ] CharucoBoardGenerate.issue_24806/1, where GetParam() = (12x2, 13, 200x150, 1)
[       OK ] CharucoBoardGenerate.issue_24806/1 (0 ms)
[ RUN      ] CharucoBoardGenerate.issue_24806/2, where GetParam() = (12x2, 13.1, 400x300, 1)
[       OK ] CharucoBoardGenerate.issue_24806/2 (0 ms)
[----------] 3 tests from CharucoBoardGenerate (0 ms total)

[----------] 4 tests from BarcodeDetector_main
[ RUN      ] BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"
[       OK ] BarcodeDetector_main.interface/0 (76 ms)
[ RUN      ] BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"
[       OK ] BarcodeDetector_main.interface/1 (25 ms)
[ RUN      ] BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"
[       OK ] BarcodeDetector_main.interface/2 (32 ms)
[ RUN      ] BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"
[       OK ] BarcodeDetector_main.interface/3 (32 ms)
[----------] 4 tests from BarcodeDetector_main (166 ms total)

[----------] 9 tests from BarcodeDetector_parameters_tune
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/0 (39 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)
[       OK ] BarcodeDetector_parameters_tune.accuracy/1 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)
[       OK ] BarcodeDetector_parameters_tune.accuracy/2 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/3 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/4 (33 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/5 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/6 (35 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/7 (34 ms)
[ RUN      ] BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)
[       OK ] BarcodeDetector_parameters_tune.accuracy/8 (34 ms)
[----------] 9 tests from BarcodeDetector_parameters_tune (313 ms total)

[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0 (2 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2 (1 ms)
[ RUN      ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3
[       OK ] CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3 (1 ms)
[----------] 4 tests from CV_ArucoDetectMarkers/ArucoThreading (5 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 4 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 4 tests
[==========] 230 tests from 77 test cases ran. (32721 ms total)
[  PASSED  ] 230 tests.
```

</details>

| Case | Result |
|---|---|
| `Objdetect_QRCode_Encode_Decode.regression` | PASS |
| `Objdetect_QRCode_Encode_Decode.regression_issue22029` | PASS |
| `Objdetect_QRCode_Encode_Decode.auto_version_pick` | PASS |
| `Objdetect_QRCode_Encode_Kanji.regression` | PASS |
| `Objdetect_QRCode_Encode_Decode_Structured_Append.regression` | PASS |
| `Objdetect_QRCode_Encode_Decode_Long_Text.regression_issue27183` | PASS |
| `Objdetect_QRCode_decodeMulti.decode_regression_16491` | PASS |
| `Objdetect_QRCode_detect.detect_regression_20882` | PASS |
| `Objdetect_QRCode_detect.detect_regression_21287` | PASS |
| `Objdetect_QRCode_detect.detect_regression_24450` | PASS |
| `Objdetect_QRCode_detect.detect_regression_22892` | PASS |
| `Objdetect_QRCode_detect.detect_regression_27783` | PASS |
| `Objdetect_QRCode_basic.not_found_qrcode` | PASS |
| `Objdetect_QRCode_detect_flipped.regression_23249` | PASS |
| `Objdetect_QRCode_decode.decode_regression_21929` | PASS |
| `Objdetect_QRCode_decode.decode_regression_version_25` | PASS |
| `Objdetect_QRCode_decode.decode_alphanumeric_out_of_range` | PASS |
| `Objdetect_QRCode_decode.unsupported_mode_returns_empty` | PASS |
| `Objdetect_QRCode_detectAndDecode.utf8_output` | PASS |
| `CV_mccRunCCheckerDetectorBasic.accuracy_SG140` | PASS |
| `CV_mccRunCCheckerDetectorBasic.accuracy_MCC24` | PASS |
| `CV_mccRunCCheckerDetectorBasic.accuracy_VINYL18` | PASS |
| `CV_mccRunCCheckerDetectorBasic.default_chart_type` | PASS |
| `Objdetect_face_detection.regression` | PASS |
| `Objdetect_face_recognition.regression` | PASS |
| `Calib3d_ChessboardSubPixDetector.accuracy` | PASS |
| `Calib3d_CornerSubPix.regression_7204` | PASS |
| `Calib3d_ChessboardDetector.badarg` | PASS |
| `Calib3d_ChessboardDetector.drawChessboardCorners_badarg` | PASS |
| `Calib3d_ChessboardDetector.accuracy` | PASS |
| `Calib3d_ChessboardDetector2.accuracy` | PASS |
| `Calib3d_ChessboardDetector3.accuracy` | PASS |
| `Calib3d_CirclesPatternDetector.accuracy` | PASS |
| `Calib3d_AsymmetricCirclesPatternDetector.accuracy` | PASS |
| `Calib3d_AsymmetricCirclesPatternDetector.regression_18713` | PASS |
| `Calib3d_AsymmetricCirclesPatternDetector.regression_19498` | PASS |
| `Calib3d_AsymmetricCirclesPatternDetectorWithClustering.accuracy` | PASS |
| `Calib3d_ChessboardWithMarkers.regression_25806_white` | PASS |
| `Calib3d_ChessboardWithMarkers.regression_25806_black` | PASS |
| `Calib3d_CirclesPatternDetectorWithClustering.accuracy` | PASS |
| `Calib3d_RotatedCirclesPatternDetector.issue_24964` | PASS |
| `Calib3d_CornerOrdering.issue_26830` | PASS |
| `Calib3d_CheckChessboard.accuracy` | PASS |
| `CV_CharucoDetection.accuracy` | PASS |
| `CV_CharucoDetection.accuracy_legacyPattern` | PASS |
| `CV_CharucoPoseEstimation.accuracy` | PASS |
| `CV_CharucoPoseEstimation.accuracy_legacyPattern` | PASS |
| `CV_CharucoDiamondDetection.accuracy` | PASS |
| `CV_CharucoBoardCreation.accuracy` | PASS |
| `Charuco.testCharucoCornersCollinear_true` | PASS |
| `Charuco.testCharucoCornersCollinear_false` | PASS |
| `Charuco.testBoardSubpixelCoords` | PASS |
| `Charuco.issue_14014` | PASS |
| `Charuco.testmatchImagePoints` | PASS |
| `Charuco.detectDiamondsClearsOutputsWithLessThanFourMarkers` | PASS |
| `Charuco.testSeveralBoardsWithCustomIds` | PASS |
| `CV_ArucoBoardPose.accuracy` | PASS |
| `CV_ArucoBoardPose.CheckNegativeZ` | PASS |
| `CV_Aruco3BoardPose.accuracy` | PASS |
| `CV_ArucoRefine.accuracy` | PASS |
| `CV_Aruco3Refine.accuracy` | PASS |
| `CV_ArucoRefineValidBitIdThreshold.strictThresholdKeepsMarkerRejected` | PASS |
| `CV_ArucoRefineValidBitIdThreshold.relaxedThresholdRecoversMarker` | PASS |
| `CV_ArucoGenerateBoard.regression_1226` | PASS |
| `CV_ArucoDictionary.extendDictionary` | PASS |
| `CV_ArucoDictionary.getDistanceToIdCellPixelRatio` | PASS |
| `CV_ArucoDictionary.getDistanceToIdCellPixelRatioPartialByte` | PASS |
| `CV_ArucoDictionary.identifyBitMask` | PASS |
| `CV_ArucoBoardGenerateImage_RotationTest.HandlesRotatedMarkersWithoutBoundingBoxError` | PASS |
| `BarcodeDetector_base.invalid` | PASS |
| `BarcodeDetector_parameters.regression` | PASS |
| `BarcodeDetector_parameters.invalid` | PASS |
| `BarcodeDetector_super_resolution.accuracy` | PASS |
| `CV_InvertedArucoDetectionPerspective.algorithmic` | PASS |
| `CV_AprilTagDetectionPerspective.algorithmic` | PASS |
| `CV_Aruco3DetectionPerspective.algorithmic` | PASS |
| `CV_ArucoDetectionSimple.algorithmic` | PASS |
| `CV_ArucoDetectionPerspective.algorithmic` | PASS |
| `CV_ArucoDetectionMarkerSize.algorithmic` | PASS |
| `CV_ArucoBitCorrection.algorithmic` | PASS |
| `CV_ArucoDetectionConfidence.algorithmic` | PASS |
| `CV_InvertedArucoDetectionConfidence.algorithmic` | PASS |
| `CV_InvertedFlagArucoDetectionConfidence.algorithmic` | PASS |
| `CV_ArucoDetectionThreshold.algorithmic` | PASS |
| `CV_InvertedArucoDetectionThreshold.algorithmic` | PASS |
| `CV_ArucoDetectMarkers.regression_3192` | PASS |
| `CV_ArucoDetectMarkers.regression_2492` | PASS |
| `CV_ArucoDetectMarkers.regression_contour_24220` | PASS |
| `CV_ArucoDetectMarkers.regression_26922` | PASS |
| `CV_ArucoMultiDict.setGetDictionaries` | PASS |
| `CV_ArucoMultiDict.noDict` | PASS |
| `CV_ArucoMultiDict.multiMarkerDetection` | PASS |
| `CV_ArucoMultiDict.multiMarkerDoubleDetection` | PASS |
| `CV_ArucoMultiDict.serialization` | PASS |
| `ArucoDictionary.getByteListFromBits_invalid` | PASS |
| `CV_ArucoTutorial.can_find_singlemarkersoriginal` | PASS |
| `CV_ArucoTutorial.can_find_gboriginal` | PASS |
| `CV_ArucoTutorial.can_find_choriginal` | PASS |
| `CV_ArucoTutorial.can_find_chocclusion` | PASS |
| `CV_ArucoTutorial.can_find_diamondmarkers` | PASS |
| `Objdetect_QRCode_Encode.regression/0, where GetParam() = "version1_mode1.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/1, where GetParam() = "version1_mode2.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/2, where GetParam() = "version1_mode4.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/3, where GetParam() = "version2_mode1.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/4, where GetParam() = "version2_mode2.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/5, where GetParam() = "version2_mode4.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/6, where GetParam() = "version3_mode2.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/7, where GetParam() = "version3_mode4.png"` | PASS |
| `Objdetect_QRCode_Encode.regression/8, where GetParam() = "version4_mode4.png"` | PASS |
| `Objdetect_QRCode_Encode_ECI.regression/0, where GetParam() = "version1_mode7.png"` | PASS |
| `Objdetect_QRCode_Encode_ECI.regression/1, where GetParam() = "version2_mode7.png"` | PASS |
| `Objdetect_QRCode_Encode_ECI.regression/2, where GetParam() = "version3_mode7.png"` | PASS |
| `Objdetect_QRCode_Encode_ECI.regression/3, where GetParam() = "version4_mode7.png"` | PASS |
| `Objdetect_QRCode_Encode_ECI.regression/4, where GetParam() = "version5_mode7.png"` | PASS |
| `Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/0, where GetParam() = QRCodeEncoder::EncodeMode::MODE_NUMERIC` | PASS |
| `Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/1, where GetParam() = QRCodeEncoder::EncodeMode::MODE_ALPHANUMERIC` | PASS |
| `Objdetect_QRCode_Encode_Decode_Structured_Append_Parameterized.regression_22205/2, where GetParam() = QRCodeEncoder::EncodeMode::MODE_BYTE` | PASS |
| `Objdetect_QRCode_decoding.error_correction/0, where GetParam() = ("err_correct_1M.png", "New")` | PASS |
| `Objdetect_QRCode_decoding.error_correction/1, where GetParam() = ("err_correct_2L.png", "Version 2 QR Code Test Image")` | PASS |
| `Objdetect_QRCode.regression/0, where GetParam() = "version_1_down.jpg"` | PASS |
| `Objdetect_QRCode.regression/1, where GetParam() = "version_1_left.jpg"` | PASS |
| `Objdetect_QRCode.regression/2, where GetParam() = "version_1_right.jpg"` | PASS |
| `Objdetect_QRCode.regression/3, where GetParam() = "version_1_up.jpg"` | PASS |
| `Objdetect_QRCode.regression/4, where GetParam() = "version_1_top.jpg"` | PASS |
| `Objdetect_QRCode.regression/5, where GetParam() = "version_2_down.jpg"` | PASS |
| `Objdetect_QRCode.regression/6, where GetParam() = "version_2_left.jpg"` | PASS |
| `Objdetect_QRCode.regression/7, where GetParam() = "version_2_right.jpg"` | PASS |
| `Objdetect_QRCode.regression/8, where GetParam() = "version_2_up.jpg"` | PASS |
| `Objdetect_QRCode.regression/9, where GetParam() = "version_2_top.jpg"` | PASS |
| `Objdetect_QRCode.regression/10, where GetParam() = "version_3_down.jpg"` | PASS |
| `Objdetect_QRCode.regression/11, where GetParam() = "version_3_left.jpg"` | PASS |
| `Objdetect_QRCode.regression/12, where GetParam() = "version_3_right.jpg"` | PASS |
| `Objdetect_QRCode.regression/13, where GetParam() = "version_3_up.jpg"` | PASS |
| `Objdetect_QRCode.regression/14, where GetParam() = "version_3_top.jpg"` | PASS |
| `Objdetect_QRCode.regression/15, where GetParam() = "version_4_down.jpg"` | PASS |
| `Objdetect_QRCode.regression/16, where GetParam() = "version_4_left.jpg"` | PASS |
| `Objdetect_QRCode.regression/17, where GetParam() = "version_4_right.jpg"` | PASS |
| `Objdetect_QRCode.regression/18, where GetParam() = "version_4_up.jpg"` | PASS |
| `Objdetect_QRCode.regression/19, where GetParam() = "version_4_top.jpg"` | PASS |
| `Objdetect_QRCode.regression/20, where GetParam() = "version_5_down.jpg"` | PASS |
| `Objdetect_QRCode.regression/21, where GetParam() = "version_5_left.jpg"` | PASS |
| `Objdetect_QRCode.regression/22, where GetParam() = "version_5_up.jpg"` | PASS |
| `Objdetect_QRCode.regression/23, where GetParam() = "version_5_top.jpg"` | PASS |
| `Objdetect_QRCode.regression/24, where GetParam() = "russian.jpg"` | PASS |
| `Objdetect_QRCode.regression/25, where GetParam() = "kanji.jpg"` | PASS |
| `Objdetect_QRCode.regression/26, where GetParam() = "link_github_ocv.jpg"` | PASS |
| `Objdetect_QRCode.regression/27, where GetParam() = "link_ocv.jpg"` | PASS |
| `Objdetect_QRCode.regression/28, where GetParam() = "link_wiki_cv.jpg"` | PASS |
| `Objdetect_QRCode_Close.regression/0, where GetParam() = "close_1.png"` | PASS |
| `Objdetect_QRCode_Close.regression/1, where GetParam() = "close_2.png"` | PASS |
| `Objdetect_QRCode_Close.regression/2, where GetParam() = "close_3.png"` | PASS |
| `Objdetect_QRCode_Close.regression/3, where GetParam() = "close_4.png"` | PASS |
| `Objdetect_QRCode_Monitor.regression/0, where GetParam() = "monitor_1.png"` | PASS |
| `Objdetect_QRCode_Monitor.regression/1, where GetParam() = "monitor_2.png"` | PASS |
| `Objdetect_QRCode_Monitor.regression/2, where GetParam() = "monitor_3.png"` | PASS |
| `Objdetect_QRCode_Monitor.regression/3, where GetParam() = "monitor_4.png"` | PASS |
| `Objdetect_QRCode_Monitor.regression/4, where GetParam() = "monitor_5.png"` | PASS |
| `Objdetect_QRCode_Curved.regression/0, where GetParam() = "curved_1.jpg"` | PASS |
| `Objdetect_QRCode_Curved.regression/1, where GetParam() = "curved_2.jpg"` | PASS |
| `Objdetect_QRCode_Curved.regression/2, where GetParam() = "curved_3.jpg"` | PASS |
| `Objdetect_QRCode_Curved.regression/3, where GetParam() = "curved_5.jpg"` | PASS |
| `Objdetect_QRCode_Curved.regression/4, where GetParam() = "curved_7.jpg"` | PASS |
| `Objdetect_QRCode_Curved.regression/5, where GetParam() = "curved_8.jpg"` | PASS |
| `Objdetect_QRCode_Multi.regression/0, where GetParam() = ("2_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/1, where GetParam() = ("2_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/2, where GetParam() = ("3_close_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/3, where GetParam() = ("3_close_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/4, where GetParam() = ("3_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/5, where GetParam() = ("3_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/6, where GetParam() = ("4_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/7, where GetParam() = ("4_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/8, where GetParam() = ("5_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/9, where GetParam() = ("5_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/10, where GetParam() = ("6_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/11, where GetParam() = ("6_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/12, where GetParam() = ("7_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/13, where GetParam() = ("7_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/14, where GetParam() = ("8_close_qrcodes.png", "contours_based")` | PASS |
| `Objdetect_QRCode_Multi.regression/15, where GetParam() = ("8_close_qrcodes.png", "aruco_based")` | PASS |
| `Objdetect_QRCode_detectMulti.detect_regression_16961/0, where GetParam() = "contours_based"` | PASS |
| `Objdetect_QRCode_detectMulti.detect_regression_16961/1, where GetParam() = "aruco_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/0, where GetParam() = "contours_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.check_output_parameters_type_19363/1, where GetParam() = "aruco_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/0, where GetParam() = "contours_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.decode_9_qrcodes_version7/1, where GetParam() = "aruco_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/0, where GetParam() = "contours_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24679/1, where GetParam() = "aruco_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/0, where GetParam() = "contours_based"` | PASS |
| `Objdetect_QRCode_detectAndDecodeMulti.detect_regression_24011/1, where GetParam() = "aruco_based"` | PASS |
| `Calib3d_CirclesGrid_RNG_Symmetric.synthetic/0, where GetParam() = 4x4` | PASS |
| `Calib3d_CirclesGrid_RNG_Symmetric.synthetic/1, where GetParam() = 6x5` | PASS |
| `Calib3d_CirclesGrid_RNG_Symmetric.synthetic/2, where GetParam() = 8x6` | PASS |
| `Calib3d_CirclesGrid_RNG_Symmetric.synthetic/3, where GetParam() = 10x8` | PASS |
| `Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/0, where GetParam() = 4x6` | PASS |
| `Calib3d_CirclesGrid_RNG_Asymmetric.synthetic/1, where GetParam() = 5x8` | PASS |
| `CharucoDraw.testDrawDetected/0, where GetParam() = 32` | PASS |
| `CharucoDraw.testDrawDetected/1, where GetParam() = 33` | PASS |
| `CharucoDraw.testDrawDetected/2, where GetParam() = 34` | PASS |
| `CharucoDraw.testDrawDetected/3, where GetParam() = 35` | PASS |
| `CharucoDraw.testDrawDetected/4, where GetParam() = 36` | PASS |
| `CharucoDraw.testDrawDetected/5, where GetParam() = 37` | PASS |
| `CharucoDraw.testDrawDetected/6, where GetParam() = 38` | PASS |
| `CharucoBoard.testWrongSizeDetection/0, where GetParam() = 3x2` | PASS |
| `CharucoBoard.testWrongSizeDetection/1, where GetParam() = 3x2` | PASS |
| `CharucoBoard.testWrongSizeDetection/2, where GetParam() = 6x2` | PASS |
| `CharucoBoard.testWrongSizeDetection/3, where GetParam() = 2x6` | PASS |
| `CharucoBoard.testWrongSizeDetection/4, where GetParam() = 3x4` | PASS |
| `CharucoBoard.testWrongSizeDetection/5, where GetParam() = 4x3` | PASS |
| `CharucoBoard.testWrongSizeDetection/6, where GetParam() = 7x3` | PASS |
| `CharucoBoard.testWrongSizeDetection/7, where GetParam() = 3x7` | PASS |
| `CharucoBoardGenerate.issue_24806/0, where GetParam() = (7x4, 13, 400x300, 24)` | PASS |
| `CharucoBoardGenerate.issue_24806/1, where GetParam() = (12x2, 13, 200x150, 1)` | PASS |
| `CharucoBoardGenerate.issue_24806/2, where GetParam() = (12x2, 13.1, 400x300, 1)` | PASS |
| `BarcodeDetector_main.interface/0, where GetParam() = "multiple/4_barcodes.jpg"` | PASS |
| `BarcodeDetector_main.interface/1, where GetParam() = "single/book.jpg"` | PASS |
| `BarcodeDetector_main.interface/2, where GetParam() = "single/bottle_1.jpg"` | PASS |
| `BarcodeDetector_main.interface/3, where GetParam() = "single/bottle_2.jpg"` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/0, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/1, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 1024)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/2, where GetParam() = (512, 0.01, 0.03, 0.06, 0.08, 2048)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/3, where GetParam() = (128, 0.01, 0.03, 0.06, 0.08, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/4, where GetParam() = (64, 0.01, 0.03, 0.06, 0.08, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/5, where GetParam() = (128, 1e-07, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/6, where GetParam() = (128, 1e-07, 0.0001, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/7, where GetParam() = (128, 1e-07, 0.1, 64)` | PASS |
| `BarcodeDetector_parameters_tune.accuracy/8, where GetParam() = (512, 0.1, 64)` | PASS |
| `CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/0, where GetParam() = 0` | PASS |
| `CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/1, where GetParam() = 1` | PASS |
| `CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/2, where GetParam() = 2` | PASS |
| `CV_ArucoDetectMarkers/ArucoThreading.number_of_threads_does_not_change_results/3, where GetParam() = 3` | PASS |

<a id="on-11"></a>

## 11. opencv_test_photo · 109 passed

Computational photography.

```sh
/usr/bin/opencv_test_photo
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 109 tests from 37 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression (143 ms)
[----------] 1 test from Photo_NPR_EdgePreserveSmoothing_RecursiveFilter (143 ms total)

[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression (360 ms)
[ RUN      ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614
[       OK ] Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614 (0 ms)
[----------] 2 tests from Photo_NPR_EdgePreserveSmoothing_NormConvFilter (360 ms total)

[----------] 1 test from Photo_NPR_DetailEnhance
[ RUN      ] Photo_NPR_DetailEnhance.regression
[       OK ] Photo_NPR_DetailEnhance.regression (153 ms)
[----------] 1 test from Photo_NPR_DetailEnhance (153 ms total)

[----------] 1 test from Photo_NPR_PencilSketch
[ RUN      ] Photo_NPR_PencilSketch.regression
[       OK ] Photo_NPR_PencilSketch.regression (136 ms)
[----------] 1 test from Photo_NPR_PencilSketch (136 ms total)

[----------] 2 tests from Photo_NPR_Stylization
[ RUN      ] Photo_NPR_Stylization.regression
[       OK ] Photo_NPR_Stylization.regression (358 ms)
[ RUN      ] Photo_NPR_Stylization.degenerate_dimension_29614
[       OK ] Photo_NPR_Stylization.degenerate_dimension_29614 (1 ms)
[----------] 2 tests from Photo_NPR_Stylization (359 ms total)

[----------] 15 tests from Imgproc_IntelligentScissorsMB
[ RUN      ] Imgproc_IntelligentScissorsMB.rect
[       OK ] Imgproc_IntelligentScissorsMB.rect (6 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.lines
[       OK ] Imgproc_IntelligentScissorsMB.lines (3 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.circles
[       OK ] Imgproc_IntelligentScissorsMB.circles (6 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.circles_gradient
[       OK ] Imgproc_IntelligentScissorsMB.circles_gradient (5 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.grayscale
[       OK ] Imgproc_IntelligentScissorsMB.grayscale (95 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_zerro_crossing_with_limit
[       OK ] Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_zerro_crossing_with_limit (63 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_canny
[       OK ] Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_canny (60 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.check_features_grayscale_0_1_0
[       OK ] Imgproc_IntelligentScissorsMB.check_features_grayscale_0_1_0 (102 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.check_features_grayscale_0_0_1
[       OK ] Imgproc_IntelligentScissorsMB.check_features_grayscale_0_0_1 (59 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color
[       OK ] Imgproc_IntelligentScissorsMB.color (92 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color_canny
[       OK ] Imgproc_IntelligentScissorsMB.color_canny (81 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color_custom_features_invalid
[       OK ] Imgproc_IntelligentScissorsMB.color_custom_features_invalid (0 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color_custom_features_edge
[       OK ] Imgproc_IntelligentScissorsMB.color_custom_features_edge (84 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color_custom_features_all
[       OK ] Imgproc_IntelligentScissorsMB.color_custom_features_all (59 ms)
[ RUN      ] Imgproc_IntelligentScissorsMB.color_custom_features_edge_magnitude
[       OK ] Imgproc_IntelligentScissorsMB.color_custom_features_edge_magnitude (59 ms)
[----------] 15 tests from Imgproc_IntelligentScissorsMB (776 ms total)

[----------] 1 test from Photo_Inpaint
[ RUN      ] Photo_Inpaint.regression
[       OK ] Photo_Inpaint.regression (238 ms)
[----------] 1 test from Photo_Inpaint (238 ms total)

[----------] 1 test from Photo_InpaintBorders
[ RUN      ] Photo_InpaintBorders.regression
[       OK ] Photo_InpaintBorders.regression (0 ms)
[----------] 1 test from Photo_InpaintBorders (0 ms total)

[----------] 1 test from Photo_Tonemap
[ RUN      ] Photo_Tonemap.regression
[       OK ] Photo_Tonemap.regression (135 ms)
[----------] 1 test from Photo_Tonemap (135 ms total)

[----------] 1 test from Photo_AlignMTB
[ RUN      ] Photo_AlignMTB.regression
[       OK ] Photo_AlignMTB.regression (244 ms)
[----------] 1 test from Photo_AlignMTB (244 ms total)

[----------] 1 test from Photo_MergeMertens
[ RUN      ] Photo_MergeMertens.regression
[       OK ] Photo_MergeMertens.regression (279 ms)
[----------] 1 test from Photo_MergeMertens (279 ms total)

[----------] 2 tests from Photo_MergeDebevec
[ RUN      ] Photo_MergeDebevec.regression
[ WARN:0@3.051] global matrix_expressions.cpp:1333 assign OpenCV/MatExpr: processing of multi-channel arrays might be changed in the future: https://github.com/opencv/opencv/issues/16739
[       OK ] Photo_MergeDebevec.regression (225 ms)
[ RUN      ] Photo_MergeDebevec.regression_depth_consistency
[       OK ] Photo_MergeDebevec.regression_depth_consistency (534 ms)
[----------] 2 tests from Photo_MergeDebevec (759 ms total)

[----------] 2 tests from Photo_MergeRobertson
[ RUN      ] Photo_MergeRobertson.regression
[       OK ] Photo_MergeRobertson.regression (208 ms)
[ RUN      ] Photo_MergeRobertson.regression_depth_consistency
[       OK ] Photo_MergeRobertson.regression_depth_consistency (451 ms)
[----------] 2 tests from Photo_MergeRobertson (660 ms total)

[----------] 2 tests from Photo_CalibrateDebevec
[ RUN      ] Photo_CalibrateDebevec.regression
[       OK ] Photo_CalibrateDebevec.regression (208 ms)
[ RUN      ] Photo_CalibrateDebevec.bug_24966
max_diff = 1.28097
max_diff = 1.14269
[       OK ] Photo_CalibrateDebevec.bug_24966 (1001 ms)
[----------] 2 tests from Photo_CalibrateDebevec (1210 ms total)

[----------] 2 tests from Photo_CalibrateRobertson
[ RUN      ] Photo_CalibrateRobertson.regression
[       OK ] Photo_CalibrateRobertson.regression (3224 ms)
[ RUN      ] Photo_CalibrateRobertson.bug_18180
[       OK ] Photo_CalibrateRobertson.bug_18180 (366 ms)
[----------] 2 tests from Photo_CalibrateRobertson (3591 ms total)

[----------] 1 test from Photo_DenoisingGrayscale
[ RUN      ] Photo_DenoisingGrayscale.regression
[       OK ] Photo_DenoisingGrayscale.regression (215 ms)
[----------] 1 test from Photo_DenoisingGrayscale (215 ms total)

[----------] 1 test from Photo_DenoisingColored
[ RUN      ] Photo_DenoisingColored.regression
[       OK ] Photo_DenoisingColored.regression (407 ms)
[----------] 1 test from Photo_DenoisingColored (407 ms total)

[----------] 1 test from Photo_DenoisingGrayscaleMulti
[ RUN      ] Photo_DenoisingGrayscaleMulti.regression
[       OK ] Photo_DenoisingGrayscaleMulti.regression (460 ms)
[----------] 1 test from Photo_DenoisingGrayscaleMulti (460 ms total)

[----------] 1 test from Photo_DenoisingColoredMulti
[ RUN      ] Photo_DenoisingColoredMulti.regression
[       OK ] Photo_DenoisingColoredMulti.regression (982 ms)
[----------] 1 test from Photo_DenoisingColoredMulti (983 ms total)

[----------] 1 test from Photo_White
[ RUN      ] Photo_White.issue_2646
[       OK ] Photo_White.issue_2646 (5 ms)
[----------] 1 test from Photo_White (5 ms total)

[----------] 1 test from Photo_DenoisingGrayscaleMulti16bitL1
[ RUN      ] Photo_DenoisingGrayscaleMulti16bitL1.regression
[       OK ] Photo_DenoisingGrayscaleMulti16bitL1.regression (884 ms)
[----------] 1 test from Photo_DenoisingGrayscaleMulti16bitL1 (884 ms total)

[----------] 1 test from Optim_denoise_tvl1
[ RUN      ] Optim_denoise_tvl1.regression_basic
test: image(248,334)=193 vs 194 - ok
test: image(489,333)=171 vs 171 - ok
test: image(425,507)=100 vs 103 - ok
test: image(489,486)=107 vs 109 - ok
test: image(223,208)=72 vs 72 - ok
test: image(418,3)=58 vs 58 - ok
test: image(63,76)=91 vs 93 - ok
test: image(29,134)=126 vs 127 - ok
test: image(219,291)=177 vs 180 - ok
test: image(384,124)=80 vs 80 - ok
[       OK ] Optim_denoise_tvl1.regression_basic (390 ms)
[----------] 1 test from Optim_denoise_tvl1 (390 ms total)

[----------] 1 test from Photo_Decolor
[ RUN      ] Photo_Decolor.regression
[       OK ] Photo_Decolor.regression (595 ms)
[----------] 1 test from Photo_Decolor (595 ms total)

[----------] 1 test from Photo_SeamlessClone_normal
[ RUN      ] Photo_SeamlessClone_normal.regression
[       OK ] Photo_SeamlessClone_normal.regression (28 ms)
[----------] 1 test from Photo_SeamlessClone_normal (28 ms total)

[----------] 1 test from Photo_SeamlessClone_mixed
[ RUN      ] Photo_SeamlessClone_mixed.regression
[       OK ] Photo_SeamlessClone_mixed.regression (12 ms)
[----------] 1 test from Photo_SeamlessClone_mixed (12 ms total)

[----------] 1 test from Photo_SeamlessClone_featureExchange
[ RUN      ] Photo_SeamlessClone_featureExchange.regression
[       OK ] Photo_SeamlessClone_featureExchange.regression (14 ms)
[----------] 1 test from Photo_SeamlessClone_featureExchange (14 ms total)

[----------] 1 test from Photo_SeamlessClone_colorChange
[ RUN      ] Photo_SeamlessClone_colorChange.regression
[       OK ] Photo_SeamlessClone_colorChange.regression (139 ms)
[----------] 1 test from Photo_SeamlessClone_colorChange (139 ms total)

[----------] 1 test from Photo_SeamlessClone_illuminationChange
[ RUN      ] Photo_SeamlessClone_illuminationChange.regression
[       OK ] Photo_SeamlessClone_illuminationChange.regression (34 ms)
[----------] 1 test from Photo_SeamlessClone_illuminationChange (34 ms total)

[----------] 1 test from Photo_SeamlessClone_textureFlattening
[ RUN      ] Photo_SeamlessClone_textureFlattening.regression
[       OK ] Photo_SeamlessClone_textureFlattening.regression (63 ms)
[----------] 1 test from Photo_SeamlessClone_textureFlattening (63 ms total)

[----------] 7 tests from ChromaticAberrationTest
[ RUN      ] ChromaticAberrationTest.LoadCalibAndCorrectImage
[       OK ] ChromaticAberrationTest.LoadCalibAndCorrectImage (27 ms)
[ RUN      ] ChromaticAberrationTest.YAMLContentsAsExpected
[       OK ] ChromaticAberrationTest.YAMLContentsAsExpected (4 ms)
[ RUN      ] ChromaticAberrationTest.InvalidSingleChannel
[       OK ] ChromaticAberrationTest.InvalidSingleChannel (4 ms)
[ RUN      ] ChromaticAberrationTest.EmptyCoeffMat
[       OK ] ChromaticAberrationTest.EmptyCoeffMat (5 ms)
[ RUN      ] ChromaticAberrationTest.MismatchedImageSize
[       OK ] ChromaticAberrationTest.MismatchedImageSize (3 ms)
[ RUN      ] ChromaticAberrationTest.WrongCoeffType
[       OK ] ChromaticAberrationTest.WrongCoeffType (5 ms)
[ RUN      ] ChromaticAberrationTest.DegreeDoesNotMatchCoeffCols
[       OK ] ChromaticAberrationTest.DegreeDoesNotMatchCoeffCols (4 ms)
[----------] 7 tests from ChromaticAberrationTest (52 ms total)

[----------] 7 tests from Photo_ColorCorrection
[ RUN      ] Photo_ColorCorrection.test_model
[       OK ] Photo_ColorCorrection.test_model (32 ms)
[ RUN      ] Photo_ColorCorrection.test_model_with_color_patches_mask
[       OK ] Photo_ColorCorrection.test_model_with_color_patches_mask (33 ms)
[ RUN      ] Photo_ColorCorrection.test_masks_weights_1
[       OK ] Photo_ColorCorrection.test_masks_weights_1 (17 ms)
[ RUN      ] Photo_ColorCorrection.test_masks_weights_2
[       OK ] Photo_ColorCorrection.test_masks_weights_2 (45 ms)
[ RUN      ] Photo_ColorCorrection.compute_color_correction_matrix
[       OK ] Photo_ColorCorrection.compute_color_correction_matrix (19 ms)
[ RUN      ] Photo_ColorCorrection.correct_image
[       OK ] Photo_ColorCorrection.correct_image (68 ms)
[ RUN      ] Photo_ColorCorrection.serialization
[       OK ] Photo_ColorCorrection.serialization (18 ms)
[----------] 7 tests from Photo_ColorCorrection (232 ms total)

[----------] 4 tests from Photo_Inpaint/formats
[ RUN      ] Photo_Inpaint/formats.basic/0, where GetParam() = (32FC1)
[       OK ] Photo_Inpaint/formats.basic/0 (3 ms)
[ RUN      ] Photo_Inpaint/formats.basic/1, where GetParam() = (16UC1)
[       OK ] Photo_Inpaint/formats.basic/1 (4 ms)
[ RUN      ] Photo_Inpaint/formats.basic/2, where GetParam() = (8UC1)
[       OK ] Photo_Inpaint/formats.basic/2 (3 ms)
[ RUN      ] Photo_Inpaint/formats.basic/3, where GetParam() = (8UC3)
[       OK ] Photo_Inpaint/formats.basic/3 (7 ms)
[----------] 4 tests from Photo_Inpaint/formats (18 ms total)

[----------] 2 tests from Photo_InpaintSmallBorders
[ RUN      ] Photo_InpaintSmallBorders.regression/0, where GetParam() = (8UC1)
[       OK ] Photo_InpaintSmallBorders.regression/0 (0 ms)
[ RUN      ] Photo_InpaintSmallBorders.regression/1, where GetParam() = (8UC3)
[       OK ] Photo_InpaintSmallBorders.regression/1 (0 ms)
[----------] 2 tests from Photo_InpaintSmallBorders (0 ms total)

[----------] 4 tests from Photo_InpaintBoolMask
[ RUN      ] Photo_InpaintBoolMask.accepts_bool_mask/0, where GetParam() = (8UC1, cv::INPAINT_NS)
[       OK ] Photo_InpaintBoolMask.accepts_bool_mask/0 (0 ms)
[ RUN      ] Photo_InpaintBoolMask.accepts_bool_mask/1, where GetParam() = (8UC1, cv::INPAINT_TELEA)
[       OK ] Photo_InpaintBoolMask.accepts_bool_mask/1 (0 ms)
[ RUN      ] Photo_InpaintBoolMask.accepts_bool_mask/2, where GetParam() = (8UC3, cv::INPAINT_NS)
[       OK ] Photo_InpaintBoolMask.accepts_bool_mask/2 (0 ms)
[ RUN      ] Photo_InpaintBoolMask.accepts_bool_mask/3, where GetParam() = (8UC3, cv::INPAINT_TELEA)
[       OK ] Photo_InpaintBoolMask.accepts_bool_mask/3 (0 ms)
[----------] 4 tests from Photo_InpaintBoolMask (0 ms total)

[----------] 16 tests from OCL_Photo/FastNlMeansDenoising
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/0 (419 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/1 (417 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/2 (513 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/3 (515 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/4 (399 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/5 (406 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/6 (711 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/7 (709 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/8 (821 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/9 (820 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/10 (943 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/11 (960 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/12 (1182 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/13 (1195 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/14 (1286 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising.Mat/15 (1283 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising (12583 ms total)

[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/0 (413 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/1 (412 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/2 (514 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/3 (517 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/4 (451 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/5 (457 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/6 (737 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/7 (734 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/8 (972 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/9 (980 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/10 (998 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/11 (1007 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/12 (1326 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/13 (1312 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/14 (1317 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)
[       OK ] OCL_Photo/FastNlMeansDenoising_hsep.Mat/15 (1314 ms)
[----------] 16 tests from OCL_Photo/FastNlMeansDenoising_hsep (13464 ms total)

[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/0 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/1 (7 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/2 (8 ms)
[ RUN      ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)
[       OK ] OCL_Photo/FastNlMeansDenoisingColored.Mat/3 (7 ms)
[----------] 4 tests from OCL_Photo/FastNlMeansDenoisingColored (29 ms total)

[----------] Global test environment tear-down
[==========] 109 tests from 37 test cases ran. (39651 ms total)
[  PASSED  ] 109 tests.
```

</details>

| Case | Result |
|---|---|
| `Photo_NPR_EdgePreserveSmoothing_RecursiveFilter.regression` | PASS |
| `Photo_NPR_EdgePreserveSmoothing_NormConvFilter.regression` | PASS |
| `Photo_NPR_EdgePreserveSmoothing_NormConvFilter.degenerate_dimension_29614` | PASS |
| `Photo_NPR_DetailEnhance.regression` | PASS |
| `Photo_NPR_PencilSketch.regression` | PASS |
| `Photo_NPR_Stylization.regression` | PASS |
| `Photo_NPR_Stylization.degenerate_dimension_29614` | PASS |
| `Imgproc_IntelligentScissorsMB.rect` | PASS |
| `Imgproc_IntelligentScissorsMB.lines` | PASS |
| `Imgproc_IntelligentScissorsMB.circles` | PASS |
| `Imgproc_IntelligentScissorsMB.circles_gradient` | PASS |
| `Imgproc_IntelligentScissorsMB.grayscale` | PASS |
| `Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_zerro_crossing_with_limit` | PASS |
| `Imgproc_IntelligentScissorsMB.check_features_grayscale_1_0_0_canny` | PASS |
| `Imgproc_IntelligentScissorsMB.check_features_grayscale_0_1_0` | PASS |
| `Imgproc_IntelligentScissorsMB.check_features_grayscale_0_0_1` | PASS |
| `Imgproc_IntelligentScissorsMB.color` | PASS |
| `Imgproc_IntelligentScissorsMB.color_canny` | PASS |
| `Imgproc_IntelligentScissorsMB.color_custom_features_invalid` | PASS |
| `Imgproc_IntelligentScissorsMB.color_custom_features_edge` | PASS |
| `Imgproc_IntelligentScissorsMB.color_custom_features_all` | PASS |
| `Imgproc_IntelligentScissorsMB.color_custom_features_edge_magnitude` | PASS |
| `Photo_Inpaint.regression` | PASS |
| `Photo_InpaintBorders.regression` | PASS |
| `Photo_Tonemap.regression` | PASS |
| `Photo_AlignMTB.regression` | PASS |
| `Photo_MergeMertens.regression` | PASS |
| `Photo_MergeDebevec.regression` | PASS |
| `Photo_MergeDebevec.regression_depth_consistency` | PASS |
| `Photo_MergeRobertson.regression` | PASS |
| `Photo_MergeRobertson.regression_depth_consistency` | PASS |
| `Photo_CalibrateDebevec.regression` | PASS |
| `Photo_CalibrateDebevec.bug_24966` | PASS |
| `Photo_CalibrateRobertson.regression` | PASS |
| `Photo_CalibrateRobertson.bug_18180` | PASS |
| `Photo_DenoisingGrayscale.regression` | PASS |
| `Photo_DenoisingColored.regression` | PASS |
| `Photo_DenoisingGrayscaleMulti.regression` | PASS |
| `Photo_DenoisingColoredMulti.regression` | PASS |
| `Photo_White.issue_2646` | PASS |
| `Photo_DenoisingGrayscaleMulti16bitL1.regression` | PASS |
| `Optim_denoise_tvl1.regression_basic` | PASS |
| `Photo_Decolor.regression` | PASS |
| `Photo_SeamlessClone_normal.regression` | PASS |
| `Photo_SeamlessClone_mixed.regression` | PASS |
| `Photo_SeamlessClone_featureExchange.regression` | PASS |
| `Photo_SeamlessClone_colorChange.regression` | PASS |
| `Photo_SeamlessClone_illuminationChange.regression` | PASS |
| `Photo_SeamlessClone_textureFlattening.regression` | PASS |
| `ChromaticAberrationTest.LoadCalibAndCorrectImage` | PASS |
| `ChromaticAberrationTest.YAMLContentsAsExpected` | PASS |
| `ChromaticAberrationTest.InvalidSingleChannel` | PASS |
| `ChromaticAberrationTest.EmptyCoeffMat` | PASS |
| `ChromaticAberrationTest.MismatchedImageSize` | PASS |
| `ChromaticAberrationTest.WrongCoeffType` | PASS |
| `ChromaticAberrationTest.DegreeDoesNotMatchCoeffCols` | PASS |
| `Photo_ColorCorrection.test_model` | PASS |
| `Photo_ColorCorrection.test_model_with_color_patches_mask` | PASS |
| `Photo_ColorCorrection.test_masks_weights_1` | PASS |
| `Photo_ColorCorrection.test_masks_weights_2` | PASS |
| `Photo_ColorCorrection.compute_color_correction_matrix` | PASS |
| `Photo_ColorCorrection.correct_image` | PASS |
| `Photo_ColorCorrection.serialization` | PASS |
| `Photo_Inpaint/formats.basic/0, where GetParam() = (32FC1)` | PASS |
| `Photo_Inpaint/formats.basic/1, where GetParam() = (16UC1)` | PASS |
| `Photo_Inpaint/formats.basic/2, where GetParam() = (8UC1)` | PASS |
| `Photo_Inpaint/formats.basic/3, where GetParam() = (8UC3)` | PASS |
| `Photo_InpaintSmallBorders.regression/0, where GetParam() = (8UC1)` | PASS |
| `Photo_InpaintSmallBorders.regression/1, where GetParam() = (8UC3)` | PASS |
| `Photo_InpaintBoolMask.accepts_bool_mask/0, where GetParam() = (8UC1, cv::INPAINT_NS)` | PASS |
| `Photo_InpaintBoolMask.accepts_bool_mask/1, where GetParam() = (8UC1, cv::INPAINT_TELEA)` | PASS |
| `Photo_InpaintBoolMask.accepts_bool_mask/2, where GetParam() = (8UC3, cv::INPAINT_NS)` | PASS |
| `Photo_InpaintBoolMask.accepts_bool_mask/3, where GetParam() = (8UC3, cv::INPAINT_TELEA)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/0, where GetParam() = (Channels(1), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/1, where GetParam() = (Channels(1), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/2, where GetParam() = (Channels(1), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/3, where GetParam() = (Channels(1), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/4, where GetParam() = (Channels(2), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/5, where GetParam() = (Channels(2), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/6, where GetParam() = (Channels(2), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/7, where GetParam() = (Channels(2), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/8, where GetParam() = (Channels(3), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/9, where GetParam() = (Channels(3), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/10, where GetParam() = (Channels(3), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/11, where GetParam() = (Channels(3), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/12, where GetParam() = (Channels(4), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/13, where GetParam() = (Channels(4), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/14, where GetParam() = (Channels(4), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising.Mat/15, where GetParam() = (Channels(4), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/0, where GetParam() = (Channels(1), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/1, where GetParam() = (Channels(1), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/2, where GetParam() = (Channels(1), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/3, where GetParam() = (Channels(1), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/4, where GetParam() = (Channels(2), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/5, where GetParam() = (Channels(2), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/6, where GetParam() = (Channels(2), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/7, where GetParam() = (Channels(2), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/8, where GetParam() = (Channels(3), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/9, where GetParam() = (Channels(3), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/10, where GetParam() = (Channels(3), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/11, where GetParam() = (Channels(3), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/12, where GetParam() = (Channels(4), 4, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/13, where GetParam() = (Channels(4), 4, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/14, where GetParam() = (Channels(4), 2, false, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoising_hsep.Mat/15, where GetParam() = (Channels(4), 2, true, true)` | PASS |
| `OCL_Photo/FastNlMeansDenoisingColored.Mat/0, where GetParam() = (Channels(3), 4, false, false)` | PASS |
| `OCL_Photo/FastNlMeansDenoisingColored.Mat/1, where GetParam() = (Channels(3), 4, true, false)` | PASS |
| `OCL_Photo/FastNlMeansDenoisingColored.Mat/2, where GetParam() = (Channels(4), 4, false, false)` | PASS |
| `OCL_Photo/FastNlMeansDenoisingColored.Mat/3, where GetParam() = (Channels(4), 4, true, false)` | PASS |

<a id="on-12"></a>

## 12. opencv_test_ptcloud · 675 passed

[Command, output and results](details/x86_64-on-12.md)

<a id="on-13"></a>

## 13. opencv_test_stereo · 24 passed

Stereo vision.

```sh
/usr/bin/opencv_test_stereo
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 24 tests from 9 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Calib3d_StereoBM
[ RUN      ] Calib3d_StereoBM.regression
progress: 0%
progress: 3%
progress: 7%
progress: 10%
progress: 14%
progress: 17%
progress: 21%
progress: 24%
progress: 28%
progress: 31%
progress: 35%
progress: 38%
progress: 42%
progress: 45%
[ WARN:0@0.717] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 49%
[       OK ] Calib3d_StereoBM.regression (813 ms)
[----------] 1 test from Calib3d_StereoBM (813 ms total)

[----------] 2 tests from Calib3d_StereoSGBM
[ RUN      ] Calib3d_StereoSGBM.regression
progress: 0%
progress: 2%
progress: 3%
progress: 5%
progress: 6%
progress: 8%
progress: 9%
progress: 11%
progress: 12%
progress: 14%
progress: 16%
progress: 17%
progress: 19%
progress: 20%
progress: 22%
progress: 23%
progress: 25%
progress: 27%
progress: 28%
progress: 30%
progress: 31%
progress: 33%
progress: 34%
progress: 36%
progress: 38%
[ WARN:0@2.305] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 39%
[ WARN:0@2.342] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 41%
[ WARN:0@2.385] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 42%
[ WARN:0@2.414] global loadsave.cpp:279 findDecoder imread_('/tmp/opencv-fixtures/opencv-extra/testdata/cv/stereomatching/datasets/tsukuba/disp6.png'): can't open/read file: check file path/integrity
progress: 44%
progress: 45%
progress: 47%
progress: 48%
[       OK ] Calib3d_StereoSGBM.regression (1843 ms)
[ RUN      ] Calib3d_StereoSGBM.deterministic
[       OK ] Calib3d_StereoSGBM.deterministic (1 ms)
[----------] 2 tests from Calib3d_StereoSGBM (1844 ms total)

[----------] 1 test from Calib3d_StereoSGBM_HH4
[ RUN      ] Calib3d_StereoSGBM_HH4.regression
[       OK ] Calib3d_StereoSGBM_HH4.regression (27 ms)
[----------] 1 test from Calib3d_StereoSGBM_HH4 (27 ms total)

[----------] 1 test from Calib3d_ReprojectImageTo3D
[ RUN      ] Calib3d_ReprojectImageTo3D.accuracy
[       OK ] Calib3d_ReprojectImageTo3D.accuracy (830 ms)
[----------] 1 test from Calib3d_ReprojectImageTo3D (831 ms total)

[----------] 4 tests from StereoGeometry
[ RUN      ] StereoGeometry.stereoRectify
[       OK ] StereoGeometry.stereoRectify (2 ms)
[ RUN      ] StereoGeometry.regression_10791
[       OK ] StereoGeometry.regression_10791 (0 ms)
[ RUN      ] StereoGeometry.regression_11131
[       OK ] StereoGeometry.regression_11131 (0 ms)
[ RUN      ] StereoGeometry.regression_23305
[       OK ] StereoGeometry.regression_23305 (0 ms)
[----------] 4 tests from StereoGeometry (3 ms total)

[----------] 1 test from fisheyeTest
[ RUN      ] fisheyeTest.stereoRectify
[       OK ] fisheyeTest.stereoRectify (0 ms)
[----------] 1 test from fisheyeTest (0 ms total)

[----------] 4 tests from Calib3d_StereoBM_BufferBM
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/0, where GetParam() = (0, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/0 (15 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/1, where GetParam() = (0, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/1 (10 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/2, where GetParam() = (1, (30, 19))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/2 (11 ms)
[ RUN      ] Calib3d_StereoBM_BufferBM.memAllocsTest/3, where GetParam() = (1, (32, 23))
[       OK ] Calib3d_StereoBM_BufferBM.memAllocsTest/3 (10 ms)
[----------] 4 tests from Calib3d_StereoBM_BufferBM (46 ms total)

[----------] 4 tests from Calib3d_ValidateDisparity
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/0, where GetParam() = (3, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/0 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/1, where GetParam() = (3, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/1 (1 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/2, where GetParam() = (4, false)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/2 (0 ms)
[ RUN      ] Calib3d_ValidateDisparity.out_of_range_disparity/3, where GetParam() = (4, true)
[       OK ] Calib3d_ValidateDisparity.out_of_range_disparity/3 (0 ms)
[----------] 4 tests from Calib3d_ValidateDisparity (1 ms total)

[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0, where GetParam() = (32, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/0 (33 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1, where GetParam() = (32, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/1 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2, where GetParam() = (64, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/2 (31 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3, where GetParam() = (64, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/3 (30 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4, where GetParam() = (128, 11)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/4 (35 ms)
[ RUN      ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5, where GetParam() = (128, 21)
[       OK ] OCL_StereoMatcher/StereoBMFixture.StereoBM/5 (43 ms)
[----------] 6 tests from OCL_StereoMatcher/StereoBMFixture (204 ms total)

[----------] Global test environment tear-down
[==========] 24 tests from 9 test cases ran. (3769 ms total)
[  PASSED  ] 24 tests.
```

</details>

| Case | Result |
|---|---|
| `Calib3d_StereoBM.regression` | PASS |
| `Calib3d_StereoSGBM.regression` | PASS |
| `Calib3d_StereoSGBM.deterministic` | PASS |
| `Calib3d_StereoSGBM_HH4.regression` | PASS |
| `Calib3d_ReprojectImageTo3D.accuracy` | PASS |
| `StereoGeometry.stereoRectify` | PASS |
| `StereoGeometry.regression_10791` | PASS |
| `StereoGeometry.regression_11131` | PASS |
| `StereoGeometry.regression_23305` | PASS |
| `fisheyeTest.stereoRectify` | PASS |
| `Calib3d_StereoBM_BufferBM.memAllocsTest/0, where GetParam() = (0, (30, 19))` | PASS |
| `Calib3d_StereoBM_BufferBM.memAllocsTest/1, where GetParam() = (0, (32, 23))` | PASS |
| `Calib3d_StereoBM_BufferBM.memAllocsTest/2, where GetParam() = (1, (30, 19))` | PASS |
| `Calib3d_StereoBM_BufferBM.memAllocsTest/3, where GetParam() = (1, (32, 23))` | PASS |
| `Calib3d_ValidateDisparity.out_of_range_disparity/0, where GetParam() = (3, false)` | PASS |
| `Calib3d_ValidateDisparity.out_of_range_disparity/1, where GetParam() = (3, true)` | PASS |
| `Calib3d_ValidateDisparity.out_of_range_disparity/2, where GetParam() = (4, false)` | PASS |
| `Calib3d_ValidateDisparity.out_of_range_disparity/3, where GetParam() = (4, true)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/0, where GetParam() = (32, 11)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/1, where GetParam() = (32, 21)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/2, where GetParam() = (64, 11)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/3, where GetParam() = (64, 21)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/4, where GetParam() = (128, 11)` | PASS |
| `OCL_StereoMatcher/StereoBMFixture.StereoBM/5, where GetParam() = (128, 21)` | PASS |

<a id="on-14"></a>

## 14. opencv_test_stitching · 22 passed

Panorama stitching.

```sh
/usr/bin/opencv_test_stitching
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 22 tests from 11 test cases.
[----------] Global test environment set-up.
[----------] 1 test from WaveCorrection
[ RUN      ] WaveCorrection.AutoWaveCorrection
[       OK ] WaveCorrection.AutoWaveCorrection (408 ms)
[----------] 1 test from WaveCorrection (408 ms total)

[----------] 1 test from ImageStitcher
[ RUN      ] ImageStitcher.setTransform
[       OK ] ImageStitcher.setTransform (776 ms)
[----------] 1 test from ImageStitcher (776 ms total)

[----------] 12 tests from ReprojectionTest
[ RUN      ] ReprojectionTest.PlaneWarper
[       OK ] ReprojectionTest.PlaneWarper (1 ms)
[ RUN      ] ReprojectionTest.AffineWarper
[       OK ] ReprojectionTest.AffineWarper (0 ms)
[ RUN      ] ReprojectionTest.CylindricalWarper
[       OK ] ReprojectionTest.CylindricalWarper (0 ms)
[ RUN      ] ReprojectionTest.SphericalWarper
[       OK ] ReprojectionTest.SphericalWarper (0 ms)
[ RUN      ] ReprojectionTest.FisheyeWarper
[       OK ] ReprojectionTest.FisheyeWarper (0 ms)
[ RUN      ] ReprojectionTest.StereographicWarper
[       OK ] ReprojectionTest.StereographicWarper (0 ms)
[ RUN      ] ReprojectionTest.CompressedRectilinearWarper
[       OK ] ReprojectionTest.CompressedRectilinearWarper (0 ms)
[ RUN      ] ReprojectionTest.CompressedRectilinearPortraitWarper
[       OK ] ReprojectionTest.CompressedRectilinearPortraitWarper (1 ms)
[ RUN      ] ReprojectionTest.PaniniWarper
[       OK ] ReprojectionTest.PaniniWarper (0 ms)
[ RUN      ] ReprojectionTest.PaniniPortraitWarper
[       OK ] ReprojectionTest.PaniniPortraitWarper (0 ms)
[ RUN      ] ReprojectionTest.MercatorWarper
[       OK ] ReprojectionTest.MercatorWarper (0 ms)
[ RUN      ] ReprojectionTest.TransverseMercatorWarper
[       OK ] ReprojectionTest.TransverseMercatorWarper (0 ms)
[----------] 12 tests from ReprojectionTest (2 ms total)

[----------] 1 test from ParallelFeaturesFinder
[ RUN      ] ParallelFeaturesFinder.IsSameWithSerial
[       OK ] ParallelFeaturesFinder.IsSameWithSerial (552 ms)
[----------] 1 test from ParallelFeaturesFinder (552 ms total)

[----------] 1 test from RangeMatcher
[ RUN      ] RangeMatcher.MatchesRangeOnly
[       OK ] RangeMatcher.MatchesRangeOnly (77 ms)
[----------] 1 test from RangeMatcher (77 ms total)

[----------] 1 test from ExposureCompensate
[ RUN      ] ExposureCompensate.SimilarityThreshold
[       OK ] ExposureCompensate.SimilarityThreshold (1237 ms)
[----------] 1 test from ExposureCompensate (1237 ms total)

[----------] 1 test from MultiBandBlender
[ RUN      ] MultiBandBlender.CanBlendTwoImages
[       OK ] MultiBandBlender.CanBlendTwoImages (33 ms)
[----------] 1 test from MultiBandBlender (34 ms total)

[----------] 1 test from OCL_SphericalWarperTest
[ RUN      ] OCL_SphericalWarperTest.Mat
[       OK ] OCL_SphericalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_SphericalWarperTest (0 ms total)

[----------] 1 test from OCL_CylindricalWarperTest
[ RUN      ] OCL_CylindricalWarperTest.Mat
[       OK ] OCL_CylindricalWarperTest.Mat (0 ms)
[----------] 1 test from OCL_CylindricalWarperTest (0 ms total)

[----------] 1 test from OCL_PlaneWarperTest
[ RUN      ] OCL_PlaneWarperTest.Mat
[       OK ] OCL_PlaneWarperTest.Mat (0 ms)
[----------] 1 test from OCL_PlaneWarperTest (0 ms total)

[----------] 1 test from OCL_AffineWarperTest
[ RUN      ] OCL_AffineWarperTest.Mat
[       OK ] OCL_AffineWarperTest.Mat (0 ms)
[----------] 1 test from OCL_AffineWarperTest (0 ms total)

[----------] Global test environment tear-down
[==========] 22 tests from 11 test cases ran. (3086 ms total)
[  PASSED  ] 22 tests.
```

</details>

| Case | Result |
|---|---|
| `WaveCorrection.AutoWaveCorrection` | PASS |
| `ImageStitcher.setTransform` | PASS |
| `ReprojectionTest.PlaneWarper` | PASS |
| `ReprojectionTest.AffineWarper` | PASS |
| `ReprojectionTest.CylindricalWarper` | PASS |
| `ReprojectionTest.SphericalWarper` | PASS |
| `ReprojectionTest.FisheyeWarper` | PASS |
| `ReprojectionTest.StereographicWarper` | PASS |
| `ReprojectionTest.CompressedRectilinearWarper` | PASS |
| `ReprojectionTest.CompressedRectilinearPortraitWarper` | PASS |
| `ReprojectionTest.PaniniWarper` | PASS |
| `ReprojectionTest.PaniniPortraitWarper` | PASS |
| `ReprojectionTest.MercatorWarper` | PASS |
| `ReprojectionTest.TransverseMercatorWarper` | PASS |
| `ParallelFeaturesFinder.IsSameWithSerial` | PASS |
| `RangeMatcher.MatchesRangeOnly` | PASS |
| `ExposureCompensate.SimilarityThreshold` | PASS |
| `MultiBandBlender.CanBlendTwoImages` | PASS |
| `OCL_SphericalWarperTest.Mat` | PASS |
| `OCL_CylindricalWarperTest.Mat` | PASS |
| `OCL_PlaneWarperTest.Mat` | PASS |
| `OCL_AffineWarperTest.Mat` | PASS |

<a id="on-15"></a>

## 15. opencv_test_video · 167 passed

Video analysis.

```sh
/usr/bin/opencv_test_video
```

<details>
<summary>Command output · exit 0</summary>

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 167 tests from 29 test cases.
[----------] Global test environment set-up.
[----------] 1 test from DaSiamRPN
[ RUN      ] DaSiamRPN.accuracy
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/dasiamrpn_model.onnx
[       OK ] DaSiamRPN.accuracy (2 ms)
[----------] 1 test from DaSiamRPN (2 ms total)

[----------] 2 tests from NanoTrack
[ RUN      ] NanoTrack.accuracy_NanoTrack_V1
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V1 (0 ms)
[ RUN      ] NanoTrack.accuracy_NanoTrack_V2
[     SKIP ] OpenCV tests: Can't find data file: dnn/onnx/models/nanotrack_backbone_sim_v2.onnx
[       OK ] NanoTrack.accuracy_NanoTrack_V2 (0 ms)
[----------] 2 tests from NanoTrack (1 ms total)

[----------] 3 tests from vittrack
[ RUN      ] vittrack.accuracy_vittrack
[ WARN:0@0.019] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] vittrack.accuracy_vittrack (51 ms)
[ RUN      ] vittrack.bbox_inside_image
[ WARN:0@0.066] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] vittrack.bbox_inside_image (54 ms)
[ RUN      ] vittrack.bbox_inside_tiny_image
[ WARN:0@0.120] global net_impl_backend.cpp:388 setPreferableTarget Targets are not supported by the new graph engine for now
[       OK ] vittrack.bbox_inside_tiny_image (12 ms)
[----------] 3 tests from vittrack (117 ms total)

[----------] 2 tests from Video_OpticalFlowPyrLK
[ RUN      ] Video_OpticalFlowPyrLK.accuracy
[       OK ] Video_OpticalFlowPyrLK.accuracy (9 ms)
[ RUN      ] Video_OpticalFlowPyrLK.submat
[       OK ] Video_OpticalFlowPyrLK.submat (9 ms)
[----------] 2 tests from Video_OpticalFlowPyrLK (18 ms total)

[----------] 1 test from Video_Kalman
[ RUN      ] Video_Kalman.accuracy
[       OK ] Video_Kalman.accuracy (1 ms)
[----------] 1 test from Video_Kalman (1 ms total)

[----------] 1 test from Video_RigidFlow
[ RUN      ] Video_RigidFlow.accuracy
[       OK ] Video_RigidFlow.accuracy (794 ms)
[----------] 1 test from Video_RigidFlow (795 ms total)

[----------] 3 tests from Video_ECC_Test_Compute
[ RUN      ] Video_ECC_Test_Compute.properties
[       OK ] Video_ECC_Test_Compute.properties (8 ms)
[ RUN      ] Video_ECC_Test_Compute.accuracy
[       OK ] Video_ECC_Test_Compute.accuracy (0 ms)
[ RUN      ] Video_ECC_Test_Compute.bug_14657
[       OK ] Video_ECC_Test_Compute.bug_14657 (0 ms)
[----------] 3 tests from Video_ECC_Test_Compute (8 ms total)

[----------] 1 test from Video_ECC_Mask
[ RUN      ] Video_ECC_Mask.accuracy
[       OK ] Video_ECC_Mask.accuracy (4030 ms)
[----------] 1 test from Video_ECC_Mask (4030 ms total)

[----------] 1 test from Video_ECC_BigMS
[ RUN      ] Video_ECC_BigMS.accuracy
[       OK ] Video_ECC_BigMS.accuracy (79 ms)
[----------] 1 test from Video_ECC_BigMS (79 ms total)

[----------] 1 test from Video_ECC_BigMS_Mask
[ RUN      ] Video_ECC_BigMS_Mask.accuracy
[       OK ] Video_ECC_BigMS_Mask.accuracy (100 ms)
[----------] 1 test from Video_ECC_BigMS_Mask (100 ms total)

[----------] 1 test from Video_ECC_BoolMask
[ RUN      ] Video_ECC_BoolMask.matches_uchar_mask
[       OK ] Video_ECC_BoolMask.matches_uchar_mask (1 ms)
[----------] 1 test from Video_ECC_BoolMask (1 ms total)

[----------] 1 test from Video_CAMShift
[ RUN      ] Video_CAMShift.accuracy
[       OK ] Video_CAMShift.accuracy (20 ms)
[----------] 1 test from Video_CAMShift (20 ms total)

[----------] 1 test from Video_MeanShift
[ RUN      ] Video_MeanShift.accuracy
[       OK ] Video_MeanShift.accuracy (18 ms)
[----------] 1 test from Video_MeanShift (18 ms total)

[----------] 2 tests from BackgroundSubtractorMOG2
[ RUN      ] BackgroundSubtractorMOG2.KnownForegroundMaskShadowsTrue
[       OK ] BackgroundSubtractorMOG2.KnownForegroundMaskShadowsTrue (15 ms)
[ RUN      ] BackgroundSubtractorMOG2.KnownForegroundMaskShadowsFalse
[       OK ] BackgroundSubtractorMOG2.KnownForegroundMaskShadowsFalse (7 ms)
[----------] 2 tests from BackgroundSubtractorMOG2 (22 ms total)

[----------] 2 tests from BackgroundSubtractorKNN
[ RUN      ] BackgroundSubtractorKNN.KnownForegroundMaskShadowsTrue
[       OK ] BackgroundSubtractorKNN.KnownForegroundMaskShadowsTrue (15 ms)
[ RUN      ] BackgroundSubtractorKNN.KnownForegroundMaskShadowsFalse
[       OK ] BackgroundSubtractorKNN.KnownForegroundMaskShadowsFalse (15 ms)
[----------] 2 tests from BackgroundSubtractorKNN (30 ms total)

[----------] 5 tests from DenseOpticalFlow_DIS
[ RUN      ] DenseOpticalFlow_DIS.ReferenceAccuracy
[       OK ] DenseOpticalFlow_DIS.ReferenceAccuracy (50 ms)
[ RUN      ] DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanZero
[       OK ] DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanZero (0 ms)
[ RUN      ] DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanFinestLevel
[       OK ] DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanFinestLevel (3 ms)
[ RUN      ] DenseOpticalFlow_DIS.ManualCoarsestScale
[       OK ] DenseOpticalFlow_DIS.ManualCoarsestScale (4 ms)
[ RUN      ] DenseOpticalFlow_DIS.regression_20185_patch_larger_than_border
[       OK ] DenseOpticalFlow_DIS.regression_20185_patch_larger_than_border (9 ms)
[----------] 5 tests from DenseOpticalFlow_DIS (67 ms total)

[----------] 1 test from DenseOpticalFlow_VariationalRefinement
[ RUN      ] DenseOpticalFlow_VariationalRefinement.ReferenceAccuracy
[       OK ] DenseOpticalFlow_VariationalRefinement.ReferenceAccuracy (288 ms)
[----------] 1 test from DenseOpticalFlow_VariationalRefinement (288 ms total)

[----------] 1 test from Video_OpticalFlowFarneback
[ RUN      ] Video_OpticalFlowFarneback.InitialFlow_Validation
[       OK ] Video_OpticalFlowFarneback.InitialFlow_Validation (1 ms)
[----------] 1 test from Video_OpticalFlowFarneback (1 ms total)

[----------] 9 tests from Tracking/DistanceAndOverlap
[ RUN      ] Tracking/DistanceAndOverlap.MIL/0, where GetParam() = ("david", 0)
Number of frames in test data: 17
Number of frames to test: 17
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.MIL/0 (973 ms)
[ RUN      ] Tracking/DistanceAndOverlap.MIL/1, where GetParam() = ("dudek", 0)
Number of frames in test data: 106
Number of frames to test: 106
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking/DistanceAndOverlap.MIL/1 (4994 ms)
[ RUN      ] Tracking/DistanceAndOverlap.MIL/2, where GetParam() = ("faceocc2", 0)
Number of frames in test data: 51
Number of frames to test: 51
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.MIL/2 (2342 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/0, where GetParam() = ("david", 0)
Number of frames in test data: 17
Number of frames to test: 17
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/0 (905 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/1, where GetParam() = ("dudek", 0)
Number of frames in test data: 106
Number of frames to test: 106
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/1 (4900 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/2, where GetParam() = ("faceocc2", 0)
Number of frames in test data: 51
Number of frames to test: 51
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.Shifted_Data_MIL/2 (2395 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/0, where GetParam() = ("david", 0)
Number of frames in test data: 17
Number of frames to test: 17
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/0 (915 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/1, where GetParam() = ("dudek", 0)
Number of frames in test data: 106
Number of frames to test: 106
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/1 (4888 ms)
[ RUN      ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/2, where GetParam() = ("faceocc2", 0)
Number of frames in test data: 51
Number of frames to test: 51
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking/DistanceAndOverlap.Scaled_Data_MIL/2 (2282 ms)
[----------] 9 tests from Tracking/DistanceAndOverlap (24597 ms total)

[----------] 9 tests from Tracking5Frames/DistanceAndOverlap
[ RUN      ] Tracking5Frames/DistanceAndOverlap.MIL/0, where GetParam() = ("david", 5)
Number of frames in test data: 17
Number of frames to test: 5
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.MIL/0 (355 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.MIL/1, where GetParam() = ("dudek", 5)
Number of frames in test data: 106
Number of frames to test: 5
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking5Frames/DistanceAndOverlap.MIL/1 (214 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.MIL/2, where GetParam() = ("faceocc2", 5)
Number of frames in test data: 51
Number of frames to test: 5
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.MIL/2 (200 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/0, where GetParam() = ("david", 5)
Number of frames in test data: 17
Number of frames to test: 5
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/0 (352 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/1, where GetParam() = ("dudek", 5)
Number of frames in test data: 106
Number of frames to test: 5
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/1 (213 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/2, where GetParam() = ("faceocc2", 5)
Number of frames in test data: 51
Number of frames to test: 5
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/2 (198 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/0, where GetParam() = ("david", 5)
Number of frames in test data: 17
Number of frames to test: 5
startFrame = 300
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/0 (345 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/1, where GetParam() = ("dudek", 5)
Number of frames in test data: 106
Number of frames to test: 5
startFrame = 1
frame size = [720 x 480]
[       OK ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/1 (214 ms)
[ RUN      ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/2, where GetParam() = ("faceocc2", 5)
Number of frames in test data: 51
Number of frames to test: 5
startFrame = 1
frame size = [320 x 240]
[       OK ] Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/2 (202 ms)
[----------] 9 tests from Tracking5Frames/DistanceAndOverlap (2293 ms total)

[----------] 8 tests from ECCfixtures/Video_ECC
[ RUN      ] ECCfixtures/Video_ECC.accuracy/0, where GetParam() = (0, false)
[       OK ] ECCfixtures/Video_ECC.accuracy/0 (976 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/1, where GetParam() = (0, true)
[       OK ] ECCfixtures/Video_ECC.accuracy/1 (355 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/2, where GetParam() = (1, false)
[       OK ] ECCfixtures/Video_ECC.accuracy/2 (1612 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/3, where GetParam() = (1, true)
[       OK ] ECCfixtures/Video_ECC.accuracy/3 (397 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/4, where GetParam() = (2, false)
[       OK ] ECCfixtures/Video_ECC.accuracy/4 (2377 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/5, where GetParam() = (2, true)
[       OK ] ECCfixtures/Video_ECC.accuracy/5 (470 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/6, where GetParam() = (3, false)
[       OK ] ECCfixtures/Video_ECC.accuracy/6 (4114 ms)
[ RUN      ] ECCfixtures/Video_ECC.accuracy/7, where GetParam() = (3, true)
[       OK ] ECCfixtures/Video_ECC.accuracy/7 (579 ms)
[----------] 8 tests from ECCfixtures/Video_ECC (10882 ms total)

[----------] 60 tests from Accumulate/Video_Acc_Cn4
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/0, where GetParam() = (1x1, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/0 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/1, where GetParam() = (1x1, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/1 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/2, where GetParam() = (1x1, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/2 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/3, where GetParam() = (1x1, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/3 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/4, where GetParam() = (1x1, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/4 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/5, where GetParam() = (1x1, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/5 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/6, where GetParam() = (1x1, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/6 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/7, where GetParam() = (1x1, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/7 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/8, where GetParam() = (1x1, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/8 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/9, where GetParam() = (1x1, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/9 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/10, where GetParam() = (3x5, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/10 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/11, where GetParam() = (3x5, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/11 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/12, where GetParam() = (3x5, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/12 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/13, where GetParam() = (3x5, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/13 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/14, where GetParam() = (3x5, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/14 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/15, where GetParam() = (3x5, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/15 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/16, where GetParam() = (3x5, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/16 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/17, where GetParam() = (3x5, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/17 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/18, where GetParam() = (3x5, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/18 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/19, where GetParam() = (3x5, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/19 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/20, where GetParam() = (17x7, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/20 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/21, where GetParam() = (17x7, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/21 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/22, where GetParam() = (17x7, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/22 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/23, where GetParam() = (17x7, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/23 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/24, where GetParam() = (17x7, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/24 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/25, where GetParam() = (17x7, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/25 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/26, where GetParam() = (17x7, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/26 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/27, where GetParam() = (17x7, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/27 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/28, where GetParam() = (17x7, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/28 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/29, where GetParam() = (17x7, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/29 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/30, where GetParam() = (37x19, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/30 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/31, where GetParam() = (37x19, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/31 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/32, where GetParam() = (37x19, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/32 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/33, where GetParam() = (37x19, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/33 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/34, where GetParam() = (37x19, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/34 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/35, where GetParam() = (37x19, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/35 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/36, where GetParam() = (37x19, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/36 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/37, where GetParam() = (37x19, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/37 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/38, where GetParam() = (37x19, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/38 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/39, where GetParam() = (37x19, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/39 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/40, where GetParam() = (128x16, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/40 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/41, where GetParam() = (128x16, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/41 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/42, where GetParam() = (128x16, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/42 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/43, where GetParam() = (128x16, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/43 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/44, where GetParam() = (128x16, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/44 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/45, where GetParam() = (128x16, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/45 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/46, where GetParam() = (128x16, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/46 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/47, where GetParam() = (128x16, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/47 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/48, where GetParam() = (128x16, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/48 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/49, where GetParam() = (128x16, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/49 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/50, where GetParam() = (641x37, 0, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/50 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/51, where GetParam() = (641x37, 0, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/51 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/52, where GetParam() = (641x37, 1, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/52 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/53, where GetParam() = (641x37, 1, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/53 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/54, where GetParam() = (641x37, 2, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/54 (0 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/55, where GetParam() = (641x37, 2, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/55 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/56, where GetParam() = (641x37, 3, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/56 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/57, where GetParam() = (641x37, 3, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/57 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/58, where GetParam() = (641x37, 4, 101)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/58 (1 ms)
[ RUN      ] Accumulate/Video_Acc_Cn4.accuracy/59, where GetParam() = (641x37, 4, 96)
[       OK ] Accumulate/Video_Acc_Cn4.accuracy/59 (0 ms)
[----------] 60 tests from Accumulate/Video_Acc_Cn4 (9 ms total)

[----------] 2 tests from FullSet/DenseOpticalFlow_DIS
[ RUN      ] FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/0, where GetParam() = (127x61)
[       OK ] FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/0 (24 ms)
[ RUN      ] FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/1, where GetParam() = (320x240)
[       OK ] FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/1 (223 ms)
[----------] 2 tests from FullSet/DenseOpticalFlow_DIS (248 ms total)

[----------] 2 tests from FullSet/DenseOpticalFlow_VariationalRefinement
[ RUN      ] FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/0, where GetParam() = (127x61)
[       OK ] FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/0 (18 ms)
[ RUN      ] FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/1, where GetParam() = (320x240)
[       OK ] FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/1 (144 ms)
[----------] 2 tests from FullSet/DenseOpticalFlow_VariationalRefinement (162 ms total)

[----------] 8 tests from OCL_Video/PyrLKOpticalFlow
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/0, where GetParam() = (11, 3)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/0 (19 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/1, where GetParam() = (11, 5)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/1 (19 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/2, where GetParam() = (15, 3)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/2 (21 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/3, where GetParam() = (15, 5)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/3 (23 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/4, where GetParam() = (21, 3)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/4 (22 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/5, where GetParam() = (21, 5)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/5 (24 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/6, where GetParam() = (25, 3)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/6 (24 ms)
[ RUN      ] OCL_Video/PyrLKOpticalFlow.Mat/7, where GetParam() = (25, 5)
[       OK ] OCL_Video/PyrLKOpticalFlow.Mat/7 (28 ms)
[----------] 8 tests from OCL_Video/PyrLKOpticalFlow (182 ms total)

[----------] 24 tests from OCL_Video/FarnebackOpticalFlow
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/0, where GetParam() = (PyrScale(0.3), PolyN(5), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/0 (317 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/1, where GetParam() = (PyrScale(0.3), PolyN(5), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/1 (458 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/2, where GetParam() = (PyrScale(0.3), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/2 (360 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/3, where GetParam() = (PyrScale(0.3), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/3 (516 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/4, where GetParam() = (PyrScale(0.3), PolyN(7), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/4 (326 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/5, where GetParam() = (PyrScale(0.3), PolyN(7), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/5 (487 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/6, where GetParam() = (PyrScale(0.3), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/6 (366 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/7, where GetParam() = (PyrScale(0.3), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/7 (536 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/8, where GetParam() = (PyrScale(0.5), PolyN(5), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/8 (365 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/9, where GetParam() = (PyrScale(0.5), PolyN(5), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/9 (549 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/10, where GetParam() = (PyrScale(0.5), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/10 (416 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/11, where GetParam() = (PyrScale(0.5), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/11 (624 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/12, where GetParam() = (PyrScale(0.5), PolyN(7), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/12 (379 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/13, where GetParam() = (PyrScale(0.5), PolyN(7), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/13 (570 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/14, where GetParam() = (PyrScale(0.5), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/14 (443 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/15, where GetParam() = (PyrScale(0.5), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/15 (644 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/16, where GetParam() = (PyrScale(0.8), PolyN(5), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/16 (693 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/17, where GetParam() = (PyrScale(0.8), PolyN(5), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/17 (1058 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/18, where GetParam() = (PyrScale(0.8), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/18 (805 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/19, where GetParam() = (PyrScale(0.8), PolyN(5), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/19 (1187 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/20, where GetParam() = (PyrScale(0.8), PolyN(7), 0, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/20 (729 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/21, where GetParam() = (PyrScale(0.8), PolyN(7), 0, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/21 (1087 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/22, where GetParam() = (PyrScale(0.8), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/22 (821 ms)
[ RUN      ] OCL_Video/FarnebackOpticalFlow.Mat/23, where GetParam() = (PyrScale(0.8), PolyN(7), 0|OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))
[       OK ] OCL_Video/FarnebackOpticalFlow.Mat/23 (1222 ms)
[----------] 24 tests from OCL_Video/FarnebackOpticalFlow (14960 ms total)

[----------] 3 tests from OCL_Video/OCL_DenseOpticalFlow_DIS
[ RUN      ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/0, where GetParam() = DISOpticalFlow::PRESET_ULTRAFAST
[       OK ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/0 (22 ms)
[ RUN      ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/1, where GetParam() = DISOpticalFlow::PRESET_FAST
[       OK ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/1 (25 ms)
[ RUN      ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/2, where GetParam() = DISOpticalFlow::PRESET_MEDIUM
[       OK ] OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/2 (43 ms)
[----------] 3 tests from OCL_Video/OCL_DenseOpticalFlow_DIS (90 ms total)

[----------] 8 tests from OCL_OCL_Video/Mog2_Update
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/0, where GetParam() = (UseGray(true), DetectShadow(true), UseFloat(false))
[ERROR:0@59.037] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.037] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.166] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.166] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin0 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.167] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.167] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/0 (196 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/1, where GetParam() = (UseGray(true), DetectShadow(true), UseFloat(true))
[ERROR:0@59.223] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.223] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.226] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.226] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin1 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.227] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.227] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/1 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/2, where GetParam() = (UseGray(true), DetectShadow(false), UseFloat(false))
[ERROR:0@59.228] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.228] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.231] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.231] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin2 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.232] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.232] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/2 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/3, where GetParam() = (UseGray(true), DetectShadow(false), UseFloat(true))
[ERROR:0@59.233] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.233] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.236] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.236] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin3 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.237] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.237] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/3 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/4, where GetParam() = (UseGray(false), DetectShadow(true), UseFloat(false))
[ERROR:0@59.238] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.238] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.241] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.241] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin4 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.242] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.242] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/4 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/5, where GetParam() = (UseGray(false), DetectShadow(true), UseFloat(true))
[ERROR:0@59.243] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.243] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.246] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.246] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin5 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.247] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.247] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/5 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/6, where GetParam() = (UseGray(false), DetectShadow(false), UseFloat(false))
[ERROR:0@59.249] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.249] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.255] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.255] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin6 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.256] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.256] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/6 (9 ms)
[ RUN      ] OCL_OCL_Video/Mog2_Update.Accuracy/7, where GetParam() = (UseGray(false), DetectShadow(false), UseFloat(true))
[ERROR:0@59.257] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.257] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.260] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.260] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin7 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.261] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.261] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_Update.Accuracy/7 (5 ms)
[----------] 8 tests from OCL_OCL_Video/Mog2_Update (235 ms total)

[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.263] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.267] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.267] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin8 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.268] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.268] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0 (7 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.269] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.272] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.273] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin9 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.273] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.274] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1 (6 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.275] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.277] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.277] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin10 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.278] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.279] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2 (5 ms)
[ RUN      ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@59.282] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@59.287] global cap_gstreamer.cpp:3074 handleMessage OpenCV | GStreamer warning: your GStreamer installation is missing a required plugin: Audio Video Interleave (AVI) demuxer
[ WARN:0@59.287] global cap_gstreamer.cpp:3090 handleMessage OpenCV | GStreamer warning: Embedded video playback halted; module uridecodebin11 reported: Your GStreamer installation is missing a plug-in.
[ WARN:0@59.288] global cap_gstreamer.cpp:1860 open OpenCV | GStreamer warning: unable to start pipeline
[ WARN:0@59.288] global cap_gstreamer.cpp:1333 isPipelinePlaying OpenCV | GStreamer warning: GStreamer: pipeline have not been created
[     SKIP ] Video file can not be opened
[       OK ] OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3 (9 ms)
[----------] 4 tests from OCL_OCL_Video/Mog2_getBackgroundImage (28 ms total)

[----------] Global test environment tear-down
[ SKIPSTAT ] 15 tests skipped
[ SKIPSTAT ] TAG='skip_other' skip 15 tests
[==========] 167 tests from 29 test cases ran. (59284 ms total)
[  PASSED  ] 167 tests.
```

</details>

| Case | Result |
|---|---|
| `DaSiamRPN.accuracy` | PASS |
| `NanoTrack.accuracy_NanoTrack_V1` | PASS |
| `NanoTrack.accuracy_NanoTrack_V2` | PASS |
| `vittrack.accuracy_vittrack` | PASS |
| `vittrack.bbox_inside_image` | PASS |
| `vittrack.bbox_inside_tiny_image` | PASS |
| `Video_OpticalFlowPyrLK.accuracy` | PASS |
| `Video_OpticalFlowPyrLK.submat` | PASS |
| `Video_Kalman.accuracy` | PASS |
| `Video_RigidFlow.accuracy` | PASS |
| `Video_ECC_Test_Compute.properties` | PASS |
| `Video_ECC_Test_Compute.accuracy` | PASS |
| `Video_ECC_Test_Compute.bug_14657` | PASS |
| `Video_ECC_Mask.accuracy` | PASS |
| `Video_ECC_BigMS.accuracy` | PASS |
| `Video_ECC_BigMS_Mask.accuracy` | PASS |
| `Video_ECC_BoolMask.matches_uchar_mask` | PASS |
| `Video_CAMShift.accuracy` | PASS |
| `Video_MeanShift.accuracy` | PASS |
| `BackgroundSubtractorMOG2.KnownForegroundMaskShadowsTrue` | PASS |
| `BackgroundSubtractorMOG2.KnownForegroundMaskShadowsFalse` | PASS |
| `BackgroundSubtractorKNN.KnownForegroundMaskShadowsTrue` | PASS |
| `BackgroundSubtractorKNN.KnownForegroundMaskShadowsFalse` | PASS |
| `DenseOpticalFlow_DIS.ReferenceAccuracy` | PASS |
| `DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanZero` | PASS |
| `DenseOpticalFlow_DIS.InvalidImgSize_CoarsestLevelLessThanFinestLevel` | PASS |
| `DenseOpticalFlow_DIS.ManualCoarsestScale` | PASS |
| `DenseOpticalFlow_DIS.regression_20185_patch_larger_than_border` | PASS |
| `DenseOpticalFlow_VariationalRefinement.ReferenceAccuracy` | PASS |
| `Video_OpticalFlowFarneback.InitialFlow_Validation` | PASS |
| `Tracking/DistanceAndOverlap.MIL/0, where GetParam() = ("david", 0)` | PASS |
| `Tracking/DistanceAndOverlap.MIL/1, where GetParam() = ("dudek", 0)` | PASS |
| `Tracking/DistanceAndOverlap.MIL/2, where GetParam() = ("faceocc2", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Shifted_Data_MIL/0, where GetParam() = ("david", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Shifted_Data_MIL/1, where GetParam() = ("dudek", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Shifted_Data_MIL/2, where GetParam() = ("faceocc2", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Scaled_Data_MIL/0, where GetParam() = ("david", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Scaled_Data_MIL/1, where GetParam() = ("dudek", 0)` | PASS |
| `Tracking/DistanceAndOverlap.Scaled_Data_MIL/2, where GetParam() = ("faceocc2", 0)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.MIL/0, where GetParam() = ("david", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.MIL/1, where GetParam() = ("dudek", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.MIL/2, where GetParam() = ("faceocc2", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/0, where GetParam() = ("david", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/1, where GetParam() = ("dudek", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Shifted_Data_MIL/2, where GetParam() = ("faceocc2", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/0, where GetParam() = ("david", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/1, where GetParam() = ("dudek", 5)` | PASS |
| `Tracking5Frames/DistanceAndOverlap.Scaled_Data_MIL/2, where GetParam() = ("faceocc2", 5)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/0, where GetParam() = (0, false)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/1, where GetParam() = (0, true)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/2, where GetParam() = (1, false)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/3, where GetParam() = (1, true)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/4, where GetParam() = (2, false)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/5, where GetParam() = (2, true)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/6, where GetParam() = (3, false)` | PASS |
| `ECCfixtures/Video_ECC.accuracy/7, where GetParam() = (3, true)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/0, where GetParam() = (1x1, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/1, where GetParam() = (1x1, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/2, where GetParam() = (1x1, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/3, where GetParam() = (1x1, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/4, where GetParam() = (1x1, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/5, where GetParam() = (1x1, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/6, where GetParam() = (1x1, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/7, where GetParam() = (1x1, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/8, where GetParam() = (1x1, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/9, where GetParam() = (1x1, 4, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/10, where GetParam() = (3x5, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/11, where GetParam() = (3x5, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/12, where GetParam() = (3x5, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/13, where GetParam() = (3x5, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/14, where GetParam() = (3x5, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/15, where GetParam() = (3x5, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/16, where GetParam() = (3x5, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/17, where GetParam() = (3x5, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/18, where GetParam() = (3x5, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/19, where GetParam() = (3x5, 4, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/20, where GetParam() = (17x7, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/21, where GetParam() = (17x7, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/22, where GetParam() = (17x7, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/23, where GetParam() = (17x7, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/24, where GetParam() = (17x7, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/25, where GetParam() = (17x7, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/26, where GetParam() = (17x7, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/27, where GetParam() = (17x7, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/28, where GetParam() = (17x7, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/29, where GetParam() = (17x7, 4, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/30, where GetParam() = (37x19, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/31, where GetParam() = (37x19, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/32, where GetParam() = (37x19, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/33, where GetParam() = (37x19, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/34, where GetParam() = (37x19, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/35, where GetParam() = (37x19, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/36, where GetParam() = (37x19, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/37, where GetParam() = (37x19, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/38, where GetParam() = (37x19, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/39, where GetParam() = (37x19, 4, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/40, where GetParam() = (128x16, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/41, where GetParam() = (128x16, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/42, where GetParam() = (128x16, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/43, where GetParam() = (128x16, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/44, where GetParam() = (128x16, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/45, where GetParam() = (128x16, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/46, where GetParam() = (128x16, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/47, where GetParam() = (128x16, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/48, where GetParam() = (128x16, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/49, where GetParam() = (128x16, 4, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/50, where GetParam() = (641x37, 0, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/51, where GetParam() = (641x37, 0, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/52, where GetParam() = (641x37, 1, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/53, where GetParam() = (641x37, 1, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/54, where GetParam() = (641x37, 2, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/55, where GetParam() = (641x37, 2, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/56, where GetParam() = (641x37, 3, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/57, where GetParam() = (641x37, 3, 96)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/58, where GetParam() = (641x37, 4, 101)` | PASS |
| `Accumulate/Video_Acc_Cn4.accuracy/59, where GetParam() = (641x37, 4, 96)` | PASS |
| `FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/0, where GetParam() = (127x61)` | PASS |
| `FullSet/DenseOpticalFlow_DIS.MultithreadReproducibility/1, where GetParam() = (320x240)` | PASS |
| `FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/0, where GetParam() = (127x61)` | PASS |
| `FullSet/DenseOpticalFlow_VariationalRefinement.MultithreadReproducibility/1, where GetParam() = (320x240)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/0, where GetParam() = (11, 3)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/1, where GetParam() = (11, 5)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/2, where GetParam() = (15, 3)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/3, where GetParam() = (15, 5)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/4, where GetParam() = (21, 3)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/5, where GetParam() = (21, 5)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/6, where GetParam() = (25, 3)` | PASS |
| `OCL_Video/PyrLKOpticalFlow.Mat/7, where GetParam() = (25, 5)` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/0, where GetParam() = (PyrScale(0.3), PolyN(5), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/1, where GetParam() = (PyrScale(0.3), PolyN(5), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/2, where GetParam() = (PyrScale(0.3), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/3, where GetParam() = (PyrScale(0.3), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/4, where GetParam() = (PyrScale(0.3), PolyN(7), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/5, where GetParam() = (PyrScale(0.3), PolyN(7), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/6, where GetParam() = (PyrScale(0.3), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/7, where GetParam() = (PyrScale(0.3), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/8, where GetParam() = (PyrScale(0.5), PolyN(5), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/9, where GetParam() = (PyrScale(0.5), PolyN(5), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/10, where GetParam() = (PyrScale(0.5), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/11, where GetParam() = (PyrScale(0.5), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/12, where GetParam() = (PyrScale(0.5), PolyN(7), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/13, where GetParam() = (PyrScale(0.5), PolyN(7), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/14, where GetParam() = (PyrScale(0.5), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/15, where GetParam() = (PyrScale(0.5), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/16, where GetParam() = (PyrScale(0.8), PolyN(5), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/17, where GetParam() = (PyrScale(0.8), PolyN(5), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/18, where GetParam() = (PyrScale(0.8), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/19, where GetParam() = (PyrScale(0.8), PolyN(5), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/20, where GetParam() = (PyrScale(0.8), PolyN(7), 0, UseInitFlow(false))` | PASS |
| `OCL_Video/FarnebackOpticalFlow.Mat/21, where GetParam() = (PyrScale(0.8), PolyN(7), 0, UseInitFlow(true))` | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/22, where GetParam() = (PyrScale(0.8), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(false))</code> | PASS |
| <code>OCL_Video/FarnebackOpticalFlow.Mat/23, where GetParam() = (PyrScale(0.8), PolyN(7), 0&#124;OPTFLOW_FARNEBACK_GAUSSIAN, UseInitFlow(true))</code> | PASS |
| `OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/0, where GetParam() = DISOpticalFlow::PRESET_ULTRAFAST` | PASS |
| `OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/1, where GetParam() = DISOpticalFlow::PRESET_FAST` | PASS |
| `OCL_Video/OCL_DenseOpticalFlow_DIS.Mat/2, where GetParam() = DISOpticalFlow::PRESET_MEDIUM` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/0, where GetParam() = (UseGray(true), DetectShadow(true), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/1, where GetParam() = (UseGray(true), DetectShadow(true), UseFloat(true))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/2, where GetParam() = (UseGray(true), DetectShadow(false), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/3, where GetParam() = (UseGray(true), DetectShadow(false), UseFloat(true))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/4, where GetParam() = (UseGray(false), DetectShadow(true), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/5, where GetParam() = (UseGray(false), DetectShadow(true), UseFloat(true))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/6, where GetParam() = (UseGray(false), DetectShadow(false), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_Update.Accuracy/7, where GetParam() = (UseGray(false), DetectShadow(false), UseFloat(true))` | PASS |
| `OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/0, where GetParam() = (DetectShadow(true), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/1, where GetParam() = (DetectShadow(true), UseFloat(true))` | PASS |
| `OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/2, where GetParam() = (DetectShadow(false), UseFloat(false))` | PASS |
| `OCL_OCL_Video/Mog2_getBackgroundImage.Accuracy/3, where GetParam() = (DetectShadow(false), UseFloat(true))` | PASS |

<a id="on-16"></a>

## 16. opencv_test_videoio · 596 cases · 555 passed, 41 failed

Check video capture, stream decoding and writing. The 41 failures include a GStreamer writer that could not open the requested X264 output.

```sh
/usr/bin/opencv_test_videoio
```

<details>
<summary>Command output · exit 1 · excerpt</summary>

[Full output (.gz)](output/x86_64-on-16.log.gz)

```text
CTEST_FULL_OUTPUT
OpenCV version: 5.1.0
OpenCV VCS version: unknown
Build type: Release
Compiler: /bin/g++  (ver 16.2.0)
Algorithm hint: ALGO_HINT_ACCURATE
HAL: NO
Parallel framework: tbb (nthreads=4)
CPU features: SSE SSE2 SSE3 *SSE4.1 *SSE4.2 *AVX *FP16 *AVX2 *AVX_VNNI? *AVX512-SKX *AVX512-CLX
OpenCL is disabled
TEST: Skip tests with tags: 'mem_6gb', 'verylong'
[==========] Running 596 tests from 42 test cases.
[----------] Global test environment set-up.
[----------] 1 test from Videoio
[ RUN      ] Videoio.exceptions
[ WARN:0@0.014] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[ WARN:0@0.015] global cap.cpp:212 open VIDEOIO(CV_MJPEG): backend is generally available but can't be used to capture by name
[       OK ] Videoio.exceptions (3 ms)
[----------] 1 test from Videoio (3 ms total)

[----------] 1 test from Videoio_MJPEG
[ RUN      ] Videoio_MJPEG.put_bits_no_heap_overflow
[       OK ] Videoio_MJPEG.put_bits_no_heap_overflow (1 ms)
[----------] 1 test from Videoio_MJPEG (1 ms total)

[----------] 10 tests from videoio_ffmpeg
[ RUN      ] videoio_ffmpeg.camera_index
[     SKIP ] OPENCV_TEST_V4L2_VIVID_DEVICE is not set
[       OK ] videoio_ffmpeg.camera_index (1 ms)
[ RUN      ] videoio_ffmpeg.image
[       OK ] videoio_ffmpeg.image (6 ms)
[ RUN      ] videoio_ffmpeg.parallel
[       OK ] videoio_ffmpeg.parallel (5386 ms)
[ RUN      ] videoio_ffmpeg.ffmpeg_check_extra_data
[       OK ] videoio_ffmpeg.ffmpeg_check_extra_data (3 ms)
[ RUN      ] videoio_ffmpeg.open_with_property
[       OK ] videoio_ffmpeg.open_with_property (1 ms)
[ RUN      ] videoio_ffmpeg.create_with_property
[       OK ] videoio_ffmpeg.create_with_property (1 ms)
[ RUN      ] videoio_ffmpeg.create_with_property_badarg
[ERROR:0@5.413] global cap_ffmpeg_impl.hpp:1097 open VIDEOIO/FFMPEG: CAP_PROP_FORMAT parameter value is invalid/unsupported: -2
[ WARN:0@5.413] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
[       OK ] videoio_ffmpeg.create_with_property_badarg (0 ms)
[ RUN      ] videoio_ffmpeg.open_with_format_cv8uc3
[       OK ] videoio_ffmpeg.open_with_format_cv8uc3 (7 ms)
[ RUN      ] videoio_ffmpeg.seek_with_negative_dts
[ERROR:0@5.422] global cap_ffmpeg_impl.hpp:1412 open Could not find decoder for codec_id=27
[ERROR:0@5.422] global cap_ffmpeg_impl.hpp:1461 open VIDEOIO/FFMPEG: Failed to initialize VideoCapture
[ WARN:0@5.422] global cap.cpp:212 open VIDEOIO(FFMPEG): backend is generally available but can't be used to capture by name
[     SKIP ] Video stream is not supported
[       OK ] videoio_ffmpeg.seek_with_negative_dts (2 ms)
[ RUN      ] videoio_ffmpeg.interlaced_frame_conversion_30299
[       OK ] videoio_ffmpeg.interlaced_frame_conversion_30299 (5 ms)
[----------] 10 tests from videoio_ffmpeg (5412 ms total)

[----------] 1 test from VideoIO_Plugins
[ RUN      ] VideoIO_Plugins.query
== Camera APIs (5):
GSTREAMER - BUILTIN
V4L2 - BUILTIN
FFMPEG - BUILTIN
UEYE - PLUGIN - NOT LOADED
OBSENSOR - BUILTIN
== Stream capture APIs (6):
FFMPEG - BUILTIN
GSTREAMER - BUILTIN
INTEL_MFX - PLUGIN - NOT LOADED
V4L2 - BUILTIN
CV_IMAGES - BUILTIN
CV_MJPEG - BUILTIN
== Writer APIs (5):
FFMPEG - BUILTIN
GSTREAMER - BUILTIN
INTEL_MFX - PLUGIN - NOT LOADED
CV_IMAGES - BUILTIN
CV_MJPEG - BUILTIN
[       OK ] VideoIO_Plugins.query (8 ms)

[... output omitted ...]

[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)
[  FAILED  ] videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER)
[  FAILED  ] videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)
[  FAILED  ] videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264"
[  FAILED  ] videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"
[  FAILED  ] videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG
[  FAILED  ] videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4)
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"
[  FAILED  ] videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"
[  FAILED  ] videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)
[  FAILED  ] videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true)
[  FAILED  ] videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true)
[  FAILED  ] Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER)
[  FAILED  ] Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)
[  FAILED  ] Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER)

41 FAILED TESTS
  YOU HAVE 15 DISABLED TESTS

```

</details>

| Case | Result |
|---|---|
| `Videoio.exceptions` | PASS |
| `Videoio_MJPEG.put_bits_no_heap_overflow` | PASS |
| `videoio_ffmpeg.camera_index` | PASS |
| `videoio_ffmpeg.image` | PASS |
| `videoio_ffmpeg.parallel` | PASS |
| `videoio_ffmpeg.ffmpeg_check_extra_data` | PASS |
| `videoio_ffmpeg.open_with_property` | PASS |
| `videoio_ffmpeg.create_with_property` | PASS |
| `videoio_ffmpeg.create_with_property_badarg` | PASS |
| `videoio_ffmpeg.open_with_format_cv8uc3` | PASS |
| `videoio_ffmpeg.seek_with_negative_dts` | PASS |
| `videoio_ffmpeg.interlaced_frame_conversion_30299` | PASS |
| `VideoIO_Plugins.query` | PASS |
| `videoio_mfx.read_invalid` | PASS |
| `videoio_mfx.write_invalid` | PASS |
| `videoio_images.basic_read` | PASS |
| `videoio_images.basic_write` | PASS |
| `videoio_images.bad` | PASS |
| `videoio_images.write_returns_status` | PASS |
| `videoio_images.seek` | PASS |
| `videoio_images.pattern_overflow` | PASS |
| `videoio_images.pattern_max` | PASS |
| `videoio_images.extract_pattern` | PASS |
| `videoio_images.bug_26457` | PASS |
| `videoio_gstreamer.unsupported_pipeline` | PASS |
| `videoio_gstreamer.gray16_writing` | PASS |
| `videoio_gstreamer.timeout_property` | PASS |
| `videoio_gstreamer_encoder_props.bitrate_changes_size` | PASS |
| `videoio_gstreamer_encoder_props.crf_changes_size` | PASS |
| `videoio_gstreamer_encoder_props.gop_limits_key_frame_interval` | PASS |
| `videoio_gstreamer_encoder_props.preset_round_trip` | PASS |
| `videoio_gstreamer_encoder_props.unsupported_property_fails_open` | PASS |
| `videoio_gstreamer_encoder_props.fourcc_path_encodes` | FAIL |
| `videoio_encapsulate_set_idr.write` | PASS |
| `ffmpeg_cap_properties.set_pos_get_msec` | PASS |
| `videoio_ffmpeg_encoder_props.crf_changes_size` | PASS |
| `videoio_ffmpeg_encoder_props.bitrate_is_not_inflated` | PASS |
| `videoio_ffmpeg_encoder_props.gop_and_preset_round_trip` | PASS |
| `videoio_ffmpeg_encoder_props.pixel_format_round_trips_with_capture_property` | PASS |
| `videoio_ffmpeg_encoder_props.unsupported_property_fails_open` | PASS |
| `videoio_ffmpeg_encoder_props.no_regression_without_properties` | FAIL |
| `videoio_dynamic.basic_write` | PASS |
| `videoio_dynamic.write_invalid` | PASS |
| `videoio_builtin.basic_avi` | PASS |
| `videoio_builtin.invalid_avi` | PASS |
| `videoio_builtin.read_write_avi` | PASS |
| `AudioOpenCheck.bad_arg_invalid_audio_stream` | PASS |
| `AudioOpenCheck.bad_arg_invalid_audio_stream_video` | PASS |
| `AudioOpenCheck.MSMF_bad_arg_invalid_audio_sample_per_second` | PASS |
| `AudioOpenCheck.bad_arg_invalid_audio_sample_per_second` | PASS |
| `videoio/videoio_bunny.read_position/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.read_position/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.read_position/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_count/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_count/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)` | PASS |
| `videoio/videoio_bunny.frame_timestamp/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_XVID_FFMPEG, where GetParam() = (640x480, FOURCC(XVID), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_FFMPEG, where GetParam() = (640x480, FOURCC(MPEG), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_IYUV_FFMPEG, where GetParam() = (640x480, FOURCC(IYUV), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_FFMPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_XVID_FFMPEG, where GetParam() = (640x480, FOURCC(XVID), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_FFMPEG, where GetParam() = (640x480, FOURCC(MPEG), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_FFMPEG, where GetParam() = (640x480, FOURCC(MJPG), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_FFV1_FFMPEG, where GetParam() = (640x480, FOURCC(FFV1), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_FFV1_FFMPEG, where GetParam() = (640x480, FOURCC(FFV1), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/480p_avi_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .avi, GSTREAMER, 28dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .avi, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_avi_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .avi, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_MPEG_GSTREAMER, where GetParam() = (640x480, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_MJPG_GSTREAMER, where GetParam() = (640x480, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_mkv_H264_GSTREAMER, where GetParam() = (640x480, FOURCC(H264), .mkv, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/480p_avi_MJPG_CV_MJPEG, where GetParam() = (640x480, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_XVID_FFMPEG, where GetParam() = (976x768, FOURCC(XVID), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_FFMPEG, where GetParam() = (976x768, FOURCC(MPEG), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_IYUV_FFMPEG, where GetParam() = (976x768, FOURCC(IYUV), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_FFMPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_XVID_FFMPEG, where GetParam() = (976x768, FOURCC(XVID), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_FFMPEG, where GetParam() = (976x768, FOURCC(MPEG), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_FFMPEG, where GetParam() = (976x768, FOURCC(MJPG), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_FFV1_FFMPEG, where GetParam() = (976x768, FOURCC(FFV1), .avi, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_FFV1_FFMPEG, where GetParam() = (976x768, FOURCC(FFV1), .mkv, FFMPEG, 30dB)` | PASS |
| `videoio/videoio_synthetic.write_read_position/768p_avi_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .avi, GSTREAMER, 28dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .avi, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_avi_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .avi, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_MPEG_GSTREAMER, where GetParam() = (976x768, FOURCC(MPEG), .mkv, GSTREAMER, 28dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_MJPG_GSTREAMER, where GetParam() = (976x768, FOURCC(MJPG), .mkv, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_mkv_H264_GSTREAMER, where GetParam() = (976x768, FOURCC(H264), .mkv, GSTREAMER, 30dB)` | FAIL |
| `videoio/videoio_synthetic.write_read_position/768p_avi_MJPG_CV_MJPEG, where GetParam() = (976x768, FOURCC(MJPG), .avi, CV_MJPEG, 30dB)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_XVID_FFMPEG, where GetParam() = (FOURCC(XVID), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_MPEG_FFMPEG, where GetParam() = (FOURCC(MPEG), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_IYUV_FFMPEG, where GetParam() = (FOURCC(IYUV), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_MJPG_FFMPEG, where GetParam() = (FOURCC(MJPG), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/mkv_XVID_FFMPEG, where GetParam() = (FOURCC(XVID), "mkv", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/mkv_MPEG_FFMPEG, where GetParam() = (FOURCC(MPEG), "mkv", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/mkv_MJPG_FFMPEG, where GetParam() = (FOURCC(MJPG), "mkv", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_FFV1_FFMPEG, where GetParam() = (FOURCC(FFV1), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/mkv_FFV1_FFMPEG, where GetParam() = (FOURCC(FFV1), "mkv", FFMPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/avi_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "avi", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/avi_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "avi", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/avi_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "avi", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/mkv_MPEG_GSTREAMER, where GetParam() = (FOURCC(MPEG), "mkv", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/mkv_MJPG_GSTREAMER, where GetParam() = (FOURCC(MJPG), "mkv", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/mkv_H264_GSTREAMER, where GetParam() = (FOURCC(H264), "mkv", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer.write_nothing/avi_MJPG_CV_MJPEG, where GetParam() = (FOURCC(MJPG), "avi", CV_MJPEG)` | PASS |
| `videoio/Videoio_Writer.write_nothing/nv12_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)NV12 ! filesink location=test.nv12", GSTREAMER)` | PASS |
| `videoio/Videoio_Writer.write_nothing/mkv_NONE_GSTREAMER, where GetParam() = (FOURCC(), "appsrc ! videoconvert ! video/x-raw, format=(string)I420 ! matroskamux ! filesink location=test.mkv", GSTREAMER)` | FAIL |
| `videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_FFMPEG, where GetParam() = (FOURCC(aaaa), "avi", FFMPEG)` | PASS |
| `videoio/Videoio_Writer_bad_fourcc.nocrash/mkv_aaaa_FFMPEG, where GetParam() = (FOURCC(aaaa), "mkv", FFMPEG)` | PASS |
| `videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_GSTREAMER, where GetParam() = (FOURCC(aaaa), "avi", GSTREAMER)` | PASS |
| `videoio/Videoio_Writer_bad_fourcc.nocrash/mkv_aaaa_GSTREAMER, where GetParam() = (FOURCC(aaaa), "mkv", GSTREAMER)` | PASS |
| `videoio/Videoio_Writer_bad_fourcc.nocrash/avi_aaaa_CV_MJPEG, where GetParam() = (FOURCC(aaaa), "avi", CV_MJPEG)` | PASS |
| `videoio/safe_capture.frames_independency/FFMPEG, where GetParam() = FFMPEG` | PASS |
| `videoio/safe_capture.frames_independency/GSTREAMER, where GetParam() = GSTREAMER` | PASS |
| `videoio/safe_capture.frames_independency/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)` | PASS |
| `videoio/safe_capture.frames_independency/BACKEND_1200, where GetParam() = UnknownVideoAPI(1200)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libxvid_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libxvid.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mjpeg_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mjpeg.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_mpeg2video_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.mpeg2video.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx264_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx264.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libx265_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libx265.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libvpxxvp9_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libvpx-vp9.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_FFMPEG_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, FFMPEG, DRM, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_NONE_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, NONE, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_NONE_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, NONE, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_ANY_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, ANY, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_ANY_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, ANY, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_MFX_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, MFX, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_MFX_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, MFX, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_VAAPI_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, VAAPI, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_VAAPI_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, VAAPI, true)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_DRM_MAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, DRM, false)` | PASS |
| `videoio/videocapture_acceleration.read/yuv420p_libaomxav1_mp4_GSTREAMER_DRM_UMAT, where GetParam() = (sample_322x242_15frames.yuv420p.libaom-av1.mp4, GSTREAMER, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_MPEG_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(MPEG), .mp4, FFMPEG, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_H264_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(H264), .mp4, FFMPEG, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/mp4_HEVC_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(HEVC), .mp4, FFMPEG, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_MJPG_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(MJPG), .avi, FFMPEG, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_NONE_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_NONE_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_ANY_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_ANY_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_MFX_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_MFX_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_VAAPI_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_VAAPI_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_DRM_MAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/avi_XVID_FFMPEG_DRM_UMAT, where GetParam() = (FOURCC(XVID), .avi, FFMPEG, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_NONE_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_NONE_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_ANY_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_ANY_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_MFX_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_MFX_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_VAAPI_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_VAAPI_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_DRM_MAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_MPEG_GSTREAMER_DRM_UMAT, where GetParam() = (FOURCC(MPEG), .mkv, GSTREAMER, 29dB, DRM, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_NONE_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, NONE, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_NONE_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, NONE, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_ANY_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, ANY, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_ANY_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, ANY, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_MFX_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, MFX, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_MFX_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, MFX, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_VAAPI_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, VAAPI, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_VAAPI_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, VAAPI, true)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_DRM_MAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, DRM, false)` | PASS |
| `videoio/videowriter_acceleration.write/mkv_H264_GSTREAMER_DRM_UMAT, where GetParam() = (FOURCC(H264), .mkv, GSTREAMER, 29dB, DRM, true)` | PASS |
| `videoio/stream_capture.read/wmv_GSTREAMER, where GetParam() = ("wmv", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/wmv_FFMPEG, where GetParam() = ("wmv", FFMPEG)` | PASS |
| `videoio/stream_capture.read/wmv_CV_MJPEG, where GetParam() = ("wmv", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/mov_GSTREAMER, where GetParam() = ("mov", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/mov_FFMPEG, where GetParam() = ("mov", FFMPEG)` | PASS |
| `videoio/stream_capture.read/mov_CV_MJPEG, where GetParam() = ("mov", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/mp4_GSTREAMER, where GetParam() = ("mp4", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/mp4_FFMPEG, where GetParam() = ("mp4", FFMPEG)` | PASS |
| `videoio/stream_capture.read/mp4_CV_MJPEG, where GetParam() = ("mp4", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/mpg_GSTREAMER, where GetParam() = ("mpg", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/mpg_FFMPEG, where GetParam() = ("mpg", FFMPEG)` | PASS |
| `videoio/stream_capture.read/mpg_CV_MJPEG, where GetParam() = ("mpg", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/avi_GSTREAMER, where GetParam() = ("avi", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/avi_FFMPEG, where GetParam() = ("avi", FFMPEG)` | PASS |
| `videoio/stream_capture.read/avi_CV_MJPEG, where GetParam() = ("avi", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/h264_GSTREAMER, where GetParam() = ("h264", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/h264_FFMPEG, where GetParam() = ("h264", FFMPEG)` | FAIL |
| `videoio/stream_capture.read/h264_CV_MJPEG, where GetParam() = ("h264", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/h265_GSTREAMER, where GetParam() = ("h265", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/h265_FFMPEG, where GetParam() = ("h265", FFMPEG)` | FAIL |
| `videoio/stream_capture.read/h265_CV_MJPEG, where GetParam() = ("h265", CV_MJPEG)` | PASS |
| `videoio/stream_capture.read/mjpg_avi_GSTREAMER, where GetParam() = ("mjpg.avi", GSTREAMER)` | PASS |
| `videoio/stream_capture.read/mjpg_avi_FFMPEG, where GetParam() = ("mjpg.avi", FFMPEG)` | PASS |
| `videoio/stream_capture.read/mjpg_avi_CV_MJPEG, where GetParam() = ("mjpg.avi", CV_MJPEG)` | PASS |
| `videoio/stream_capture_ffmpeg.raw/h264, where GetParam() = "h264"` | FAIL |
| `videoio/stream_capture_ffmpeg.raw/h265, where GetParam() = "h265"` | FAIL |
| `videoio/stream_capture_ffmpeg.raw/mjpg_avi, where GetParam() = "mjpg.avi"` | PASS |
| `videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/FFMPEG, where GetParam() = FFMPEG` | FAIL |
| `videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1400, where GetParam() = UnknownVideoAPI(1400)` | PASS |
| `videoio/PreciseSeekingTest.seek_nonInteger_fps_frame_accurate/BACKEND_1200, where GetParam() = UnknownVideoAPI(1200)` | PASS |
| `videoio_v4l2.formats/YV12, where GetParam() = 16-byte object <59-56 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F>` | PASS |
| `videoio_v4l2.formats/YU12, where GetParam() = 16-byte object <59-55 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F>` | PASS |
| `videoio_v4l2.formats/NV12, where GetParam() = 16-byte object <4E-56 31-32 01-00 00-00 00-00 80-3F 00-00 C0-3F>` | PASS |
| `videoio_v4l2.formats/NV21, where GetParam() = 16-byte object <4E-56 32-31 01-00 00-00 00-00 80-3F 00-00 C0-3F>` | PASS |
| `videoio_v4l2.formats/411P, where GetParam() = 16-byte object <34-31 31-50 03-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/YUYV, where GetParam() = 16-byte object <59-55 59-56 02-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/UYVY, where GetParam() = 16-byte object <55-59 56-59 02-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/S910, where GetParam() = 16-byte object <53-39 31-30 03-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/RGGB, where GetParam() = 16-byte object <52-47 47-42 01-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/BA81, where GetParam() = 16-byte object <42-41 38-31 01-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/GBRG, where GetParam() = 16-byte object <47-42 52-47 01-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/GRBG, where GetParam() = 16-byte object <47-52 42-47 01-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/RGB3, where GetParam() = 16-byte object <52-47 42-33 03-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/Y16_, where GetParam() = 16-byte object <59-31 36-20 01-02 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/Y16x, where GetParam() = 16-byte object <59-31 36-A0 01-02 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/Y10_, where GetParam() = 16-byte object <59-31 30-20 01-02 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/GREY, where GetParam() = 16-byte object <47-52 45-59 01-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/BGR3, where GetParam() = 16-byte object <42-47 52-33 03-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/XR24, where GetParam() = 16-byte object <58-52 32-34 04-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio_v4l2.formats/AR24, where GetParam() = 16-byte object <41-52 32-34 04-00 00-00 00-00 80-3F 00-00 80-3F>` | PASS |
| `videoio/VideoCaptureAPITests.mp4_orientation_default_auto/FFMPEG, where GetParam() = FFMPEG` | FAIL |
| `videoio/VideoCaptureAPITests.mp4_orientation_forced/FFMPEG, where GetParam() = FFMPEG` | FAIL |
| `videoio/VideoCaptureAPITests.mp4_orientation_switch/FFMPEG, where GetParam() = FFMPEG` | FAIL |
| `videoio/videoio_mfx.read_write_raw/480p_1FPS_mpeg2, where GetParam() = (640x480, 1, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_1FPS_264, where GetParam() = (640x480, 1, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_1FPS_265, where GetParam() = (640x480, 1, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_30FPS_mpeg2, where GetParam() = (640x480, 30, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_30FPS_264, where GetParam() = (640x480, 30, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_30FPS_265, where GetParam() = (640x480, 30, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_100FPS_mpeg2, where GetParam() = (640x480, 100, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_100FPS_264, where GetParam() = (640x480, 100, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/480p_100FPS_265, where GetParam() = (640x480, 100, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_1FPS_mpeg2, where GetParam() = (638x478, 1, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_1FPS_264, where GetParam() = (638x478, 1, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_1FPS_265, where GetParam() = (638x478, 1, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_30FPS_mpeg2, where GetParam() = (638x478, 30, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_30FPS_264, where GetParam() = (638x478, 30, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_30FPS_265, where GetParam() = (638x478, 30, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_100FPS_mpeg2, where GetParam() = (638x478, 100, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_100FPS_264, where GetParam() = (638x478, 100, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/478p_100FPS_265, where GetParam() = (638x478, 100, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_1FPS_mpeg2, where GetParam() = (636x476, 1, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_1FPS_264, where GetParam() = (636x476, 1, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_1FPS_265, where GetParam() = (636x476, 1, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_30FPS_mpeg2, where GetParam() = (636x476, 30, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_30FPS_264, where GetParam() = (636x476, 30, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_30FPS_265, where GetParam() = (636x476, 30, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_100FPS_mpeg2, where GetParam() = (636x476, 100, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_100FPS_264, where GetParam() = (636x476, 100, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/476p_100FPS_265, where GetParam() = (636x476, 100, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_1FPS_mpeg2, where GetParam() = (1920x1080, 1, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_1FPS_264, where GetParam() = (1920x1080, 1, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_1FPS_265, where GetParam() = (1920x1080, 1, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_30FPS_mpeg2, where GetParam() = (1920x1080, 30, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_30FPS_264, where GetParam() = (1920x1080, 30, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_30FPS_265, where GetParam() = (1920x1080, 30, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_100FPS_mpeg2, where GetParam() = (1920x1080, 100, 0x561c475ca187 pointing to ".mpeg2")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_100FPS_264, where GetParam() = (1920x1080, 100, 0x561c475ca18e pointing to ".264")` | PASS |
| `videoio/videoio_mfx.read_write_raw/1080p_100FPS_265, where GetParam() = (1920x1080, 100, 0x561c475ca193 pointing to ".265")` | PASS |
| `videoio_images/videoio_image_seq_start.open/0, where GetParam() = CV_IMAGES` | PASS |
| `videoio_images/videoio_image_seq_start.open/1, where GetParam() = FFMPEG` | PASS |
| `videoio/videoio_gstreamer.read_check/0, where GetParam() = ("video/x-raw, format=BGR", 640x480, 640x480, 4)` | PASS |
| `videoio/videoio_gstreamer.read_check/1, where GetParam() = ("video/x-raw, format=BGRA", 640x480, 640x480, 3)` | PASS |
| `videoio/videoio_gstreamer.read_check/2, where GetParam() = ("video/x-raw, format=RGBA", 640x480, 640x480, 1)` | PASS |
| `videoio/videoio_gstreamer.read_check/3, where GetParam() = ("video/x-raw, format=BGRx", 640x480, 640x480, 3)` | PASS |
| `videoio/videoio_gstreamer.read_check/4, where GetParam() = ("video/x-raw, format=RGBx", 640x480, 640x480, 1)` | PASS |
| `videoio/videoio_gstreamer.read_check/5, where GetParam() = ("video/x-raw, format=GRAY8", 640x480, 640x480, 8)` | PASS |
| `videoio/videoio_gstreamer.read_check/6, where GetParam() = ("video/x-raw, format=UYVY", 640x480, 640x480, 107)` | PASS |
| `videoio/videoio_gstreamer.read_check/7, where GetParam() = ("video/x-raw, format=YUY2", 640x480, 640x480, 115)` | PASS |
| `videoio/videoio_gstreamer.read_check/8, where GetParam() = ("video/x-raw, format=YVYU", 640x480, 640x480, 117)` | PASS |
| `videoio/videoio_gstreamer.read_check/9, where GetParam() = ("video/x-raw, format=NV12", 640x480, 640x720, 90)` | PASS |
| `videoio/videoio_gstreamer.read_check/10, where GetParam() = ("video/x-raw, format=NV21", 640x480, 640x720, 92)` | PASS |
| `videoio/videoio_gstreamer.read_check/11, where GetParam() = ("video/x-raw, format=YV12", 640x480, 640x720, 98)` | PASS |
| `videoio/videoio_gstreamer.read_check/12, where GetParam() = ("video/x-raw, format=I420", 640x480, 640x720, 100)` | PASS |
| `videoio/videoio_gstreamer.read_check/13, where GetParam() = ("video/x-bayer", 640x480, 640x480, 48)` | PASS |
| `videoio/videoio_gstreamer.read_check/14, where GetParam() = ("jpegenc ! image/jpeg", 640x480, 640x480, 4)` | FAIL |
| `videoio/videoio_gstreamer.read_check/15, where GetParam() = ("video/x-raw, format=BGR", 322x242, 322x242, 4)` | PASS |
| `videoio/videoio_gstreamer.read_check/16, where GetParam() = ("video/x-raw, format=GRAY8", 322x242, 322x242, 8)` | PASS |
| `videoio/videoio_gstreamer.read_check/17, where GetParam() = ("video/x-raw, format=NV12", 322x242, 322x363, 90)` | PASS |
| `videoio/videoio_gstreamer.read_check/18, where GetParam() = ("video/x-raw, format=NV21", 322x242, 322x363, 92)` | PASS |
| `videoio/videoio_gstreamer.read_check/19, where GetParam() = ("video/x-raw, format=YV12", 322x242, 322x363, 98)` | PASS |
| `videoio/videoio_gstreamer.read_check/20, where GetParam() = ("video/x-raw, format=I420", 322x242, 322x363, 100)` | PASS |
| `videoio/videoio_gstreamer.read_check/21, where GetParam() = ("video/x-raw, format=GRAY16_LE", 640x480, 640x480, 8)` | PASS |
| `videoio/videoio_gstreamer.read_check/22, where GetParam() = ("video/x-raw, format=GRAY16_BE", 640x480, 640x480, 8)` | PASS |
| `videoio/gstreamer_bunny.manual_seek/mov, where GetParam() = "mov"` | FAIL |
| `videoio/gstreamer_bunny.manual_seek/mp4, where GetParam() = "mp4"` | FAIL |
| `videoio/gstreamer_bunny.manual_seek/avi, where GetParam() = "avi"` | FAIL |
| `videoio/gstreamer_bunny.manual_seek/mjpg_avi, where GetParam() = "mjpg.avi"` | FAIL |
| `videoio/videoio_ffmpeg.write_big/NONE_avi_4096p, where GetParam() = ("", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/DX50_avi_4096p, where GetParam() = ("DX50", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/FLV1_avi_4096p, where GetParam() = ("FLV1", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/H261_avi_288p, where GetParam() = ("H261", "avi", 352x288)` | PASS |
| `videoio/videoio_ffmpeg.write_big/H263_avi_576p, where GetParam() = ("H263", "avi", 704x576)` | PASS |
| `videoio/videoio_ffmpeg.write_big/I420_avi_4096p, where GetParam() = ("I420", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/MJPG_avi_4096p, where GetParam() = ("MJPG", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/mp4v_avi_4096p, where GetParam() = ("mp4v", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/MPEG_avi_576p, where GetParam() = ("MPEG", "avi", 720x576)` | PASS |
| `videoio/videoio_ffmpeg.write_big/XVID_avi_4096p, where GetParam() = ("XVID", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/H264_mp4_2160p, where GetParam() = ("H264", "mp4", 4096x2160)` | PASS |
| `videoio/videoio_ffmpeg.write_big/FFV1_avi_4096p, where GetParam() = ("FFV1", "avi", 4096x4096)` | PASS |
| `videoio/videoio_ffmpeg.write_big/FFV1_mkv_4096p, where GetParam() = ("FFV1", "mkv", 4096x4096)` | PASS |
| `videoio_read.threads/h264_0_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 0, true)` | PASS |
| `videoio_read.threads/h264_0_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 0, false)` | PASS |
| `videoio_read.threads/h264_1_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 1, true)` | PASS |
| `videoio_read.threads/h264_1_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 1, false)` | PASS |
| `videoio_read.threads/h264_2_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 2, true)` | PASS |
| `videoio_read.threads/h264_2_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 2, false)` | PASS |
| `videoio_read.threads/h264_50_RAW, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 50, true)` | PASS |
| `videoio_read.threads/h264_50_ENC, where GetParam() = (("video/big_buck_bunny.h264", 125, false), 50, false)` | PASS |
| `videoio_read.threads/mjpg_avi_0_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 0, true)` | PASS |
| `videoio_read.threads/mjpg_avi_0_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 0, false)` | PASS |
| `videoio_read.threads/mjpg_avi_1_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 1, true)` | PASS |
| `videoio_read.threads/mjpg_avi_1_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 1, false)` | PASS |
| `videoio_read.threads/mjpg_avi_2_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 2, true)` | PASS |
| `videoio_read.threads/mjpg_avi_2_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 2, false)` | PASS |
| `videoio_read.threads/mjpg_avi_50_RAW, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 50, true)` | PASS |
| `videoio_read.threads/mjpg_avi_50_ENC, where GetParam() = (("video/big_buck_bunny.mjpg.avi", 125, true), 50, false)` | PASS |
| `videoio_container.read/0, where GetParam() = (FFMPEG, "video/big_buck_bunny", "h264", "h264", "h264", "I420")` | PASS |
| `videoio_container.read/1, where GetParam() = (FFMPEG, "video/big_buck_bunny", "h265", "h265", "hevc", "I420")` | PASS |
| `videoio_container.read/2, where GetParam() = (FFMPEG, "video/big_buck_bunny", "mjpg.avi", "mjpg", "MJPG", "I420")` | PASS |
| `videoio_container.read/3, where GetParam() = (FFMPEG, "video/sample_322x242_15frames.yuv420p.libx264", "mp4", "h264", "h264", "I420")` | PASS |
| `videoio_container_get.read/0, where GetParam() = (FFMPEG, "video/big_buck_bunny.mp4", 384, 672, 125, 483, 24)` | PASS |
| `videoio_container_get.read/1, where GetParam() = (FFMPEG, "video/big_buck_bunny.mjpg.avi", 384, 672, 125, 2713, 24)` | PASS |
| `videoio_container_get.read/2, where GetParam() = (FFMPEG, "video/sample_322x242_15frames.yuv420p.libx264.mp4", 242, 322, 15, 542, 25)` | PASS |
| `videoio_encapsulate.write/0, where GetParam() = ("video/big_buck_bunny.h264", "avi", 125, 125, false, false)` | FAIL |
| `videoio_encapsulate.write/1, where GetParam() = ("video/big_buck_bunny.h265", "mp4", 125, 125, false, false)` | FAIL |
| `videoio_encapsulate.write/2, where GetParam() = ("video/big_buck_bunny.wmv", "wmv", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/3, where GetParam() = ("video/big_buck_bunny.mp4", "mp4", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/4, where GetParam() = ("video/big_buck_bunny.mjpg.avi", "mp4", 0, 4, false, true)` | PASS |
| `videoio_encapsulate.write/5, where GetParam() = ("video/big_buck_bunny.mov", "mp4", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/6, where GetParam() = ("video/big_buck_bunny.avi", "mp4", 125, 125, false, false)` | PASS |
| `videoio_encapsulate.write/7, where GetParam() = ("video/big_buck_bunny.mpg", "mp4", 12, 13, true, true)` | PASS |
| `videoio_encapsulate.write/8, where GetParam() = ("video/VID00003-20100701-2204.wmv", "wmv", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/9, where GetParam() = ("video/VID00003-20100701-2204.mpg", "mp4", 12, 13, false, false)` | PASS |
| `videoio_encapsulate.write/10, where GetParam() = ("video/VID00003-20100701-2204.avi", "mp4", 12, 13, false, false)` | PASS |
| `videoio_encapsulate.write/11, where GetParam() = ("video/VID00003-20100701-2204.3GP", "mp4", 51, 52, false, false)` | PASS |
| `videoio_encapsulate.write/12, where GetParam() = ("video/sample_sorenson.avi", "mp4", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/13, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libxvid.mp4", "mp4", 3, 4, false, true)` | PASS |
| `videoio_encapsulate.write/14, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mpeg2video.mp4", "mpg", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/15, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mjpeg.mp4", "mp4", 0, 5, false, true)` | PASS |
| `videoio_encapsulate.write/16, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "ts", 15, 15, true, true)` | FAIL |
| `videoio_encapsulate.write/17, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "webm", 128, 129, false, true)` | PASS |
| `videoio_encapsulate.write/18, where GetParam() = ("../cv/video/1920x1080.avi", "mp4", 12, 13, false, true)` | PASS |
| `videoio_encapsulate.write/19, where GetParam() = ("../cv/video/768x576.avi", "avi", 15, 16, false, true)` | FAIL |
| `videoio/ffmpeg_cap_properties.can_read_property/0, where GetParam() = ("video/big_buck_bunny.avi", { (47, 5851), (5, 24), (4, 384), (3, 672) })` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/0_VP80, where GetParam() = ("../cv/tracking/faceocc2/data/faceocc2.webm", "VP80")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/1_hevc, where GetParam() = ("video/big_buck_bunny.h265", "hevc")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/2_h264, where GetParam() = ("video/big_buck_bunny.h264", "h264")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/3_VP90, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libvpx-vp9.mp4", "VP90")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/4_AV01, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libaom-av1.mp4", "AV01")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/5_FMP4, where GetParam() = ("video/big_buck_bunny.mp4", "FMP4")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/6_mpg2, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mpeg2video.mp4", "mpg2")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/7_MJPG, where GetParam() = ("video/sample_322x242_15frames.yuv420p.mjpeg.mp4", "MJPG")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/8_FMP4, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libxvid.mp4", "FMP4")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/9_hevc, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx265.mp4", "hevc")` | PASS |
| `videoio/ffmpeg_get_fourcc.check_short_codecs/10_h264, where GetParam() = ("video/sample_322x242_15frames.yuv420p.libx264.mp4", "h264")` | PASS |
| `videoio_ffmpeg_16bit.basic/FFV1_avi_GRAY_SUP, where GetParam() = ("FFV1", "avi", false, true)` | PASS |
| `videoio_ffmpeg_16bit.basic/FFV1_mkv_GRAY_SUP, where GetParam() = ("FFV1", "mkv", false, true)` | PASS |
| `videoio_ffmpeg_16bit.basic/FFV1_avi_COLOR_NOT, where GetParam() = ("FFV1", "avi", true, false)` | PASS |
| `videoio_ffmpeg_16bit.basic/FFV1_mkv_COLOR_NOT, where GetParam() = ("FFV1", "mkv", true, false)` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC1_expected_CV_8U_isColor_true, where GetParam() = (2, 0, true, false, "input_CV_16UC1_expected_CV_8U_isColor_true")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC1_expected_CV_8U_isColor_true, where GetParam() = (0, 0, true, false, "input_CV_8UC1_expected_CV_8U_isColor_true")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_8U_isColor_true_valid, where GetParam() = (64, 0, true, true, "input_CV_8UC3_expected_CV_8U_isColor_true_valid")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_8U_isColor_true_valid, where GetParam() = (66, 0, true, true, "input_CV_16UC3_expected_CV_8U_isColor_true_valid")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_8U_isColor_false, where GetParam() = (64, 0, false, false, "input_CV_8UC3_expected_CV_8U_isColor_false")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_8U_isColor_false, where GetParam() = (66, 0, false, false, "input_CV_16UC3_expected_CV_8U_isColor_false")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC3_expected_CV_16U_isColor_false, where GetParam() = (64, 2, false, false, "input_CV_8UC3_expected_CV_16U_isColor_false")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC3_expected_CV_16U_isColor_false, where GetParam() = (66, 2, false, false, "input_CV_16UC3_expected_CV_16U_isColor_false")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_8UC1_expected_CV_16U_isColor_false_valid, where GetParam() = (0, 2, false, true, "input_CV_8UC1_expected_CV_16U_isColor_false_valid")` | PASS |
| `videoio_ffmpeg_channel_mismatch.basic/input_CV_16UC1_expected_CV_8U_isColor_false_valid, where GetParam() = (2, 0, false, true, "input_CV_16UC1_expected_CV_8U_isColor_false_valid")` | PASS |
| `videoio_ffmpeg_alpha_channel.write_read/0, where GetParam() = ("FFV1", "mkv")` | PASS |
| `videoio_ffmpeg_alpha_channel.write_read/1, where GetParam() = ("FFV1", "avi")` | PASS |
| `Audio.audio/wav_1CN_GSTREAMER, where GetParam() = ("test_audio.wav", 1, 132300, 0.0001, GSTREAMER)` | FAIL |
| `Audio.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 132522, 0.15, GSTREAMER)` | FAIL |
| `Media.audio/mp4_1CN_GSTREAMER, where GetParam() = ("test_audio.mp4", 1, 0.15, 64, 240, 320, 90, 132299, 30, 30, GSTREAMER)` | FAIL |
