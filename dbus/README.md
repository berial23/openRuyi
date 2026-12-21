# dbus 1.16.6 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for dbus 1.16.6, disabled by default. RPMs were built, installed and tested with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstalled_tests`, its required `-Dmodular_tests` setting, the test dependencies, and the installed-test files in the main package. Existing package layout and build-time check configuration are preserved.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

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

Fresh native openRuyi Creek containers were used for installation and runtime tests.

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware20,1 | SpacemiT K3 Pico-ITX |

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

The exact build and install commands are retained below.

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

**Individual command records, with all original output excerpts:**

[x86_64: every command, argument and output](x86_64-commands-and-output.md)

[riscv64: every command, argument and output](riscv64-commands-and-output.md).

<a id="scripts-and-files"></a>

## Saved scripts and logs

| Saved file | Contents |
|---|---|
| `harness.py` | Installs the RPMs, checks file ownership/presence, and runs smoke/tests. |
| `config.json` | Exact RPM identities/hashes, dependencies, payload expectations and fixtures. |
| `command.json` | Container invocation, image, mounts and permissions. |
| Installation / test logs | Command stdout/stderr and process exits. The archive guide maps numbered logs to named tests. |

The [optional script and log appendix](appendix.md) provides the actual saved files, complete output, ownership details and checksums. 

<a id="source-and-artifacts"></a>

## Source binding

[PR #2002](https://github.com/openRuyi-Project/openRuyi/pull/2002) · [Package source](https://github.com/berial23/openRuyi/tree/773e40a2ce5cfe6d54b14248ad3289f1d224825e/SPECS/dbus) · [Source identity](../artifacts/dbus/source.json)
