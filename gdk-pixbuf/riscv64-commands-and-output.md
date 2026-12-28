# gdk-pixbuf · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With `-Dinstalled_tests=true`, `gdk-pixbuf-tests` includes 23 image loader tests, their descriptors and reference images.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 23 | 343 | 319 | 24 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 23 | 343 | 319 | 24 | 0 |

All 23 entries passed on both architectures. The loaders skipped 24 cases involving unsupported image formats.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. animation.test · 2 passed

Decode animation frames.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/animation
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S15f1342941de0f42153e937363c904d8
1..2
# Start of animation tests
ok 1 /animation/gif
ok 2 /animation/ani
# End of animation tests
```

</details>

| Case | Result |
|---|---|
| `/animation/gif` | PASS |
| `/animation/ani` | PASS |

<a id="on-2"></a>

## 2. cve-2015-4491.test · 4 passed

Check the image-decoder regression.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S6b2404d780b1b12e6b4b2f7afb80c94e
1..4
# Start of pixbuf tests
# Start of cve-2015-4491 tests
ok 1 /pixbuf/cve-2015-4491/original
ok 2 /pixbuf/cve-2015-4491/scale-overflow
ok 3 /pixbuf/cve-2015-4491/scale-x-overflow
ok 4 /pixbuf/cve-2015-4491/scale-y-overflow
# End of cve-2015-4491 tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/cve-2015-4491/original` | PASS |
| `/pixbuf/cve-2015-4491/scale-overflow` | PASS |
| `/pixbuf/cve-2015-4491/scale-x-overflow` | PASS |
| `/pixbuf/cve-2015-4491/scale-y-overflow` | PASS |

<a id="on-3"></a>

## 3. pixbuf-area-updated.test · 4 passed

Track updated image regions.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S6608d394fe57d981ab21dd80efb83811
1..4
# Start of pixbuf tests
# Start of area-updated tests
ok 1 /pixbuf/area-updated/ico
# slow test /pixbuf/area-updated/ico executed in 0.52 secs
ok 2 /pixbuf/area-updated/gif
ok 3 /pixbuf/area-updated/gif2
ok 4 /pixbuf/area-updated/gif3
# End of area-updated tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/area-updated/ico` | PASS |
| `/pixbuf/area-updated/gif` | PASS |
| `/pixbuf/area-updated/gif2` | PASS |
| `/pixbuf/area-updated/gif3` | PASS |

<a id="on-4"></a>

## 4. pixbuf-composite.test · 2 passed

Blend pixels into a destination image.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Se40e25d26b18a9ba326ef43143cec1c8
1..2
# Start of pixbuf tests
ok 1 /pixbuf/composite1
ok 2 /pixbuf/composite2
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/composite1` | PASS |
| `/pixbuf/composite2` | PASS |

<a id="on-5"></a>

## 5. pixbuf-construction.test · 3 passed

Create pixel buffers.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S78b2c1fcfc2f2dd012d85463c84b40bc
1..3
# Start of pixbuf tests
# Start of construction tests
ok 1 /pixbuf/construction/no_construct_properties
ok 2 /pixbuf/construction/pixels
ok 3 /pixbuf/construction/bytes
# End of construction tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/construction/no_construct_properties` | PASS |
| `/pixbuf/construction/pixels` | PASS |
| `/pixbuf/construction/bytes` | PASS |

<a id="on-6"></a>

## 6. pixbuf-dpi.test · 6 passed

Read or preserve resolution metadata.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S0599ced92041ba2e57417dbcf1a18eda
1..6
# Start of pixbuf tests
# Start of dpi tests
ok 1 /pixbuf/dpi/png
ok 2 /pixbuf/dpi/png-incremental
ok 3 /pixbuf/dpi/jpeg
ok 4 /pixbuf/dpi/jpeg-incremental
ok 5 /pixbuf/dpi/tiff
ok 6 /pixbuf/dpi/tiff-incremental
# End of dpi tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/dpi/png` | PASS |
| `/pixbuf/dpi/png-incremental` | PASS |
| `/pixbuf/dpi/jpeg` | PASS |
| `/pixbuf/dpi/jpeg-incremental` | PASS |
| `/pixbuf/dpi/tiff` | PASS |
| `/pixbuf/dpi/tiff-incremental` | PASS |

<a id="on-7"></a>

## 7. pixbuf-fail.test · 82 cases · 70 passed, 12 skipped

Handle malformed images and size limits.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S324a197a9e5d848edab4fc9069ebab06
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..82
# Start of pixbuf tests
# Start of fail_tiny tests
ok 1 /pixbuf/fail_tiny/CVE-2017-2862.jpg
ok 2 /pixbuf/fail_tiny/CVE-2022-48622.ani
ok 3 /pixbuf/fail_tiny/DoS.tga
ok 4 /pixbuf/fail_tiny/androstanRezeptor.tga
ok 5 /pixbuf/fail_tiny/bug776694.bmp
ok 6 /pixbuf/fail_tiny/bug777315.bmp
ok 7 /pixbuf/fail_tiny/bug778204.ico
ok 8 /pixbuf/fail_tiny/bug778584.gif
ok 9 /pixbuf/fail_tiny/bug779012.ico
ok 10 /pixbuf/fail_tiny/bug779016-infinite.icns
ok 11 /pixbuf/fail_tiny/bug780269.tif
ok 12 /pixbuf/fail_tiny/bug784903-overflow-dimensions.tiff
ok 13 /pixbuf/fail_tiny/bug785973.gif.disabled # SKIP format not supported
ok 14 /pixbuf/fail_tiny/bug793470-crasher.png
ok 15 /pixbuf/fail_tiny/colormap-image-without-colormap.tga
ok 16 /pixbuf/fail_tiny/empty-file.tga
ok 17 /pixbuf/fail_tiny/hang_114.gif
ok 18 /pixbuf/fail_tiny/invalid.1.bmp
ok 19 /pixbuf/fail_tiny/invalid.1.gif
ok 20 /pixbuf/fail_tiny/invalid.1.ico
ok 21 /pixbuf/fail_tiny/invalid.1.png
ok 22 /pixbuf/fail_tiny/invalid.1.ppm
ok 23 /pixbuf/fail_tiny/invalid.2.gif.disabled # SKIP format not supported
ok 24 /pixbuf/fail_tiny/invalid.2.png
ok 25 /pixbuf/fail_tiny/invalid.2.ppm
ok 26 /pixbuf/fail_tiny/invalid.3.gif.disabled # SKIP format not supported
ok 27 /pixbuf/fail_tiny/invalid.3.ico
ok 28 /pixbuf/fail_tiny/invalid.3.png
ok 29 /pixbuf/fail_tiny/invalid.3.ppm
ok 30 /pixbuf/fail_tiny/invalid.4.gif
ok 31 /pixbuf/fail_tiny/invalid.4.png
ok 32 /pixbuf/fail_tiny/invalid.5.ppm
ok 33 /pixbuf/fail_tiny/invalid.6.ppm
ok 34 /pixbuf/fail_tiny/invalid.7.ppm
ok 35 /pixbuf/fail_tiny/invalid.8.ppm
ok 36 /pixbuf/fail_tiny/issue-95-too-narrow.xpm # SKIP format not supported
ok 37 /pixbuf/fail_tiny/issue-95-too-short.xpm # SKIP format not supported
ok 38 /pixbuf/fail_tiny/issue-95.xpm # SKIP format not supported
ok 39 /pixbuf/fail_tiny/overflow-codes-max.gif
ok 40 /pixbuf/fail_tiny/overflow-codes.gif
ok 41 /pixbuf/fail_tiny/overflow.tga
# End of fail_tiny tests
# Start of fail_huge tests
ok 42 /pixbuf/fail_huge/CVE-2017-2862.jpg
ok 43 /pixbuf/fail_huge/CVE-2022-48622.ani
ok 44 /pixbuf/fail_huge/DoS.tga
ok 45 /pixbuf/fail_huge/androstanRezeptor.tga
ok 46 /pixbuf/fail_huge/bug776694.bmp
ok 47 /pixbuf/fail_huge/bug777315.bmp
ok 48 /pixbuf/fail_huge/bug778204.ico
ok 49 /pixbuf/fail_huge/bug778584.gif
ok 50 /pixbuf/fail_huge/bug779012.ico
ok 51 /pixbuf/fail_huge/bug779016-infinite.icns
ok 52 /pixbuf/fail_huge/bug780269.tif
ok 53 /pixbuf/fail_huge/bug784903-overflow-dimensions.tiff
ok 54 /pixbuf/fail_huge/bug785973.gif.disabled # SKIP format not supported
ok 55 /pixbuf/fail_huge/bug793470-crasher.png
ok 56 /pixbuf/fail_huge/colormap-image-without-colormap.tga
ok 57 /pixbuf/fail_huge/empty-file.tga
ok 58 /pixbuf/fail_huge/hang_114.gif
ok 59 /pixbuf/fail_huge/invalid.1.bmp
ok 60 /pixbuf/fail_huge/invalid.1.gif
ok 61 /pixbuf/fail_huge/invalid.1.ico
ok 62 /pixbuf/fail_huge/invalid.1.png
ok 63 /pixbuf/fail_huge/invalid.1.ppm
ok 64 /pixbuf/fail_huge/invalid.2.gif.disabled # SKIP format not supported
ok 65 /pixbuf/fail_huge/invalid.2.png
ok 66 /pixbuf/fail_huge/invalid.2.ppm
ok 67 /pixbuf/fail_huge/invalid.3.gif.disabled # SKIP format not supported
ok 68 /pixbuf/fail_huge/invalid.3.ico
ok 69 /pixbuf/fail_huge/invalid.3.png
ok 70 /pixbuf/fail_huge/invalid.3.ppm
ok 71 /pixbuf/fail_huge/invalid.4.gif
ok 72 /pixbuf/fail_huge/invalid.4.png
ok 73 /pixbuf/fail_huge/invalid.5.ppm
ok 74 /pixbuf/fail_huge/invalid.6.ppm
ok 75 /pixbuf/fail_huge/invalid.7.ppm
ok 76 /pixbuf/fail_huge/invalid.8.ppm
ok 77 /pixbuf/fail_huge/issue-95-too-narrow.xpm # SKIP format not supported
ok 78 /pixbuf/fail_huge/issue-95-too-short.xpm # SKIP format not supported
ok 79 /pixbuf/fail_huge/issue-95.xpm # SKIP format not supported
ok 80 /pixbuf/fail_huge/overflow-codes-max.gif
ok 81 /pixbuf/fail_huge/overflow-codes.gif
ok 82 /pixbuf/fail_huge/overflow.tga
# End of fail_huge tests
# End of pixbuf tests
```

</details>

The runner skipped 12 malformed image inputs because their formats were unsupported.

| Case | Result |
|---|---|
| `/pixbuf/fail_tiny/CVE-2017-2862.jpg` | PASS |
| `/pixbuf/fail_tiny/CVE-2022-48622.ani` | PASS |
| `/pixbuf/fail_tiny/DoS.tga` | PASS |
| `/pixbuf/fail_tiny/androstanRezeptor.tga` | PASS |
| `/pixbuf/fail_tiny/bug776694.bmp` | PASS |
| `/pixbuf/fail_tiny/bug777315.bmp` | PASS |
| `/pixbuf/fail_tiny/bug778204.ico` | PASS |
| `/pixbuf/fail_tiny/bug778584.gif` | PASS |
| `/pixbuf/fail_tiny/bug779012.ico` | PASS |
| `/pixbuf/fail_tiny/bug779016-infinite.icns` | PASS |
| `/pixbuf/fail_tiny/bug780269.tif` | PASS |
| `/pixbuf/fail_tiny/bug784903-overflow-dimensions.tiff` | PASS |
| `/pixbuf/fail_tiny/bug785973.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_tiny/bug793470-crasher.png` | PASS |
| `/pixbuf/fail_tiny/colormap-image-without-colormap.tga` | PASS |
| `/pixbuf/fail_tiny/empty-file.tga` | PASS |
| `/pixbuf/fail_tiny/hang_114.gif` | PASS |
| `/pixbuf/fail_tiny/invalid.1.bmp` | PASS |
| `/pixbuf/fail_tiny/invalid.1.gif` | PASS |
| `/pixbuf/fail_tiny/invalid.1.ico` | PASS |
| `/pixbuf/fail_tiny/invalid.1.png` | PASS |
| `/pixbuf/fail_tiny/invalid.1.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.2.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_tiny/invalid.2.png` | PASS |
| `/pixbuf/fail_tiny/invalid.2.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.3.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_tiny/invalid.3.ico` | PASS |
| `/pixbuf/fail_tiny/invalid.3.png` | PASS |
| `/pixbuf/fail_tiny/invalid.3.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.4.gif` | PASS |
| `/pixbuf/fail_tiny/invalid.4.png` | PASS |
| `/pixbuf/fail_tiny/invalid.5.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.6.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.7.ppm` | PASS |
| `/pixbuf/fail_tiny/invalid.8.ppm` | PASS |
| `/pixbuf/fail_tiny/issue-95-too-narrow.xpm` | SKIP · format not supported |
| `/pixbuf/fail_tiny/issue-95-too-short.xpm` | SKIP · format not supported |
| `/pixbuf/fail_tiny/issue-95.xpm` | SKIP · format not supported |
| `/pixbuf/fail_tiny/overflow-codes-max.gif` | PASS |
| `/pixbuf/fail_tiny/overflow-codes.gif` | PASS |
| `/pixbuf/fail_tiny/overflow.tga` | PASS |
| `/pixbuf/fail_huge/CVE-2017-2862.jpg` | PASS |
| `/pixbuf/fail_huge/CVE-2022-48622.ani` | PASS |
| `/pixbuf/fail_huge/DoS.tga` | PASS |
| `/pixbuf/fail_huge/androstanRezeptor.tga` | PASS |
| `/pixbuf/fail_huge/bug776694.bmp` | PASS |
| `/pixbuf/fail_huge/bug777315.bmp` | PASS |
| `/pixbuf/fail_huge/bug778204.ico` | PASS |
| `/pixbuf/fail_huge/bug778584.gif` | PASS |
| `/pixbuf/fail_huge/bug779012.ico` | PASS |
| `/pixbuf/fail_huge/bug779016-infinite.icns` | PASS |
| `/pixbuf/fail_huge/bug780269.tif` | PASS |
| `/pixbuf/fail_huge/bug784903-overflow-dimensions.tiff` | PASS |
| `/pixbuf/fail_huge/bug785973.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_huge/bug793470-crasher.png` | PASS |
| `/pixbuf/fail_huge/colormap-image-without-colormap.tga` | PASS |
| `/pixbuf/fail_huge/empty-file.tga` | PASS |
| `/pixbuf/fail_huge/hang_114.gif` | PASS |
| `/pixbuf/fail_huge/invalid.1.bmp` | PASS |
| `/pixbuf/fail_huge/invalid.1.gif` | PASS |
| `/pixbuf/fail_huge/invalid.1.ico` | PASS |
| `/pixbuf/fail_huge/invalid.1.png` | PASS |
| `/pixbuf/fail_huge/invalid.1.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.2.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_huge/invalid.2.png` | PASS |
| `/pixbuf/fail_huge/invalid.2.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.3.gif.disabled` | SKIP · format not supported |
| `/pixbuf/fail_huge/invalid.3.ico` | PASS |
| `/pixbuf/fail_huge/invalid.3.png` | PASS |
| `/pixbuf/fail_huge/invalid.3.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.4.gif` | PASS |
| `/pixbuf/fail_huge/invalid.4.png` | PASS |
| `/pixbuf/fail_huge/invalid.5.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.6.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.7.ppm` | PASS |
| `/pixbuf/fail_huge/invalid.8.ppm` | PASS |
| `/pixbuf/fail_huge/issue-95-too-narrow.xpm` | SKIP · format not supported |
| `/pixbuf/fail_huge/issue-95-too-short.xpm` | SKIP · format not supported |
| `/pixbuf/fail_huge/issue-95.xpm` | SKIP · format not supported |
| `/pixbuf/fail_huge/overflow-codes-max.gif` | PASS |
| `/pixbuf/fail_huge/overflow-codes.gif` | PASS |
| `/pixbuf/fail_huge/overflow.tga` | PASS |

<a id="on-8"></a>

## 8. pixbuf-gif-circular-table.test · 1 passed

Handle circular GIF table references.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S89768b3c32680e03ebdf1f85c05e8cfa
1..1
# Start of pixbuf tests
# Start of gif tests
ok 1 /pixbuf/gif/circular-table
# End of gif tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/gif/circular-table` | PASS |

<a id="on-9"></a>

## 9. pixbuf-gif.test · 66 passed

Decode GIF data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S2add6a36de0d4b5bcedef2ed91bd8157
1..66
# Start of pixbuf tests
# Start of gif tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/gif/depth1
ok 2 /pixbuf/gif/depth2
ok 3 /pixbuf/gif/depth3
ok 4 /pixbuf/gif/depth4
ok 5 /pixbuf/gif/depth5
ok 6 /pixbuf/gif/depth6
ok 7 /pixbuf/gif/depth7
ok 8 /pixbuf/gif/depth8
ok 9 /pixbuf/gif/four-colors
ok 10 /pixbuf/gif/local-color-table
ok 11 /pixbuf/gif/no-global-color-table
ok 12 /pixbuf/gif/zero-width
ok 13 /pixbuf/gif/zero-height
ok 14 /pixbuf/gif/zero-size
ok 15 /pixbuf/gif/invalid-background
ok 16 /pixbuf/gif/all-reds
ok 17 /pixbuf/gif/all-greens
ok 18 /pixbuf/gif/all-blues
ok 19 /pixbuf/gif/interlace
ok 20 /pixbuf/gif/image-inside-bg
ok 21 /pixbuf/gif/image-overlap-bg
ok 22 /pixbuf/gif/image-outside-bg
ok 23 /pixbuf/gif/missing-pixels
ok 24 /pixbuf/gif/extra-pixels
ok 25 /pixbuf/gif/extra-data
ok 26 /pixbuf/gif/no-clear
ok 27 /pixbuf/gif/no-eoi
ok 28 /pixbuf/gif/no-clear-and-eoi
ok 29 /pixbuf/gif/invalid-colors
ok 30 /pixbuf/gif/max-width
ok 31 /pixbuf/gif/max-height
ok 32 /pixbuf/gif/4095-codes-clear
ok 33 /pixbuf/gif/4095-codes
ok 34 /pixbuf/gif/255-codes
ok 35 /pixbuf/gif/large-codes
ok 36 /pixbuf/gif/max-codes
ok 37 /pixbuf/gif/transparent
ok 38 /pixbuf/gif/invalid-transparent
ok 39 /pixbuf/gif/disabled-transparent
ok 40 /pixbuf/gif/loop-infinite
ok 41 /pixbuf/gif/loop-once
ok 42 /pixbuf/gif/loop-max
ok 43 /pixbuf/gif/loop-buffer
ok 44 /pixbuf/gif/loop-buffer_max
ok 45 /pixbuf/gif/loop-animexts
ok 46 /pixbuf/gif/animation
ok 47 /pixbuf/gif/animation-speed
ok 48 /pixbuf/gif/animation-no-delays
ok 49 /pixbuf/gif/animation-zero-delays
ok 50 /pixbuf/gif/dispose-none
ok 51 /pixbuf/gif/dispose-keep
ok 52 /pixbuf/gif/dispose-restore-background
ok 53 /pixbuf/gif/comment
ok 54 /pixbuf/gif/large-comment
ok 55 /pixbuf/gif/nul-comment
ok 56 /pixbuf/gif/invalid-ascii-comment
ok 57 /pixbuf/gif/invalid-utf8-comment
ok 58 /pixbuf/gif/plain-text
ok 59 /pixbuf/gif/xmp-data
ok 60 /pixbuf/gif/xmp-data-empty
ok 61 /pixbuf/gif/icc-color-profile
ok 62 /pixbuf/gif/icc-color-profile-empty
ok 63 /pixbuf/gif/unknown-application-extension
ok 64 /pixbuf/gif/nul-application-extension
ok 65 /pixbuf/gif/gif87a
ok 66 /pixbuf/gif/gif87a-animation
# End of gif tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/gif/depth1` | PASS |
| `/pixbuf/gif/depth2` | PASS |
| `/pixbuf/gif/depth3` | PASS |
| `/pixbuf/gif/depth4` | PASS |
| `/pixbuf/gif/depth5` | PASS |
| `/pixbuf/gif/depth6` | PASS |
| `/pixbuf/gif/depth7` | PASS |
| `/pixbuf/gif/depth8` | PASS |
| `/pixbuf/gif/four-colors` | PASS |
| `/pixbuf/gif/local-color-table` | PASS |
| `/pixbuf/gif/no-global-color-table` | PASS |
| `/pixbuf/gif/zero-width` | PASS |
| `/pixbuf/gif/zero-height` | PASS |
| `/pixbuf/gif/zero-size` | PASS |
| `/pixbuf/gif/invalid-background` | PASS |
| `/pixbuf/gif/all-reds` | PASS |
| `/pixbuf/gif/all-greens` | PASS |
| `/pixbuf/gif/all-blues` | PASS |
| `/pixbuf/gif/interlace` | PASS |
| `/pixbuf/gif/image-inside-bg` | PASS |
| `/pixbuf/gif/image-overlap-bg` | PASS |
| `/pixbuf/gif/image-outside-bg` | PASS |
| `/pixbuf/gif/missing-pixels` | PASS |
| `/pixbuf/gif/extra-pixels` | PASS |
| `/pixbuf/gif/extra-data` | PASS |
| `/pixbuf/gif/no-clear` | PASS |
| `/pixbuf/gif/no-eoi` | PASS |
| `/pixbuf/gif/no-clear-and-eoi` | PASS |
| `/pixbuf/gif/invalid-colors` | PASS |
| `/pixbuf/gif/max-width` | PASS |
| `/pixbuf/gif/max-height` | PASS |
| `/pixbuf/gif/4095-codes-clear` | PASS |
| `/pixbuf/gif/4095-codes` | PASS |
| `/pixbuf/gif/255-codes` | PASS |
| `/pixbuf/gif/large-codes` | PASS |
| `/pixbuf/gif/max-codes` | PASS |
| `/pixbuf/gif/transparent` | PASS |
| `/pixbuf/gif/invalid-transparent` | PASS |
| `/pixbuf/gif/disabled-transparent` | PASS |
| `/pixbuf/gif/loop-infinite` | PASS |
| `/pixbuf/gif/loop-once` | PASS |
| `/pixbuf/gif/loop-max` | PASS |
| `/pixbuf/gif/loop-buffer` | PASS |
| `/pixbuf/gif/loop-buffer_max` | PASS |
| `/pixbuf/gif/loop-animexts` | PASS |
| `/pixbuf/gif/animation` | PASS |
| `/pixbuf/gif/animation-speed` | PASS |
| `/pixbuf/gif/animation-no-delays` | PASS |
| `/pixbuf/gif/animation-zero-delays` | PASS |
| `/pixbuf/gif/dispose-none` | PASS |
| `/pixbuf/gif/dispose-keep` | PASS |
| `/pixbuf/gif/dispose-restore-background` | PASS |
| `/pixbuf/gif/comment` | PASS |
| `/pixbuf/gif/large-comment` | PASS |
| `/pixbuf/gif/nul-comment` | PASS |
| `/pixbuf/gif/invalid-ascii-comment` | PASS |
| `/pixbuf/gif/invalid-utf8-comment` | PASS |
| `/pixbuf/gif/plain-text` | PASS |
| `/pixbuf/gif/xmp-data` | PASS |
| `/pixbuf/gif/xmp-data-empty` | PASS |
| `/pixbuf/gif/icc-color-profile` | PASS |
| `/pixbuf/gif/icc-color-profile-empty` | PASS |
| `/pixbuf/gif/unknown-application-extension` | PASS |
| `/pixbuf/gif/nul-application-extension` | PASS |
| `/pixbuf/gif/gif87a` | PASS |
| `/pixbuf/gif/gif87a-animation` | PASS |

<a id="on-10"></a>

## 10. pixbuf-icc.test · 4 passed

Handle embedded color profiles.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S784e032ce90f540407e678843bda5535
1..4
# Start of pixbuf tests
# Start of icc tests
ok 1 /pixbuf/icc/png
ok 2 /pixbuf/icc/jpeg
# Start of png tests
ok 3 /pixbuf/icc/png/incremental
# End of png tests
# Start of jpeg tests
ok 4 /pixbuf/icc/jpeg/incremental
# End of jpeg tests
# End of icc tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/icc/png` | PASS |
| `/pixbuf/icc/jpeg` | PASS |
| `/pixbuf/icc/png/incremental` | PASS |
| `/pixbuf/icc/jpeg/incremental` | PASS |

<a id="on-11"></a>

## 11. pixbuf-icon-serialize.test · 1 passed

Serialize icon data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sb2c512f9c844b30f6f6102e2420bbdbf
1..1
# Start of pixbuf tests
# Start of icon tests
ok 1 /pixbuf/icon/serialize
# End of icon tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/icon/serialize` | PASS |

<a id="on-12"></a>

## 12. pixbuf-jpeg.test · 4 passed

Decode JPEG data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sad462af7e77dcc26f3fa8a3df300dd5f
1..4
# Start of pixbuf tests
# Start of jpeg tests
ok 1 /pixbuf/jpeg/inverted_cmyk_jpeg
ok 2 /pixbuf/jpeg/bug775218
ok 3 /pixbuf/jpeg/at_size
ok 4 /pixbuf/jpeg/issue70
# End of jpeg tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/jpeg/inverted_cmyk_jpeg` | PASS |
| `/pixbuf/jpeg/bug775218` | PASS |
| `/pixbuf/jpeg/at_size` | PASS |
| `/pixbuf/jpeg/issue70` | PASS |

<a id="on-13"></a>

## 13. pixbuf-pixdata.test · 4 passed

Handle serialized pixel data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S215d17283b9fb9a204841b93049c4e75
1..4
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/pixdata
# Start of pixdata tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 34200
# GdkPixbuf-DEBUG: 	Copy pixels == false
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding rle
# GdkPixbuf-DEBUG: 	Dimensions: 89 x 96
# GdkPixbuf-DEBUG: 	Rowstride: 356, Length: 8406
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 2 /pixbuf/pixdata/success
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 3 /pixbuf/pixdata/bug775693
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == true
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 4144
# GdkPixbuf-DEBUG: 	Rowstride: 256, Length: 80
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 4 /pixbuf/pixdata/bug775229
# End of pixdata tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/pixdata` | PASS |
| `/pixbuf/pixdata/success` | PASS |
| `/pixbuf/pixdata/bug775693` | PASS |
| `/pixbuf/pixdata/bug775229` | PASS |

<a id="on-14"></a>

## 14. pixbuf-randomly-modified.test · 67 passed

Read modified image data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sa0c2a74c78537c1ab1e783043d460afd
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# Modified image is written to pixbuf-randomly-modified-image
1..67
# Start of pixbuf tests
# Start of randomly-modified tests
ok 1 /pixbuf/randomly-modified/bad-header.ico
ok 2 /pixbuf/randomly-modified/bmp-line-overflow.bmp
ok 3 /pixbuf/randomly-modified/bug775232.pnm
ok 4 /pixbuf/randomly-modified/bug775242.bmp
ok 5 /pixbuf/randomly-modified/bug775648.qtif
ok 6 /pixbuf/randomly-modified/bug775697.jpg
ok 7 /pixbuf/randomly-modified/bug776040.ico
ok 8 /pixbuf/randomly-modified/crash.ico
ok 9 /pixbuf/randomly-modified/decodecolormap.bmp
ok 10 /pixbuf/randomly-modified/invalid.1.xpm
ok 11 /pixbuf/randomly-modified/invalid.2.ico
ok 12 /pixbuf/randomly-modified/invalid.4.ppm
ok 13 /pixbuf/randomly-modified/valid.1.bmp
ok 14 /pixbuf/randomly-modified/valid.1.gif
ok 15 /pixbuf/randomly-modified/valid.1.jpeg
ok 16 /pixbuf/randomly-modified/valid.1.png
ok 17 /pixbuf/randomly-modified/valid.1.ppm
ok 18 /pixbuf/randomly-modified/valid.1.tga
ok 19 /pixbuf/randomly-modified/valid.1.tiff
ok 20 /pixbuf/randomly-modified/valid.1.xbm
ok 21 /pixbuf/randomly-modified/valid.1.xpm
ok 22 /pixbuf/randomly-modified/valid.2.jpeg
# slow test /pixbuf/randomly-modified/valid.2.jpeg executed in 1.10 secs
ok 23 /pixbuf/randomly-modified/valid.2.ppm
ok 24 /pixbuf/randomly-modified/valid.2.tga
ok 25 /pixbuf/randomly-modified/valid.3.ppm
ok 26 /pixbuf/randomly-modified/valid.4.ppm
# Start of fail tests
ok 27 /pixbuf/randomly-modified/fail/CVE-2017-2862.jpg
ok 28 /pixbuf/randomly-modified/fail/CVE-2022-48622.ani
ok 29 /pixbuf/randomly-modified/fail/DoS.tga
ok 30 /pixbuf/randomly-modified/fail/androstanRezeptor.tga
ok 31 /pixbuf/randomly-modified/fail/bug776694.bmp
ok 32 /pixbuf/randomly-modified/fail/bug777315.bmp
ok 33 /pixbuf/randomly-modified/fail/bug778204.ico
ok 34 /pixbuf/randomly-modified/fail/bug778584.gif
ok 35 /pixbuf/randomly-modified/fail/bug779012.ico
ok 36 /pixbuf/randomly-modified/fail/bug779016-infinite.icns
ok 37 /pixbuf/randomly-modified/fail/bug780269.tif
ok 38 /pixbuf/randomly-modified/fail/bug784903-overflow-dimensions.tiff
ok 39 /pixbuf/randomly-modified/fail/bug785973.gif.disabled
ok 40 /pixbuf/randomly-modified/fail/bug793470-crasher.png
ok 41 /pixbuf/randomly-modified/fail/colormap-image-without-colormap.tga
ok 42 /pixbuf/randomly-modified/fail/empty-file.tga
ok 43 /pixbuf/randomly-modified/fail/hang_114.gif
ok 44 /pixbuf/randomly-modified/fail/invalid.1.bmp
ok 45 /pixbuf/randomly-modified/fail/invalid.1.gif
ok 46 /pixbuf/randomly-modified/fail/invalid.1.ico
ok 47 /pixbuf/randomly-modified/fail/invalid.1.png
ok 48 /pixbuf/randomly-modified/fail/invalid.1.ppm
ok 49 /pixbuf/randomly-modified/fail/invalid.2.gif.disabled
ok 50 /pixbuf/randomly-modified/fail/invalid.2.png
ok 51 /pixbuf/randomly-modified/fail/invalid.2.ppm
ok 52 /pixbuf/randomly-modified/fail/invalid.3.gif.disabled
ok 53 /pixbuf/randomly-modified/fail/invalid.3.ico
ok 54 /pixbuf/randomly-modified/fail/invalid.3.png
ok 55 /pixbuf/randomly-modified/fail/invalid.3.ppm
ok 56 /pixbuf/randomly-modified/fail/invalid.4.gif
ok 57 /pixbuf/randomly-modified/fail/invalid.4.png
ok 58 /pixbuf/randomly-modified/fail/invalid.5.ppm
ok 59 /pixbuf/randomly-modified/fail/invalid.6.ppm
ok 60 /pixbuf/randomly-modified/fail/invalid.7.ppm
ok 61 /pixbuf/randomly-modified/fail/invalid.8.ppm
ok 62 /pixbuf/randomly-modified/fail/issue-95-too-narrow.xpm
ok 63 /pixbuf/randomly-modified/fail/issue-95-too-short.xpm
ok 64 /pixbuf/randomly-modified/fail/issue-95.xpm
ok 65 /pixbuf/randomly-modified/fail/overflow-codes-max.gif
ok 66 /pixbuf/randomly-modified/fail/overflow-codes.gif
ok 67 /pixbuf/randomly-modified/fail/overflow.tga
# End of fail tests
# End of randomly-modified tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/randomly-modified/bad-header.ico` | PASS |
| `/pixbuf/randomly-modified/bmp-line-overflow.bmp` | PASS |
| `/pixbuf/randomly-modified/bug775232.pnm` | PASS |
| `/pixbuf/randomly-modified/bug775242.bmp` | PASS |
| `/pixbuf/randomly-modified/bug775648.qtif` | PASS |
| `/pixbuf/randomly-modified/bug775697.jpg` | PASS |
| `/pixbuf/randomly-modified/bug776040.ico` | PASS |
| `/pixbuf/randomly-modified/crash.ico` | PASS |
| `/pixbuf/randomly-modified/decodecolormap.bmp` | PASS |
| `/pixbuf/randomly-modified/invalid.1.xpm` | PASS |
| `/pixbuf/randomly-modified/invalid.2.ico` | PASS |
| `/pixbuf/randomly-modified/invalid.4.ppm` | PASS |
| `/pixbuf/randomly-modified/valid.1.bmp` | PASS |
| `/pixbuf/randomly-modified/valid.1.gif` | PASS |
| `/pixbuf/randomly-modified/valid.1.jpeg` | PASS |
| `/pixbuf/randomly-modified/valid.1.png` | PASS |
| `/pixbuf/randomly-modified/valid.1.ppm` | PASS |
| `/pixbuf/randomly-modified/valid.1.tga` | PASS |
| `/pixbuf/randomly-modified/valid.1.tiff` | PASS |
| `/pixbuf/randomly-modified/valid.1.xbm` | PASS |
| `/pixbuf/randomly-modified/valid.1.xpm` | PASS |
| `/pixbuf/randomly-modified/valid.2.jpeg` | PASS |
| `/pixbuf/randomly-modified/valid.2.ppm` | PASS |
| `/pixbuf/randomly-modified/valid.2.tga` | PASS |
| `/pixbuf/randomly-modified/valid.3.ppm` | PASS |
| `/pixbuf/randomly-modified/valid.4.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/CVE-2017-2862.jpg` | PASS |
| `/pixbuf/randomly-modified/fail/CVE-2022-48622.ani` | PASS |
| `/pixbuf/randomly-modified/fail/DoS.tga` | PASS |
| `/pixbuf/randomly-modified/fail/androstanRezeptor.tga` | PASS |
| `/pixbuf/randomly-modified/fail/bug776694.bmp` | PASS |
| `/pixbuf/randomly-modified/fail/bug777315.bmp` | PASS |
| `/pixbuf/randomly-modified/fail/bug778204.ico` | PASS |
| `/pixbuf/randomly-modified/fail/bug778584.gif` | PASS |
| `/pixbuf/randomly-modified/fail/bug779012.ico` | PASS |
| `/pixbuf/randomly-modified/fail/bug779016-infinite.icns` | PASS |
| `/pixbuf/randomly-modified/fail/bug780269.tif` | PASS |
| `/pixbuf/randomly-modified/fail/bug784903-overflow-dimensions.tiff` | PASS |
| `/pixbuf/randomly-modified/fail/bug785973.gif.disabled` | PASS |
| `/pixbuf/randomly-modified/fail/bug793470-crasher.png` | PASS |
| `/pixbuf/randomly-modified/fail/colormap-image-without-colormap.tga` | PASS |
| `/pixbuf/randomly-modified/fail/empty-file.tga` | PASS |
| `/pixbuf/randomly-modified/fail/hang_114.gif` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.1.bmp` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.1.gif` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.1.ico` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.1.png` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.1.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.2.gif.disabled` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.2.png` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.2.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.3.gif.disabled` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.3.ico` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.3.png` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.3.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.4.gif` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.4.png` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.5.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.6.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.7.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/invalid.8.ppm` | PASS |
| `/pixbuf/randomly-modified/fail/issue-95-too-narrow.xpm` | PASS |
| `/pixbuf/randomly-modified/fail/issue-95-too-short.xpm` | PASS |
| `/pixbuf/randomly-modified/fail/issue-95.xpm` | PASS |
| `/pixbuf/randomly-modified/fail/overflow-codes-max.gif` | PASS |
| `/pixbuf/randomly-modified/fail/overflow-codes.gif` | PASS |
| `/pixbuf/randomly-modified/fail/overflow.tga` | PASS |

<a id="on-15"></a>

## 15. pixbuf-readonly-to-mutable.test · 2 passed

Obtain writable pixels from read-only data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sbc8c46136fe457c3626d2de20af37bbf
1..2
# Start of pixbuf tests
# Start of readonly tests
ok 1 /pixbuf/readonly/mutate
ok 2 /pixbuf/readonly/readpixelbytes
# End of readonly tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/readonly/mutate` | PASS |
| `/pixbuf/readonly/readpixelbytes` | PASS |

<a id="on-16"></a>

## 16. pixbuf-reftest.test · 52 cases · 40 passed, 12 skipped

Compare decoded images with references.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sa3a81e35bbf676a2b4c85673a7ec08aa
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..52
# Start of pixbuf tests
# Start of reftest tests
ok 1 /pixbuf/reftest/bug696331.png.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/bug785447.ico'
ok 2 /pixbuf/reftest/bug785447.ico
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/cat.jpg'
ok 3 /pixbuf/reftest/cat.jpg
ok 4 /pixbuf/reftest/colormap-too-small.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/mandatory-bitmasks.bmp'
ok 5 /pixbuf/reftest/mandatory-bitmasks.bmp
ok 6 /pixbuf/reftest/rle-too-many-pixels-2.tga.disabled # SKIP format not supported
ok 7 /pixbuf/reftest/rle-too-many-pixels.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/squares.ico'
ok 8 /pixbuf/reftest/squares.ico
# Start of tga tests
ok 9 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-left.tga.disabled # SKIP format not supported
ok 10 /pixbuf/reftest/tga/gtk-logo-16bpp-bottom-right.tga.disabled # SKIP format not supported
ok 11 /pixbuf/reftest/tga/gtk-logo-16bpp-top-left.tga.disabled # SKIP format not supported
ok 12 /pixbuf/reftest/tga/gtk-logo-16bpp-top-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-left.tga'
ok 13 /pixbuf/reftest/tga/gtk-logo-24bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-bottom-right.tga'
ok 14 /pixbuf/reftest/tga/gtk-logo-24bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-left.tga'
ok 15 /pixbuf/reftest/tga/gtk-logo-24bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-24bpp-top-right.tga'
ok 16 /pixbuf/reftest/tga/gtk-logo-24bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-left.tga'
ok 17 /pixbuf/reftest/tga/gtk-logo-32bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-bottom-right.tga'
ok 18 /pixbuf/reftest/tga/gtk-logo-32bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-left.tga'
ok 19 /pixbuf/reftest/tga/gtk-logo-32bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-32bpp-top-right.tga'
ok 20 /pixbuf/reftest/tga/gtk-logo-32bpp-top-right.tga
ok 21 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 22 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-left.tga'
ok 23 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-8bpp-top-right.tga'
ok 24 /pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-right.tga
ok 25 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled # SKIP format not supported
ok 26 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled # SKIP format not supported
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-left.tga'
ok 27 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-cmap-rle-8bpp-top-right.tga'
ok 28 /pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-left.tga'
ok 29 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-bottom-right.tga'
ok 30 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-left.tga'
ok 31 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-16bpp-top-right.tga'
ok 32 /pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-left.tga'
ok 33 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-bottom-right.tga'
ok 34 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-left.tga'
ok 35 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-8bpp-top-right.tga'
ok 36 /pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga'
ok 37 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga'
ok 38 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-left.tga'
ok 39 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-16bpp-top-right.tga'
ok 40 /pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga'
ok 41 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga'
ok 42 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-left.tga'
ok 43 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-gray-rle-8bpp-top-right.tga'
ok 44 /pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-left.tga'
ok 45 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-bottom-right.tga'
ok 46 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-left.tga'
ok 47 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-24bpp-top-right.tga'
ok 48 /pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-left.tga'
ok 49 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-bottom-right.tga'
ok 50 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-right.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-left.tga'
ok 51 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-left.tga
# Loading ref file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga.ref.png' for test file '/usr/libexec/installed-tests/gdk-pixbuf/test-images/reftests/tga/gtk-logo-rle-32bpp-top-right.tga'
ok 52 /pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-right.tga
# End of tga tests
# End of reftest tests
# End of pixbuf tests
```

</details>

The runner skipped 12 reference images because their formats were unsupported.

| Case | Result |
|---|---|
| `/pixbuf/reftest/bug696331.png.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/bug785447.ico` | PASS |
| `/pixbuf/reftest/cat.jpg` | PASS |
| `/pixbuf/reftest/colormap-too-small.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/mandatory-bitmasks.bmp` | PASS |
| `/pixbuf/reftest/rle-too-many-pixels-2.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/rle-too-many-pixels.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/squares.ico` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-16bpp-bottom-left.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-16bpp-bottom-right.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-16bpp-top-left.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-16bpp-top-right.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-24bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-24bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-24bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-24bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-32bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-32bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-32bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-32bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled` | SKIP · format not supported |
| `/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-right.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-left.tga` | PASS |
| `/pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-right.tga` | PASS |

<a id="on-17"></a>

## 17. pixbuf-resource.test · 2 passed

Load images from resources.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S40c0e3e83595f33150e8033cb7ba20d1
1..2
# Start of pixbuf tests
# GdkPixbuf-DEBUG: gdk_pixbuf_from_pixdata() called on:
# GdkPixbuf-DEBUG: 	Encoding raw
# GdkPixbuf-DEBUG: 	Dimensions: 48 x 48
# GdkPixbuf-DEBUG: 	Rowstride: 192, Length: 9240
# GdkPixbuf-DEBUG: 	Copy pixels == false
ok 1 /pixbuf/resource
# Start of resource tests
ok 2 /pixbuf/resource/at-scale
# End of resource tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/resource` | PASS |
| `/pixbuf/resource/at-scale` | PASS |

<a id="on-18"></a>

## 18. pixbuf-save.test · 3 passed

Write image data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S64b6d029ca08e91bd1fbc007ba8487e7
1..3
# Start of pixbuf tests
# Start of save tests
ok 1 /pixbuf/save/roundtrip
ok 2 /pixbuf/save/options
ok 3 /pixbuf/save/ico
# End of save tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/save/roundtrip` | PASS |
| `/pixbuf/save/options` | PASS |
| `/pixbuf/save/ico` | PASS |

<a id="on-19"></a>

## 19. pixbuf-scale-two-step.test · 9 passed

Resize images in two passes.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S28efdeb86f5f6c39bc1c7b3c708c65ec
1..9
# Start of pixbuf tests
# Start of scale tests
# Start of two-step tests
ok 1 /pixbuf/scale/two-step/tiles
ok 2 /pixbuf/scale/two-step/bilinear
ok 3 /pixbuf/scale/two-step/hyper
# Start of offset tests
ok 4 /pixbuf/scale/two-step/offset/tiles
ok 5 /pixbuf/scale/two-step/offset/bilinear
ok 6 /pixbuf/scale/two-step/offset/hyper
# End of offset tests
# Start of dest tests
ok 7 /pixbuf/scale/two-step/dest/tiles
ok 8 /pixbuf/scale/two-step/dest/bilinear
ok 9 /pixbuf/scale/two-step/dest/hyper
# End of dest tests
# End of two-step tests
# End of scale tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/scale/two-step/tiles` | PASS |
| `/pixbuf/scale/two-step/bilinear` | PASS |
| `/pixbuf/scale/two-step/hyper` | PASS |
| `/pixbuf/scale/two-step/offset/tiles` | PASS |
| `/pixbuf/scale/two-step/offset/bilinear` | PASS |
| `/pixbuf/scale/two-step/offset/hyper` | PASS |
| `/pixbuf/scale/two-step/dest/tiles` | PASS |
| `/pixbuf/scale/two-step/dest/bilinear` | PASS |
| `/pixbuf/scale/two-step/dest/hyper` | PASS |

<a id="on-20"></a>

## 20. pixbuf-scale.test · 18 passed

Scale pixel data.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S9f0034cab38578c2f206a6c00e6b4d3c
1..18
# Start of pixbuf tests
# Start of scale tests
ok 1 /pixbuf/scale/png
ok 2 /pixbuf/scale/bmp
ok 3 /pixbuf/scale/gif
ok 4 /pixbuf/scale/jpeg
ok 5 /pixbuf/scale/tga
ok 6 /pixbuf/scale/xpm
ok 7 /pixbuf/scale/xbm
# Start of halve-checkerboard tests
ok 8 /pixbuf/scale/halve-checkerboard/nearest
ok 9 /pixbuf/scale/halve-checkerboard/tiles
ok 10 /pixbuf/scale/halve-checkerboard/bilinear
ok 11 /pixbuf/scale/halve-checkerboard/hyper
# End of halve-checkerboard tests
# Start of offset tests
ok 12 /pixbuf/scale/offset/nearest
ok 13 /pixbuf/scale/offset/tiles
ok 14 /pixbuf/scale/offset/bilinear
ok 15 /pixbuf/scale/offset/hyper
# End of offset tests
# Start of dest tests
ok 16 /pixbuf/scale/dest/nearest
ok 17 /pixbuf/scale/dest/tiles
ok 18 /pixbuf/scale/dest/bilinear
# End of dest tests
# End of scale tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/scale/png` | PASS |
| `/pixbuf/scale/bmp` | PASS |
| `/pixbuf/scale/gif` | PASS |
| `/pixbuf/scale/jpeg` | PASS |
| `/pixbuf/scale/tga` | PASS |
| `/pixbuf/scale/xpm` | PASS |
| `/pixbuf/scale/xbm` | PASS |
| `/pixbuf/scale/halve-checkerboard/nearest` | PASS |
| `/pixbuf/scale/halve-checkerboard/tiles` | PASS |
| `/pixbuf/scale/halve-checkerboard/bilinear` | PASS |
| `/pixbuf/scale/halve-checkerboard/hyper` | PASS |
| `/pixbuf/scale/offset/nearest` | PASS |
| `/pixbuf/scale/offset/tiles` | PASS |
| `/pixbuf/scale/offset/bilinear` | PASS |
| `/pixbuf/scale/offset/hyper` | PASS |
| `/pixbuf/scale/dest/nearest` | PASS |
| `/pixbuf/scale/dest/tiles` | PASS |
| `/pixbuf/scale/dest/bilinear` | PASS |

<a id="on-21"></a>

## 21. pixbuf-short-gif-write.test · 2 passed

Process short GIF writes.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S1485944326de635cf0f2efa8ce256ccb
1..2
# Start of animation tests
ok 1 /animation/short_gif_write
ok 2 /animation/load_first_frame
# End of animation tests
```

</details>

| Case | Result |
|---|---|
| `/animation/short_gif_write` | PASS |
| `/animation/load_first_frame` | PASS |

<a id="on-22"></a>

## 22. pixbuf-stream.test · 4 passed

Read images through streams.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S2e9781f7d80de1df124af5d612980ad9
1..4
# Start of pixbuf tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /pixbuf/stream
# Start of stream tests
ok 2 /pixbuf/stream/async
ok 3 /pixbuf/stream/scale
# Start of scale tests
ok 4 /pixbuf/stream/scale/async
# End of scale tests
# End of stream tests
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/stream` | PASS |
| `/pixbuf/stream/async` | PASS |
| `/pixbuf/stream/scale` | PASS |
| `/pixbuf/stream/scale/async` | PASS |

<a id="on-23"></a>

## 23. pixbuf-threads.test · 1 passed

Exercise concurrent image operations.

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sf1732231c364e301c1b97f637b69db1f
1..1
# Start of pixbuf tests
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.png
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.gif
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.bmp
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.2.jpeg
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tga
# reading /usr/libexec/installed-tests/gdk-pixbuf/test-images/randomly-modified/valid.1.tiff
ok 1 /pixbuf/threads
# End of pixbuf tests
```

</details>

| Case | Result |
|---|---|
| `/pixbuf/threads` | PASS |
