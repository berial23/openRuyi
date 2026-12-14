# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 29039 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 29554 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 814 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 150 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 8007 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 819 | OBS job identity and worker/build statistics |
| <code>build-dependency-preparation/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/build-result.json</code> | 3727 | Native build command arguments, exit codes and produced RPM identities |
| <code>build-dependency-preparation/buildrequires.log</code> | 134 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build-dependency-preparation/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/command.json</code> | 662 | Recorded container invocation, image, permissions and mounts. |
| <code>build-dependency-preparation/container-isolation.json</code> | 946 | Image identity, permissions, mounts/isolation and final container state |
| <code>build-dependency-preparation/container.log</code> | 192 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpms.log</code> | 6189 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/expanded-spec.log</code> | 4826 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build-dependency-preparation/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-base-tools.log</code> | 772 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-base-tools.stderr.log</code> | 2658 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-buildrequires.log</code> | 2906 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-buildrequires.stderr.log</code> | 5644 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/prepared-image.json</code> | 110 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 3885 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 134 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 656 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 947 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 156 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 6189 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 4893 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 7890 | Build/source identity and RPM header/file manifest |
| <code>build/rpmbuild.log</code> | 11339 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 4632 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 879 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 4385 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 39 | Container removal result |
| <code>runtime/container-isolation.json</code> | 1036 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 303 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52361 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 8373 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-1.nor.it20261212on.x86_64.rpm dbus-tools; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 37 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' rtkit; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3474 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 922 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 681 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 6 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/rtkit/rtkit-test; exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V rtkit; exit 0; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 6 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/rtkit/rtkit-test; exit 0; step owners-000 |
| <code>runtime/polkit-package-files.log</code> | 1838 | Command output: rpm -ql polkit; exit 0; step polkit-package-files |
| <code>runtime/private-polkit-daemon.log</code> | 0 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/private-rtkit-daemon.log</code> | 208 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/private-system-bus.log</code> | 0 | Command output: sh -c 'mkdir -p /run/dbus; dbus-daemon --system --fork --nopidfile'; exit 0; step private-system-bus |
| <code>runtime/result.json</code> | 8213 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V rtkit; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 14 | Command output: /usr/bin/rtkitctl --version; exit 0; step smoke-0 |
| <code>runtime/temporary-polkit-fixture.rules</code> | 239 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/test-0000.log</code> | 359 | Output selected for final test result: /usr/libexec/installed-tests/rtkit/rtkit-test |
| <code>runtime/test-prerequisites-nevra.log</code> | 33 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools; exit 0; step test-prerequisites-nevra |
