# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 1917635 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 57803 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 825 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 153 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 8106 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 826 | OBS job identity and worker/build statistics |
| <code>analysis/pipewire-source-prerequisites.json</code> | 3438 | Structured supporting build, source, RPM or scenario metadata |
| <code>analysis/pipewire-x86_64-failure-analysis.json</code> | 1013 | Structured supporting build, source, RPM or scenario metadata |
| <code>build-dependency-preparation/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/build-result.json</code> | 5523 | Native build command arguments, exit codes and produced RPM identities |
| <code>build-dependency-preparation/buildrequires.log</code> | 763 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build-dependency-preparation/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/command.json</code> | 671 | Recorded container invocation, image, permissions and mounts. |
| <code>build-dependency-preparation/container-isolation.json</code> | 947 | Image identity, permissions, mounts/isolation and final container state |
| <code>build-dependency-preparation/container.log</code> | 195 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpms.log</code> | 12284 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/expanded-spec.log</code> | 15917 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build-dependency-preparation/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-base-tools.log</code> | 772 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-base-tools.stderr.log</code> | 2658 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-buildrequires.log</code> | 18527 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-buildrequires.stderr.log</code> | 36349 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/prepared-image.json</code> | 110 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 14353 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 763 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 665 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 947 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 159 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 12284 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 16126 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 511923 | Build/source identity and RPM header/file manifest |
| <code>build/rpmbuild.log</code> | 1809870 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 7754 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 790 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 400098 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 42 | Container removal result |
| <code>runtime/container-isolation.json</code> | 955 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 1396 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/entry-00000.log</code> | 136656 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops.test |
| <code>runtime/entry-00001.log</code> | 8714 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/benchmark-resample.test |
| <code>runtime/entry-00002.log</code> | 18368 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioadapter.test |
| <code>runtime/entry-00003.log</code> | 549027 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-audioconvert.test |
| <code>runtime/entry-00004.log</code> | 196422 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-channelmix.test |
| <code>runtime/entry-00005.log</code> | 2626 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-fmt-ops.test |
| <code>runtime/entry-00006.log</code> | 146 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-peaks.test |
| <code>runtime/entry-00007.log</code> | 788849 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample-delay.test |
| <code>runtime/entry-00008.log</code> | 225860 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audioconvert/test-resample.test |
| <code>runtime/entry-00009.log</code> | 31376 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audiomixer/benchmark-mix-ops.test |
| <code>runtime/entry-00010.log</code> | 572 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/audiomixer/test-mix-ops.test |
| <code>runtime/entry-00011.log</code> | 243 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/control/test-mixer-ump-sort.test |
| <code>runtime/entry-00012.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-cpp.test |
| <code>runtime/entry-00013.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-endpoint.test |
| <code>runtime/entry-00014.log</code> | 1309 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-filter.test |
| <code>runtime/entry-00015.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-interfaces.test |
| <code>runtime/entry-00017.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-protocol-native.test |
| <code>runtime/entry-00018.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-security-context.test |
| <code>runtime/entry-00019.log</code> | 0 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/pw-test-stream.test |
| <code>runtime/entry-00020.log</code> | 159 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-aec.test |
| <code>runtime/entry-00021.log</code> | 678 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-dict.test |
| <code>runtime/entry-00022.log</code> | 257 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-benchmark-pod.test |
| <code>runtime/entry-00023.log</code> | 168 | Output selected for final test result: /usr/share/installed-tests/pipewire-0.3/spa-stress-ringbuffer.test |
| <code>runtime/harness.py</code> | 52361 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 33857 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-1.nor.it20261212on.x86_64.rpm /bundle/rpms/pipewire-jack-1.5.84-1.nor.it20261212on.x86_64.rpm; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 89 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' pipewire pipewire-jack; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 6498 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 80671 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 70801 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 765 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/lib64/spa-0.2/audiotestsrc/libspa-audiotestsrc.so /usr/lib64/spa-0.2/videotestsrc/libspa-videotestsrc.so /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed- … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V pipewire pipewire-jack; exit 0; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 747 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-fmt-ops /usr/libexec/installed-tests/pipewire-0.3/audioconvert/benchmark-resample /usr/libexec/installed-tests/pipewire-0.3/audioconvert/test … (full arguments below); exit 0; step owners-000 |
| <code>runtime/result.json</code> | 153098 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V pipewire pipewire-jack; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 82 | Command output: /usr/bin/pipewire --version; exit 0; step smoke-0 |
