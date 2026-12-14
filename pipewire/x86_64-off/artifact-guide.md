# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 1901666 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 57767 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 816 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 152 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 8008 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 825 | OBS job identity and worker/build statistics |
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
| <code>build/build-result.json</code> | 14414 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 763 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 668 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 947 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 160 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 12284 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 15917 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 482274 | Build/source identity and RPM header/file manifest |
| <code>build/rpmbuild.log</code> | 1790830 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 7758 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 793 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 369214 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 43 | Container removal result |
| <code>runtime/container-isolation.json</code> | 955 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 138 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52361 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 33720 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-1.nor.it20261212off.x86_64.rpm /bundle/rpms/pipewire-jack-1.5.84-1.nor.it20261212off.x86_64.rpm; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 91 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' pipewire pipewire-jack; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 6471 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/result.json</code> | 3913 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/smoke-0.log</code> | 82 | Command output: /usr/bin/pipewire --version; exit 0; step smoke-0 |
