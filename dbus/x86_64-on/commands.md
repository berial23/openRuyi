# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-1.nor.it20261211on.x86_64.rpm /bundle/rpms/dbus-common-1.16.6-1.nor.it2 … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; dbus dbus-common dbus-tools</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/installed-tests/dbus/data … (full arguments below)</code> | 0 | <code>runtime/owners-000.log</code> |
| [owners-001](#step-8) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf /usr/libexec/installed-tests/dbus/data/vali … (full arguments below)</code> | 0 | <code>runtime/owners-001.log</code> |
| [owners-002](#step-9) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus/test-loopback_with_config.test /usr/share/installed-tests/dbus/test-marshal.test /usr/share/installed-tests/dbus/test-marsh … (full arguments below)</code> | 0 | <code>runtime/owners-002.log</code> |
| [rpm-verify](#step-10) | <code>rpm -V dbus dbus-common dbus-tools</code> | 0 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-11) | <code>/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames</code> | 0 | <code>runtime/smoke-0.log</code> |
| [inventory-owners-000](#step-12) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/bin/dbus-test-tool /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script /usr/libexec/i … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-owners-001](#step-13) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf /usr/libexec/installed-tests/dbus/data/valid-conf … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-001.log</code> |
| [inventory-owners-002](#step-14) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/share/installed-tests/dbus/test-header-fields.test /usr/share/installed-tests/dbus/test-header-fields_with_config.test /usr/share/installed-tests/dbus/test-loopback.test /usr/share/installed-tests/dbus … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-002.log</code> |
| [inventory-rpm-integrity](#step-15) | <code>rpm -V dbus dbus-common dbus-tools</code> | 0 | <code>runtime/inventory-rpm-integrity.log</code> |

---

<a id="step-1"></a>

## architecture

Exit: **0**. Execution UID: 0.

```sh
rpm --eval '%{_arch}'
```

Key output:

```text
x86_64
```

---

<a id="step-2"></a>

## baseline-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
libarchive 0:3.8.9-9.4.or.x86_64
rpm 0:6.0.1-22.1.or.x86_64
rpm-config-openruyi 0:20251216-41.1.or.noarch
libsolv 0:0.7.37-10.29.or.x86_64
python3-libs 0:3.14.9-16.1.or.x86_64
nghttp2 0:1.69.0-8.75.or.x86_64
curl 0:8.23.0-14.1.or.x86_64
zchunk 0:1.5.3-5.62.or.x86_64
librepo 0:1.21.1-7.4.or.x86_64
libdnf5 0:5.4.2.0-13.1.or.x86_64
libdnf5-cli 0:5.4.2.0-13.1.or.x86_64
dnf5 0:5.4.2.0-13.1.or.x86_64
python3 0:3.14.9-16.1.or.x86_64
openruyi-repos 0:4-6.2.or.x86_64
```

---

<a id="step-3"></a>

## install

Exit: **0**. Execution UID: 0.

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

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.0 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                   Arch   Version                     Repository              Size
Upgrading:
 systemd-libs             x86_64 0:262.2-29.5.or             Base                 2.4 MiB
   replacing systemd-libs x86_64 0:262.2-29.1.or             openruyi-bootstrap   2.4 MiB
Installing:
>>> Creating group 'systemd-journal' with GID 997.
>>> Creating group 'systemd-coredump' with GID 996.
>>> Creating user 'systemd-coredump' (systemd Core Dumper) with UID 996 and GID 996.
>>> Creating group 'systemd-imds' with GID 995.
>>> Creating user 'systemd-imds' (systemd Instance Metadata) with UID 995 and GID 995.
>>> Creating group 'systemd-oom' with GID 994.
>>> Creating user 'systemd-oom' (systemd Userspace OOM Killer) with UID 994 and GID 994.
>>> 
[14/17] Installing dbus-tools-0:1.16.6- 100% |  13.6 MiB/s | 361.8 KiB |  00m00s
[15/17] Installing dbus-0:1.16.6-1.nor. 100% |  15.7 MiB/s |   2.5 MiB |  00m00s
[16/17] Installing dbus-common-0:1.16.6 100% | 287.8 KiB/s |  19.6 KiB |  00m00s
[17/17] Removing systemd-libs-0:262.2-2 100% |  48.0   B/s |  14.0   B |  00m00s
Warning: skipped OpenPGP checks for 3 packages from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus dbus-common dbus-tools
```

Key output:

```text
dbus-1.16.6-1.nor.it20261211on.x86_64
dbus-common-1.16.6-1.nor.it20261211on.noarch
dbus-tools-1.16.6-1.nor.it20261211on.x86_64
```

---

<a id="step-5"></a>

## dependency-check

Exit: **0**. Execution UID: 0.

```sh
dnf check
```

Key output:

```text

```

---

<a id="step-6"></a>

## installed-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
systemd-libs 0:262.2-29.5.or.x86_64
systemd-shared 0:262.2-29.5.or.x86_64
libcap-ng 0:0.8.5-4.110.or.x86_64
systemd-sysusers 0:262.2-29.5.or.x86_64
mpfr 0:4.2.2-3.97.or.x86_64
gawk 0:5.4.0-7.71.or.x86_64
audit 0:4.2.1-9.2.or.x86_64
dbus-broker 0:37-7.2.or.x86_64
systemd-pam 0:262.2-29.5.or.x86_64
update-alternatives 0:1.33-12.17.or.x86_64
systemd 0:262.2-29.5.or.x86_64
dbus-tools 0:1.16.6-1.nor.it20261211on.x86_64
dbus 0:1.16.6-1.nor.it20261211on.x86_64
dbus-common 0:1.16.6-1.nor.it20261211on.noarch
```

---

<a id="step-7"></a>

## owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cancel.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/client-out-of-mechanisms.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cookie-sha1-username.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cookie-sha1.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-auto.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-failed.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-root.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-silly.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-username.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/extra-bytes.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/fail-after-n-attempts.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/fallback.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-command-client.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-command.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-hex-encoding.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/mechanisms.auth-script \
  /usr/libexec/installed-tests/dbus/data/dbus-installed-tests.aaprofile \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-1.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-2.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-1.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-mode.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-element.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-1.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-1.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-3.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/double-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/impossible-send.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/limit-no-name.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/ludicrous-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/negative-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/non-numeric-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/not-well-formed.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-at-console.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-context.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-rule-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-contradiction.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-member-no-path.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-mixed.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-attributes.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-rule-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/send-and-receive.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/truncated-file.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/unknown-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/boolean-has-no-value.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoExec.service \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoService.service \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoUser.service \
  /usr/libexec/installed-tests/dbus/data/sha-1/Readme.txt \
  /usr/libexec/installed-tests/dbus/data/sha-1/bit-hashes.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/bit-messages.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/byte-hashes.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/byte-messages.sha1 \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDeniedByAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorName.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByNonexistentAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.SendPrefixAllowed.internal.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.internal.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable1.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable2.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable3.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/org.freedesktop.systemd1.service \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-fail.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-pass.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/many-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/no-activation.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.d/test.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/tmp-session-like-system.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/as-another-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/basic.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/check-own-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf
```

Key output:

```text
dbus
```

---

<a id="step-8"></a>

## owners-001

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/entities.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/finite-timeout.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/forbidding.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/incoming-limit.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/limit-containers.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/listen-autolaunch-win.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/listen-unix-runtime.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/many-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-completed-connections.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-connections-per-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-containers.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-match-rules-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-names-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-replies-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/minimal.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/multi-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/pending-fd-timeout.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/send-destination-prefix-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/session.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/standard-session-dirs.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/systemd-activation.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/tmp-session.conf \
  /usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw \
  /usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw \
  /usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteSegfaultService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuite.PrivServer.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteForkingEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteSegfaultService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service \
  /usr/libexec/installed-tests/dbus/integration/transient-services.sh \
  /usr/libexec/installed-tests/dbus/manual-authz \
  /usr/libexec/installed-tests/dbus/manual-backtrace \
  /usr/libexec/installed-tests/dbus/manual-dir-iter \
  /usr/libexec/installed-tests/dbus/manual-tcp \
  /usr/libexec/installed-tests/dbus/manual-test-thread-blocking \
  /usr/libexec/installed-tests/dbus/test-apparmor-activation \
  /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh \
  /usr/libexec/installed-tests/dbus/test-assertions \
  /usr/libexec/installed-tests/dbus/test-atomic \
  /usr/libexec/installed-tests/dbus/test-corrupt \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh \
  /usr/libexec/installed-tests/dbus/test-desktop-file \
  /usr/libexec/installed-tests/dbus/test-fdpass \
  /usr/libexec/installed-tests/dbus/test-hash \
  /usr/libexec/installed-tests/dbus/test-header-fields \
  /usr/libexec/installed-tests/dbus/test-loopback \
  /usr/libexec/installed-tests/dbus/test-marshal \
  /usr/libexec/installed-tests/dbus/test-message \
  /usr/libexec/installed-tests/dbus/test-misc-internals \
  /usr/libexec/installed-tests/dbus/test-monitor \
  /usr/libexec/installed-tests/dbus/test-printf \
  /usr/libexec/installed-tests/dbus/test-refs \
  /usr/libexec/installed-tests/dbus/test-relay \
  /usr/libexec/installed-tests/dbus/test-sd-activation \
  /usr/libexec/installed-tests/dbus/test-server-oom \
  /usr/libexec/installed-tests/dbus/test-service \
  /usr/libexec/installed-tests/dbus/test-shell \
  /usr/libexec/installed-tests/dbus/test-sleep-forever \
  /usr/libexec/installed-tests/dbus/test-strings \
  /usr/libexec/installed-tests/dbus/test-syntax \
  /usr/libexec/installed-tests/dbus/test-sysdeps \
  /usr/libexec/installed-tests/dbus/test-syslog \
  /usr/libexec/installed-tests/dbus/test-uid-permissions \
  /usr/libexec/installed-tests/dbus/test-userdb \
  /usr/libexec/installed-tests/dbus/test-variant \
  /usr/share/installed-tests/dbus/integration/transient-services.sh.test \
  /usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-apparmor-activation.sh.test \
  /usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-assertions.test \
  /usr/share/installed-tests/dbus/test-assertions_with_config.test \
  /usr/share/installed-tests/dbus/test-atomic.test \
  /usr/share/installed-tests/dbus/test-atomic_with_config.test \
  /usr/share/installed-tests/dbus/test-corrupt.test \
  /usr/share/installed-tests/dbus/test-corrupt_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test \
  /usr/share/installed-tests/dbus/test-desktop-file.test \
  /usr/share/installed-tests/dbus/test-desktop-file_with_config.test \
  /usr/share/installed-tests/dbus/test-fdpass.test \
  /usr/share/installed-tests/dbus/test-fdpass_with_config.test \
  /usr/share/installed-tests/dbus/test-hash.test \
  /usr/share/installed-tests/dbus/test-hash_with_config.test \
  /usr/share/installed-tests/dbus/test-header-fields.test \
  /usr/share/installed-tests/dbus/test-header-fields_with_config.test
```

Key output:

```text
dbus
```

---

<a id="step-9"></a>

## owners-002

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/share/installed-tests/dbus/test-loopback.test \
  /usr/share/installed-tests/dbus/test-loopback_with_config.test \
  /usr/share/installed-tests/dbus/test-marshal.test \
  /usr/share/installed-tests/dbus/test-marshal_with_config.test \
  /usr/share/installed-tests/dbus/test-message.test \
  /usr/share/installed-tests/dbus/test-message_with_config.test \
  /usr/share/installed-tests/dbus/test-misc-internals.test \
  /usr/share/installed-tests/dbus/test-misc-internals_with_config.test \
  /usr/share/installed-tests/dbus/test-monitor.test \
  /usr/share/installed-tests/dbus/test-monitor_with_config.test \
  /usr/share/installed-tests/dbus/test-printf.test \
  /usr/share/installed-tests/dbus/test-printf_with_config.test \
  /usr/share/installed-tests/dbus/test-refs.test \
  /usr/share/installed-tests/dbus/test-refs_with_config.test \
  /usr/share/installed-tests/dbus/test-relay.test \
  /usr/share/installed-tests/dbus/test-relay_with_config.test \
  /usr/share/installed-tests/dbus/test-sd-activation.test \
  /usr/share/installed-tests/dbus/test-sd-activation_with_config.test \
  /usr/share/installed-tests/dbus/test-server-oom.test \
  /usr/share/installed-tests/dbus/test-server-oom_with_config.test \
  /usr/share/installed-tests/dbus/test-shell.test \
  /usr/share/installed-tests/dbus/test-shell_with_config.test \
  /usr/share/installed-tests/dbus/test-strings.test \
  /usr/share/installed-tests/dbus/test-strings_with_config.test \
  /usr/share/installed-tests/dbus/test-syntax.test \
  /usr/share/installed-tests/dbus/test-syntax_with_config.test \
  /usr/share/installed-tests/dbus/test-sysdeps.test \
  /usr/share/installed-tests/dbus/test-sysdeps_with_config.test \
  /usr/share/installed-tests/dbus/test-syslog.test \
  /usr/share/installed-tests/dbus/test-syslog_with_config.test \
  /usr/share/installed-tests/dbus/test-uid-permissions.test \
  /usr/share/installed-tests/dbus/test-uid-permissions_with_config.test \
  /usr/share/installed-tests/dbus/test-userdb.test \
  /usr/share/installed-tests/dbus/test-userdb_with_config.test \
  /usr/share/installed-tests/dbus/test-variant.test \
  /usr/share/installed-tests/dbus/test-variant_with_config.test
```

Key output:

```text
dbus
```

---

<a id="step-10"></a>

## rpm-verify

Exit: **0**. Execution UID: 0.

```sh
rpm -V dbus dbus-common dbus-tools
```

Key output:

```text

```

---

<a id="step-11"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

Key output:

```text
method return time=1796963897.211454 sender=org.freedesktop.DBus -> destination=:1.0 serial=3 reply_serial=2
   array [
      string "org.freedesktop.DBus"
      string ":1.0"
   ]
```

---

<a id="step-12"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/bin/dbus-test-tool \
  /usr/libexec/installed-tests/dbus/data/auth/anonymous-client-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/anonymous-server-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cancel.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/client-out-of-mechanisms.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cookie-sha1-username.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/cookie-sha1.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-auto.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-failed.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-root.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-silly.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-successful.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/external-username.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/extra-bytes.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/fail-after-n-attempts.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/fallback.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-command-client.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-command.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/invalid-hex-encoding.auth-script \
  /usr/libexec/installed-tests/dbus/data/auth/mechanisms.auth-script \
  /usr/libexec/installed-tests/dbus/data/dbus-installed-tests.aaprofile \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-1.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic-2.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/basic/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-1.conf \
  /usr/libexec/installed-tests/dbus/data/equiv-config-files/entities/entities-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/apparmor-bad-mode.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-element.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/bad-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-1.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/badselinux-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-1.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-2.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/circular-3.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/double-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/impossible-send.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/limit-no-name.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/ludicrous-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/negative-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/non-numeric-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/not-well-formed.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-at-console.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-context.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-bad-rule-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-contradiction.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-member-no-path.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-mixed.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-attributes.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/policy-no-rule-attribute.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/send-and-receive.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/truncated-file.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-config-files/unknown-limit.conf \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/boolean-has-no-value.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/fixed-array-not-divisible.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/issue418.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/mis-nested-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/truncated-variant-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw \
  /usr/libexec/installed-tests/dbus/data/invalid-messages/zero-length-variant-sig.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoExec.service \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoService.service \
  /usr/libexec/installed-tests/dbus/data/invalid-service-files-system/org.freedesktop.DBus.TestSuiteNoUser.service \
  /usr/libexec/installed-tests/dbus/data/sha-1/Readme.txt \
  /usr/libexec/installed-tests/dbus/data/sha-1/bit-hashes.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/bit-messages.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/byte-hashes.sha1 \
  /usr/libexec/installed-tests/dbus/data/sha-1/byte-messages.sha1 \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.ReceiveDeniedByAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByAppArmorName.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendDeniedByNonexistentAppArmorLabel.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.SendPrefixAllowed.internal.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.internal.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SendPrefixDenied.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable1.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable2.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/com.example.SystemdActivatable3.service \
  /usr/libexec/installed-tests/dbus/data/systemd-activation/org.freedesktop.systemd1.service \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-fail.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/debug-allow-all-pass.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/many-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/no-activation.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/system.d/test.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files-system/tmp-session-like-system.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/as-another-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/basic.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/basic.d/basic.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/check-own-rules.conf
```

Key output:

```text
dbus-tools
dbus
```

---

<a id="step-13"></a>

## inventory-owners-001

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/count-fds.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all-sha1.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/debug-allow-all.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/entities.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/finite-timeout.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/forbidding.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/incoming-limit.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/limit-containers.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/listen-autolaunch-win.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/listen-unix-runtime.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/many-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-completed-connections.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-connections-per-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-containers.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-match-rules-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-names-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/max-replies-per-connection.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/minimal.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/multi-user.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/pending-fd-timeout.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/send-destination-prefix-rules.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/session.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/standard-session-dirs.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/systemd-activation.conf \
  /usr/libexec/installed-tests/dbus/data/valid-config-files/tmp-session.conf \
  /usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw \
  /usr/libexec/installed-tests/dbus/data/valid-messages/byteswap-fd-index.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw \
  /usr/libexec/installed-tests/dbus/data/valid-messages/minimal.message-raw.hex \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteSegfaultService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files-system/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuite.PrivServer.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteForkingEchoService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteSegfaultService.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceFail.service \
  /usr/libexec/installed-tests/dbus/data/valid-service-files/org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess.service \
  /usr/libexec/installed-tests/dbus/integration/transient-services.sh \
  /usr/libexec/installed-tests/dbus/manual-authz \
  /usr/libexec/installed-tests/dbus/manual-backtrace \
  /usr/libexec/installed-tests/dbus/manual-dir-iter \
  /usr/libexec/installed-tests/dbus/manual-tcp \
  /usr/libexec/installed-tests/dbus/manual-test-thread-blocking \
  /usr/libexec/installed-tests/dbus/test-apparmor-activation \
  /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh \
  /usr/libexec/installed-tests/dbus/test-assertions \
  /usr/libexec/installed-tests/dbus/test-atomic \
  /usr/libexec/installed-tests/dbus/test-corrupt \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop \
  /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh \
  /usr/libexec/installed-tests/dbus/test-desktop-file \
  /usr/libexec/installed-tests/dbus/test-fdpass \
  /usr/libexec/installed-tests/dbus/test-hash \
  /usr/libexec/installed-tests/dbus/test-header-fields \
  /usr/libexec/installed-tests/dbus/test-loopback \
  /usr/libexec/installed-tests/dbus/test-marshal \
  /usr/libexec/installed-tests/dbus/test-message \
  /usr/libexec/installed-tests/dbus/test-misc-internals \
  /usr/libexec/installed-tests/dbus/test-monitor \
  /usr/libexec/installed-tests/dbus/test-printf \
  /usr/libexec/installed-tests/dbus/test-refs \
  /usr/libexec/installed-tests/dbus/test-relay \
  /usr/libexec/installed-tests/dbus/test-sd-activation \
  /usr/libexec/installed-tests/dbus/test-server-oom \
  /usr/libexec/installed-tests/dbus/test-service \
  /usr/libexec/installed-tests/dbus/test-shell \
  /usr/libexec/installed-tests/dbus/test-sleep-forever \
  /usr/libexec/installed-tests/dbus/test-strings \
  /usr/libexec/installed-tests/dbus/test-syntax \
  /usr/libexec/installed-tests/dbus/test-sysdeps \
  /usr/libexec/installed-tests/dbus/test-syslog \
  /usr/libexec/installed-tests/dbus/test-uid-permissions \
  /usr/libexec/installed-tests/dbus/test-userdb \
  /usr/libexec/installed-tests/dbus/test-variant \
  /usr/share/doc/dbus/examples/GetAllMatchRules.py \
  /usr/share/installed-tests/dbus/integration/transient-services.sh.test \
  /usr/share/installed-tests/dbus/integration/transient-services.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-apparmor-activation.sh.test \
  /usr/share/installed-tests/dbus/test-apparmor-activation.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-assertions.test \
  /usr/share/installed-tests/dbus/test-assertions_with_config.test \
  /usr/share/installed-tests/dbus/test-atomic.test \
  /usr/share/installed-tests/dbus/test-atomic_with_config.test \
  /usr/share/installed-tests/dbus/test-corrupt.test \
  /usr/share/installed-tests/dbus/test-corrupt_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-eavesdrop_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon-fork.sh_with_config.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon.test \
  /usr/share/installed-tests/dbus/test-dbus-daemon_with_config.test \
  /usr/share/installed-tests/dbus/test-desktop-file.test \
  /usr/share/installed-tests/dbus/test-desktop-file_with_config.test \
  /usr/share/installed-tests/dbus/test-fdpass.test \
  /usr/share/installed-tests/dbus/test-fdpass_with_config.test \
  /usr/share/installed-tests/dbus/test-hash.test \
  /usr/share/installed-tests/dbus/test-hash_with_config.test
```

Key output:

```text
dbus
```

---

<a id="step-14"></a>

## inventory-owners-002

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/share/installed-tests/dbus/test-header-fields.test \
  /usr/share/installed-tests/dbus/test-header-fields_with_config.test \
  /usr/share/installed-tests/dbus/test-loopback.test \
  /usr/share/installed-tests/dbus/test-loopback_with_config.test \
  /usr/share/installed-tests/dbus/test-marshal.test \
  /usr/share/installed-tests/dbus/test-marshal_with_config.test \
  /usr/share/installed-tests/dbus/test-message.test \
  /usr/share/installed-tests/dbus/test-message_with_config.test \
  /usr/share/installed-tests/dbus/test-misc-internals.test \
  /usr/share/installed-tests/dbus/test-misc-internals_with_config.test \
  /usr/share/installed-tests/dbus/test-monitor.test \
  /usr/share/installed-tests/dbus/test-monitor_with_config.test \
  /usr/share/installed-tests/dbus/test-printf.test \
  /usr/share/installed-tests/dbus/test-printf_with_config.test \
  /usr/share/installed-tests/dbus/test-refs.test \
  /usr/share/installed-tests/dbus/test-refs_with_config.test \
  /usr/share/installed-tests/dbus/test-relay.test \
  /usr/share/installed-tests/dbus/test-relay_with_config.test \
  /usr/share/installed-tests/dbus/test-sd-activation.test \
  /usr/share/installed-tests/dbus/test-sd-activation_with_config.test \
  /usr/share/installed-tests/dbus/test-server-oom.test \
  /usr/share/installed-tests/dbus/test-server-oom_with_config.test \
  /usr/share/installed-tests/dbus/test-shell.test \
  /usr/share/installed-tests/dbus/test-shell_with_config.test \
  /usr/share/installed-tests/dbus/test-strings.test \
  /usr/share/installed-tests/dbus/test-strings_with_config.test \
  /usr/share/installed-tests/dbus/test-syntax.test \
  /usr/share/installed-tests/dbus/test-syntax_with_config.test \
  /usr/share/installed-tests/dbus/test-sysdeps.test \
  /usr/share/installed-tests/dbus/test-sysdeps_with_config.test \
  /usr/share/installed-tests/dbus/test-syslog.test \
  /usr/share/installed-tests/dbus/test-syslog_with_config.test \
  /usr/share/installed-tests/dbus/test-uid-permissions.test \
  /usr/share/installed-tests/dbus/test-uid-permissions_with_config.test \
  /usr/share/installed-tests/dbus/test-userdb.test \
  /usr/share/installed-tests/dbus/test-userdb_with_config.test \
  /usr/share/installed-tests/dbus/test-variant.test \
  /usr/share/installed-tests/dbus/test-variant_with_config.test
```

Key output:

```text
dbus
```

---

<a id="step-15"></a>

## inventory-rpm-integrity

Exit: **0**. Execution UID: 0.

```sh
rpm -V dbus dbus-common dbus-tools
```

Key output:

```text

```
