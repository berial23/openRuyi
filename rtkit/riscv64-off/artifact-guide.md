# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>build/binaries-after.xml</code> | 353 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 353 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 38803 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 29504 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 28696 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 151 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 14728 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 738 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 885 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 3473 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 41 | Container removal result |
| <code>runtime/container-isolation.json</code> | 1036 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 165 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52232 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 7640 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-3.1.nor.it20261201off.riscv64.rpm dbus-tools; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 41 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' rtkit; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3701 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/result.json</code> | 3677 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/smoke-0.log</code> | 14 | Command output: /usr/bin/rtkitctl --version; exit 0; step smoke-0 |
| <code>runtime/test-prerequisites-nevra.log</code> | 34 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools; exit 0; step test-prerequisites-nevra |
