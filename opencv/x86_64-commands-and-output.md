# opencv 5.1.0 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/opencv)

Test image processing, calibration, codecs, neural networks and video backends.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/opencv/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/opencv/_log?nostream=1) | PASS | present | PASS | 16 entries (14 passed, 2 failed) · 46,934 cases (46,878 passed, 56 failed) |

The x86_64 failures affect image codecs and video I/O. The individual GoogleTest records identify the failing parameters.

<a id="x86_64-off"></a>

## Tests OFF

[Build log](evidence/x86_64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/opencv/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

</details>

<a id="x86_64-on"></a>

## Tests ON

[Build log](evidence/x86_64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/opencv/appendix.md)

### Installed tests · ON

16 of 16 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>opencv_test_calib</code>](#on-1) | PASS | 51 | 51 passed | Camera calibration |
| [<code>opencv_test_core</code>](#on-2) | PASS | 25735 | 25,735 passed | Core arrays and arithmetic |
| [<code>opencv_test_dnn</code>](#on-3) | PASS | 5642 | 5,642 passed | Neural network operators |
| [<code>opencv_test_features</code>](#on-4) | PASS | 164 | 164 passed | Image features and matching |
| [<code>opencv_test_flann</code>](#on-5) | PASS | 11 | 11 passed | Nearest-neighbor searches |
| [<code>opencv_test_geometry</code>](#on-6) | PASS | 331 | 331 passed | Geometric operations |
| [<code>opencv_test_highgui</code>](#on-7) | PASS | 7 | 7 passed | High-level user interface |
| [<code>opencv_test_imgcodecs</code>](#on-8) | FAIL | 790 | 775 passed, 15 failed | Image encoding and decoding |
| [<code>opencv_test_imgproc</code>](#on-9) | PASS | 12380 | 12,380 passed | Pixel processing and transformations |
| [<code>opencv_test_objdetect</code>](#on-10) | PASS | 230 | 230 passed | Object detection |
| [<code>opencv_test_photo</code>](#on-11) | PASS | 109 | 109 passed | Computational photography |
| [<code>opencv_test_ptcloud</code>](#on-12) | PASS | 675 | 675 passed | Point cloud operations |
| [<code>opencv_test_stereo</code>](#on-13) | PASS | 24 | 24 passed | Stereo vision |
| [<code>opencv_test_stitching</code>](#on-14) | PASS | 22 | 22 passed | Panorama stitching |
| [<code>opencv_test_video</code>](#on-15) | PASS | 167 | 167 passed | Video analysis |
| [<code>opencv_test_videoio</code>](#on-16) | FAIL | 596 | 555 passed, 41 failed | Video capture and file I/O |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DISPLAY": ":99",
  "OPENCV_SAMPLES_DATA_PATH": "/tmp/opencv-fixtures/opencv-samples",
  "OPENCV_TEST_DATA_PATH": "/tmp/opencv-fixtures/opencv-extra/testdata"
}
```

</details>

<a id="on-1"></a>

### 1. opencv_test_calib

**PASS** · exit 0 · 51 GoogleTest results · 51 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/bin/opencv_test_calib
```


| Case | Result |
|---|---|
| <code>multiview_calibration.accuracy</code> | PASS |
| <code>MultiViewTest.OneLine</code> | PASS |
| <code>MultiViewTest.OneLineInitialGuess</code> | PASS |
| <code>MultiViewTest.CamsToFloor</code> | PASS |
| <code>MultiViewTest.Hetero</code> | PASS |
| <code>RegisterCamerasTest.hetero1</code> | PASS |
| <code>RegisterCamerasTest.hetero2</code> | PASS |
| <code>fisheyeTest.CalibrationIsInvariantToPointLayout</code> | PASS |
| <code>fisheyeTest.CalibrationHandlesTranslatedObjectPoints</code> | PASS |
| <code>fisheyeTest.CalibrationRefinesNearCollinearView</code> | PASS |
| <code>fisheyeTest.CalibrationCheckCondRejectsNearCollinearView</code> | PASS |
| <code>fisheyeTest.Calibration</code> | PASS |
| <code>fisheyeTest.CalibrationWithFixedFocalLength</code> | PASS |
| <code>fisheyeTest.Homography</code> | PASS |
| <code>fisheyeTest.InitExtrinsicsIgnoresPointsThatCannotBeUndistorted</code> | PASS |
| <code>fisheyeTest.EstimateUncertainties</code> | PASS |
| <code>fisheyeTest.stereoCalibrate</code> | PASS |
| <code>fisheyeTest.stereoCalibrateFixIntrinsic</code> | PASS |
| <code>fisheyeTest.CalibrationWithDifferentPointsNumber</code> | PASS |
| <code>fisheyeTest.NormalMatrixSingularity</code> | PASS |
| <code>fisheyeTest.stereoCalibrateWithPerViewTransformations</code> | PASS |
| <code>fisheyeTest.multiview_calibration</code> | PASS |
| <code>fisheyeTest.cameraRegistrationWithPerViewTransformations</code> | PASS |
| <code>cameraCalibrationTiltTest.calibrateCamera</code> | PASS |
| <code>Calib3d_CalibrateCamera_CPP.badarg</code> | PASS |
| <code>Calib3d_CalibrateCamera_CPP.accuracy_on_artificial_data</code> | PASS |
| <code>Calib3d_CalibrateCamera_CPP.regression</code> | PASS |
| <code>Calib3d_CalibrateCamera_CPP.nonContinuousPointVectors</code> | PASS |
| <code>Calib3d_Rodrigues_CPP.badarg</code> | PASS |
| <code>Calib3d_ProjectPoints_CPP.badarg</code> | PASS |
| <code>Calib3d_CameraRegistration_CPP.regression</code> | PASS |
| <code>Calib3d_StereoCalibrate_CPP.regression</code> | PASS |
| <code>Calib3d_StereoCalibrate_CPP.extended</code> | PASS |
| <code>Calib3d_MultiviewCalibrate_CPP.regression</code> | PASS |
| <code>Calib_StereoCalibrate.regression_22421</code> | PASS |
| <code>Calib_StereoCalibrate.float64Points</code> | PASS |
| <code>Calib_CalibrateCamera.size4DistortionCoeffs</code> | PASS |
| <code>Calib_CalibrateCamera.float64Points</code> | PASS |
| <code>Calib_CalibrateCamera.dims3PointArrays</code> | PASS |
| <code>Calib_CalibrateCamera.deterministic_across_threads</code> | PASS |
| <code>Calib_CalibrateCameraRO.float64Points</code> | PASS |
| <code>Calib_InitCameraMatrix2D.float64Points</code> | PASS |
| <code>Calib_RegisterCameras.float64Points</code> | PASS |
| <code>Calib3d_CalibrateHandEye.regression_eye_in_hand</code> | PASS |
| <code>Calib3d_CalibrateHandEye.regression_eye_to_hand</code> | PASS |
| <code>Calib3d_CalibrateHandEye.regression_17986</code> | PASS |
| <code>Calib3d_CalibrateHandEye.regression_24871</code> | PASS |
| <code>Calib3d_CalibrateRobotWorldHandEye.regression</code> | PASS |
| <code>Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/0, where GetParam() = 1</code> | PASS |
| <code>Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/1, where GetParam() = 1e-07</code> | PASS |
| <code>Fisheye/FisheyeExtrinsicRefinementScaleTest.IsInvariantToObjectPointScale/2, where GetParam() = 2.22507e-308</code> | PASS |

<a id="on-2"></a>

### 2. opencv_test_core

**PASS** · exit 0 · 25735 GoogleTest results · 25,735 passed · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/bin/opencv_test_core
```


Case results · [1–950](cases/x86_64-on-2-1.md) · [951–1900](cases/x86_64-on-2-2.md) · [1901–2850](cases/x86_64-on-2-3.md) · [2851–3800](cases/x86_64-on-2-4.md) · [3801–4750](cases/x86_64-on-2-5.md) · [4751–5700](cases/x86_64-on-2-6.md) · [5701–6650](cases/x86_64-on-2-7.md) · [6651–7600](cases/x86_64-on-2-8.md) · [7601–8550](cases/x86_64-on-2-9.md) · [8551–9500](cases/x86_64-on-2-10.md) · [9501–10450](cases/x86_64-on-2-11.md) · [10451–11400](cases/x86_64-on-2-12.md) · [11401–12350](cases/x86_64-on-2-13.md) · [12351–13300](cases/x86_64-on-2-14.md) · [13301–14250](cases/x86_64-on-2-15.md) · [14251–15200](cases/x86_64-on-2-16.md) · [15201–16150](cases/x86_64-on-2-17.md) · [16151–17100](cases/x86_64-on-2-18.md) · [17101–18050](cases/x86_64-on-2-19.md) · [18051–19000](cases/x86_64-on-2-20.md) · [19001–19950](cases/x86_64-on-2-21.md) · [19951–20900](cases/x86_64-on-2-22.md) · [20901–21850](cases/x86_64-on-2-23.md) · [21851–22800](cases/x86_64-on-2-24.md) · [22801–23750](cases/x86_64-on-2-25.md) · [23751–24700](cases/x86_64-on-2-26.md) · [24701–25650](cases/x86_64-on-2-27.md) · [25651–25735](cases/x86_64-on-2-28.md)

<a id="on-3"></a>

### 3. opencv_test_dnn

**PASS** · exit 0 · 5642 GoogleTest results · 5,642 passed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/bin/opencv_test_dnn
```


Case results · [1–950](cases/x86_64-on-3-1.md) · [951–1900](cases/x86_64-on-3-2.md) · [1901–2850](cases/x86_64-on-3-3.md) · [2851–3800](cases/x86_64-on-3-4.md) · [3801–4750](cases/x86_64-on-3-5.md) · [4751–5642](cases/x86_64-on-3-6.md)

<a id="on-4"></a>

### 4. opencv_test_features

**PASS** · exit 0 · 164 GoogleTest results · 164 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/bin/opencv_test_features
```


Case results · [1–164](cases/x86_64-on-4-1.md)

<a id="on-5"></a>

### 5. opencv_test_flann

**PASS** · exit 0 · 11 GoogleTest results · 11 passed · E1 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/bin/opencv_test_flann
```


| Case | Result |
|---|---|
| <code>Flann_Index.radiusSearch_output_size_matches_returned_count</code> | PASS |
| <code>Flann_Index.empty_data_build_and_search</code> | PASS |
| <code>Flann_GenericIndex.empty_data_kdtree</code> | PASS |
| <code>Flann_LshTable.badarg</code> | PASS |
| <code>Flann_LshTable.bad_any_cast</code> | PASS |
| <code>Flann_KMeansIndex.load_more_trees_than_default</code> | PASS |
| <code>Flann_KMeansIndex.load_rejects_bad_branching_and_trees</code> | PASS |
| <code>Flann_KMeansIndex.destroy_after_truncated_load</code> | PASS |
| <code>Flann_Heap.popMin_returns_sorted</code> | PASS |
| <code>Flann_Heap.insert_respects_capacity</code> | PASS |
| <code>Flann_Heap.getPooledInstance_concurrent_usage</code> | PASS |

<a id="on-6"></a>

### 6. opencv_test_geometry

**PASS** · exit 0 · 331 GoogleTest results · 331 passed · E1 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/bin/opencv_test_geometry
```


Case results · [1–331](cases/x86_64-on-6-1.md)

<a id="on-7"></a>

### 7. opencv_test_highgui

**PASS** · exit 0 · 7 GoogleTest results · 7 passed · E1 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/bin/opencv_test_highgui
```


| Case | Result |
|---|---|
| <code>OpenGL_Buffer.resize_keeps_id</code> | PASS |
| <code>OpenGL_Shader.compile_and_type</code> | PASS |
| <code>Highgui_GUI.regression</code> | PASS |
| <code>Highgui_GUI.trackbar_unsafe</code> | PASS |
| <code>Highgui_GUI.trackbar</code> | PASS |
| <code>Highgui_GUI.small_width_image</code> | PASS |
| <code>Highgui_GUI.currentUIFramework</code> | PASS |

<a id="on-8"></a>

### 8. opencv_test_imgcodecs

**FAIL** · exit 1 · 790 GoogleTest results · 775 passed, 15 failed · E1 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/bin/opencv_test_imgcodecs
```

The runner reported failed assertions. The failing case names are listed below.


Case results · [1–790 (15 failed)](cases/x86_64-on-8-1.md)

<a id="on-9"></a>

### 9. opencv_test_imgproc

**PASS** · exit 0 · 12380 GoogleTest results · 12,380 passed · E1 · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/bin/opencv_test_imgproc
```


Case results · [1–950](cases/x86_64-on-9-1.md) · [951–1900](cases/x86_64-on-9-2.md) · [1901–2850](cases/x86_64-on-9-3.md) · [2851–3800](cases/x86_64-on-9-4.md) · [3801–4750](cases/x86_64-on-9-5.md) · [4751–5700](cases/x86_64-on-9-6.md) · [5701–6650](cases/x86_64-on-9-7.md) · [6651–7600](cases/x86_64-on-9-8.md) · [7601–8550](cases/x86_64-on-9-9.md) · [8551–9500](cases/x86_64-on-9-10.md) · [9501–10450](cases/x86_64-on-9-11.md) · [10451–11400](cases/x86_64-on-9-12.md) · [11401–12350](cases/x86_64-on-9-13.md) · [12351–12380](cases/x86_64-on-9-14.md)

<a id="on-10"></a>

### 10. opencv_test_objdetect

**PASS** · exit 0 · 230 GoogleTest results · 230 passed · E1 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/bin/opencv_test_objdetect
```


Case results · [1–230](cases/x86_64-on-10-1.md)

<a id="on-11"></a>

### 11. opencv_test_photo

**PASS** · exit 0 · 109 GoogleTest results · 109 passed · E1 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/bin/opencv_test_photo
```


Case results · [1–109](cases/x86_64-on-11-1.md)

<a id="on-12"></a>

### 12. opencv_test_ptcloud

**PASS** · exit 0 · 675 GoogleTest results · 675 passed · E1 · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/bin/opencv_test_ptcloud
```


Case results · [1–675](cases/x86_64-on-12-1.md)

<a id="on-13"></a>

### 13. opencv_test_stereo

**PASS** · exit 0 · 24 GoogleTest results · 24 passed · E1 · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/bin/opencv_test_stereo
```


| Case | Result |
|---|---|
| <code>Calib3d_StereoBM.regression</code> | PASS |
| <code>Calib3d_StereoSGBM.regression</code> | PASS |
| <code>Calib3d_StereoSGBM.deterministic</code> | PASS |
| <code>Calib3d_StereoSGBM_HH4.regression</code> | PASS |
| <code>Calib3d_ReprojectImageTo3D.accuracy</code> | PASS |
| <code>StereoGeometry.stereoRectify</code> | PASS |
| <code>StereoGeometry.regression_10791</code> | PASS |
| <code>StereoGeometry.regression_11131</code> | PASS |
| <code>StereoGeometry.regression_23305</code> | PASS |
| <code>fisheyeTest.stereoRectify</code> | PASS |
| <code>Calib3d_StereoBM_BufferBM.memAllocsTest/0, where GetParam() = (0, (30, 19))</code> | PASS |
| <code>Calib3d_StereoBM_BufferBM.memAllocsTest/1, where GetParam() = (0, (32, 23))</code> | PASS |
| <code>Calib3d_StereoBM_BufferBM.memAllocsTest/2, where GetParam() = (1, (30, 19))</code> | PASS |
| <code>Calib3d_StereoBM_BufferBM.memAllocsTest/3, where GetParam() = (1, (32, 23))</code> | PASS |
| <code>Calib3d_ValidateDisparity.out_of_range_disparity/0, where GetParam() = (3, false)</code> | PASS |
| <code>Calib3d_ValidateDisparity.out_of_range_disparity/1, where GetParam() = (3, true)</code> | PASS |
| <code>Calib3d_ValidateDisparity.out_of_range_disparity/2, where GetParam() = (4, false)</code> | PASS |
| <code>Calib3d_ValidateDisparity.out_of_range_disparity/3, where GetParam() = (4, true)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/0, where GetParam() = (32, 11)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/1, where GetParam() = (32, 21)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/2, where GetParam() = (64, 11)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/3, where GetParam() = (64, 21)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/4, where GetParam() = (128, 11)</code> | PASS |
| <code>OCL_StereoMatcher/StereoBMFixture.StereoBM/5, where GetParam() = (128, 21)</code> | PASS |

<a id="on-14"></a>

### 14. opencv_test_stitching

**PASS** · exit 0 · 22 GoogleTest results · 22 passed · E1 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/bin/opencv_test_stitching
```


| Case | Result |
|---|---|
| <code>WaveCorrection.AutoWaveCorrection</code> | PASS |
| <code>ImageStitcher.setTransform</code> | PASS |
| <code>ReprojectionTest.PlaneWarper</code> | PASS |
| <code>ReprojectionTest.AffineWarper</code> | PASS |
| <code>ReprojectionTest.CylindricalWarper</code> | PASS |
| <code>ReprojectionTest.SphericalWarper</code> | PASS |
| <code>ReprojectionTest.FisheyeWarper</code> | PASS |
| <code>ReprojectionTest.StereographicWarper</code> | PASS |
| <code>ReprojectionTest.CompressedRectilinearWarper</code> | PASS |
| <code>ReprojectionTest.CompressedRectilinearPortraitWarper</code> | PASS |
| <code>ReprojectionTest.PaniniWarper</code> | PASS |
| <code>ReprojectionTest.PaniniPortraitWarper</code> | PASS |
| <code>ReprojectionTest.MercatorWarper</code> | PASS |
| <code>ReprojectionTest.TransverseMercatorWarper</code> | PASS |
| <code>ParallelFeaturesFinder.IsSameWithSerial</code> | PASS |
| <code>RangeMatcher.MatchesRangeOnly</code> | PASS |
| <code>ExposureCompensate.SimilarityThreshold</code> | PASS |
| <code>MultiBandBlender.CanBlendTwoImages</code> | PASS |
| <code>OCL_SphericalWarperTest.Mat</code> | PASS |
| <code>OCL_CylindricalWarperTest.Mat</code> | PASS |
| <code>OCL_PlaneWarperTest.Mat</code> | PASS |
| <code>OCL_AffineWarperTest.Mat</code> | PASS |

<a id="on-15"></a>

### 15. opencv_test_video

**PASS** · exit 0 · 167 GoogleTest results · 167 passed · E1 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/bin/opencv_test_video
```


Case results · [1–167](cases/x86_64-on-15-1.md)

<a id="on-16"></a>

### 16. opencv_test_videoio

**FAIL** · exit 1 · 596 GoogleTest results · 555 passed, 41 failed · E1 · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/bin/opencv_test_videoio
```

The runner reported failed assertions. The failing case names are listed below.


Case results · [1–596 (41 failed)](cases/x86_64-on-16-1.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.x86_64.rpm xorg-server-xvfb
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V opencv
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

</details>
