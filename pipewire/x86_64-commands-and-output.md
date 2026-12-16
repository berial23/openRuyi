# pipewire — x86_64 individual commands and output

[Return to the reviewer report](README.md#test-results).

## Final result coverage

Every one of the **59 installed entries** is included below. Recorded commands retain their arguments, exits and captured output. Entries not executed retain candidate commands and prerequisites, with an explicit absence of process output.

| Final result | Entries | Recorded process runs / output | Not executed / no process output |
|---|---:|---:|---:|
| Failed | 1 | 1 | 0 |
| Environment prerequisites missing | 36 | 0 | 36 |
| Passed | 22 | 22 | 0 |

<details>
<summary>Recorded test environment</summary>

| Environment | Recorded value |
|---|---|
| Architecture | x86_64 |
| Test container | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) |
| Platform | VMware20,1 |
| Kernel | 7.3.6-200.fc44.x86_64 |
| Podman | 5.8.9 |
| Firmware | VMW201.00V.21805430.B64.2305221830 |

</details>

This architecture log includes every installed entry: successful commands, upstream skips, failures, hardware-limited probes and commands not run because prerequisites were missing. Recorded output is retained when a process ran; entries not executed explicitly have no process output. No result is hidden behind numbered pages.

**59 installed entries:** 22 passed; 36 environment prerequisites missing; 1 failed.

Recorded process runs: **23** (including **0** prerequisite-limited probes); not executed: **36**.

Execution UID: **2000** unless an entry explicitly records another UID.

## Skipped, prerequisite-limited and failed entries

36 environment prerequisites missing; 1 failed.

### Executed commands with upstream skips or failures

Each record below shows its command, full arguments, raw exit and corresponding captured output.

<a id="command-20"></a>

<details open>
<summary>spa-benchmark-aec.test — FAIL (exit 254)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec&quot;}</code>

Cannot load aec/libspa-aec-webrtc.so: the original SPEC disables WebRTC AEC. The descriptor also omits the required recording/playback/output arguments.

**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec
```

**Output:**

```text
can't load /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: /usr/lib64/spa-0.2/aec/libspa-aec-webrtc.so: cannot open shared object file: No such file or directory
```

</details>

<details>
<summary>All prerequisite-limited and manual entries — commands, reasons and output status</summary>

### Not executed: missing prerequisites or manual scenarios

Every entry below was **not executed**. Its recorded candidate command (or suite-definition file) and missing prerequisites are retained. **Exit code: not applicable; output: no process output was produced.**

**1 entries — Environment prerequisites missing:** The upstream entry opens the PipeWire ALSA PCM in an unbounded 20-thread loop; a private capture graph and defined stress-duration/load oracle are required. Required setup: running private PipeWire server and capture graph; controlled stress duration or completed-workload oracle for the upstream infinite loop

| Candidate command and arguments — not executed |
|---|
| <code>/usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test</code><br><code>/usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-capture; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-dsp-filter; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-dsp-sink; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-dsp-sink2; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-dsp-src; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-src; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-src-ring; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for audio-src-ring2; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for bluez-session; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for export-sink; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for export-source; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-source</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for export-spa; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for export-spa-device; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for gmain; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/gmain</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for internal; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/internal</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for ump-source; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source</code> |

**2 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-dsp-play; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play</code> |
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play</code> |

**2 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for local-v4l2; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2</code> |
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for midi-src; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for adapter-control; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for example-control; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for local-videotestsrc; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-dsp-src; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-play; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-play-fixate; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-play-pull; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-play-reneg; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-play-sync; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-src; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-src-alloc; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-src-fixate; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-src-reneg; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg</code> |

**1 entries — Environment prerequisites missing:** Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. Required setup: running PipeWire/media session; matching media source/sink/graph peer for video-src-sync; audio/video output observation or graph assertions

| Candidate command and arguments — not executed |
|---|
| <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync</code> |

</details>

## Passed command records

The original successful command records and their output excerpts are retained below.

<a id="command-1"></a>

<details>
<summary>benchmark-fmt-ops.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops
```

**Output:**

```text
485436893    	test_16_to_16d                   c 	 samples 0, channels 1
515463917    	test_16_to_16d                   c 	 samples 0, channels 2
598802395    	test_16_to_16d                   c 	 samples 0, channels 4
598802395    	test_16_to_16d                   c 	 samples 0, channels 6
595238095    	test_16_to_16d                   c 	 samples 0, channels 8
598802395    	test_16_to_16d                   c 	 samples 0, channels 11
440528634    	test_16_to_16d                   c 	 samples 1, channels 1
373134328    	test_16_to_16d                   c 	 samples 1, channels 2
41135335     	test_u8d_f32d                    c 	 samples 64, channels 2
10185373     	test_u8d_f32d                    c 	 samples 65, channels 8
9044862      	test_u8d_f32d                    c 	 samples 86, channels 6
41425020     	test_u8d_f32d                    c 	 samples 128, channels 1
10687186     	test_u8d_f32d                    c 	 samples 129, channels 4
11756407     	test_u8d_f32d                    c 	 samples 257, channels 2
866220       	test_u8d_f32d                    c 	 samples 373, channels 11
1563501      	test_u8d_f32d                    c 	 samples 512, channels 8
12009126     	test_u8d_f32d                    c 	 samples 513, channels 1
1531721      	test_u8d_f32d                    c 	 samples 683, channels 6
1624906      	test_u8d_f32d                    c 	 samples 1024, channels 4
1653767      	test_u8d_f32d                    c 	 samples 2048, channels 2
1671290      	test_u8d_f32d                    c 	 samples 4096, channels 1
got get CPU flags 1035225
```

</details>

<a id="command-2"></a>

<details>
<summary>benchmark-resample.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample
```

**Output:**

```text
96200096     	native           ssse3 	22050->48000 samples 0, channels 2
93066542     	native           avx 	22050->48000 samples 0, channels 2
86956521     	native           c 	22050->48000 samples 0, channels 2
83752093     	native           sse 	22050->48000 samples 0, channels 2
16758840     	native           ssse3 	22050->48000 samples 1, channels 2
10437323     	native           sse 	22050->48000 samples 1, channels 2
9732833      	native           c 	22050->48000 samples 1, channels 2
4327973      	native           avx 	22050->48000 samples 1, channels 2
3257488      	native           c 	96000->48000 samples 1, channels 2
534183       	native           avx 	96000->48000 samples 128, channels 2
483651       	native           sse 	96000->48000 samples 128, channels 2
305637       	native           ssse3 	96000->48000 samples 128, channels 2
108685       	native           c 	96000->48000 samples 128, channels 2
205910       	native           avx 	96000->48000 samples 513, channels 2
141848       	native           sse 	96000->48000 samples 513, channels 2
80894        	native           ssse3 	96000->48000 samples 513, channels 2
35251        	native           c 	96000->48000 samples 513, channels 2
24600        	native           avx 	96000->48000 samples 4096, channels 2
15428        	native           sse 	96000->48000 samples 4096, channels 2
10353        	native           ssse3 	96000->48000 samples 4096, channels 2
4878         	native           c 	96000->48000 samples 4096, channels 2
got get CPU flags 1035225
```

</details>

<a id="command-3"></a>

<details>
<summary>test-audioadapter.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter
```

**Output:**

```text
[D] spa.test-source [test-source.c:844 impl_init()] 0x55b878949010: init
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55b878949010: add listener 0x7ffc7c8ed1f0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9afe245010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9afe245010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f9afe245010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f9afe245010: add port 1:0 position:UNK 0 0 0
[I] spa.audioadapter [audioadapter.c:2192 impl_init()] 0x55b878949a60: loaded converter audio.convert, hnd 0x7f9afe245010, convert 0x7f9afe245028
[D] spa.audioadapter [audioadapter.c:639 configure_convert()] 0x55b878949a60: configure convert 0x7f9afe245028
[D] spa.audioadapter [audioadapter.c:282 link_io()] 0x55b878949a60: controls
[D] spa.audioadapter [audioadapter.c:299 link_io()] 0x55b878949a60: set RateMatch on follower disabled -2 No such file or directory
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55b878949a60: info full:0 change:00000005
[D] spa.audioadapter [audioadapter.c:371 emit_node_info()] param 2 flags:00000006
[D] spa.audioadapter [audioadapter.c:782 reconfigure_mode()] 0x55b878949a60: passthrough mode 1
[T] spa.audioadapter [audioadapter.c:1592 impl_node_add_listener()] 0x55b878949a60: add listener 0x7ffc7c8ecbe0
[T] spa.test-source [test-source.c:140 impl_node_add_listener()] 0x55b878949010: add listener 0x7ffc7c8ecaf0
[D] spa.audioadapter [audioadapter.c:1316 follower_info()] 0x55b878949a60: info change:00000005 0:1
[D] spa.audioadapter [audioadapter.c:1339 follower_info()] 0x55b878949a60: follower info Output
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55b878949a60: info full:0 change:00000004
[D] spa.audioadapter [audioadapter.c:1405 follower_port_info()] 0x55b878949a60: follower port info Output 0x55b8789491c8 00000009 recalc:0
[D] spa.audioadapter [audioadapter.c:348 emit_node_info()] 0x55b878949a60: info full:1 change:00000000
[D] spa.audioconvert [audioconvert.c:1222 free_tmp()] free tmp 0
```

</details>

<a id="command-4"></a>

<details>
<summary>test-audioconvert.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert
```

**Output:**

```text
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f942bb29010: port config direction:0 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f942bb29010: add port 0:0 position:UNK 0 0 0
[D] spa.audioconvert [audioconvert.c:1880 reconfigure_mode()] 0x7f942bb29010: port config direction:1 monitor:0 control:0 mode:2 0
[D] spa.audioconvert [audioconvert.c:483 init_port()] 0x7f942bb29010: add port 1:0 position:UNK 0 0 0
[T] spa.audioconvert [audioconvert.c:2609 impl_node_add_listener()] 0x7f942bb29010: add listener 0x7ffc9af940d0
input 129, output 129
port 0 0 0x55e8281f0028
port 1 0 0x55e8281f8818
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7f942bb29010: use buffers 1 on port 1:4
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7f942bb29010: clear buffers 0x55e82821a7c0 0
[W] spa.audioconvert [audioconvert.c:3277 impl_node_port_use_buffers()] 0x7f942bb29010: memory 0 on buffer 0 not aligned
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7f942bb29010: set io 1 on port 1:4 0x7ffc9af878d0
[D] spa.audioconvert [audioconvert.c:3214 impl_node_port_use_buffers()] 0x7f942bb29010: use buffers 1 on port 1:5
[D] spa.audioconvert [audioconvert.c:2915 clear_buffers()] 0x7f942bb29010: clear buffers 0x55e828222fb0 0
[D] spa.audioconvert [audioconvert.c:3321 impl_node_port_set_io()] 0x7f942bb29010: set io 1 on port 1:5 0x7ffc9af878d8
[T] spa.audioconvert [audioconvert.c:3519 add_dst_remap_stage()] 0x7f942bb29010: stage 0
[T] spa.audioconvert [audioconvert.c:3579 add_src_convert_stage()] 0x7f942bb29010: stage 1
[T] spa.audioconvert [audioconvert.c:3668 add_channelmix_stage()] 0x7f942bb29010: stage 2
[D] spa.audioconvert [audioconvert.c:3791 recalc_stages()] got 3 processing stages
[D] spa.audioconvert [audioconvert.c:1222 free_tmp()] free tmp 32768
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7f942bb5fd70: free
```

</details>

<a id="command-5"></a>

<details>
<summary>test-channelmix.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix
```

**Output:**

```text
[D][test-channelmix.c:46 test_mix()] start 1->2 (00000004 -> 00000018)
[D][channelmix-ops.c:796 channelmix_init()] selected channelmix_f32_1_2_c delay:0 options:00000000
[D][channelmix-ops.c:200 make_matrix()] src-mask:00000004 dst-mask:00000018 options:00000000
[D][channelmix-ops.c:237 make_matrix()] matching channels
[I][channelmix-ops.c:265 make_matrix()] unassigned downmix 00000001 00000006
[I][channelmix-ops.c:269 make_matrix()] assign MONO to STEREO (1.000000)
[I][channelmix-ops.c:505 make_matrix()] unassigned upmix 00000000 lfe:12000.000000
[I][channelmix-ops.c:661 make_matrix()]      MONO  
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 4: -0.333366
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 5: -0.291013
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 6: 0.005494
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 7: -0.323802
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 8: -0.368317
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 9: -0.385571
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 10: 0.137658
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 11: 0.021594
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 12: -0.477596
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 13: 0.283072
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 14: 0.009349
[D][channelmix-ops.c:736 impl_channelmix_set_volume()] 11 15: 0.481559
[D][channelmix-ops.c:751 impl_channelmix_set_volume()] flags:00000000
got CPU flags 1035225
```

</details>

<a id="command-6"></a>

<details>
<summary>test-fmt-ops.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops
```

**Output:**

```text
test test_f32_s8:
test test_f32d_s8:
test test_f32_s8d:
test test_f32d_s8d:
test test_s8_f32:
test test_s8d_f32:
test test_s8_f32d:
test test_s8d_f32d:
test test_lossless_s32:
test test_lossless_s32_lossless_subset:
test test_lossless_u32:
test noise conv_f32d_to_s8_noise_c:
test noise conv_f32d_to_u8_noise_c:
test noise conv_f32d_to_s16_noise_c:
test noise conv_f32d_to_s24_noise_c:
test noise conv_f32d_to_s32_noise_c:
got CPU flags 1035225
```

</details>

<a id="command-7"></a>

<details>
<summary>test-peaks.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks
```

**Output:**

```text
got CPU flags 1035225
c peaks min:-1.249038 max:1.248930
c peaks abs-max:1.249038
sse peaks min:-1.249038 max:1.248930
sse peaks abs-max:1.249038
```

</details>

<a id="command-8"></a>

<details>
<summary>test-resample-delay.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay
```

**Output:**

```text

-- test_find_delay
find_delay = 3.12345 (exact 3.1234)
inp(128) = ...
out(345) = ...
out(435) = ...
out(256) = ...
inp(255) = ...
out(510) = ...
inp(256) = 0.0562717, 0.0614553, 0.0666226, 0.0717729, 0.0769053, 0.08202, 0.087116, 0.0921932, 0.0972508, 0.102289, 0.107306, 0.112302, 0.117278, 0.122231, 0.127162, 0.132071, 0.136956, 0.141818, 0.146656, 0.151469, 0.156257, 0.161021, 0.165758, 0.170469, 0.175153, 0.179811, 0.184441, 0.189043, 0.193617, 0.198162, 0.202679, 0.207165, 0.211622, 0.216048, 0.220444, 0.224809, 0.229143, 0.233444, 0.237714, 0.241951, 0.246155, 0.250326, 0.254463, 0.258567, 0.262636, 0.26667, 0.27067, 0.274634, 0.278563, 0.282455, 0.286312, 0.290131, 0.293914, 0.29766, 0.301368, 0.305038, 0.308671, 0.312264, 0.315819, 0.319336, 0.322812, 0.32625, 0.329647, 0.333005, 0.336322, 0.339599, 0.342835, 0.34603, 0.349183, 0.352295, 0.355365, 0.358393, 0.361379, 0.364323, 0.367224, 0.370082, 0.372897, 0.375669, 0.378397, 0.381082, 0.383723, 0.38632, 0.388872, 0.391381, 0.393845, 0.396264, 0.398638, 0.400968, 0.403252, 0.405491, 0.407685, 0.409833, 0.411936, 0.413992, 0.416003, 0.417968, 0.419887, 0.421759, 0.423586, 0.425366, 0.427099, 0.428786, 0.430426, 0.43202, 0.433567, 0.435067, 0.43652, 0.437926, 0.439285, 0.440597, 0.441862, 0.44308, 0.444251, 0.445374, 0.44645, 0.44748, 0.448462, 0.449396, 0.450284, 0.45
out(512) = -0.0935373, -0.0908172, -0.0880976, -0.0853785, -0.0826601, -0.0799421, -0.0772248, -0.0745083, -0.0717927, -0.0690781, -0.0663644, -0.0636516, -0.06094, -0.0582296, -0.0555205, -0.0528126, -0.0501061, -0.0474011, -0.0446975, -0.0419956, -0.0392952, -0.0365966, -0.0338998, -0.0312047, -0.0285116, -0.0258205, -0.0231314, -0.0204444, -0.0177596, -0.015077, -0.0123968, -0.00971884, -0.00704335, -0.00437037, -0.00169994, 0.000967859, 0.00363297, 0.00629532, 0.00895486, 0.0116115, 0.0142652, 0.0169159, 0.0195635, 0.022208, 0.0248492, 0.0274872, 0.0301219, 0.0327532, 0.035381, 0.0380053, 0.040626, 0.0432431, 0.0458565, 0.0484661, 0.0510718, 0.0536737, 0.0562717, 0.0588655, 0.0614553, 0.064041, 0.0666226, 0.0691999, 0.0717728, 0.0743413, 0.0769053, 0.0794649, 0.08202, 0.0845703, 0.087116, 0.089657, 0.0921932, 0.0947244, 0.0972508, 0.0997722, 0.102289, 0.1048, 0.107306, 0.109807, 0.112302, 0.114793, 0.117278, 0.119757, 0.122231, 0.124699, 0.127162, 0.129619, 0.132071, 0.134516, 0.136956, 0.13939, 0.141818, 0.14424, 0.146656, 0.149065, 0.151469, 0.153866, 0.156257, 0.158642, 0.16102, 0.163392, 0.165758, 0.168117, 0.170469, 0.172814, 0.175153, 0.177486, 0.179811, 0.182129, 0.18444
delay: expect = 28, got = 27.9999
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7ffd328b6e30: free
```

</details>

<a id="command-9"></a>

<details>
<summary>test-resample.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample
```

**Output:**

```text
[I] spa.resample [resample-native.c:570 resample_native_init()] native 0x7ffeb2fe8500: c:0.870000 q:4 w:0 in:44100 out:44100 gcd:44100 n_taps:56 n_phases:256 features:00000000:00000000
0 1 0.000000 0
1 1 0.000000 0
2 1 0.000000 0
3 1 0.000000 0
4 1 0.000000 0
5 1 0.000000 0
6 1 0.000000 0
487: 64 64 64 64 64
488: 64 64 64 64 64
489: 64 64 64 64 64
490: 64 64 64 64 64
491: 64 64 64 64 64
492: 64 64 64 64 64
493: 64 64 64 64 64
494: 64 64 64 64 64
495: 64 64 64 64 64
496: 64 64 64 64 64
497: 64 64 64 64 64
498: 64 64 64 64 64
499: 64 64 64 64 64
[D] spa.resample [resample-native.c:238 impl_native_free()] native 0x7ffeb2fe84f0: free
```

</details>

<a id="command-10"></a>

<details>
<summary>benchmark-mix-ops.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops
```

**Output:**

```text
216919739    	test_f32                         avx 	 samples 0, src 1
159744408    	test_f32                         sse 	 samples 0, src 1
89766606     	test_f32                         c 	 samples 0, src 1
467289719    	test_f32                         c 	 samples 0, src 2
231481481    	test_f32                         avx 	 samples 0, src 2
215517241    	test_f32                         sse 	 samples 0, src 2
512820512    	test_f32                         c 	 samples 0, src 4
207900207    	test_f32                         sse 	 samples 0, src 4
499767       	test_u8                          c 	 samples 373, src 11
390438       	test_u8                          c 	 samples 512, src 8
358635       	test_u8                          c 	 samples 512, src 8
108225108    	test_u8                          c 	 samples 513, src 1
83542188     	test_u8                          c 	 samples 513, src 1
448591       	test_u8                          c 	 samples 683, src 6
189266       	test_u8                          c 	 samples 683, src 6
258943       	test_u8                          c 	 samples 1024, src 4
232650       	test_u8                          c 	 samples 1024, src 4
305444       	test_u8                          c 	 samples 2048, src 2
298982       	test_u8                          c 	 samples 2048, src 2
34928396     	test_u8                          c 	 samples 4096, src 1
19182812     	test_u8                          c 	 samples 4096, src 1
got get CPU flags 1035225
```

</details>

<a id="command-11"></a>

<details>
<summary>test-mix-ops.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops
```

**Output:**

```text
test_s8_0
test_s8_1
test_s8_4
test_u8_0
test_u8_1
test_u8_4
test_s16_0
test_s16_1
test_f32_4
test_f32_0_sse
test_f32_1_sse
test_f32_4_sse
test_f32_0_avx
test_f32_1_avx
test_f32_4_avx
test_f64_0
test_f64_1
test_f64_4
test_f64_0_sse2
test_f64_1_sse2
test_f64_4_sse2
got get CPU flags 1035225
```

</details>

<a id="command-12"></a>

<details>
<summary>test-mixer-ump-sort.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort
```

**Output:**

```text
Running mixer UMP sort tests...
test_ump_event_sort_offset_priority: PASS
test_ump_event_sort_same_offset_different_channels: PASS
test_ump_event_sort_priority_controller_vs_note: PASS
test_event_compare_priority_table: PASS
All tests passed!
```

</details>

<a id="command-13"></a>

<details>
<summary>pw-test-cpp.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp
```

**Output:**

```text

```

</details>

<a id="command-14"></a>

<details>
<summary>pw-test-endpoint.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint
```

**Output:**

```text

```

</details>

<a id="command-15"></a>

<details>
<summary>pw-test-filter.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-filter.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-filter&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-filter
```

**Output:**

```text
state unconnected
wait connect
state connecting
sync 1073741830
object: id:0 type:PipeWire:Interface:Core/4
object: id:2 type:PipeWire:Interface:SecurityContext/3
object: id:1 type:PipeWire:Interface:Module/3
object: id:3 type:PipeWire:Interface:Module/3
object: id:20 type:PipeWire:Interface:Node/3
done 1073741832
state paused
add port
wait port
sync 1073741835
object: id:21 type:PipeWire:Interface:Port/3
done 1073741835
port added
remove port
sync 1073741837
object: id:21
done 1073741837
destroy
```

</details>

<a id="command-16"></a>

<details>
<summary>pw-test-interfaces.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces
```

**Output:**

```text

```

</details>

<a id="command-17"></a>

<details>
<summary>pw-test-protocol-native.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native
```

**Output:**

```text

```

</details>

<a id="command-18"></a>

<details>
<summary>pw-test-security-context.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context
```

**Output:**

```text

```

</details>

<a id="command-19"></a>

<details>
<summary>pw-test-stream.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-stream.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/pw-test-stream&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-stream
```

**Output:**

```text

```

</details>

<a id="command-21"></a>

<details>
<summary>spa-benchmark-dict.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict
```

**Output:**

```text
10 elapsed 4836215 count 100000 = 20677327/sec
10 sort elapsed 179480
10 elapsed 4435737 count 100000 = 22544167/sec 1.043164 speedup
20 elapsed 7040352 count 100000 = 14203835/sec
20 sort elapsed 58394
20 elapsed 5762427 count 100000 = 17353799/sec 1.207626 speedup
50 elapsed 14399753 count 100000 = 6944563/sec
50 sort elapsed 63526
50 elapsed 9072113 count 100000 = 11022790/sec 1.574764 speedup
100 elapsed 19259188 count 100000 = 5192326/sec
100 sort elapsed 146118
100 elapsed 8382092 count 100000 = 11930195/sec 2.255436 speedup
1000 elapsed 181008252 count 100000 = 552461/sec
1000 sort elapsed 346455
1000 elapsed 13757341 count 100000 = 7268846/sec 12.799096 speedup
```

</details>

<a id="command-22"></a>

<details>
<summary>spa-benchmark-pod.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod
```

**Output:**

```text
test_builder() : elapsed 652824556 count 10000000 = 15318051/sec
test_builder2() : elapsed 1000000005 count 5741119 = 5741118/sec
test_parse() : elapsed 502247211 count 10000000 = 19910513/sec
test_parser() : elapsed 755334607 count 10000000 = 13239165/sec
```

</details>

<a id="command-23"></a>

<details>
<summary>spa-stress-ringbuffer.test — PASS (exit 0)</summary>

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test</code>
- Installed descriptor: <code>{&quot;type&quot;: &quot;session&quot;, &quot;exec&quot;: &quot;/usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer&quot;}</code>
**Command and arguments:**

```sh
/usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer
```

**Output:**

```text
starting ringbuffer stress test
buffer size (bytes): 8192
array size (bytes): 252
reader started on cpu: 3
writer started on cpu: 1
read 2147483772, written 2147483772
```

</details>

[Saved scripts and complete original logs](appendix.md).
