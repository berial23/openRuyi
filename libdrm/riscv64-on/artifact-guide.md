# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>build/binaries-after.xml</code> | 471 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 471 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 186921 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 27786 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 26982 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 154 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 28976 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 740 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 809 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 7889 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container.log</code> | 427 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/entry-00001.log</code> | 748 | Output selected for final test result: /usr/bin/drmdevice |
| <code>runtime/entry-00008.log</code> | 594 | Output selected for final test result: /usr/bin/modeprint |
| <code>runtime/entry-00009.log</code> | 505 | Output selected for final test result: /usr/bin/modetest |
| <code>runtime/entry-00018.log</code> | 169 | Output selected for final test result: /usr/bin/vbltest |
| <code>runtime/harness.py</code> | 52232 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 2511 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201on.riscv64.rpm; exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 44 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' libdrm; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3161 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 17653 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 15351 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 133 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/amdgpu_stress /usr/bin/drmdevice /usr/bin/etnaviv_2d_test /usr/bin/etnaviv_bo_cache_test /usr/bin/etnaviv_cmd_stream_test /usr/bin/exynos_fimg2d_event /usr/bin/exynos_fimg2d_perf /usr/bin/exynos_fi … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V libdrm; exit 0; step inventory-rpm-integrity |
| <code>runtime/owners-000.log</code> | 133 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/amdgpu_stress /usr/bin/drmdevice /usr/bin/etnaviv_2d_test /usr/bin/etnaviv_bo_cache_test /usr/bin/etnaviv_cmd_stream_test /usr/bin/exynos_fimg2d_event /usr/bin/exynos_fimg2d_perf /usr/bin/exynos_fi … (full arguments below); exit 0; step owners-000 |
| <code>runtime/result.json</code> | 36880 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V libdrm; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 15 | Command output: python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'; exit 0; step smoke-0 |
