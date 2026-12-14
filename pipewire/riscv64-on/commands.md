# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/pipewire-jack-1.5.84- … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; pipewire pipewire-jack</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test … (full arguments below)</code> | 0 | <code>runtime/owners-000.log</code> |
| [rpm-verify](#step-8) | <code>rpm -V pipewire pipewire-jack</code> | 0 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-9) | <code>/usr/bin/pipewire --version</code> | 0 | <code>runtime/smoke-0.log</code> |
| [inventory-owners-000](#step-10) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/lib64/spa-0.2/audiotestsrc/libspa-audiotestsrc.so /usr/lib64/spa-0.2/videotestsrc/libspa-videotestsrc.so /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed- … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-rpm-integrity](#step-11) | <code>rpm -V pipewire pipewire-jack</code> | 0 | <code>runtime/inventory-rpm-integrity.log</code> |

---

<a id="step-1"></a>

## architecture

Exit: **0**. Execution UID: 0.

```sh
rpm --eval '%{_arch}'
```

Key output:

```text
riscv64
```

---

<a id="step-2"></a>

## baseline-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
npth 0:1.8-5.2.or.riscv64
libarchive 0:3.8.9-9.4.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
ncurses 0:6.5-9.5.or.riscv64
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
```

---

<a id="step-3"></a>

## install

Exit: **0**. Execution UID: 0.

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

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.1 MiB/s |  23.0 MiB |  00m02s
Repositories loaded.
Package                       Arch    Version                       Repository        Size
Upgrading:
 systemd-libs                 riscv64 0:262.2-29.2.or               Base           2.1 MiB
   replacing systemd-libs     riscv64 0:261.1-25.2.or               Base           2.0 MiB
Installing:
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire.socket' → '/usr/lib/systemd/user/pipewire.socket'.
>>> Created symlink '/etc/systemd/user/default.target.wants/pipewire-pulse.service' → '/usr/lib/systemd/user/pipewire-pulse.service'.
>>> Created symlink '/etc/systemd/user/sockets.target.wants/pipewire-pulse.socket' → '/usr/lib/systemd/user/pipewire-pulse.socket'.
>>> 
[117/118] Installing pipewire-jack-0:1. 100% |  16.2 MiB/s | 496.4 KiB |  00m00s
[118/118] Removing systemd-libs-0:261.1 100% |   1.0   B/s |  16.0   B |  00m09s
>>> Running %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Finished %triggerin scriptlet: systemd-0:262.2-29.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'pipewire' with GID 989.
>>> Creating user 'pipewire' (PipeWire System Daemon) with UID 989 and GID 989.
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' pipewire pipewire-jack
```

Key output:

```text
pipewire-1.5.84-3.1.nor.it20261201on.riscv64
pipewire-jack-1.5.84-3.1.nor.it20261201on.riscv64
```

---

<a id="step-5"></a>

## dependency-check

Exit: **0**. Execution UID: 0.

```sh
dnf check
```

Key output:

```text

```

---

<a id="step-6"></a>

## installed-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
pkgconf 0:3.0.11-9.1.or.riscv64
gawk 0:5.4.0-7.9.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
dbus-broker 0:37-7.2.or.riscv64
polkit 0:126-8.1.or.riscv64
rtkit 0:0.14-6.1.or.riscv64
pulseaudio 0:17.0-11.9.or.riscv64
libcanberra 0:0.30-3.39.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
libsoup 0:3.7.1-9.13.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
gtk3 0:3.24.51-10.13.or.riscv64
libevent 0:2.1.12-3.45.or.riscv64
libdaemon 0:0.14-9.2.or.riscv64
avahi 0:0.9~rc5-9.2.or.riscv64
vulkan-loader 0:1.4.357.0-6.3.or.riscv64
SDL2 0:2.32.10-8.3.or.riscv64
pipewire 0:1.5.84-3.1.nor.it20261201on.riscv64
```

---

<a id="step-7"></a>

## owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay \
  /usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops \
  /usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-sink \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-source \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-spa \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device \
  /usr/libexec/installed-tests/pipewire-0.3/examples/gmain \
  /usr/libexec/installed-tests/pipewire-0.3/examples/internal \
  /usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source \
  /usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/midi-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-filter \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-stream \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod \
  /usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test \
  /usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test \
  /usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-filter.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-stream.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test \
  /usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test
```

Key output:

```text
pipewire
```

---

<a id="step-8"></a>

## rpm-verify

Exit: **0**. Execution UID: 0.

```sh
rpm -V pipewire pipewire-jack
```

Key output:

```text

```

---

<a id="step-9"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/pipewire --version
```

Key output:

```text
/usr/bin/pipewire
Compiled with libpipewire 1.5.84
Linked with libpipewire 1.5.84
```

---

<a id="step-10"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/lib64/spa-0.2/audiotestsrc/libspa-audiotestsrc.so \
  /usr/lib64/spa-0.2/videotestsrc/libspa-videotestsrc.so \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioadapter \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-audioconvert \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-channelmix \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-peaks \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample \
  /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test-resample-delay \
  /usr/libexec/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops \
  /usr/libexec/installed-tests/pipewire-0.3/audiomixer/test-mix-ops \
  /usr/libexec/installed-tests/pipewire-0.3/control/test-mixer-ump-sort \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-capture \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-filter \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-sink2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-dsp-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring \
  /usr/libexec/installed-tests/pipewire-0.3/examples/audio-src-ring2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/bluez-session \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-sink \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-source \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-spa \
  /usr/libexec/installed-tests/pipewire-0.3/examples/export-spa-device \
  /usr/libexec/installed-tests/pipewire-0.3/examples/gmain \
  /usr/libexec/installed-tests/pipewire-0.3/examples/internal \
  /usr/libexec/installed-tests/pipewire-0.3/examples/jack/ump-source \
  /usr/libexec/installed-tests/pipewire-0.3/examples/jack/video-dsp-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/local-v4l2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/midi-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/adapter-control \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/example-control \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-v4l2 \
  /usr/libexec/installed-tests/pipewire-0.3/examples/spa/local-videotestsrc \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-dsp-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-fixate \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-pull \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-reneg \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-play-sync \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-alloc \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-fixate \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-reneg \
  /usr/libexec/installed-tests/pipewire-0.3/examples/video-src-sync \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-cpp \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-endpoint \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-filter \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-interfaces \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-protocol-native \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-security-context \
  /usr/libexec/installed-tests/pipewire-0.3/pw-test-stream \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-aec \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-dict \
  /usr/libexec/installed-tests/pipewire-0.3/spa-benchmark-pod \
  /usr/libexec/installed-tests/pipewire-0.3/spa-stress-ringbuffer \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test \
  /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test \
  /usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test \
  /usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test \
  /usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-filter.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-pipewire-alsa-stress.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test \
  /usr/share/installed-tests/pipewire-0.3/pw-test-stream.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test \
  /usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test \
  /usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test
```

Key output:

```text
pipewire
```

---

<a id="step-11"></a>

## inventory-rpm-integrity

Exit: **0**. Execution UID: 0.

```sh
rpm -V pipewire pipewire-jack
```

Key output:

```text

```
