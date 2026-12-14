# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>analysis/entry-assessment-overrides.json</code> | 801 | Structured supporting build, source, RPM or scenario metadata |
| <code>analysis/pipewire-riscv64-failure-analysis.json</code> | 1016 | Structured supporting build, source, RPM or scenario metadata |
| <code>analysis/pipewire-source-prerequisites.json</code> | 3438 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/binaries-after.xml</code> | 6481 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 6481 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 1914235 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 57919 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 59312 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 154 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 489547 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 745 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 796 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 354203 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 44 | Container removal result |
| <code>runtime/container-isolation.json</code> | 955 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 138 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52232 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 32722 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/pipewire-1.5.84-3.1.nor.it20261201off.riscv64.rpm /bundle/rpms/pipewire-jack-1.5.84 … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 97 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' pipewire pipewire-jack; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 6738 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/result.json</code> | 3908 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/smoke-0.log</code> | 82 | Command output: /usr/bin/pipewire --version; exit 0; step smoke-0 |
