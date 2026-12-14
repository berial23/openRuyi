# What every archive file contains

[Profile overview](README.md) · [Test commands/results](tests.md)

Every numbered log below is mapped to its test or actual command and exit status. These original files are optional; the profile report already shows the result, arguments and key output.

| Archive member | Bytes | Meaning / command |
|---|---:|---|
| <code>build/binaries-after.xml</code> | 675 | Complete list of produced binary RPM files |
| <code>build/binaries-before.xml</code> | 675 | Complete list of produced binary RPM files |
| <code>build/build.log</code> | 415520 | Complete RPM build output, including build-time checks |
| <code>build/buildenv.txt</code> | 29079 | Supporting file retained by the recorded build/test scenario |
| <code>build/buildinfo.xml</code> | 28355 | OBS build inputs, dependencies and target configuration |
| <code>build/history.xml</code> | 153 | OBS source revision and performed build identity |
| <code>build/manifest.json</code> | 75658 | Build/source identity and RPM header/file manifest |
| <code>build/statistics.xml</code> | 738 | OBS job identity and worker/build statistics |
| <code>runtime/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/command.json</code> | 754 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/config.json</code> | 88173 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/container-cleanup.log</code> | 34 | Container removal result |
| <code>runtime/container-isolation.json</code> | 954 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/container.log</code> | 3758 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/entry-00000.log</code> | 50 | Command output: env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap; exit 0; step entry-00000 |
| <code>runtime/entry-00001.log</code> | 50 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap; exit 0; step entry-00001 |
| <code>runtime/entry-00002.log</code> | 48 | Output selected for final test result: /usr/share/installed-tests/dbus/test-apparmor-activation.sh.test |
| <code>runtime/entry-00003.log</code> | 48 | Output selected for final test result: /usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test |
| <code>runtime/entry-00004.log</code> | 480 | Output selected for final test result: /usr/share/installed-tests/dbus/test-assertions.test |
| <code>runtime/entry-00005.log</code> | 480 | Output selected for final test result: /usr/share/installed-tests/dbus/test-assertions_with_config.test |
| <code>runtime/entry-00006.log</code> | 363 | Output selected for final test result: /usr/share/installed-tests/dbus/test-atomic.test |
| <code>runtime/entry-00007.log</code> | 401 | Output selected for final test result: /usr/share/installed-tests/dbus/test-atomic_with_config.test |
| <code>runtime/entry-00008.log</code> | 270 | Output selected for final test result: /usr/share/installed-tests/dbus/test-corrupt.test |
| <code>runtime/entry-00009.log</code> | 270 | Output selected for final test result: /usr/share/installed-tests/dbus/test-corrupt_with_config.test |
| <code>runtime/entry-00010.log</code> | 317 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test |
| <code>runtime/entry-00011.log</code> | 317 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test |
| <code>runtime/entry-00012.log</code> | 771 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test |
| <code>runtime/entry-00013.log</code> | 780 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test |
| <code>runtime/entry-00014.log</code> | 8828 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon.test |
| <code>runtime/entry-00015.log</code> | 250989 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap; exit 0; step entry-00015 |
| <code>runtime/entry-00016.log</code> | 1479 | Output selected for final test result: /usr/share/installed-tests/dbus/test-desktop-file.test |
| <code>runtime/entry-00017.log</code> | 1479 | Output selected for final test result: /usr/share/installed-tests/dbus/test-desktop-file_with_config.test |
| <code>runtime/entry-00018.log</code> | 521 | Output selected for final test result: /usr/share/installed-tests/dbus/test-fdpass.test |
| <code>runtime/entry-00019.log</code> | 521 | Output selected for final test result: /usr/share/installed-tests/dbus/test-fdpass_with_config.test |
| <code>runtime/entry-00020.log</code> | 369 | Output selected for final test result: /usr/share/installed-tests/dbus/test-hash.test |
| <code>runtime/entry-00021.log</code> | 407 | Output selected for final test result: /usr/share/installed-tests/dbus/test-hash_with_config.test |
| <code>runtime/entry-00022.log</code> | 973 | Output selected for final test result: /usr/share/installed-tests/dbus/test-header-fields.test |
| <code>runtime/entry-00023.log</code> | 973 | Output selected for final test result: /usr/share/installed-tests/dbus/test-header-fields_with_config.test |
| <code>runtime/entry-00024.log</code> | 3087 | Output selected for final test result: /usr/share/installed-tests/dbus/test-loopback.test |
| <code>runtime/entry-00025.log</code> | 3087 | Output selected for final test result: /usr/share/installed-tests/dbus/test-loopback_with_config.test |
| <code>runtime/entry-00026.log</code> | 260 | Output selected for final test result: /usr/share/installed-tests/dbus/test-marshal.test |
| <code>runtime/entry-00027.log</code> | 260 | Output selected for final test result: /usr/share/installed-tests/dbus/test-marshal_with_config.test |
| <code>runtime/entry-00028.log</code> | 2181 | Output selected for final test result: /usr/share/installed-tests/dbus/test-message.test |
| <code>runtime/entry-00029.log</code> | 2181 | Output selected for final test result: /usr/share/installed-tests/dbus/test-message_with_config.test |
| <code>runtime/entry-00030.log</code> | 2052 | Output selected for final test result: /usr/share/installed-tests/dbus/test-misc-internals.test |
| <code>runtime/entry-00031.log</code> | 2090 | Output selected for final test result: /usr/share/installed-tests/dbus/test-misc-internals_with_config.test |
| <code>runtime/entry-00032.log</code> | 24279 | Output selected for final test result: /usr/share/installed-tests/dbus/test-monitor.test |
| <code>runtime/entry-00033.log</code> | 63435 | Output selected for final test result: /usr/share/installed-tests/dbus/test-monitor_with_config.test |
| <code>runtime/entry-00034.log</code> | 45 | Output selected for final test result: /usr/share/installed-tests/dbus/test-printf.test |
| <code>runtime/entry-00035.log</code> | 45 | Output selected for final test result: /usr/share/installed-tests/dbus/test-printf_with_config.test |
| <code>runtime/entry-00036.log</code> | 816 | Output selected for final test result: /usr/share/installed-tests/dbus/test-refs.test |
| <code>runtime/entry-00037.log</code> | 816 | Output selected for final test result: /usr/share/installed-tests/dbus/test-refs_with_config.test |
| <code>runtime/entry-00038.log</code> | 2618 | Output selected for final test result: /usr/share/installed-tests/dbus/test-relay.test |
| <code>runtime/entry-00039.log</code> | 2618 | Output selected for final test result: /usr/share/installed-tests/dbus/test-relay_with_config.test |
| <code>runtime/entry-00040.log</code> | 1661 | Output selected for final test result: /usr/share/installed-tests/dbus/test-sd-activation.test |
| <code>runtime/entry-00041.log</code> | 5783 | Output selected for final test result: /usr/share/installed-tests/dbus/test-sd-activation_with_config.test |
| <code>runtime/entry-00042.log</code> | 234 | Output selected for final test result: /usr/share/installed-tests/dbus/test-server-oom.test |
| <code>runtime/entry-00043.log</code> | 234 | Output selected for final test result: /usr/share/installed-tests/dbus/test-server-oom_with_config.test |
| <code>runtime/entry-00044.log</code> | 1638 | Output selected for final test result: /usr/share/installed-tests/dbus/test-shell.test |
| <code>runtime/entry-00045.log</code> | 1638 | Output selected for final test result: /usr/share/installed-tests/dbus/test-shell_with_config.test |
| <code>runtime/entry-00046.log</code> | 351 | Output selected for final test result: /usr/share/installed-tests/dbus/test-strings.test |
| <code>runtime/entry-00047.log</code> | 389 | Output selected for final test result: /usr/share/installed-tests/dbus/test-strings_with_config.test |
| <code>runtime/entry-00048.log</code> | 291 | Output selected for final test result: /usr/share/installed-tests/dbus/test-syntax.test |
| <code>runtime/entry-00049.log</code> | 291 | Output selected for final test result: /usr/share/installed-tests/dbus/test-syntax_with_config.test |
| <code>runtime/entry-00050.log</code> | 455 | Output selected for final test result: /usr/share/installed-tests/dbus/test-sysdeps.test |
| <code>runtime/entry-00051.log</code> | 584 | Output selected for final test result: /usr/share/installed-tests/dbus/test-sysdeps_with_config.test |
| <code>runtime/entry-00052.log</code> | 138 | Output selected for final test result: /usr/share/installed-tests/dbus/test-syslog.test |
| <code>runtime/entry-00053.log</code> | 138 | Output selected for final test result: /usr/share/installed-tests/dbus/test-syslog_with_config.test |
| <code>runtime/entry-00054.log</code> | 816 | Output selected for final test result: /usr/share/installed-tests/dbus/test-uid-permissions.test |
| <code>runtime/entry-00055.log</code> | 564 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap; exit 0; step entry-00055 |
| <code>runtime/entry-00056.log</code> | 386 | Output selected for final test result: /usr/share/installed-tests/dbus/test-userdb.test |
| <code>runtime/entry-00057.log</code> | 386 | Output selected for final test result: /usr/share/installed-tests/dbus/test-userdb_with_config.test |
| <code>runtime/entry-00058.log</code> | 159 | Output selected for final test result: /usr/share/installed-tests/dbus/test-variant.test |
| <code>runtime/entry-00059.log</code> | 159 | Output selected for final test result: /usr/share/installed-tests/dbus/test-variant_with_config.test |
| <code>runtime/entry-00061.log</code> | 64 | Output selected for final test result: /usr/libexec/installed-tests/dbus/manual-backtrace |
| <code>runtime/entry-00062.log</code> | 527 | Output selected for final test result: /usr/libexec/installed-tests/dbus/manual-dir-iter |
| <code>runtime/entry-00063.log</code> | 171820 | Output selected for final test result: /usr/libexec/installed-tests/dbus/manual-tcp |
| <code>runtime/entry-00064.log</code> | 1009 | Command output: /usr/libexec/installed-tests/dbus/manual-test-thread-blocking; exit -6; step entry-00064 |
| <code>runtime/fd-limits/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/fd-limits/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/fd-limits/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/fd-limits/cleanup.log</code> | 40 | Container removal result |
| <code>runtime/fd-limits/command.json</code> | 1133 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/fd-limits/config.json</code> | 88173 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/fd-limits/container-isolation.json</code> | 958 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/fd-limits/container.log</code> | 359 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/fd-limits/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/fd-limits/entry-00015.log</code> | 241258 | Output selected for final test result: /usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test |
| <code>runtime/fd-limits/harness.py</code> | 55789 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/fd-limits/install.log</code> | 4378 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.no … (full arguments below); exit 0; step install |
| <code>runtime/fd-limits/installed-nevra.log</code> | 135 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/fd-limits/installed-rpms.log</code> | 3389 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/fd-limits/installed-test-inventory.json</code> | 124274 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/fd-limits/inventory-owners-000.log</code> | 506 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/fd-limits/inventory-owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/fd-limits/inventory-owners-002.log</code> | 190 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/fd-limits/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step inventory-rpm-integrity |
| <code>runtime/fd-limits/owners-000.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below); exit 0; step owners-000 |
| <code>runtime/fd-limits/owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below); exit 0; step owners-001 |
| <code>runtime/fd-limits/owners-002.log</code> | 180 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below); exit 0; step owners-002 |
| <code>runtime/fd-limits/request.json</code> | 188 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/fd-limits/result.json</code> | 130795 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/fd-limits/rpm-verify.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step rpm-verify |
| <code>runtime/fd-limits/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
| <code>runtime/harness.py</code> | 55352 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/install.log</code> | 4378 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.no … (full arguments below); exit 0; step install |
| <code>runtime/installed-nevra.log</code> | 135 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/installed-rpms.log</code> | 3389 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/installed-test-inventory-final.json</code> | 152401 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/installed-test-inventory.json</code> | 124274 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/inventory-owners-000.log</code> | 506 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/inventory-owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/inventory-owners-002.log</code> | 190 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step inventory-rpm-integrity |
| <code>runtime/normal-thread-scenario/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/normal-thread-scenario/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/normal-thread-scenario/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/normal-thread-scenario/cleanup.log</code> | 53 | Container removal result |
| <code>runtime/normal-thread-scenario/command.json</code> | 1115 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/normal-thread-scenario/config.json</code> | 88173 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/normal-thread-scenario/container-isolation.json</code> | 928 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/normal-thread-scenario/container.log</code> | 333 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/normal-thread-scenario/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/normal-thread-scenario/entry-00064.log</code> | 1695 | Output selected for final test result: /usr/libexec/installed-tests/dbus/manual-test-thread-blocking |
| <code>runtime/normal-thread-scenario/harness.py</code> | 55823 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/normal-thread-scenario/install.log</code> | 4378 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.no … (full arguments below); exit 0; step install |
| <code>runtime/normal-thread-scenario/installed-nevra.log</code> | 135 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/normal-thread-scenario/installed-rpms.log</code> | 3389 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/normal-thread-scenario/installed-test-inventory.json</code> | 124274 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/normal-thread-scenario/inventory-owners-000.log</code> | 506 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/normal-thread-scenario/inventory-owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/normal-thread-scenario/inventory-owners-002.log</code> | 190 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/normal-thread-scenario/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step inventory-rpm-integrity |
| <code>runtime/normal-thread-scenario/owners-000.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below); exit 0; step owners-000 |
| <code>runtime/normal-thread-scenario/owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below); exit 0; step owners-001 |
| <code>runtime/normal-thread-scenario/owners-002.log</code> | 180 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below); exit 0; step owners-002 |
| <code>runtime/normal-thread-scenario/request.json</code> | 182 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/normal-thread-scenario/result.json</code> | 133621 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/normal-thread-scenario/rpm-verify.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step rpm-verify |
| <code>runtime/normal-thread-scenario/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
| <code>runtime/owners-000.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below); exit 0; step owners-000 |
| <code>runtime/owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below); exit 0; step owners-001 |
| <code>runtime/owners-002.log</code> | 180 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below); exit 0; step owners-002 |
| <code>runtime/private-fixtures/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/private-fixtures/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/private-fixtures/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/private-fixtures/cleanup.log</code> | 47 | Container removal result |
| <code>runtime/private-fixtures/command.json</code> | 1091 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/private-fixtures/config.json</code> | 88173 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/private-fixtures/container-isolation.json</code> | 927 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/private-fixtures/container.log</code> | 545 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/private-fixtures/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/private-fixtures/entry-00000.log</code> | 598 | Output selected for final test result: /usr/share/installed-tests/dbus/integration/transient-services.sh.test |
| <code>runtime/private-fixtures/entry-00001.log</code> | 598 | Output selected for final test result: /usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test |
| <code>runtime/private-fixtures/entry-00015.log</code> | 257333 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap; exit 0; step entry-00015 |
| <code>runtime/private-fixtures/entry-00055.log</code> | 564 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap; exit 0; step entry-00055 |
| <code>runtime/private-fixtures/harness.py</code> | 55823 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/private-fixtures/install.log</code> | 4378 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.no … (full arguments below); exit 0; step install |
| <code>runtime/private-fixtures/installed-nevra.log</code> | 135 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/private-fixtures/installed-rpms.log</code> | 3389 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/private-fixtures/installed-test-inventory.json</code> | 124274 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/private-fixtures/inventory-owners-000.log</code> | 506 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/private-fixtures/inventory-owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/private-fixtures/inventory-owners-002.log</code> | 190 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/private-fixtures/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step inventory-rpm-integrity |
| <code>runtime/private-fixtures/owners-000.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below); exit 0; step owners-000 |
| <code>runtime/private-fixtures/owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below); exit 0; step owners-001 |
| <code>runtime/private-fixtures/owners-002.log</code> | 180 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below); exit 0; step owners-002 |
| <code>runtime/private-fixtures/private-session-bus.log</code> | 1820 | Private fixture/configuration used by the recorded test scenario |
| <code>runtime/private-fixtures/request.json</code> | 313 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/private-fixtures/result.json</code> | 140005 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/private-fixtures/rpm-verify.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step rpm-verify |
| <code>runtime/private-fixtures/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
| <code>runtime/privileged-cases/architecture.log</code> | 8 | Command output: rpm --eval '%{_arch}'; exit 0; step architecture |
| <code>runtime/privileged-cases/base-harness.py</code> | 27841 | Shared RPM installation, ownership checks and process execution functions. |
| <code>runtime/privileged-cases/baseline-rpms.log</code> | 2904 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step baseline-rpms |
| <code>runtime/privileged-cases/cleanup.log</code> | 47 | Container removal result |
| <code>runtime/privileged-cases/command.json</code> | 1091 | Recorded container invocation, image, permissions and mounts. |
| <code>runtime/privileged-cases/config.json</code> | 88173 | Exact RPM names/hashes, expected test payload, dependencies and fixture settings. |
| <code>runtime/privileged-cases/container-isolation.json</code> | 927 | Image identity, permissions, mounts/isolation and final container state |
| <code>runtime/privileged-cases/container.log</code> | 425 | Supporting private fixture/scenario output; final verdict uses the mapped test output above |
| <code>runtime/privileged-cases/dependency-check.log</code> | 0 | Command output: dnf check; exit 0; step dependency-check |
| <code>runtime/privileged-cases/entry-00015.log</code> | 253470 | Command output: env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap; exit 0; step entry-00015 |
| <code>runtime/privileged-cases/entry-00055.log</code> | 1140 | Output selected for final test result: /usr/share/installed-tests/dbus/test-uid-permissions_with_config.test |
| <code>runtime/privileged-cases/harness.py</code> | 55789 | Performs this profile’s installation, file checks, smoke commands and installed-test execution. |
| <code>runtime/privileged-cases/install.log</code> | 4378 | Command output: dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/dbus-common-1.16.6-1.1.no … (full arguments below); exit 0; step install |
| <code>runtime/privileged-cases/installed-nevra.log</code> | 135 | Command output: rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}<br>' dbus dbus-common dbus-tools; exit 0; step installed-nevra |
| <code>runtime/privileged-cases/installed-rpms.log</code> | 3389 | Command output: rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}<br>'; exit 0; step installed-rpms |
| <code>runtime/privileged-cases/installed-test-inventory.json</code> | 124274 | Complete installed-test files, roles, hashes and entry mapping |
| <code>runtime/privileged-cases/inventory-owners-000.log</code> | 506 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below); exit 0; step inventory-owners-000 |
| <code>runtime/privileged-cases/inventory-owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below); exit 0; step inventory-owners-001 |
| <code>runtime/privileged-cases/inventory-owners-002.log</code> | 190 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below); exit 0; step inventory-owners-002 |
| <code>runtime/privileged-cases/inventory-rpm-integrity.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step inventory-rpm-integrity |
| <code>runtime/privileged-cases/owners-000.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below); exit 0; step owners-000 |
| <code>runtime/privileged-cases/owners-001.log</code> | 500 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below); exit 0; step owners-001 |
| <code>runtime/privileged-cases/owners-002.log</code> | 180 | Command output: rpm -qf --qf '%{NAME}<br>' /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below); exit 0; step owners-002 |
| <code>runtime/privileged-cases/request.json</code> | 233 | Selects the private fixture scenario and installed entries used by this execution. |
| <code>runtime/privileged-cases/result.json</code> | 133741 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/privileged-cases/rpm-verify.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step rpm-verify |
| <code>runtime/privileged-cases/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
| <code>runtime/result.json</code> | 293034 | Structured installation/test outcome, phase commands and file inventory |
| <code>runtime/rpm-verify.log</code> | 0 | Command output: rpm -V dbus dbus-common dbus-tools; exit 0; step rpm-verify |
| <code>runtime/smoke-0.log</code> | 181 | Command output: /usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames; exit 0; step smoke-0 |
