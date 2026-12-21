# pipewire 1.5.84 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for pipewire 1.5.84, disabled by default. The macro controls `-Dinstalled_tests=enabled/disabled`, the test-program and metadata file lists in the existing main package, and the matching `pipewire-jack` runtime requirement when enabled.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 22 passed; 36 environment prerequisites missing; 1 failed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 22 passed; 36 environment prerequisites missing; 1 failed |

<a id="findings"></a>

## Findings and limits

All four builds and installations passed; each ON profile has **22 PASS, one FAIL and 36 not executed**. Both architecture builds also recorded 51 OK and zero failed build-time tests.

**`spa-benchmark-aec` failed (exit 254):** the unchanged SPEC disables WebRTC AEC, but the benchmark directly loads the missing `aec/libspa-aec-webrtc.so`. Its descriptor also lacks the recording/playback/output file arguments.

The 36 environment-limited entries comprise 35 continuous examples needing media graph peers/interaction and one unbounded 20-thread ALSA stress program needing a private PipeWire capture graph and a defined duration/workload oracle. The stress entry does not inherently require a physical ALSA card.

<a id="environment"></a>

## Environment

Fresh native openRuyi Creek containers were used for installation and runtime tests.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test descriptor | 24 | 24 | GNOME installed-test metadata naming the executable |
| Program referenced by a test descriptor | 24 | 24 | Executable named by a descriptor; not a second independent test |
| Loadable module / configuration | 2 | 2 | Runtime-loaded support module / configuration |
| Test program or descriptor | 35 | 35 | Independent test programs / installed test entries |

<details>
<summary>Both architectures: identical installed path lists — every installed file name</summary>

### Test descriptor (24)

```text
/usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test
/usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test
/usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test
/usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test
/usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test
/usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test
/usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test
/usr/share/installed-tests/pipewire-0.3/pw-test-filter.test
/usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test
/usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test
/usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test
/usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test
/usr/share/installed-tests/pipewire-0.3/pw-test-stream.test
/usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test
/usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test
/usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test
/usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test
```

### Program referenced by a test descriptor (24)

```text
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample
/usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops
/usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops
/usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort
/usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp
/usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint
/usr/libexec/installed-tests/pipewire-0.3/pw-test-filter
/usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces
/usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress
/usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native
/usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context
/usr/libexec/installed-tests/pipewire-0.3/pw-test-stream
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict
/usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod
/usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer
```

### Loadable module / configuration (2)

```text
/usr/lib64/spa-0.2/audiotestsrc/libspa-audiotestsrc.so
/usr/lib64/spa-0.2/videotestsrc/libspa-videotestsrc.so
```

### Test program or descriptor (35)

```text
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring
/usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2
/usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session
/usr/libexec/installed-tests/pipewire-0.3/examples/export-sink
/usr/libexec/installed-tests/pipewire-0.3/examples/export-source
/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa
/usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device
/usr/libexec/installed-tests/pipewire-0.3/examples/gmain
/usr/libexec/installed-tests/pipewire-0.3/examples/internal
/usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source
/usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play
/usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2
/usr/libexec/installed-tests/pipewire-0.3/examples/midi-src
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2
/usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc
/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play
/usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg
/usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg
/usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

The exact build and install commands are retained below.

<a id="x86_64-off"></a>

<details>
<summary>x86_64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261212off' \
  --define \
  'bcond_override_default_tests 0' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/pipewire' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/pipewire/pipewire.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/pipewire-1.5.84-1.nor.it20261212off.x86_64.rpm \
  /bundle/rpms/pipewire-jack-1.5.84-1.nor.it20261212off.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/pipewire --version
```

Exit: **0**.

</details>

<a id="x86_64-on"></a>

<details>
<summary>x86_64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261212on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/pipewire' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/pipewire/pipewire.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/pipewire-1.5.84-1.nor.it20261212on.x86_64.rpm \
  /bundle/rpms/pipewire-jack-1.5.84-1.nor.it20261212on.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/pipewire --version
```

Exit: **0**.

</details>

<a id="riscv64-off"></a>

<details>
<summary>riscv64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/pipewire-jack-1.5.84-3.1.nor.it20261201off.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/pipewire --version
```

Exit: **0**.

</details>

<a id="riscv64-on"></a>

<details>
<summary>riscv64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/pipewire-jack-1.5.84-3.1.nor.it20261201on.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/pipewire --version
```

Exit: **0**.

</details>

<a id="test-results"></a>

## Installed-test commands and results

**Individual command records, with all original output excerpts:**

[x86_64: every command, argument and output](x86_64-commands-and-output.md)

[riscv64: every command, argument and output](riscv64-commands-and-output.md).

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. 

<a id="source-and-artifacts"></a>

## Source binding

[PR #2102](https://github.com/openRuyi-Project/openRuyi/pull/2102) · [Package source](https://github.com/berial23/openRuyi/tree/f7f02d924bb16cba6dcaebc03f9fd7c24c670314/SPECS/pipewire) · [Source identity](../artifacts/pipewire/source.json)
