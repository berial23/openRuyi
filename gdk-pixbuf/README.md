# gdk-pixbuf 2.44.8 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for gdk-pixbuf 2.44.8, disabled by default. The macro controls `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 21 passed; 2 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 21 passed; 2 passed with upstream skips |

<a id="findings"></a>

## Findings and limits

No failure or prerequisite-limited outcome is recorded in the selected completed profiles.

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
| data-or-configuration | 432 | 432 |
| descriptor | 23 | 23 |
| descriptor-program | 23 | 23 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/gdk-pixbuf/1_partyanimsm2.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/aero.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/animation — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug143608-comment.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug753605-atsize.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775218.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775229.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775693.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/circular-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491 — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/icc-profile.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/icc-profile.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/issue205.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/issue70.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/large.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/large.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/premature-end.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/premature-end.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-animation.ani — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image-rle.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2017-2862.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2022-48622.ani — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/DoS.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/androstanRezeptor.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug776694.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug777315.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778204.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778584.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779012.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779016-infinite.icns — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug780269.tif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug784903-overflow-dimensions.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug785973.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug793470-crasher.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/colormap-image-without-colormap.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/empty-file.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/hang_114.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.5.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.6.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.7.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.8.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-narrow.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-short.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/TESTS — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.icc — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.xmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random_image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/sRGB.icc — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/test.xmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bad-header.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bmp-line-overflow.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775232.pnm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775242.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775648.qtif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775697.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug776040.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/crash.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/decodecolormap.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.1.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.2.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.4.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xbm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.3.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.4.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-opaque.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-opaque.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/animation.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/cve-2015-4491.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-area-updated.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-composite.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-construction.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-dpi.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-fail.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-icc.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-icon-serialize.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-jpeg.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-pixdata.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-randomly-modified.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-reftest.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-resource.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-save.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale-two-step.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-short-gif-write.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-stream.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-threads.test — descriptor — owner gdk-pixbuf-tests
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/gdk-pixbuf/1_partyanimsm2.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/aero.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/animation — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug143608-comment.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug753605-atsize.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775218.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775229.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/bug775693.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/circular-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491 — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/dpi.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/icc-profile.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/icc-profile.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/issue205.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/issue70.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/large.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/large.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads — descriptor-program — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/premature-end.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/premature-end.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-animation.ani — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image-rle.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image.pixdata — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2017-2862.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/CVE-2022-48622.ani — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/DoS.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/androstanRezeptor.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug776694.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug777315.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778204.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug778584.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779012.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug779016-infinite.icns — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug780269.tif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug784903-overflow-dimensions.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug785973.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/bug793470-crasher.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/colormap-image-without-colormap.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/empty-file.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/hang_114.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.1.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.2.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.gif.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.3.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.4.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.5.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.6.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.7.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/invalid.8.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-narrow.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95-too-short.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/issue-95.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/fail/overflow.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/255-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes-clear.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/4095-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/TESTS — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-blues.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-greens.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/all-reds.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-erase.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-fill.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image-explicit-zero-delay.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-multi-image.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-no-delays.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-speed.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation-zero-delays.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.0.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.1.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.3.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/checkerboard.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth2.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth3.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth4.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth5.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth6.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth7.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/depth8.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/disabled-transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-keep.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-none.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-background.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/dispose-restore-previous.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/double-clears.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.icc — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/empty.xmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/extra-pixels.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors-transparent.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/four-colors.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a-animation.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/gif87a.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/high-color.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile-empty.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/icc-color-profile.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-inside-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-outside-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-overlap-bg.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/image-zero-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-combine.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/images-overlap.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/interlace.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-ascii-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-background.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-code.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-colors.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/invalid-utf8-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/large-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/local-color-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-animexts.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-buffer_max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-infinite.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/loop-once.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/many-clears.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-height.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/max-width.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/missing-pixels.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear-and-eoi.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-clear.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-eoi.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/no-global-color-table.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-application-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/nul-comment.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes-max.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/overflow-codes.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/plain-text.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random-image.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/random_image.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/sRGB.icc — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/test.xmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent-dot.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/transparent.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-application-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/unknown-extension.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-dot.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/white-hline2.rgba — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data-empty.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/xmp-data.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-height.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-size.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.conf — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/gif-test-suite/zero-width.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bad-header.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bmp-line-overflow.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775232.pnm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775242.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775648.qtif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug775697.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/bug776040.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/crash.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/decodecolormap.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.1.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.2.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/invalid.4.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xbm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.xpm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.3.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.4.ppm — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug696331.png.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/colormap-too-small.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels-2.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/rle-too-many-pixels.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-16bpp.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-opaque.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-opaque.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo.ref.png — data-or-configuration — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/animation.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/cve-2015-4491.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-area-updated.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-composite.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-construction.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-dpi.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-fail.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-gif.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-icc.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-icon-serialize.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-jpeg.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-pixdata.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-randomly-modified.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-reftest.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-resource.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-save.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale-two-step.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-scale.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-short-gif-write.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-stream.test — descriptor — owner gdk-pixbuf-tests
/usr/share/installed-tests/gdk-pixbuf/pixbuf-threads.test — descriptor — owner gdk-pixbuf-tests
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/gdk-pixbuf-tests-2.44.8-1.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf gdk-pixbuf-tests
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/gdk-pixbuf-tests-2.44.8-1.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf gdk-pixbuf-tests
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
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
  "currenthead": "77835e79a041b309de8b40d9e23e9b2ea29a6c49",
  "currenttree": "14fe8abdcacfd4c27dac08f730f385d640f16030",
  "testedhead": "d325b766e009eb24d82716241dadff486cee9b63",
  "testedtree": "14fe8abdcacfd4c27dac08f730f385d640f16030",
  "spec_sha256": "be3567fae59525eca73afd167e221f88e6aa8e1deb029504d0a15178013d433c",
  "input_equivalent": true
}
```

