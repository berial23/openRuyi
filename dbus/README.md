# dbus 1.16.6 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for dbus 1.16.6, disabled by default. RPMs were built, installed and tested with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstalled_tests`, its required `-Dmodular_tests` setting, the test dependencies, and the installed-test files in the main package. Existing package layout and build-time check configuration are preserved.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

[Results](#results) · [Findings](#findings) · [Environment](#environment) · [Installed files](#installed-files) · [Commands and results](#test-results)

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 14 passed with upstream skips; 6 skipped by upstream; 44 passed; 1 manual interaction required |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 14 passed with upstream skips; 6 skipped by upstream; 43 passed; 1 manual interaction required; 1 failed |

<a id="findings"></a>

## Findings and limits

All four builds and installations passed. The riscv64 ON `manual-test-thread-blocking` process aborted with **SIGABRT (exit -6)**: its threaded reply-latency assertion measured **13,527,365 µs against a fixed 10,000,000 µs limit**. This failure is retained.

Each ON profile also has six upstream-skipped entries and one manual entry requiring the specified operator scenario. Fourteen completed entries include upstream-skipped subcases; their skip messages appear in the command/result table.

<a id="environment"></a>

## Environment

Fresh native openRuyi Creek containers were used for installation and runtime tests. Host package inventories were unchanged and the test containers were removed.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |
| Kernel | 7.3.6-200.fc44.x86_64 | 7.3.4-2.0_561.1.or |
| Podman | 5.8.9 | 5.8.2 |
| Firmware | VMW201.00V.21805430.B64.2305221830 | 2022.10-g1f3cd97b |

RISC-V RPMs were built by OBS from the submitted source revision. The x86_64 RPMs were built from the identical committed SPEC and source archives in native openRuyi containers: OBS could not resolve Meson's Python ABI 3.14 dependency because its x86_64 repository offered Python 3.15. The native build containers supplied the matching Python 3.14 build environment. No package-recipe or source changes were applied for the fallback.

D-Bus testing used private session buses and UID 2000 for ordinary cases, with isolated UID 0 and file-descriptor-limit scenarios for tests requiring those privileges.

<a id="installed-files"></a>

## Installed test files

| Installed file group | x86_64 ON paths | riscv64 ON paths | Purpose |
|---|---:|---:|---|
| Test data / configuration | 136 | 136 | Input files, expected output, fixtures and configuration |
| Test descriptor | 60 | 60 | GNOME installed-test metadata naming the executable |
| Program referenced by a test descriptor | 30 | 30 | Executable named by a descriptor; not a second independent test |
| Helper program | 5 | 5 | Supporting executable rather than an independent test |
| Symbolic link | 2 | 2 | References to other installed test payload |
| Test program or descriptor | 5 | 5 | Independent test programs / installed test entries |

Helpers, data, descriptors and their executables are not counted as extra successful tests.

<details>
<summary>Both architectures: identical installed path lists — every installed file name</summary>

### Test data / configuration (136)

```text
/usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script
/usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script
/usr/libexec/installed-tests/dbus/data/auth/cancel.auth-script
/usr/libexec/installed-tests/dbus/data/auth/client-out-of-mechanisms.auth-script
/usr/libexec/installed-tests/dbus/data/auth/cookie-sha1-username.auth-script
/usr/libexec/installed-tests/dbus/data/auth/cookie-sha1.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-auto.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-failed.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-root.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-silly.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-successful.auth-script
/usr/libexec/installed-tests/dbus/data/auth/external-username.auth-script
/usr/libexec/installed-tests/dbus/data/auth/extra-bytes.auth-script
/usr/libexec/installed-tests/dbus/data/auth/fail-after-n-attempts.auth-script
/usr/libexec/installed-tests/dbus/data/auth/fallback.auth-script
/usr/libexec/installed-tests/dbus/data/auth/invalid-command-client.auth-script
/usr/libexec/installed-tests/dbus/data/auth/invalid-command.auth-script
/usr/libexec/installed-tests/dbus/data/auth/invalid-hex-encoding.auth-script
/usr/libexec/installed-tests/dbus/data/auth/mechanisms.auth-script
/usr/libexec/installed-tests/dbus/data/dbus-installed-tests.aaprofile
/usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-1.conf
/usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-2.conf
/usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic.d/basic.conf
/usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/basic.d/basic.conf
/usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-1.conf
/usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-2.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-mode.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute-2.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-element.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-limit.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-1.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-2.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-1.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-2.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-3.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/double-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/impossible-send.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/limit-no-name.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/ludicrous-limit.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/negative-limit.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/non-numeric-limit.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/not-well-formed.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-at-console.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-context.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-rule-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-contradiction.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-member-no-path.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-mixed.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-attributes.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-rule-attribute.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/send-and-receive.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/truncated-file.conf
/usr/libexec/installed-tests/dbus/data/invalid-config-files/unknown-limit.conf
/usr/libexec/installed-tests/dbus/data/invalid-messages/boolean-has-no-value.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw.hex
/usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw.hex
/usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw.hex
/usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw.hex
/usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw
/usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw.hex
/usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoExec.service
/usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoService.service
/usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoUser.service
/usr/libexec/installed-tests/dbus/data/sha-1/Readme.txt
/usr/libexec/installed-tests/dbus/data/sha-1/bit-hashes.sha1
/usr/libexec/installed-tests/dbus/data/sha-1/bit-messages.sha1
/usr/libexec/installed-tests/dbus/data/sha-1/byte-hashes.sha1
/usr/libexec/installed-tests/dbus/data/sha-1/byte-messages.sha1
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDenied.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDeniedByAppArmorLabel.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDenied.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorLabel.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorName.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByNonexistentAppArmorLabel.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.SendPrefixAllowed.internal.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.internal.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable1.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable2.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable3.service
/usr/libexec/installed-tests/dbus/data/systemd-activation/org.freedesktop.systemd1.service
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-fail.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-pass.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/many-rules.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/no-activation.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.d/test.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/tmp-session-like-system.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/as-another-user.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/basic.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/basic.d/basic.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/check-own-rules.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/entities.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/finite-timeout.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/forbidding.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/incoming-limit.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/limit-containers.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/listen-autolaunch-win.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/listen-unix-runtime.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/many-rules.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-completed-connections.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-connections-per-user.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-containers.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-match-rules-per-connection.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-names-per-connection.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/max-replies-per-connection.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/minimal.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/multi-user.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/pending-fd-timeout.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/send-destination-prefix-rules.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/standard-session-dirs.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/systemd-activation.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/tmp-session.conf
/usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw
/usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw.hex
/usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw
/usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw.hex
/usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteEchoService.service
/usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteSegfaultService.service
/usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service
/usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuite.PrivServer.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteEchoService.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteForkingEchoService.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteSegfaultService.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service
/usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service
```

### Test descriptor (60)

```text
/usr/share/installed-tests/dbus/integration/transient-services.sh.test
/usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test
/usr/share/installed-tests/dbus/test-apparmor-activation.sh.test
/usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test
/usr/share/installed-tests/dbus/test-assertions.test
/usr/share/installed-tests/dbus/test-assertions_with_config.test
/usr/share/installed-tests/dbus/test-atomic.test
/usr/share/installed-tests/dbus/test-atomic_with_config.test
/usr/share/installed-tests/dbus/test-corrupt.test
/usr/share/installed-tests/dbus/test-corrupt_with_config.test
/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test
/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test
/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test
/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test
/usr/share/installed-tests/dbus/test-dbus-daemon.test
/usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test
/usr/share/installed-tests/dbus/test-desktop-file.test
/usr/share/installed-tests/dbus/test-desktop-file_with_config.test
/usr/share/installed-tests/dbus/test-fdpass.test
/usr/share/installed-tests/dbus/test-fdpass_with_config.test
/usr/share/installed-tests/dbus/test-hash.test
/usr/share/installed-tests/dbus/test-hash_with_config.test
/usr/share/installed-tests/dbus/test-header-fields.test
/usr/share/installed-tests/dbus/test-header-fields_with_config.test
/usr/share/installed-tests/dbus/test-loopback.test
/usr/share/installed-tests/dbus/test-loopback_with_config.test
/usr/share/installed-tests/dbus/test-marshal.test
/usr/share/installed-tests/dbus/test-marshal_with_config.test
/usr/share/installed-tests/dbus/test-message.test
/usr/share/installed-tests/dbus/test-message_with_config.test
/usr/share/installed-tests/dbus/test-misc-internals.test
/usr/share/installed-tests/dbus/test-misc-internals_with_config.test
/usr/share/installed-tests/dbus/test-monitor.test
/usr/share/installed-tests/dbus/test-monitor_with_config.test
/usr/share/installed-tests/dbus/test-printf.test
/usr/share/installed-tests/dbus/test-printf_with_config.test
/usr/share/installed-tests/dbus/test-refs.test
/usr/share/installed-tests/dbus/test-refs_with_config.test
/usr/share/installed-tests/dbus/test-relay.test
/usr/share/installed-tests/dbus/test-relay_with_config.test
/usr/share/installed-tests/dbus/test-sd-activation.test
/usr/share/installed-tests/dbus/test-sd-activation_with_config.test
/usr/share/installed-tests/dbus/test-server-oom.test
/usr/share/installed-tests/dbus/test-server-oom_with_config.test
/usr/share/installed-tests/dbus/test-shell.test
/usr/share/installed-tests/dbus/test-shell_with_config.test
/usr/share/installed-tests/dbus/test-strings.test
/usr/share/installed-tests/dbus/test-strings_with_config.test
/usr/share/installed-tests/dbus/test-syntax.test
/usr/share/installed-tests/dbus/test-syntax_with_config.test
/usr/share/installed-tests/dbus/test-sysdeps.test
/usr/share/installed-tests/dbus/test-sysdeps_with_config.test
/usr/share/installed-tests/dbus/test-syslog.test
/usr/share/installed-tests/dbus/test-syslog_with_config.test
/usr/share/installed-tests/dbus/test-uid-permissions.test
/usr/share/installed-tests/dbus/test-uid-permissions_with_config.test
/usr/share/installed-tests/dbus/test-userdb.test
/usr/share/installed-tests/dbus/test-userdb_with_config.test
/usr/share/installed-tests/dbus/test-variant.test
/usr/share/installed-tests/dbus/test-variant_with_config.test
```

### Program referenced by a test descriptor (30)

```text
/usr/libexec/installed-tests/dbus/integration/transient-services.sh
/usr/libexec/installed-tests/dbus/test-apparmor-activation.sh
/usr/libexec/installed-tests/dbus/test-assertions
/usr/libexec/installed-tests/dbus/test-atomic
/usr/libexec/installed-tests/dbus/test-corrupt
/usr/libexec/installed-tests/dbus/test-dbus-daemon
/usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop
/usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh
/usr/libexec/installed-tests/dbus/test-desktop-file
/usr/libexec/installed-tests/dbus/test-fdpass
/usr/libexec/installed-tests/dbus/test-hash
/usr/libexec/installed-tests/dbus/test-header-fields
/usr/libexec/installed-tests/dbus/test-loopback
/usr/libexec/installed-tests/dbus/test-marshal
/usr/libexec/installed-tests/dbus/test-message
/usr/libexec/installed-tests/dbus/test-misc-internals
/usr/libexec/installed-tests/dbus/test-monitor
/usr/libexec/installed-tests/dbus/test-printf
/usr/libexec/installed-tests/dbus/test-refs
/usr/libexec/installed-tests/dbus/test-relay
/usr/libexec/installed-tests/dbus/test-sd-activation
/usr/libexec/installed-tests/dbus/test-server-oom
/usr/libexec/installed-tests/dbus/test-shell
/usr/libexec/installed-tests/dbus/test-strings
/usr/libexec/installed-tests/dbus/test-syntax
/usr/libexec/installed-tests/dbus/test-sysdeps
/usr/libexec/installed-tests/dbus/test-syslog
/usr/libexec/installed-tests/dbus/test-uid-permissions
/usr/libexec/installed-tests/dbus/test-userdb
/usr/libexec/installed-tests/dbus/test-variant
```

### Helper program (5)

```text
/usr/bin/dbus-test-tool
/usr/libexec/installed-tests/dbus/test-apparmor-activation
/usr/libexec/installed-tests/dbus/test-service
/usr/libexec/installed-tests/dbus/test-sleep-forever
/usr/share/doc/dbus/examples/GetAllMatchRules.py
```

### Symbolic link (2)

```text
/usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.conf
/usr/libexec/installed-tests/dbus/data/valid-config-files/session.conf
```

### Test program or descriptor (5)

```text
/usr/libexec/installed-tests/dbus/manual-authz
/usr/libexec/installed-tests/dbus/manual-backtrace
/usr/libexec/installed-tests/dbus/manual-dir-iter
/usr/libexec/installed-tests/dbus/manual-tcp
/usr/libexec/installed-tests/dbus/manual-test-thread-blocking
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

The exact commands and exit codes are retained below. OFF profiles verify the optional test payload is absent; ON profiles verify its complete file list, ownership and permissions.

<a id="x86_64-off"></a>

<details>
<summary>x86_64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211off' \
  --define \
  'bcond_override_default_tests 0' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/dbus' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/dbus/dbus.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.nor.it20261211off.x86_64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.nor.it20261211off.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

</details>

<a id="x86_64-on"></a>

<details>
<summary>x86_64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (native openRuyi container rpmbuild).

```sh
rpmbuild \
  -ba \
  --define \
  'autorelease 1%{?dist}' \
  --define \
  'autochangelog %{nil}' \
  --define \
  'dist .nor.it20261211on' \
  --define \
  'bcond_override_default_tests 1' \
  --define \
  '_topdir /tmp/rpmbuild' \
  --define \
  '_sourcedir /bundle/dbus' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/dbus/dbus.spec
```

Exit: **0**.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.nor.it20261211on.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

</details>

<a id="riscv64-off"></a>

<details>
<summary>riscv64 / tests OFF — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201off.riscv64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.1.nor.it20261201off.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.1.nor.it20261201off.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

</details>

<a id="riscv64-on"></a>

<details>
<summary>riscv64 / tests ON — build, install and smoke commands</summary>

**Build:** PASS (OBS).

OBS ran the submitted source on its architecture-matched worker; no synthetic manual invocation is substituted.

### install

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/dbus-1.16.6-1.1.nor.it20261201on.riscv64.rpm \
  /bundle/rpms/dbus-common-1.16.6-1.1.nor.it20261201on.noarch.rpm \
  /bundle/rpms/dbus-tools-1.16.6-1.1.nor.it20261201on.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Exit: **0**.

</details>

<a id="test-results"></a>

## Installed-test commands and results

The complete command/result comparison remains below. **Individual command records, with all original output excerpts:** [x86_64: every command, argument and output](x86_64-commands-and-output.md) · [riscv64: every command, argument and output](riscv64-commands-and-output.md). These architecture logs include skipped and failed command/output records, attempted prerequisite-limited probes, and every unexecuted candidate command with its reason and explicit output status.

<details>
<summary>riscv64 — failure output and explicit output checks</summary>

### manual-test-thread-blocking

```sh
/usr/libexec/installed-tests/dbus/manual-test-thread-blocking
```

Environment: <code>{&quot;DBUS_TEST_DATA&quot;: &quot;/usr/libexec/installed-tests/dbus/data&quot;, &quot;DBUS_TEST_EXEC&quot;: &quot;/usr/libexec/installed-tests/dbus&quot;, &quot;DBUS_TEST_TIMEOUT_MULTIPLIER&quot;: &quot;4&quot;}</code>.

FAIL (exit -6). SIGABRT: threaded reply latency 13,527,365 µs exceeded the fixed 10,000,000 µs assertion.

```text
TAP version 14
# random seed: R02S849aa4945174c1811adaffe2f7cbf31f
1..1
# Bug Reference: https://bugs.freedesktop.org/show_bug.cgi?id=102839
# Resetting test timeout (reference: 0x2b1474a220; factor: 1)
# thread 0x2b1474c570: 0/1000
# thread 0x2b1474c710: 0/1000
# thread 0x2b1474c8b0: 0/1000
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527365 <= 10000000)
Bail out!
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527453 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527345 <= 10000000)
ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527784 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527453 <= 10000000)
not ok /thread-blocking - ERROR:../test/thread-blocking.c:158:client_caller_thread_cb: assertion failed (time_after - time_before <= 10 * G_USEC_PER_SEC): (13527784 <= 10000000)
**
```

</details>

The columns below contain the **actual recorded commands and arguments**, including per-command environment overrides. Commands under **not executed** are candidates, not executed tests. Exit 0 means command completion; the separate upstream-skip labels are preserved.

Repeated environment overrides are defined once here and referenced by name in the command table.

| Environment | Exact recorded overrides |
|---|---|
| E1 | <code>{&quot;DBUS_SESSION_BUS_ADDRESS&quot;: &quot;unix:path=/tmp/tester/run/bus&quot;}</code> |
| E2 | <code>{&quot;DBUS_TEST_DATA&quot;: &quot;/usr/libexec/installed-tests/dbus/data&quot;, &quot;DBUS_TEST_EXEC&quot;: &quot;/usr/libexec/installed-tests/dbus&quot;, &quot;DBUS_TEST_TIMEOUT_MULTIPLIER&quot;: &quot;4&quot;}</code> |

### Different architecture results — 1 named entries

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code> | <code>/usr/libexec/installed-tests/dbus/manual-test-thread-blocking</code><br>Environment: E2 | PASS (exit 0) | FAIL (exit -6) | riscv64: SIGABRT: threaded reply latency 13,527,365 µs exceeded the fixed 10,000,000 µs assertion. |

### UPSTREAM SKIP — 6 named entries

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 1 × - this test can only be run as root |
| <code>/usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 1 × - this test can only be run as root |
| <code>/usr/share/installed-tests/dbus/test-assertions.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-assertions --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 1 × Assertions disabled<br>4 × Assertions or checks disabled |
| <code>/usr/share/installed-tests/dbus/test-assertions_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 1 × Assertions disabled<br>4 × Assertions or checks disabled |
| <code>/usr/share/installed-tests/dbus/test-sd-activation.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-sd-activation --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 8 × DBUS_TEST_DATA not set |
| <code>/usr/share/installed-tests/dbus/test-uid-permissions.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap</code> | UPSTREAM SKIP (exit 0) | UPSTREAM SKIP (exit 0) | 4 × DBUS_TEST_DATA not set |

<details>
<summary>PASS + upstream skips — 14 named entries</summary>

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/share/installed-tests/dbus/integration/transient-services.sh.test</code> | <code>env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap</code><br>Environment: E1 | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × session bus does not appear to be managed by systemd |
| <code>/usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap</code><br>Environment: E1 | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × session bus does not appear to be managed by systemd |
| <code>/usr/share/installed-tests/dbus/test-atomic.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-atomic --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-atomic_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 15 × DBUS_TEST_DATA not set<br>1 × Cannot test, only uid 0 is expected to raise fd limit |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × Cannot test, uid 0 is immune to this limit |
| <code>/usr/share/installed-tests/dbus/test-hash.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-hash --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-hash_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether hash leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-misc-internals.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-misc-internals --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-misc-internals_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether misc leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether address leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether server leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether signature leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether mem-pool leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether list leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether userdb leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-monitor.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-monitor --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 6 × DBUS_TEST_DATA not set |
| <code>/usr/share/installed-tests/dbus/test-strings.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-strings --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-strings_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × unable to determine whether initial nss query leaked memory (not compiled with memory instrumentation)<br>1 × unable to determine whether skip_blank leaked memory (not compiled with memory instrumentation) |
| <code>/usr/share/installed-tests/dbus/test-sysdeps.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-sysdeps --tap</code> | PASS + upstream skips (exit 0) | PASS + upstream skips (exit 0) | 1 × DBUS_TEST_EXEC not set |

</details>

<details>
<summary>PASS — 43 named entries</summary>

| Installed test file / descriptor | Recorded command and parameters | x86_64 | riscv64 | Result explanation / key output |
|---|---|---|---|---|
| <code>/usr/libexec/installed-tests/dbus/manual-backtrace</code> | <code>/usr/libexec/installed-tests/dbus/manual-backtrace</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/libexec/installed-tests/dbus/manual-dir-iter</code> | <code>/usr/libexec/installed-tests/dbus/manual-dir-iter /usr/libexec/installed-tests/dbus/data</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/libexec/installed-tests/dbus/manual-tcp</code> | <code>python3 -c &#x27;import subprocess,sys;rc=0<br>for f in [&quot;ipv4&quot;,&quot;ipv6&quot;]:<br> print(&quot;ADDRESS FAMILY&quot;,f,flush=True);r=subprocess.run([sys.argv[1],f]);rc=rc or r.returncode<br>sys.exit(rc)&#x27; /usr/libexec/installed-tests/dbus/manual-tcp</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-corrupt.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-corrupt --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-corrupt_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-corrupt --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-desktop-file.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-desktop-file --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-desktop-file_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-desktop-file --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-fdpass.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-fdpass --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-fdpass_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-fdpass --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-header-fields.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-header-fields --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-header-fields_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-header-fields --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-loopback.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-loopback --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-loopback_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-loopback --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-marshal.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-marshal --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-marshal_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-marshal --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-message.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-message --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-message_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-message --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-monitor_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-monitor --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-printf.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-printf --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-printf_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-printf --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-refs.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-refs --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-refs_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-refs --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-relay.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-relay --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-relay_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-relay --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-sd-activation_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sd-activation --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-server-oom.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-server-oom --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-server-oom_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-server-oom --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-shell.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-shell --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-shell_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-shell --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-syntax.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-syntax --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-syntax_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syntax --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-sysdeps_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sysdeps --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-syslog.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-syslog --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-syslog_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syslog --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-uid-permissions_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-userdb.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-userdb --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-userdb_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-userdb --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-variant.test</code> | <code>env /usr/libexec/installed-tests/dbus/test-variant --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |
| <code>/usr/share/installed-tests/dbus/test-variant_with_config.test</code> | <code>env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-variant --tap</code> | PASS (exit 0) | PASS (exit 0) | Completed successfully. |

</details>

### NOT RUN: manual — 1 named entries

**1 entries — prerequisite:** Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required. Required setup: the ordinary session regression descriptors run separately with their own fixtures

| Installed test file / suite | Candidate command (not executed) | x86_64 | riscv64 |
|---|---|---|---|
| <code>/usr/libexec/installed-tests/dbus/manual-authz</code> | <code>/usr/libexec/installed-tests/dbus/manual-authz</code> | NOT RUN: manual | NOT RUN: manual |

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. It is not needed to read the validation conclusions above.

<a id="source-and-artifacts"></a>

## Source binding

- Existing PR: [2002](https://github.com/openRuyi-Project/openRuyi/pull/2002).
- Checked PR head: `773e40a2ce5cfe6d54b14248ad3289f1d224825e`. Its package directory matches the tested inputs.
- Tested commit(s): `15b70e2bde11d2b505b111a9f9139427e517990a`.

[All six package reports](../README.md).
