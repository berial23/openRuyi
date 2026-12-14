# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 6843311 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 36624 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 812 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 152 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 7593 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 825 | OBS job identity and worker/build statistics |
| <code>build-diagnostics/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/build-result.json</code> | 4774 | Native build command arguments, exit codes and produced RPM identities |
| <code>build-diagnostics/buildrequires.log</code> | 678 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build-diagnostics/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/command.json</code> | 628 | Recorded container invocation, image, permissions and mounts. |
| <code>build-diagnostics/container-isolation.json</code> | 891 | Image identity, permissions, mounts/isolation and final container state |
| <code>build-diagnostics/container.log</code> | 198 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/environment-rpms.log</code> | 7401 | Package inventory of the isolated build/test container |
| <code>build-diagnostics/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build-diagnostics/exception.log</code> | 423 | Captured exception/failed-stage explanation from this build or test runner |
| <code>build-diagnostics/expanded-spec.log</code> | 64660 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build-diagnostics/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/install-buildrequires.log</code> | 7647 | Supporting file retained by the recorded build/test scenario |
| <code>build-diagnostics/install-buildrequires.stderr.log</code> | 14714 | Captured stderr of the corresponding recorded command |
| <code>build-diagnostics/manifest.json</code> | 263 | Build/source identity and RPM header/file manifest |
| <code>build-diagnostics/rpmbuild.log</code> | 6700419 | Complete RPM build output, including build-time checks |
| <code>build-diagnostics/rpmbuild.stderr.log</code> | 17742 | Captured stderr of the corresponding recorded command |
| <code>build/actual-build-options.log</code> | 57828 | Supporting file retained by the recorded build/test scenario |
| <code>build/actual-build-options.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 10922 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 678 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/checkpoint.json</code> | 534 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/command.json</code> | 709 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 945 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 226 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 7401 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 64661 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/install-buildrequires.log</code> | 15 | Supporting file retained by the recorded build/test scenario |
| <code>build/install-buildrequires.stderr.log</code> | 2709 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 294399 | Build/source identity and RPM header/file manifest |
| <code>build/meson-logs/install-log.txt</code> | 125855 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/meson-log.txt</code> | 524939 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/meson-setup.txt</code> | 27451 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/testlog.json</code> | 17505117 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/meson-logs/testlog.junit.xml</code> | 12787323 | OBS source/build configuration or identity metadata |
| <code>build/meson-logs/testlog.txt</code> | 14350721 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-reconfigure.log</code> | 27472 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-reconfigure.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/rpmbuild.log</code> | 540936 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 21677 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 970 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 360530 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 37 | Container removal result |
| <code>runtime/container-isolation.json</code> | 1105 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 175 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 55488 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 17430 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/systemd-262.2-1.nor.it20261211off.x86_64.rpm /bundle/rpms/systemd-libs-262.2-1.nor. … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 382 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' systemd systemd-libs systemd-networkd systemd-pam systemd-resolved systemd-rpm-macros systemd-shared systemd-sysusers; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 4369 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/result.json</code> | 8471 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/smoke-0.log</code> | 308 | Command output: /usr/bin/systemctl --version; exit 0; step smoke-0 |
| <code>runtime/smoke-1.log</code> | 308 | Command output: /usr/bin/systemd-analyze --version; exit 0; step smoke-1 |
| <code>runtime/test-prerequisites-nevra.log</code> | 412 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools diffutils cryptsetup-libs elfutils libarchive libpwquality libmicrohttpd kmod-libs libseccomp cpio kbd libcap-progs python-pytest; exit 0; step test-prerequisites-nevra |
