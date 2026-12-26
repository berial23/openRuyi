# pipewire 1.5.84 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/pipewire)

Check audio conversion, graph processing, buffering and media benchmarks.

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/pipewire/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/pipewire/_log?nostream=1) | PASS | present | PASS | 59 entries (22 passed, 1 failed, 36 limited) |

The AEC benchmark could not load the WebRTC AEC library. Continuous examples and the stress tool need live media peers or a bounded workload.

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · ok 51, fail 0.

[Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201off.x86_64.rpm /bundle/rpms/pipewire-jack-1.5.84-3.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' pipewire pipewire-jack
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/pipewire --version
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · ok 51, fail 0.

[Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz)

### Installed tests · ON

23 of 59 entries invoked. Only entry results were reported.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>benchmark-fmt-ops.test</code>](#on-1) | PASS | — | — |
| [<code>benchmark-resample.test</code>](#on-2) | PASS | — | — |
| [<code>test-audioadapter.test</code>](#on-3) | PASS | — | — |
| [<code>test-audioconvert.test</code>](#on-4) | PASS | — | — |
| [<code>test-channelmix.test</code>](#on-5) | PASS | — | — |
| [<code>test-fmt-ops.test</code>](#on-6) | PASS | — | — |
| [<code>test-peaks.test</code>](#on-7) | PASS | — | — |
| [<code>test-resample-delay.test</code>](#on-8) | PASS | — | — |
| [<code>test-resample.test</code>](#on-9) | PASS | — | — |
| [<code>benchmark-mix-ops.test</code>](#on-10) | PASS | — | — |
| [<code>test-mix-ops.test</code>](#on-11) | PASS | — | — |
| [<code>test-mixer-ump-sort.test</code>](#on-12) | PASS | — | — |
| [<code>pw-test-cpp.test</code>](#on-13) | PASS | — | — |
| [<code>pw-test-endpoint.test</code>](#on-14) | PASS | — | — |
| [<code>pw-test-filter.test</code>](#on-15) | PASS | — | — |
| [<code>pw-test-interfaces.test</code>](#on-16) | PASS | — | — |
| [<code>pw-test-pipewire-alsa-stress.test</code>](#on-17) | BLOCKED | — | — |
| [<code>pw-test-protocol-native.test</code>](#on-18) | PASS | — | — |
| [<code>pw-test-security-context.test</code>](#on-19) | PASS | — | — |
| [<code>pw-test-stream.test</code>](#on-20) | PASS | — | — |
| [<code>spa-benchmark-aec.test</code>](#on-21) | FAIL | — | — |
| [<code>spa-benchmark-dict.test</code>](#on-22) | PASS | — | — |
| [<code>spa-benchmark-pod.test</code>](#on-23) | PASS | — | — |
| [<code>spa-stress-ringbuffer.test</code>](#on-24) | PASS | — | — |
| [<code>audio-capture</code>](#on-25) | BLOCKED | — | — |
| [<code>audio-dsp-filter</code>](#on-26) | BLOCKED | — | — |
| [<code>audio-dsp-sink</code>](#on-27) | BLOCKED | — | — |
| [<code>audio-dsp-sink2</code>](#on-28) | BLOCKED | — | — |
| [<code>audio-dsp-src</code>](#on-29) | BLOCKED | — | — |
| [<code>audio-src</code>](#on-30) | BLOCKED | — | — |
| [<code>audio-src-ring</code>](#on-31) | BLOCKED | — | — |
| [<code>audio-src-ring2</code>](#on-32) | BLOCKED | — | — |
| [<code>bluez-session</code>](#on-33) | BLOCKED | — | — |
| [<code>export-sink</code>](#on-34) | BLOCKED | — | — |
| [<code>export-source</code>](#on-35) | BLOCKED | — | — |
| [<code>export-spa</code>](#on-36) | BLOCKED | — | — |
| [<code>export-spa-device</code>](#on-37) | BLOCKED | — | — |
| [<code>gmain</code>](#on-38) | BLOCKED | — | — |
| [<code>internal</code>](#on-39) | BLOCKED | — | — |
| [<code>ump-source</code>](#on-40) | BLOCKED | — | — |
| [<code>video-dsp-play</code>](#on-41) | BLOCKED | — | — |
| [<code>local-v4l2</code>](#on-42) | BLOCKED | — | — |
| [<code>midi-src</code>](#on-43) | BLOCKED | — | — |
| [<code>adapter-control</code>](#on-44) | BLOCKED | — | — |
| [<code>example-control</code>](#on-45) | BLOCKED | — | — |
| [<code>local-v4l2</code>](#on-46) | BLOCKED | — | — |
| [<code>local-videotestsrc</code>](#on-47) | BLOCKED | — | — |
| [<code>video-dsp-play</code>](#on-48) | BLOCKED | — | — |
| [<code>video-dsp-src</code>](#on-49) | BLOCKED | — | — |
| [<code>video-play</code>](#on-50) | BLOCKED | — | — |
| [<code>video-play-fixate</code>](#on-51) | BLOCKED | — | — |
| [<code>video-play-pull</code>](#on-52) | BLOCKED | — | — |
| [<code>video-play-reneg</code>](#on-53) | BLOCKED | — | — |
| [<code>video-play-sync</code>](#on-54) | BLOCKED | — | — |
| [<code>video-src</code>](#on-55) | BLOCKED | — | — |
| [<code>video-src-alloc</code>](#on-56) | BLOCKED | — | — |
| [<code>video-src-fixate</code>](#on-57) | BLOCKED | — | — |
| [<code>video-src-reneg</code>](#on-58) | BLOCKED | — | — |
| [<code>video-src-sync</code>](#on-59) | BLOCKED | — | — |

<a id="on-1"></a>

### 1. benchmark-fmt-ops.test

**PASS** · exit 0 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops
```

<a id="on-2"></a>

### 2. benchmark-resample.test

**PASS** · exit 0 · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample
```

<a id="on-3"></a>

### 3. test-audioadapter.test

**PASS** · exit 0 · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter
```

<a id="on-4"></a>

### 4. test-audioconvert.test

**PASS** · exit 0 · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert
```

<a id="on-5"></a>

### 5. test-channelmix.test

**PASS** · exit 0 · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix
```

<a id="on-6"></a>

### 6. test-fmt-ops.test

**PASS** · exit 0 · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops
```

<a id="on-7"></a>

### 7. test-peaks.test

**PASS** · exit 0 · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks
```

<a id="on-8"></a>

### 8. test-resample-delay.test

**PASS** · exit 0 · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay
```

<a id="on-9"></a>

### 9. test-resample.test

**PASS** · exit 0 · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample
```

<a id="on-10"></a>

### 10. benchmark-mix-ops.test

**PASS** · exit 0 · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops
```

<a id="on-11"></a>

### 11. test-mix-ops.test

**PASS** · exit 0 · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops
```

<a id="on-12"></a>

### 12. test-mixer-ump-sort.test

**PASS** · exit 0 · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort
```

<a id="on-13"></a>

### 13. pw-test-cpp.test

**PASS** · exit 0 · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp
```

<a id="on-14"></a>

### 14. pw-test-endpoint.test

**PASS** · exit 0 · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint
```

<a id="on-15"></a>

### 15. pw-test-filter.test

**PASS** · exit 0 · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-filter
```

<a id="on-16"></a>

### 16. pw-test-interfaces.test

**PASS** · exit 0 · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces
```

<a id="on-17"></a>

### 17. pw-test-pipewire-alsa-stress.test

**BLOCKED** · not run

Installed path · <code>/usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test</code>

The upstream entry opens the PipeWire ALSA PCM in an unbounded 20-thread loop; a private capture graph and defined stress-duration/load oracle are required.

<a id="on-18"></a>

### 18. pw-test-protocol-native.test

**PASS** · exit 0 · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native
```

<a id="on-19"></a>

### 19. pw-test-security-context.test

**PASS** · exit 0 · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context
```

<a id="on-20"></a>

### 20. pw-test-stream.test

**PASS** · exit 0 · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-stream
```

<a id="on-21"></a>

### 21. spa-benchmark-aec.test

**FAIL** · exit 254 · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec
```

The WebRTC AEC plug-in could not be loaded.

<a id="on-22"></a>

### 22. spa-benchmark-dict.test

**PASS** · exit 0 · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict
```

<a id="on-23"></a>

### 23. spa-benchmark-pod.test

**PASS** · exit 0 · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod
```

<a id="on-24"></a>

### 24. spa-stress-ringbuffer.test

**PASS** · exit 0 · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer
```

<a id="on-25"></a>

### 25. audio-capture

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-26"></a>

### 26. audio-dsp-filter

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-27"></a>

### 27. audio-dsp-sink

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-28"></a>

### 28. audio-dsp-sink2

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-29"></a>

### 29. audio-dsp-src

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-30"></a>

### 30. audio-src

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-31"></a>

### 31. audio-src-ring

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-32"></a>

### 32. audio-src-ring2

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-33"></a>

### 33. bluez-session

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-34"></a>

### 34. export-sink

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-35"></a>

### 35. export-source

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-source</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-36"></a>

### 36. export-spa

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-37"></a>

### 37. export-spa-device

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-38"></a>

### 38. gmain

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/gmain</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-39"></a>

### 39. internal

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/internal</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-40"></a>

### 40. ump-source

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-41"></a>

### 41. video-dsp-play

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-42"></a>

### 42. local-v4l2

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-43"></a>

### 43. midi-src

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-44"></a>

### 44. adapter-control

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-45"></a>

### 45. example-control

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-46"></a>

### 46. local-v4l2

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-47"></a>

### 47. local-videotestsrc

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-48"></a>

### 48. video-dsp-play

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-49"></a>

### 49. video-dsp-src

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-50"></a>

### 50. video-play

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-51"></a>

### 51. video-play-fixate

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-52"></a>

### 52. video-play-pull

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-53"></a>

### 53. video-play-reneg

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-54"></a>

### 54. video-play-sync

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-55"></a>

### 55. video-src

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-56"></a>

### 56. video-src-alloc

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-57"></a>

### 57. video-src-fixate

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-58"></a>

### 58. video-src-reneg

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

<a id="on-59"></a>

### 59. video-src-sync

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync</code>

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/pipewire-jack-1.5.84-3.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' pipewire pipewire-jack
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V pipewire pipewire-jack
```

**smoke-0** · exit 0

```sh
/usr/bin/pipewire --version
```

</details>


<a id="command-1"></a><a id="command-10"></a><a id="command-11"></a><a id="command-12"></a><a id="command-13"></a><a id="command-14"></a><a id="command-15"></a><a id="command-16"></a><a id="command-17"></a><a id="command-18"></a><a id="command-19"></a><a id="command-2"></a><a id="command-20"></a><a id="command-21"></a><a id="command-22"></a><a id="command-23"></a><a id="command-3"></a><a id="command-4"></a><a id="command-5"></a><a id="command-6"></a><a id="command-7"></a><a id="command-8"></a><a id="command-9"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/pipewire/x86_64-commands-and-output.md). These historical records are excluded from the current counts.
