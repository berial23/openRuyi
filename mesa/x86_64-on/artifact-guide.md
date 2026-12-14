# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 20634548 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt</code> | 44105 | Supporting file retained by the recorded build/test scenario |
| <code>OBS/buildinfo.xml</code> | 813 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 154 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 8028 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml</code> | 824 | OBS job identity and worker/build statistics |
| <code>build-dependency-preparation/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/build-result.json</code> | 6268 | Native build command arguments, exit codes and produced RPM identities |
| <code>build-dependency-preparation/buildrequires.log</code> | 972 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build-dependency-preparation/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/command.json</code> | 653 | Recorded container invocation, image, permissions and mounts. |
| <code>build-dependency-preparation/container-isolation.json</code> | 946 | Image identity, permissions, mounts/isolation and final container state |
| <code>build-dependency-preparation/container.log</code> | 191 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpms.log</code> | 9334 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/expanded-spec.log</code> | 12063 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build-dependency-preparation/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-base-tools.log</code> | 772 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-base-tools.stderr.log</code> | 2658 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-buildrequires.log</code> | 10199 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-buildrequires.stderr.log</code> | 18600 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/prepared-image.json</code> | 110 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/architecture.log</code> | 7 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 5925 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 972 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 647 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 947 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 155 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 9334 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/expanded-spec.log</code> | 12217 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 66305 | Build/source identity and RPM header/file manifest |
| <code>build/rpmbuild.log</code> | 20536760 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 9014 | Captured stderr of the corresponding recorded command |
| <code>runtime/architecture.log</code> | 7 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2696 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 800 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 27917 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 38 | Container removal result |
| <code>runtime/container-isolation.json</code> | 955 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 291 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/harness.py</code> | 52954 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 7628 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.1-1.nor.it20261211on.x86_64.rpm /bundle/rpms/mesa-dril-26.3.1-1.nor.it2 … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 413 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3882 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 8332 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 8332 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 200 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/intel_gfx11_mi_builder_test /usr/bin/intel_gfx125_mi_builder_test /usr/bin/intel_gfx12_mi_builder_test /usr/bin/intel_gfx20_mi_builder_test /usr/bin/intel_gfx30_mi_builder_test /usr/bin/intel_gfx7_ … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers; exit 0; step inventory-rpm-integrity |
| <code>runtime/mesa-vulkan-license-files.log</code> | 53 | Command output: rpm -qL mesa-vulkan-drivers; exit 0; step mesa-vulkan-license-files |
| <code>runtime/mesa-vulkan-license-header.log</code> | 21 | Command output: rpm -q --qf '%{LICENSE}<br>' mesa-vulkan-drivers; exit 0; step mesa-vulkan-license-header |
| <code>runtime/owners-000.log</code> | 200 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/intel_gfx11_mi_builder_test /usr/bin/intel_gfx125_mi_builder_test /usr/bin/intel_gfx12_mi_builder_test /usr/bin/intel_gfx20_mi_builder_test /usr/bin/intel_gfx30_mi_builder_test /usr/bin/intel_gfx7_ … (full arguments below); exit 0; step owners-000 |
| <code>runtime/result.json</code> | 24550 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 30 | Command output: python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'; exit 0; step smoke-0 |
