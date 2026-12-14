# Environment prerequisites missing — riscv64 / tests ON

[All results](tests.md) · [Profile overview](README.md)

| Test / suite | Attempt | Command / parameters | Exit | Result / reason |
|---|---|---|---|---|
| [<code>/usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test</code>](#entry-1) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress</code> | — | The upstream entry repeatedly opens the PipeWire ALSA PCM in an unbounded 20-thread loop. It requires a private working PipeWire capture graph and a defined stress-duration/load oracle; physical ALSA hardware is not an inherent requirement. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture</code>](#entry-2) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter</code>](#entry-3) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink</code>](#entry-4) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2</code>](#entry-5) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src</code>](#entry-6) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src</code>](#entry-7) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring</code>](#entry-8) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2</code>](#entry-9) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session</code>](#entry-10) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink</code>](#entry-11) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-source</code>](#entry-12) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-source</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa</code>](#entry-13) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device</code>](#entry-14) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/gmain</code>](#entry-15) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/gmain</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/internal</code>](#entry-16) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/internal</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source</code>](#entry-17) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play</code>](#entry-18) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2</code>](#entry-19) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src</code>](#entry-20) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control</code>](#entry-21) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control</code>](#entry-22) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2</code>](#entry-23) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc</code>](#entry-24) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play</code>](#entry-25) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src</code>](#entry-26) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play</code>](#entry-27) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate</code>](#entry-28) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull</code>](#entry-29) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg</code>](#entry-30) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync</code>](#entry-31) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src</code>](#entry-32) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc</code>](#entry-33) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate</code>](#entry-34) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg</code>](#entry-35) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |
| [<code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync</code>](#entry-36) | Not executed | <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync</code> | — | Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available. |

---

<a id="entry-1"></a>

## pw-test-pipewire-alsa-stress.test

- File / descriptor: <code>/usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

The upstream entry repeatedly opens the PipeWire ALSA PCM in an unbounded 20-thread loop. It requires a private working PipeWire capture graph and a defined stress-duration/load oracle; physical ALSA hardware is not an inherent requirement.

Prerequisites / supplied fixture requirements:

- running private PipeWire server and capture graph
- controlled stress duration or completed-workload oracle for the upstream infinite loop

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress
```

Installed descriptor fields:

```json
{
  "type": "session",
  "exec": "/usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress"
}
```

No process output exists for this entry because the required scenario was not executed.

The final prerequisite assessment uses <code>analysis/entry-assessment-overrides.json</code>; the source-based explanation is included in [Supporting explanations](README.md#failure-explanations).

---

<a id="entry-2"></a>

## audio-capture

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-capture
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-3"></a>

## audio-dsp-filter

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-dsp-filter
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-4"></a>

## audio-dsp-sink

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-dsp-sink
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-5"></a>

## audio-dsp-sink2

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-dsp-sink2
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-6"></a>

## audio-dsp-src

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-dsp-src
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-7"></a>

## audio-src

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-src
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-8"></a>

## audio-src-ring

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-src-ring
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-9"></a>

## audio-src-ring2

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for audio-src-ring2
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-10"></a>

## bluez-session

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for bluez-session
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-11"></a>

## export-sink

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for export-sink
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-12"></a>

## export-source

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-source</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for export-source
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/export-source
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-13"></a>

## export-spa

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for export-spa
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-14"></a>

## export-spa-device

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for export-spa-device
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-15"></a>

## gmain

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/gmain</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for gmain
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/gmain
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-16"></a>

## internal

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/internal</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for internal
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/internal
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-17"></a>

## ump-source

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for ump-source
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-18"></a>

## video-dsp-play

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-dsp-play
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-19"></a>

## local-v4l2

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for local-v4l2
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-20"></a>

## midi-src

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for midi-src
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-21"></a>

## adapter-control

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for adapter-control
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-22"></a>

## example-control

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for example-control
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-23"></a>

## local-v4l2

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for local-v4l2
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-24"></a>

## local-videotestsrc

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for local-videotestsrc
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-25"></a>

## video-dsp-play

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-dsp-play
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-26"></a>

## video-dsp-src

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-dsp-src
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-27"></a>

## video-play

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-play
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-28"></a>

## video-play-fixate

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-play-fixate
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-29"></a>

## video-play-pull

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-play-pull
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-30"></a>

## video-play-reneg

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-play-reneg
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-31"></a>

## video-play-sync

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-play-sync
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-32"></a>

## video-src

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-src
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-33"></a>

## video-src-alloc

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-src-alloc
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-34"></a>

## video-src-fixate

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-src-fixate
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-35"></a>

## video-src-reneg

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-src-reneg
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg
```

No process output exists for this entry because the required scenario was not executed.

---

<a id="entry-36"></a>

## video-src-sync

- File / descriptor: <code>/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync</code>
- Final result: **Environment prerequisites missing**
- Attempt: Not executed
- Recorded exit code: not applicable

Continuous PipeWire example is an integration stimulus, not a finite self-check; no configured media graph/peer is available.

Prerequisites / supplied fixture requirements:

- running PipeWire/media session
- matching media source/sink/graph peer for video-src-sync
- audio/video output observation or graph assertions

Recorded candidate command (not executed for this result):

```sh
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync
```

No process output exists for this entry because the required scenario was not executed.
