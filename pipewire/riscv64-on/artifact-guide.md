# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>analysis/entry-assessment-overrides.json</code> | 801 | Structured supporting build, source, RPM or scenario metadata |
| <code>analysis/pipewire-riscv64-failure-analysis.json</code> | 1016 | Structured supporting build, source, RPM or scenario metadata |
| <code>analysis/pipewire-source-prerequisites.json</code> | 3438 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/binaries-after.xml</code> | 6426 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 6426 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 1931492 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 57955 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 59339 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 154 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 506518 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 745 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 793 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 375441 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 43 | Container removal result |
| <code>runtime/container-isolation.json</code> | 955 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 1419 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/entry-00000.log</code> | 120584 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test |
| <code>runtime/entry-00001.log</code> | 2132 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test |
| <code>runtime/entry-00002.log</code> | 18038 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test |
| <code>runtime/entry-00003.log</code> | 541709 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test |
| <code>runtime/entry-00004.log</code> | 196419 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test |
| <code>runtime/entry-00005.log</code> | 2412 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test |
| <code>runtime/entry-00006.log</code> | 76 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test |
| <code>runtime/entry-00007.log</code> | 788328 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test |
| <code>runtime/entry-00008.log</code> | 225816 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test |
| <code>runtime/entry-00009.log</code> | 24932 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test |
| <code>runtime/entry-00010.log</code> | 428 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test |
| <code>runtime/entry-00011.log</code> | 243 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test |
| <code>runtime/entry-00012.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test |
| <code>runtime/entry-00013.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test |
| <code>runtime/entry-00014.log</code> | 1309 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-filter.test |
| <code>runtime/entry-00015.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test |
| <code>runtime/entry-00017.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test |
| <code>runtime/entry-00018.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test |
| <code>runtime/entry-00019.log</code> | 6 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-stream.test |
| <code>runtime/entry-00020.log</code> | 159 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test |
| <code>runtime/entry-00021.log</code> | 676 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test |
| <code>runtime/entry-00022.log</code> | 254 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test |
| <code>runtime/entry-00023.log</code> | 168 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test |
| <code>runtime/harness.py</code> | 52232 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 32856 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/pipewire-jack-1.5.84- … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 95 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' pipewire pipewire-jack; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 6766 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 80535 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 70668 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 765 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib64/spa-0.2/audiotestsrc/libspa-audiotestsrc.so /usr/lib64/spa-0.2/videotestsrc/libspa-videotestsrc.so /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed- … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V pipewire pipewire-jack; exit 0; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 747 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test … (full arguments below); exit 0; step owners-000 |
| <code>runtime/result.json</code> | 152888 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V pipewire pipewire-jack; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 82 | Command output: /usr/bin/pipewire --version; exit 0; step smoke-0 |
