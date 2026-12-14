# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>build/binaries-after.xml</code> | 351 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 351 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 39006 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 29540 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 28723 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 151 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 15244 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 736 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 882 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 3697 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 40 | Container removal result |
| <code>runtime/container-isolation.json</code> | 1036 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 303 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52232 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 7612 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/rtkit-0.14-3.1.nor.it20261201on.riscv64.rpm dbus-tools; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 40 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' rtkit; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3700 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 922 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 681 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 6 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/rtkit/rtkit-test; exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V rtkit; exit 0; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 6 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/rtkit/rtkit-test; exit 0; step owners-000 |
| <code>runtime/polkit-package-files.log</code> | 1838 | Command output: rpm -ql polkit; exit 0; step polkit-package-files |
| <code>runtime/private-polkit-daemon.log</code> | 0 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/private-rtkit-daemon.log</code> | 208 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/private-system-bus.log</code> | 0 | Command output: sh -c 'mkdir -p /run/dbus; dbus-daemon --system --fork --nopidfile'; exit 0; step private-system-bus |
| <code>runtime/result.json</code> | 8231 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V rtkit; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 14 | Command output: /usr/bin/rtkitctl --version; exit 0; step smoke-0 |
| <code>runtime/temporary-polkit-fixture.rules</code> | 239 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/test-0000.log</code> | 359 | Output selected for final test result: /usr/libexec/installed-tests/rtkit/rtkit-test |
| <code>runtime/test-prerequisites-nevra.log</code> | 34 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus-tools; exit 0; step test-prerequisites-nevra |
