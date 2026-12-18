# opencv 5.1.0 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for opencv 5.1.0, disabled by default. The macro controls `-DBUILD_TESTS` and `-DINSTALL_TESTS` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 14 passed; 2 failed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 11 passed; 5 failed |

<a id="findings"></a>

## Findings and limits

TIFF image-codec checks and GStreamer video-I/O cases fail on both architectures. RISC-V additionally reports DNN float8 conversion failures and image-processing/stereo assertions.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| test-entry | 16 | 16 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/bin/opencv_test_calib — test-entry — owner opencv
/usr/bin/opencv_test_core — test-entry — owner opencv
/usr/bin/opencv_test_dnn — test-entry — owner opencv
/usr/bin/opencv_test_features — test-entry — owner opencv
/usr/bin/opencv_test_flann — test-entry — owner opencv
/usr/bin/opencv_test_geometry — test-entry — owner opencv
/usr/bin/opencv_test_highgui — test-entry — owner opencv
/usr/bin/opencv_test_imgcodecs — test-entry — owner opencv
/usr/bin/opencv_test_imgproc — test-entry — owner opencv
/usr/bin/opencv_test_objdetect — test-entry — owner opencv
/usr/bin/opencv_test_photo — test-entry — owner opencv
/usr/bin/opencv_test_ptcloud — test-entry — owner opencv
/usr/bin/opencv_test_stereo — test-entry — owner opencv
/usr/bin/opencv_test_stitching — test-entry — owner opencv
/usr/bin/opencv_test_video — test-entry — owner opencv
/usr/bin/opencv_test_videoio — test-entry — owner opencv
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/bin/opencv_test_calib — test-entry — owner opencv
/usr/bin/opencv_test_core — test-entry — owner opencv
/usr/bin/opencv_test_dnn — test-entry — owner opencv
/usr/bin/opencv_test_features — test-entry — owner opencv
/usr/bin/opencv_test_flann — test-entry — owner opencv
/usr/bin/opencv_test_geometry — test-entry — owner opencv
/usr/bin/opencv_test_highgui — test-entry — owner opencv
/usr/bin/opencv_test_imgcodecs — test-entry — owner opencv
/usr/bin/opencv_test_imgproc — test-entry — owner opencv
/usr/bin/opencv_test_objdetect — test-entry — owner opencv
/usr/bin/opencv_test_photo — test-entry — owner opencv
/usr/bin/opencv_test_ptcloud — test-entry — owner opencv
/usr/bin/opencv_test_stereo — test-entry — owner opencv
/usr/bin/opencv_test_stitching — test-entry — owner opencv
/usr/bin/opencv_test_video — test-entry — owner opencv
/usr/bin/opencv_test_videoio — test-entry — owner opencv
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.x86_64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201off.riscv64.rpm /bundle/rpms/libtiff-4.7.2-8.2.or.riscv64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv libtiff
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/opencv-5.1.0-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/libtiff-4.7.2-8.2.or.riscv64.rpm xorg-server-xvfb
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' opencv libtiff
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libopencv_core.so.501'"'"'); print("OpenCV core load OK")'
```

Exit: 0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "092c1eb4269d8b9221901411dc0046888b2e024a",
  "currenttree": "295c12c0ec813ef60a366f42a7b8e23956044957",
  "testedhead": "aee01238c37675edf7197622c96e9a78eb76ac8c",
  "testedtree": "295c12c0ec813ef60a366f42a7b8e23956044957",
  "spec_sha256": "6cd1c04ebfc3bb47b1257ca50a8dcec9825f58c7576116846aca1068e5101868",
  "input_equivalent": true
}
```

