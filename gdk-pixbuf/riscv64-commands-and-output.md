# gdk-pixbuf 2.44.8 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/gdk-pixbuf)

Decode images and animations and check transformations, metadata and malformed inputs.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/gdk-pixbuf/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/gdk-pixbuf/_log?nostream=1) | PASS | present | PASS | 23 entries (23 passed) · 343 cases (319 passed, 24 skipped) |

Each architecture skipped 24 unsupported-format cases.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 23, fail 0.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/gdk-pixbuf/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 23, fail 0.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/gdk-pixbuf/appendix.md)

### Installed tests · ON

23 of 23 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>animation.test</code>](#on-1) | PASS | 2 | 2 passed | Decode animation frames |
| [<code>cve-2015-4491.test</code>](#on-2) | PASS | 4 | 4 passed | Check the image-decoder regression |
| [<code>pixbuf-area-updated.test</code>](#on-3) | PASS | 4 | 4 passed | Track updated image regions |
| [<code>pixbuf-composite.test</code>](#on-4) | PASS | 2 | 2 passed | Blend pixels into a destination image |
| [<code>pixbuf-construction.test</code>](#on-5) | PASS | 3 | 3 passed | Create pixel buffers |
| [<code>pixbuf-dpi.test</code>](#on-6) | PASS | 6 | 6 passed | Read or preserve resolution metadata |
| [<code>pixbuf-fail.test</code>](#on-7) | PASS | 82 | 70 passed, 12 skipped | Handle malformed images and size limits |
| [<code>pixbuf-gif-circular-table.test</code>](#on-8) | PASS | 1 | 1 passed | Handle circular GIF table references |
| [<code>pixbuf-gif.test</code>](#on-9) | PASS | 66 | 66 passed | Decode GIF data |
| [<code>pixbuf-icc.test</code>](#on-10) | PASS | 4 | 4 passed | Handle embedded color profiles |
| [<code>pixbuf-icon-serialize.test</code>](#on-11) | PASS | 1 | 1 passed | Serialize icon data |
| [<code>pixbuf-jpeg.test</code>](#on-12) | PASS | 4 | 4 passed | Decode JPEG data |
| [<code>pixbuf-pixdata.test</code>](#on-13) | PASS | 4 | 4 passed | Handle serialized pixel data |
| [<code>pixbuf-randomly-modified.test</code>](#on-14) | PASS | 67 | 67 passed | Read modified image data |
| [<code>pixbuf-readonly-to-mutable.test</code>](#on-15) | PASS | 2 | 2 passed | Obtain writable pixels from read-only data |
| [<code>pixbuf-reftest.test</code>](#on-16) | PASS | 52 | 40 passed, 12 skipped | Compare decoded images with references |
| [<code>pixbuf-resource.test</code>](#on-17) | PASS | 2 | 2 passed | Load images from resources |
| [<code>pixbuf-save.test</code>](#on-18) | PASS | 3 | 3 passed | Write image data |
| [<code>pixbuf-scale-two-step.test</code>](#on-19) | PASS | 9 | 9 passed | Resize images in two passes |
| [<code>pixbuf-scale.test</code>](#on-20) | PASS | 18 | 18 passed | Scale pixel data |
| [<code>pixbuf-short-gif-write.test</code>](#on-21) | PASS | 2 | 2 passed | Process short GIF writes |
| [<code>pixbuf-stream.test</code>](#on-22) | PASS | 4 | 4 passed | Read images through streams |
| [<code>pixbuf-threads.test</code>](#on-23) | PASS | 1 | 1 passed | Exercise concurrent image operations |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. animation.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/animation
```


| Case | Result |
|---|---|
| <code>/animation/gif</code> | PASS |
| <code>/animation/ani</code> | PASS |

<a id="on-2"></a>

### 2. cve-2015-4491.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/cve-2015-4491
```


| Case | Result |
|---|---|
| <code>/pixbuf/cve-2015-4491/original</code> | PASS |
| <code>/pixbuf/cve-2015-4491/scale-overflow</code> | PASS |
| <code>/pixbuf/cve-2015-4491/scale-x-overflow</code> | PASS |
| <code>/pixbuf/cve-2015-4491/scale-y-overflow</code> | PASS |

<a id="on-3"></a>

### 3. pixbuf-area-updated.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-area-updated
```


| Case | Result |
|---|---|
| <code>/pixbuf/area-updated/ico</code> | PASS |
| <code>/pixbuf/area-updated/gif</code> | PASS |
| <code>/pixbuf/area-updated/gif2</code> | PASS |
| <code>/pixbuf/area-updated/gif3</code> | PASS |

<a id="on-4"></a>

### 4. pixbuf-composite.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-composite
```


| Case | Result |
|---|---|
| <code>/pixbuf/composite1</code> | PASS |
| <code>/pixbuf/composite2</code> | PASS |

<a id="on-5"></a>

### 5. pixbuf-construction.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-construction
```


| Case | Result |
|---|---|
| <code>/pixbuf/construction/no_construct_properties</code> | PASS |
| <code>/pixbuf/construction/pixels</code> | PASS |
| <code>/pixbuf/construction/bytes</code> | PASS |

<a id="on-6"></a>

### 6. pixbuf-dpi.test

**PASS** · exit 0 · 6 TAP results · 6 passed · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-dpi
```


| Case | Result |
|---|---|
| <code>/pixbuf/dpi/png</code> | PASS |
| <code>/pixbuf/dpi/png-incremental</code> | PASS |
| <code>/pixbuf/dpi/jpeg</code> | PASS |
| <code>/pixbuf/dpi/jpeg-incremental</code> | PASS |
| <code>/pixbuf/dpi/tiff</code> | PASS |
| <code>/pixbuf/dpi/tiff-incremental</code> | PASS |

<a id="on-7"></a>

### 7. pixbuf-fail.test

**PASS** · exit 0 · 82 TAP results · 70 passed, 12 skipped · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-fail
```

The runner skipped 12 malformed image inputs because their formats were unsupported.


Case results · [1–82](cases/riscv64-on-7-1.md)

<a id="on-8"></a>

### 8. pixbuf-gif-circular-table.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif-circular-table
```


| Case | Result |
|---|---|
| <code>/pixbuf/gif/circular-table</code> | PASS |

<a id="on-9"></a>

### 9. pixbuf-gif.test

**PASS** · exit 0 · 66 TAP results · 66 passed · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-gif
```


Case results · [1–66](cases/riscv64-on-9-1.md)

<a id="on-10"></a>

### 10. pixbuf-icc.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icc
```


| Case | Result |
|---|---|
| <code>/pixbuf/icc/png</code> | PASS |
| <code>/pixbuf/icc/jpeg</code> | PASS |
| <code>/pixbuf/icc/png/incremental</code> | PASS |
| <code>/pixbuf/icc/jpeg/incremental</code> | PASS |

<a id="on-11"></a>

### 11. pixbuf-icon-serialize.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-icon-serialize
```


| Case | Result |
|---|---|
| <code>/pixbuf/icon/serialize</code> | PASS |

<a id="on-12"></a>

### 12. pixbuf-jpeg.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-jpeg
```


| Case | Result |
|---|---|
| <code>/pixbuf/jpeg/inverted_cmyk_jpeg</code> | PASS |
| <code>/pixbuf/jpeg/bug775218</code> | PASS |
| <code>/pixbuf/jpeg/at_size</code> | PASS |
| <code>/pixbuf/jpeg/issue70</code> | PASS |

<a id="on-13"></a>

### 13. pixbuf-pixdata.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-pixdata
```


| Case | Result |
|---|---|
| <code>/pixbuf/pixdata</code> | PASS |
| <code>/pixbuf/pixdata/success</code> | PASS |
| <code>/pixbuf/pixdata/bug775693</code> | PASS |
| <code>/pixbuf/pixdata/bug775229</code> | PASS |

<a id="on-14"></a>

### 14. pixbuf-randomly-modified.test

**PASS** · exit 0 · 67 TAP results · 67 passed · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-randomly-modified
```


Case results · [1–67](cases/riscv64-on-14-1.md)

<a id="on-15"></a>

### 15. pixbuf-readonly-to-mutable.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-readonly-to-mutable
```


| Case | Result |
|---|---|
| <code>/pixbuf/readonly/mutate</code> | PASS |
| <code>/pixbuf/readonly/readpixelbytes</code> | PASS |

<a id="on-16"></a>

### 16. pixbuf-reftest.test

**PASS** · exit 0 · 52 TAP results · 40 passed, 12 skipped · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-reftest
```

The runner skipped 12 reference images because their formats were unsupported.


| Case | Result |
|---|---|
| <code>/pixbuf/reftest/bug696331.png.disabled</code> | SKIP |
| <code>/pixbuf/reftest/bug785447.ico</code> | PASS |
| <code>/pixbuf/reftest/cat.jpg</code> | PASS |
| <code>/pixbuf/reftest/colormap-too-small.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/mandatory-bitmasks.bmp</code> | PASS |
| <code>/pixbuf/reftest/rle-too-many-pixels-2.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/rle-too-many-pixels.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/squares.ico</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-16bpp-bottom-left.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-16bpp-bottom-right.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-16bpp-top-left.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-16bpp-top-right.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-24bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-24bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-24bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-24bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-32bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-32bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-32bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-32bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-left.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-bottom-right.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-8bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-left.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-bottom-right.tga.disabled</code> | SKIP |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-cmap-rle-8bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-16bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-16bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-8bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-8bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-16bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-gray-rle-8bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-24bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-24bpp-top-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-32bpp-bottom-right.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-left.tga</code> | PASS |
| <code>/pixbuf/reftest/tga/gtk-logo-rle-32bpp-top-right.tga</code> | PASS |

<a id="on-17"></a>

### 17. pixbuf-resource.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00016.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-resource
```


| Case | Result |
|---|---|
| <code>/pixbuf/resource</code> | PASS |
| <code>/pixbuf/resource/at-scale</code> | PASS |

<a id="on-18"></a>

### 18. pixbuf-save.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-save
```


| Case | Result |
|---|---|
| <code>/pixbuf/save/roundtrip</code> | PASS |
| <code>/pixbuf/save/options</code> | PASS |
| <code>/pixbuf/save/ico</code> | PASS |

<a id="on-19"></a>

### 19. pixbuf-scale-two-step.test

**PASS** · exit 0 · 9 TAP results · 9 passed · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale-two-step
```


| Case | Result |
|---|---|
| <code>/pixbuf/scale/two-step/tiles</code> | PASS |
| <code>/pixbuf/scale/two-step/bilinear</code> | PASS |
| <code>/pixbuf/scale/two-step/hyper</code> | PASS |
| <code>/pixbuf/scale/two-step/offset/tiles</code> | PASS |
| <code>/pixbuf/scale/two-step/offset/bilinear</code> | PASS |
| <code>/pixbuf/scale/two-step/offset/hyper</code> | PASS |
| <code>/pixbuf/scale/two-step/dest/tiles</code> | PASS |
| <code>/pixbuf/scale/two-step/dest/bilinear</code> | PASS |
| <code>/pixbuf/scale/two-step/dest/hyper</code> | PASS |

<a id="on-20"></a>

### 20. pixbuf-scale.test

**PASS** · exit 0 · 18 TAP results · 18 passed · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-scale
```


| Case | Result |
|---|---|
| <code>/pixbuf/scale/png</code> | PASS |
| <code>/pixbuf/scale/bmp</code> | PASS |
| <code>/pixbuf/scale/gif</code> | PASS |
| <code>/pixbuf/scale/jpeg</code> | PASS |
| <code>/pixbuf/scale/tga</code> | PASS |
| <code>/pixbuf/scale/xpm</code> | PASS |
| <code>/pixbuf/scale/xbm</code> | PASS |
| <code>/pixbuf/scale/halve-checkerboard/nearest</code> | PASS |
| <code>/pixbuf/scale/halve-checkerboard/tiles</code> | PASS |
| <code>/pixbuf/scale/halve-checkerboard/bilinear</code> | PASS |
| <code>/pixbuf/scale/halve-checkerboard/hyper</code> | PASS |
| <code>/pixbuf/scale/offset/nearest</code> | PASS |
| <code>/pixbuf/scale/offset/tiles</code> | PASS |
| <code>/pixbuf/scale/offset/bilinear</code> | PASS |
| <code>/pixbuf/scale/offset/hyper</code> | PASS |
| <code>/pixbuf/scale/dest/nearest</code> | PASS |
| <code>/pixbuf/scale/dest/tiles</code> | PASS |
| <code>/pixbuf/scale/dest/bilinear</code> | PASS |

<a id="on-21"></a>

### 21. pixbuf-short-gif-write.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-short-gif-write
```


| Case | Result |
|---|---|
| <code>/animation/short_gif_write</code> | PASS |
| <code>/animation/load_first_frame</code> | PASS |

<a id="on-22"></a>

### 22. pixbuf-stream.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-stream
```


| Case | Result |
|---|---|
| <code>/pixbuf/stream</code> | PASS |
| <code>/pixbuf/stream/async</code> | PASS |
| <code>/pixbuf/stream/scale</code> | PASS |
| <code>/pixbuf/stream/scale/async</code> | PASS |

<a id="on-23"></a>

### 23. pixbuf-threads.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/libexec/installed-tests/gdk-pixbuf/pixbuf-threads
```


| Case | Result |
|---|---|
| <code>/pixbuf/threads</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gdk-pixbuf-2.44.8-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/gdk-pixbuf-tests-2.44.8-1.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gdk-pixbuf gdk-pixbuf-tests
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 1

```sh
rpm -V gdk-pixbuf gdk-pixbuf-tests
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgdk_pixbuf-2.0.so.0'"'"'); print("library load OK")'
```

</details>
