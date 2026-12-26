# opencv 5.1.0 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/opencv)

Test image processing, calibration, codecs, neural networks and video backends.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/opencv/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/opencv/_log?nostream=1) | PASS | present | PASS | In progress · 16 entries (9 pending, 5 passed, 1 failed, 1 timed out) · 21,962 cases (21,958 passed, 3 failed, 1 timed out) |

The core suite exceeded the 600-second limit. Its last started case and the recorded results are listed separately from the unstarted cases.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.riscv64.rpm xorg-server-xvfb libtiff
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

<a id="riscv64-on"></a>

## Tests ON

**Partial run. Pending entries are excluded from case counts.**

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)

### Installed tests · ON

7 of 16 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>opencv_test_calib</code>](#on-1) | PASS | 51 | 51 passed |
| [<code>opencv_test_core</code>](#on-2) | TIMEOUT | 15757 | 15,756 passed, 1 timed out |
| [<code>opencv_test_dnn</code>](#on-3) | FAIL | 5642 | 5,639 passed, 3 failed |
| [<code>opencv_test_features</code>](#on-4) | PASS | 163 | 163 passed |
| [<code>opencv_test_flann</code>](#on-5) | PASS | 11 | 11 passed |
| [<code>opencv_test_geometry</code>](#on-6) | PASS | 331 | 331 passed |
| [<code>opencv_test_highgui</code>](#on-7) | PASS | 7 | 7 passed |
| [<code>opencv_test_imgcodecs</code>](#on-8) | PENDING | — | — |
| [<code>opencv_test_imgproc</code>](#on-9) | PENDING | — | — |
| [<code>opencv_test_objdetect</code>](#on-10) | PENDING | — | — |
| [<code>opencv_test_photo</code>](#on-11) | PENDING | — | — |
| [<code>opencv_test_ptcloud</code>](#on-12) | PENDING | — | — |
| [<code>opencv_test_stereo</code>](#on-13) | PENDING | — | — |
| [<code>opencv_test_stitching</code>](#on-14) | PENDING | — | — |
| [<code>opencv_test_video</code>](#on-15) | PENDING | — | — |
| [<code>opencv_test_videoio</code>](#on-16) | PENDING | — | — |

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

**TIMEOUT** · exit -9 · 15757 GoogleTest results · 15,756 passed, 1 timed out · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/bin/opencv_test_core
```

The process reached its time limit before completing the suite.

The runner announced 25634 tests and logged 15757 starts.


Case results · [1–950](cases/riscv64-on-2-1.md) · [951–1900](cases/riscv64-on-2-2.md) · [1901–2850](cases/riscv64-on-2-3.md) · [2851–3800](cases/riscv64-on-2-4.md) · [3801–4750](cases/riscv64-on-2-5.md) · [4751–5700](cases/riscv64-on-2-6.md) · [5701–6650](cases/riscv64-on-2-7.md) · [6651–7600](cases/riscv64-on-2-8.md) · [7601–8550](cases/riscv64-on-2-9.md) · [8551–9500](cases/riscv64-on-2-10.md) · [9501–10450](cases/riscv64-on-2-11.md) · [10451–11400](cases/riscv64-on-2-12.md) · [11401–12350](cases/riscv64-on-2-13.md) · [12351–13300](cases/riscv64-on-2-14.md) · [13301–14250](cases/riscv64-on-2-15.md) · [14251–15200](cases/riscv64-on-2-16.md) · [15201–15757](cases/riscv64-on-2-17.md)

<a id="on-3"></a>

### 3. opencv_test_dnn

**FAIL** · exit 1 · 5642 GoogleTest results · 5,639 passed, 3 failed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/bin/opencv_test_dnn
```

The runner reported failed assertions. The failing case names are listed below.


Case results · [1–950](cases/riscv64-on-3-1.md) · [951–1900 (3 failed)](cases/riscv64-on-3-2.md) · [1901–2850](cases/riscv64-on-3-3.md) · [2851–3800](cases/riscv64-on-3-4.md) · [3801–4750](cases/riscv64-on-3-5.md) · [4751–5642](cases/riscv64-on-3-6.md)

<a id="on-4"></a>

### 4. opencv_test_features

**PASS** · exit 0 · 163 GoogleTest results · 163 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/bin/opencv_test_features
```


Case results · [1–163](cases/riscv64-on-4-1.md)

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


Case results · [1–331](cases/riscv64-on-6-1.md)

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

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_imgcodecs</code>

<a id="on-9"></a>

### 9. opencv_test_imgproc

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_imgproc</code>

<a id="on-10"></a>

### 10. opencv_test_objdetect

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_objdetect</code>

<a id="on-11"></a>

### 11. opencv_test_photo

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_photo</code>

<a id="on-12"></a>

### 12. opencv_test_ptcloud

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_ptcloud</code>

<a id="on-13"></a>

### 13. opencv_test_stereo

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_stereo</code>

<a id="on-14"></a>

### 14. opencv_test_stitching

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_stitching</code>

<a id="on-15"></a>

### 15. opencv_test_video

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_video</code>

<a id="on-16"></a>

### 16. opencv_test_videoio

**PENDING** · not run

Installed path · <code>/usr/bin/opencv_test_videoio</code>


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.riscv64.rpm xorg-server-xvfb libtiff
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
