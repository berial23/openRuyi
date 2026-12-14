# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 278625 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 27947 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 804 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 152 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 7024 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 819 | OBS job identity and worker/build statistics |
| <code>build/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 4840 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 122 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 619 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 891 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 180 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 5575 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 7908 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/install-buildrequires.log</code> | 1399 | Supporting file retained by the recorded build/test scenario |
| <code>build/install-buildrequires.stderr.log</code> | 2957 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 26607 | Build/source identity and RPM header/file manifest |
| <code>build/rpmbuild.log</code> | 253042 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 5654 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 754 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 28820 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 34 | Container removal result |
| <code>runtime/container-isolation.json</code> | 954 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 138 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 55352 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 5133 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.nor.it20261211off.x86_64.rpm /bundle/rpms/dbus-common-1.16.6-1.nor.it … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 130 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3168 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/result.json</code> | 4608 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
