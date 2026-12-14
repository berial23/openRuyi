# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>OBS/build.log</code> | 20190375 | Complete RPM build output, including build-time checks |
| <code>OBS/buildenv.txt.error.json</code> | 70 | Structured supporting build, source, RPM or scenario metadata |
| <code>OBS/buildinfo.xml</code> | 909 | OBS build inputs, dependencies and target configuration |
| <code>OBS/history.xml</code> | 16 | OBS source revision and performed build identity |
| <code>OBS/manifest.json</code> | 7412 | Build/source identity and RPM header/file manifest |
| <code>OBS/statistics.xml.error.json</code> | 72 | OBS job identity and worker/build statistics |
| <code>build-dependency-preparation/architecture.log</code> | 8 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/build-result.json</code> | 6268 | Native build command arguments, exit codes and produced RPM identities |
| <code>build-dependency-preparation/buildrequires.log</code> | 972 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build-dependency-preparation/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/command.json</code> | 656 | Recorded container invocation, image, permissions and mounts. |
| <code>build-dependency-preparation/container-isolation.json</code> | 948 | Image identity, permissions, mounts/isolation and final container state |
| <code>build-dependency-preparation/container.log</code> | 191 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/environment-rpms.log</code> | 9553 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build-dependency-preparation/expanded-spec.log</code> | 12199 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build-dependency-preparation/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-base-tools.log</code> | 10367 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-base-tools.stderr.log</code> | 18440 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/install-buildrequires.log</code> | 11023 | Supporting file retained by the recorded build/test scenario |
| <code>build-dependency-preparation/install-buildrequires.stderr.log</code> | 19107 | Captured stderr of the corresponding recorded command |
| <code>build-dependency-preparation/prepared-image.json</code> | 111 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/architecture.log</code> | 8 | Supporting file retained by the recorded build/test scenario |
| <code>build/architecture.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/build-result.json</code> | 3470 | Native build command arguments, exit codes and produced RPM identities |
| <code>build/buildrequires.log</code> | 972 | Resolved SPEC build dependencies for the selected ON/OFF build |
| <code>build/buildrequires.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/command.json</code> | 650 | Recorded container invocation, image, permissions and mounts. |
| <code>build/container-isolation.json</code> | 948 | Image identity, permissions, mounts/isolation and final container state |
| <code>build/container.log</code> | 170 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.log</code> | 0 | Supporting file retained by the recorded build/test scenario |
| <code>build/dependency-check.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-python.log</code> | 14 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-python.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpm.log</code> | 18 | Supporting file retained by the recorded build/test scenario |
| <code>build/environment-rpm.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/environment-rpms.log</code> | 9553 | Package inventory of the isolated build/test container |
| <code>build/environment-rpms.stderr.log</code> | 0 | Package inventory of the isolated build/test container |
| <code>build/exception.log</code> | 425 | Captured exception/failed-stage explanation from this build or test runner |
| <code>build/expanded-spec.log</code> | 12353 | Complete macro-expanded SPEC for the selected ON/OFF build |
| <code>build/expanded-spec.stderr.log</code> | 0 | Captured stderr of the corresponding recorded command |
| <code>build/manifest.json</code> | 1004 | Build/source identity and RPM header/file manifest |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/install-log.txt</code> | 7290 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/meson-log.txt</code> | 402999 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/meson-setup.txt</code> | 29768 | Supporting file retained by the recorded build/test scenario |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/testlog.json</code> | 1643381 | Structured supporting build, source, RPM or scenario metadata |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/testlog.junit.xml</code> | 1229122 | OBS source/build configuration or identity metadata |
| <code>build/meson-logs/mesa-26.3.1-build__mesa-26.3.1__riscv64-openruyi-linux__meson-logs/testlog.txt</code> | 1502278 | Supporting file retained by the recorded build/test scenario |
| <code>build/rpmbuild.log</code> | 20084052 | Complete RPM build output, including build-time checks |
| <code>build/rpmbuild.stderr.log</code> | 8272 | Captured stderr of the corresponding recorded command |
