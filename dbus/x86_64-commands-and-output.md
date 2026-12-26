# dbus 1.16.6 · x86_64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/dbus)

Check message delivery, service activation, bus policies and connection handling.

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `07cf9328e2`. The PR still points to `2b99b031ea`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/dbus/README.md)

Test environment · openRuyi Creek container on a Fedora 44 VMware VM. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#x86_64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64/x86_64/dbus/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#x86_64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/x86_64-tests-on/x86_64/dbus/_log?nostream=1) | PASS | present | PASS | 65 entries (64 passed, 1 limited) · 477 cases (400 passed, 77 skipped) |

The manual authorization scenario requires operator interaction.

<a id="x86_64-off"></a>

## Tests OFF

Build-time checks · ok 6, fail 0.

[Build log](evidence/x86_64-off-build.log.gz) · [Run archive](evidence/x86_64-off-run.tar.gz) · [install.log](evidence/x86_64-off-install.log.gz) · [container.log](evidence/x86_64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201off.x86_64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201off.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201off.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus dbus-common dbus-tools
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

</details>

<a id="x86_64-on"></a>

## Tests ON

Build-time checks · ok 26, fail 0, skipped 2.

[Build log](evidence/x86_64-on-build.log.gz) · [Run archive](evidence/x86_64-on-run.tar.gz) · [install.log](evidence/x86_64-on-install.log.gz) · [container.log](evidence/x86_64-on-container.log.gz)

### Installed tests · ON

64 of 65 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>transient-services.sh.test</code>](#on-1) | PASS | — | — |
| [<code>transient-services.sh_with_config.test</code>](#on-2) | PASS | — | — |
| [<code>test-apparmor-activation.sh.test</code>](#on-3) | PASS | — | — |
| [<code>test-apparmor-activation.sh_with_config.test</code>](#on-4) | PASS | — | — |
| [<code>test-assertions.test</code>](#on-5) | PASS | 5 | 5 skipped |
| [<code>test-assertions_with_config.test</code>](#on-6) | PASS | 5 | 5 skipped |
| [<code>test-atomic.test</code>](#on-7) | PASS | 3 | 2 passed, 1 skipped |
| [<code>test-atomic_with_config.test</code>](#on-8) | PASS | 3 | 2 passed, 1 skipped |
| [<code>test-corrupt.test</code>](#on-9) | PASS | 4 | 4 passed |
| [<code>test-corrupt_with_config.test</code>](#on-10) | PASS | 4 | 4 passed |
| [<code>test-dbus-daemon-eavesdrop.test</code>](#on-11) | PASS | 3 | 3 passed |
| [<code>test-dbus-daemon-eavesdrop_with_config.test</code>](#on-12) | PASS | 3 | 3 passed |
| [<code>test-dbus-daemon-fork.sh.test</code>](#on-13) | PASS | 3 | 3 passed |
| [<code>test-dbus-daemon-fork.sh_with_config.test</code>](#on-14) | PASS | 3 | 3 passed |
| [<code>test-dbus-daemon.test</code>](#on-15) | PASS | 37 | 21 passed, 16 skipped |
| [<code>test-dbus-daemon_with_config.test</code>](#on-16) | PASS | 37 | 35 passed, 2 skipped |
| [<code>test-desktop-file.test</code>](#on-17) | PASS | 25 | 25 passed |
| [<code>test-desktop-file_with_config.test</code>](#on-18) | PASS | 25 | 25 passed |
| [<code>test-fdpass.test</code>](#on-19) | PASS | 15 | 15 passed |
| [<code>test-fdpass_with_config.test</code>](#on-20) | PASS | 15 | 15 passed |
| [<code>test-hash.test</code>](#on-21) | PASS | 3 | 1 passed, 2 skipped |
| [<code>test-hash_with_config.test</code>](#on-22) | PASS | 3 | 1 passed, 2 skipped |
| [<code>test-header-fields.test</code>](#on-23) | PASS | 5 | 5 passed |
| [<code>test-header-fields_with_config.test</code>](#on-24) | PASS | 5 | 5 passed |
| [<code>test-loopback.test</code>](#on-25) | PASS | 15 | 15 passed |
| [<code>test-loopback_with_config.test</code>](#on-26) | PASS | 15 | 15 passed |
| [<code>test-marshal.test</code>](#on-27) | PASS | 4 | 4 passed |
| [<code>test-marshal_with_config.test</code>](#on-28) | PASS | 4 | 4 passed |
| [<code>test-message.test</code>](#on-29) | PASS | 13 | 13 passed |
| [<code>test-message_with_config.test</code>](#on-30) | PASS | 13 | 13 passed |
| [<code>test-misc-internals.test</code>](#on-31) | PASS | 15 | 7 passed, 8 skipped |
| [<code>test-misc-internals_with_config.test</code>](#on-32) | PASS | 15 | 7 passed, 8 skipped |
| [<code>test-monitor.test</code>](#on-33) | PASS | 19 | 13 passed, 6 skipped |
| [<code>test-monitor_with_config.test</code>](#on-34) | PASS | 19 | 19 passed |
| [<code>test-printf.test</code>](#on-35) | PASS | 8 | 8 passed |
| [<code>test-printf_with_config.test</code>](#on-36) | PASS | 8 | 8 passed |
| [<code>test-refs.test</code>](#on-37) | PASS | 4 | 4 passed |
| [<code>test-refs_with_config.test</code>](#on-38) | PASS | 4 | 4 passed |
| [<code>test-relay.test</code>](#on-39) | PASS | 8 | 8 passed |
| [<code>test-relay_with_config.test</code>](#on-40) | PASS | 8 | 8 passed |
| [<code>test-sd-activation.test</code>](#on-41) | PASS | 8 | 8 skipped |
| [<code>test-sd-activation_with_config.test</code>](#on-42) | PASS | 8 | 8 passed |
| [<code>test-server-oom.test</code>](#on-43) | PASS | 5 | 5 passed |
| [<code>test-server-oom_with_config.test</code>](#on-44) | PASS | 5 | 5 passed |
| [<code>test-shell.test</code>](#on-45) | PASS | 11 | 11 passed |
| [<code>test-shell_with_config.test</code>](#on-46) | PASS | 11 | 11 passed |
| [<code>test-strings.test</code>](#on-47) | PASS | 3 | 1 passed, 2 skipped |
| [<code>test-strings_with_config.test</code>](#on-48) | PASS | 3 | 1 passed, 2 skipped |
| [<code>test-syntax.test</code>](#on-49) | PASS | 8 | 8 passed |
| [<code>test-syntax_with_config.test</code>](#on-50) | PASS | 8 | 8 passed |
| [<code>test-sysdeps.test</code>](#on-51) | PASS | 6 | 5 passed, 1 skipped |
| [<code>test-sysdeps_with_config.test</code>](#on-52) | PASS | 6 | 6 passed |
| [<code>test-syslog.test</code>](#on-53) | PASS | 1 | 1 passed |
| [<code>test-syslog_with_config.test</code>](#on-54) | PASS | 1 | 1 passed |
| [<code>test-uid-permissions.test</code>](#on-55) | PASS | 4 | 4 skipped |
| [<code>test-uid-permissions_with_config.test</code>](#on-56) | PASS | 4 | 4 skipped |
| [<code>test-userdb.test</code>](#on-57) | PASS | 1 | 1 passed |
| [<code>test-userdb_with_config.test</code>](#on-58) | PASS | 1 | 1 passed |
| [<code>test-variant.test</code>](#on-59) | PASS | 2 | 2 passed |
| [<code>test-variant_with_config.test</code>](#on-60) | PASS | 2 | 2 passed |
| [<code>manual-authz</code>](#on-61) | BLOCKED | — | — |
| [<code>manual-backtrace</code>](#on-62) | PASS | — | — |
| [<code>manual-dir-iter</code>](#on-63) | PASS | — | — |
| [<code>manual-tcp</code>](#on-64) | PASS | — | — |
| [<code>manual-test-thread-blocking</code>](#on-65) | PASS | 1 | 1 passed |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DBUS_TEST_DATA": "/usr/libexec/installed-tests/dbus/data",
  "DBUS_TEST_EXEC": "/usr/libexec/installed-tests/dbus",
  "DBUS_TEST_TIMEOUT_MULTIPLIER": "4"
}
```

</details>

<a id="on-1"></a>

### 1. transient-services.sh.test

**PASS** · exit 0 · UID 2000 · <code>entry-00000.log</code>

```sh
env /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

<a id="on-2"></a>

### 2. transient-services.sh_with_config.test

**PASS** · exit 0 · UID 2000 · <code>entry-00001.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/integration/transient-services.sh --tap
```

<a id="on-3"></a>

### 3. test-apparmor-activation.sh.test

**PASS** · exit 0 · UID 2000 · <code>entry-00002.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

<a id="on-4"></a>

### 4. test-apparmor-activation.sh_with_config.test

**PASS** · exit 0 · UID 2000 · <code>entry-00003.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-apparmor-activation.sh --tap
```

<a id="on-5"></a>

### 5. test-assertions.test

**PASS** · exit 0 · 5 TAP results · 5 skipped · UID 2000 · <code>entry-00004.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-assertions --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/assertions/assert</code> | SKIP |
| <code>/assertions/assert_error_is_set</code> | SKIP |
| <code>/assertions/assert_error_is_clear</code> | SKIP |
| <code>/assertions/assert_error_xor_true</code> | SKIP |
| <code>/assertions/assert_error_xor_false</code> | SKIP |

<a id="on-6"></a>

### 6. test-assertions_with_config.test

**PASS** · exit 0 · 5 TAP results · 5 skipped · UID 2000 · <code>entry-00005.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-assertions --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/assertions/assert</code> | SKIP |
| <code>/assertions/assert_error_is_set</code> | SKIP |
| <code>/assertions/assert_error_is_clear</code> | SKIP |
| <code>/assertions/assert_error_xor_true</code> | SKIP |
| <code>/assertions/assert_error_xor_false</code> | SKIP |

<a id="on-7"></a>

### 7. test-atomic.test

**PASS** · exit 0 · 3 TAP results · 2 passed, 1 skipped · UID 2000 · <code>entry-00006.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-atomic --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>atomic_inc/dec</code> | PASS |
| <code>atomic_set_[non]zero</code> | PASS |

<a id="on-8"></a>

### 8. test-atomic_with_config.test

**PASS** · exit 0 · 3 TAP results · 2 passed, 1 skipped · UID 2000 · <code>entry-00007.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-atomic --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>atomic_inc/dec</code> | PASS |
| <code>atomic_set_[non]zero</code> | PASS |

<a id="on-9"></a>

### 9. test-corrupt.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00008.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-corrupt --tap
```


| Case | Result |
|---|---|
| <code>/corrupt/tcp</code> | PASS |
| <code>/corrupt/unix</code> | PASS |
| <code>/corrupt/byte-order/tcp</code> | PASS |
| <code>/corrupt/byte-order/unix</code> | PASS |

<a id="on-10"></a>

### 10. test-corrupt_with_config.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00009.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-corrupt --tap
```


| Case | Result |
|---|---|
| <code>/corrupt/tcp</code> | PASS |
| <code>/corrupt/unix</code> | PASS |
| <code>/corrupt/byte-order/tcp</code> | PASS |
| <code>/corrupt/byte-order/unix</code> | PASS |

<a id="on-11"></a>

### 11. test-dbus-daemon-eavesdrop.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00010.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap
```


| Case | Result |
|---|---|
| <code>/eavedrop/match_keyword/broadcast</code> | PASS |
| <code>/eavedrop/match_keyword/unicast_to_receiver</code> | PASS |
| <code>/eavedrop/match_keyword/unicast_to_sender</code> | PASS |

<a id="on-12"></a>

### 12. test-dbus-daemon-eavesdrop_with_config.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00011.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-eavesdrop --tap
```


| Case | Result |
|---|---|
| <code>/eavedrop/match_keyword/broadcast</code> | PASS |
| <code>/eavedrop/match_keyword/unicast_to_receiver</code> | PASS |
| <code>/eavedrop/match_keyword/unicast_to_sender</code> | PASS |

<a id="on-13"></a>

### 13. test-dbus-daemon-fork.sh.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00012.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap
```


| Case | Result |
|---|---|
| <code>normal dbus-daemon</code> | PASS |
| <code>dbus-daemon with stdin closed</code> | PASS |
| <code>dbus-daemon with stdin, stdout, stderr closed</code> | PASS |

<a id="on-14"></a>

### 14. test-dbus-daemon-fork.sh_with_config.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00013.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon-fork.sh --tap
```


| Case | Result |
|---|---|
| <code>normal dbus-daemon</code> | PASS |
| <code>dbus-daemon with stdin closed</code> | PASS |
| <code>dbus-daemon with stdin, stdout, stderr closed</code> | PASS |

<a id="on-15"></a>

### 15. test-dbus-daemon.test

**PASS** · exit 0 · 37 TAP results · 21 passed, 16 skipped · UID 2000 · <code>entry-00014.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/creds</code> | PASS |
| <code>/processid</code> | PASS |
| <code>/unix-runtime-is-default</code> | SKIP |
| <code>/echo/session</code> | PASS |
| <code>/echo/limited</code> | SKIP |
| <code>/no-reply/disconnect</code> | PASS |
| <code>/no-reply/timeout</code> | SKIP |
| <code>/canonical-path/uae</code> | PASS |
| <code>/limits/max-completed-connections</code> | SKIP |
| <code>/limits/max-connections-per-user</code> | SKIP |
| <code>/limits/max-replies-per-connection</code> | SKIP |
| <code>/limits/max-match-rules-per-connection</code> | SKIP |
| <code>/limits/max-names-per-connection</code> | SKIP |
| <code>/limits/pending-fd-timeout</code> | SKIP |
| <code>/match/remove/fails</code> | PASS |
| <code>/match/remove/succeeds</code> | PASS |
| <code>/peer/ping</code> | PASS |
| <code>/peer/get-machine-id</code> | PASS |
| <code>/properties/get-invalid-iface</code> | PASS |
| <code>/properties/get-invalid-path</code> | PASS |
| <code>/properties/get-invalid</code> | PASS |
| <code>/properties/get-all-invalid-iface</code> | PASS |
| <code>/properties/get-all-invalid-path</code> | PASS |
| <code>/properties/set-invalid-iface</code> | PASS |
| <code>/properties/set-invalid-path</code> | PASS |
| <code>/properties/set-invalid</code> | PASS |
| <code>/properties/set</code> | PASS |
| <code>/properties/features</code> | PASS |
| <code>/properties/interfaces</code> | PASS |
| <code>/properties/get-all</code> | PASS |
| <code>/policy/count-fds</code> | SKIP |
| <code>/system-policy/reply-matching</code> | SKIP |
| <code>/system-policy/allow-signals</code> | SKIP |
| <code>/system-policy/send-destination/prefix</code> | SKIP |
| <code>/fd-limit/session</code> | SKIP |
| <code>/fd-limit/system</code> | SKIP |
| <code>/activation/forking</code> | SKIP |

<a id="on-16"></a>

### 16. test-dbus-daemon_with_config.test

**PASS** · exit 0 · 37 TAP results · 35 passed, 2 skipped · UID 2000 · <code>entry-00015.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-dbus-daemon --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/creds</code> | PASS |
| <code>/processid</code> | PASS |
| <code>/unix-runtime-is-default</code> | PASS |
| <code>/echo/session</code> | PASS |
| <code>/echo/limited</code> | PASS |
| <code>/no-reply/disconnect</code> | PASS |
| <code>/no-reply/timeout</code> | PASS |
| <code>/canonical-path/uae</code> | PASS |
| <code>/limits/max-completed-connections</code> | PASS |
| <code>/limits/max-connections-per-user</code> | PASS |
| <code>/limits/max-replies-per-connection</code> | PASS |
| <code>/limits/max-match-rules-per-connection</code> | PASS |
| <code>/limits/max-names-per-connection</code> | PASS |
| <code>/limits/pending-fd-timeout</code> | PASS |
| <code>/match/remove/fails</code> | PASS |
| <code>/match/remove/succeeds</code> | PASS |
| <code>/peer/ping</code> | PASS |
| <code>/peer/get-machine-id</code> | PASS |
| <code>/properties/get-invalid-iface</code> | PASS |
| <code>/properties/get-invalid-path</code> | PASS |
| <code>/properties/get-invalid</code> | PASS |
| <code>/properties/get-all-invalid-iface</code> | PASS |
| <code>/properties/get-all-invalid-path</code> | PASS |
| <code>/properties/set-invalid-iface</code> | PASS |
| <code>/properties/set-invalid-path</code> | PASS |
| <code>/properties/set-invalid</code> | PASS |
| <code>/properties/set</code> | PASS |
| <code>/properties/features</code> | PASS |
| <code>/properties/interfaces</code> | PASS |
| <code>/properties/get-all</code> | PASS |
| <code>/policy/count-fds</code> | PASS |
| <code>/system-policy/reply-matching</code> | PASS |
| <code>/system-policy/allow-signals</code> | PASS |
| <code>/system-policy/send-destination/prefix</code> | PASS |
| <code>/fd-limit/session</code> | SKIP |
| <code>/fd-limit/system</code> | SKIP |
| <code>/activation/forking</code> | PASS |

<a id="on-17"></a>

### 17. test-desktop-file.test

**PASS** · exit 0 · 25 TAP results · 25 passed · UID 2000 · <code>entry-00016.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-desktop-file --tap
```


| Case | Result |
|---|---|
| <code>/desktop-file/valid/newlines</code> | PASS |
| <code>/desktop-file/valid/spaces</code> | PASS |
| <code>/desktop-file/valid/normal</code> | PASS |
| <code>/desktop-file/valid/empty value</code> | PASS |
| <code>/desktop-file/valid/empty section</code> | PASS |
| <code>/desktop-file/valid/empty section with newline</code> | PASS |
| <code>/desktop-file/valid/odd whitespace</code> | PASS |
| <code>/desktop-file/valid/Misc printable ASCII in section heading</code> | PASS |
| <code>/desktop-file/valid/Backslash in section heading</code> | PASS |
| <code>/desktop-file/valid/empty</code> | PASS |
| <code>/desktop-file/invalid/unterminated section heading</code> | PASS |
| <code>/desktop-file/invalid/newline in section heading</code> | PASS |
| <code>/desktop-file/invalid/tab in section heading</code> | PASS |
| <code>/desktop-file/invalid/junk after section heading</code> | PASS |
| <code>/desktop-file/invalid/opening square bracket in section heading</code> | PASS |
| <code>/desktop-file/invalid/closing square bracket in section heading</code> | PASS |
| <code>/desktop-file/invalid/control character in section heading</code> | PASS |
| <code>/desktop-file/invalid/backspace in section heading</code> | PASS |
| <code>/desktop-file/invalid/NUL in section heading</code> | PASS |
| <code>/desktop-file/invalid/non-ASCII in section heading</code> | PASS |
| <code>/desktop-file/invalid/bare string not in section</code> | PASS |
| <code>/desktop-file/invalid/key-value not in section</code> | PASS |
| <code>/desktop-file/invalid/contains control character</code> | PASS |
| <code>/desktop-file/invalid/contains nul</code> | PASS |
| <code>/desktop-file/invalid/empty section name</code> | PASS |

<a id="on-18"></a>

### 18. test-desktop-file_with_config.test

**PASS** · exit 0 · 25 TAP results · 25 passed · UID 2000 · <code>entry-00017.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-desktop-file --tap
```


| Case | Result |
|---|---|
| <code>/desktop-file/valid/newlines</code> | PASS |
| <code>/desktop-file/valid/spaces</code> | PASS |
| <code>/desktop-file/valid/normal</code> | PASS |
| <code>/desktop-file/valid/empty value</code> | PASS |
| <code>/desktop-file/valid/empty section</code> | PASS |
| <code>/desktop-file/valid/empty section with newline</code> | PASS |
| <code>/desktop-file/valid/odd whitespace</code> | PASS |
| <code>/desktop-file/valid/Misc printable ASCII in section heading</code> | PASS |
| <code>/desktop-file/valid/Backslash in section heading</code> | PASS |
| <code>/desktop-file/valid/empty</code> | PASS |
| <code>/desktop-file/invalid/unterminated section heading</code> | PASS |
| <code>/desktop-file/invalid/newline in section heading</code> | PASS |
| <code>/desktop-file/invalid/tab in section heading</code> | PASS |
| <code>/desktop-file/invalid/junk after section heading</code> | PASS |
| <code>/desktop-file/invalid/opening square bracket in section heading</code> | PASS |
| <code>/desktop-file/invalid/closing square bracket in section heading</code> | PASS |
| <code>/desktop-file/invalid/control character in section heading</code> | PASS |
| <code>/desktop-file/invalid/backspace in section heading</code> | PASS |
| <code>/desktop-file/invalid/NUL in section heading</code> | PASS |
| <code>/desktop-file/invalid/non-ASCII in section heading</code> | PASS |
| <code>/desktop-file/invalid/bare string not in section</code> | PASS |
| <code>/desktop-file/invalid/key-value not in section</code> | PASS |
| <code>/desktop-file/invalid/contains control character</code> | PASS |
| <code>/desktop-file/invalid/contains nul</code> | PASS |
| <code>/desktop-file/invalid/empty section name</code> | PASS |

<a id="on-19"></a>

### 19. test-fdpass.test

**PASS** · exit 0 · 15 TAP results · 15 passed · UID 2000 · <code>entry-00018.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-fdpass --tap
```


| Case | Result |
|---|---|
| <code>/unsupported</code> | PASS |
| <code>/relay</code> | PASS |
| <code>/limit</code> | PASS |
| <code>/too-many/plus1</code> | PASS |
| <code>/too-many/plus2</code> | PASS |
| <code>/too-many/plus17</code> | PASS |
| <code>/too-many/split</code> | PASS |
| <code>/flood/1</code> | PASS |
| <code>/flood/half-limit</code> | PASS |
| <code>/flood/over-half-limit</code> | PASS |
| <code>/flood/limit</code> | PASS |
| <code>/odd-limit/minus1</code> | PASS |
| <code>/odd-limit/at</code> | PASS |
| <code>/odd-limit/plus1</code> | PASS |
| <code>/odd-limit/plus2</code> | PASS |

<a id="on-20"></a>

### 20. test-fdpass_with_config.test

**PASS** · exit 0 · 15 TAP results · 15 passed · UID 2000 · <code>entry-00019.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-fdpass --tap
```


| Case | Result |
|---|---|
| <code>/unsupported</code> | PASS |
| <code>/relay</code> | PASS |
| <code>/limit</code> | PASS |
| <code>/too-many/plus1</code> | PASS |
| <code>/too-many/plus2</code> | PASS |
| <code>/too-many/plus17</code> | PASS |
| <code>/too-many/split</code> | PASS |
| <code>/flood/1</code> | PASS |
| <code>/flood/half-limit</code> | PASS |
| <code>/flood/over-half-limit</code> | PASS |
| <code>/flood/limit</code> | PASS |
| <code>/odd-limit/minus1</code> | PASS |
| <code>/odd-limit/at</code> | PASS |
| <code>/odd-limit/plus1</code> | PASS |
| <code>/odd-limit/plus2</code> | PASS |

<a id="on-21"></a>

### 21. test-hash.test

**PASS** · exit 0 · 3 TAP results · 1 passed, 2 skipped · UID 2000 · <code>entry-00020.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-hash --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>hash</code> | PASS |
| <code>TAP 3</code> | SKIP |

<a id="on-22"></a>

### 22. test-hash_with_config.test

**PASS** · exit 0 · 3 TAP results · 1 passed, 2 skipped · UID 2000 · <code>entry-00021.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-hash --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>hash</code> | PASS |
| <code>TAP 3</code> | SKIP |

<a id="on-23"></a>

### 23. test-header-fields.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00022.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-header-fields --tap
```


| Case | Result |
|---|---|
| <code>/message/weird-header-field/none</code> | PASS |
| <code>/message/weird-header-field/append</code> | PASS |
| <code>/message/weird-header-field/change</code> | PASS |
| <code>/message/weird-header-field/prepend</code> | PASS |
| <code>/message/weird-header-field/multi</code> | PASS |

<a id="on-24"></a>

### 24. test-header-fields_with_config.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00023.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-header-fields --tap
```


| Case | Result |
|---|---|
| <code>/message/weird-header-field/none</code> | PASS |
| <code>/message/weird-header-field/append</code> | PASS |
| <code>/message/weird-header-field/change</code> | PASS |
| <code>/message/weird-header-field/prepend</code> | PASS |
| <code>/message/weird-header-field/multi</code> | PASS |

<a id="on-25"></a>

### 25. test-loopback.test

**PASS** · exit 0 · 15 TAP results · 15 passed · UID 2000 · <code>entry-00024.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-loopback --tap
```


| Case | Result |
|---|---|
| <code>/builtin-filters</code> | PASS |
| <code>/connect/tcp</code> | PASS |
| <code>/connect/nonce-tcp</code> | PASS |
| <code>/connect/unix/tmpdir</code> | PASS |
| <code>/connect/unix/dir</code> | PASS |
| <code>/connect/unix/runtime</code> | PASS |
| <code>/connect/unix/no-runtime</code> | PASS |
| <code>/message/tcp</code> | PASS |
| <code>/message/nonce-tcp</code> | PASS |
| <code>/message/bad-guid/tcp</code> | PASS |
| <code>/message/bad-guid/unix</code> | PASS |
| <code>/message/unix/tmpdir</code> | PASS |
| <code>/message/unix/dir</code> | PASS |
| <code>/stall/nonce-tcp</code> | PASS |
| <code>/epipe/unix</code> | PASS |

<a id="on-26"></a>

### 26. test-loopback_with_config.test

**PASS** · exit 0 · 15 TAP results · 15 passed · UID 2000 · <code>entry-00025.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-loopback --tap
```


| Case | Result |
|---|---|
| <code>/builtin-filters</code> | PASS |
| <code>/connect/tcp</code> | PASS |
| <code>/connect/nonce-tcp</code> | PASS |
| <code>/connect/unix/tmpdir</code> | PASS |
| <code>/connect/unix/dir</code> | PASS |
| <code>/connect/unix/runtime</code> | PASS |
| <code>/connect/unix/no-runtime</code> | PASS |
| <code>/message/tcp</code> | PASS |
| <code>/message/nonce-tcp</code> | PASS |
| <code>/message/bad-guid/tcp</code> | PASS |
| <code>/message/bad-guid/unix</code> | PASS |
| <code>/message/unix/tmpdir</code> | PASS |
| <code>/message/unix/dir</code> | PASS |
| <code>/stall/nonce-tcp</code> | PASS |
| <code>/epipe/unix</code> | PASS |

<a id="on-27"></a>

### 27. test-marshal.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00026.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-marshal --tap
```


| Case | Result |
|---|---|
| <code>/demarshal/le</code> | PASS |
| <code>/demarshal/be</code> | PASS |
| <code>/demarshal/needed/le</code> | PASS |
| <code>/demarshal/needed/be</code> | PASS |

<a id="on-28"></a>

### 28. test-marshal_with_config.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00027.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-marshal --tap
```


| Case | Result |
|---|---|
| <code>/demarshal/le</code> | PASS |
| <code>/demarshal/be</code> | PASS |
| <code>/demarshal/needed/le</code> | PASS |
| <code>/demarshal/needed/be</code> | PASS |

<a id="on-29"></a>

### 29. test-message.test

**PASS** · exit 0 · 13 TAP results · 13 passed · UID 2000 · <code>entry-00028.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-message --tap
```


| Case | Result |
|---|---|
| <code>/message/fd</code> | PASS |
| <code>/message/zero-iter</code> | PASS |
| <code>/message/array/array</code> | PASS |
| <code>/message/array/dict</code> | PASS |
| <code>/message/array/variant</code> | PASS |
| <code>/message/valid/byteswap-fd-index</code> | PASS |
| <code>/message/valid/minimal</code> | PASS |
| <code>/message/invalid/boolean-has-no-value</code> | PASS |
| <code>/message/invalid/fixed-array-not-divisible</code> | PASS |
| <code>/message/invalid/issue418</code> | PASS |
| <code>/message/invalid/mis-nested-sig</code> | PASS |
| <code>/message/invalid/truncated-variant-sig</code> | PASS |
| <code>/message/invalid/zero-length-variant-sig</code> | PASS |

<a id="on-30"></a>

### 30. test-message_with_config.test

**PASS** · exit 0 · 13 TAP results · 13 passed · UID 2000 · <code>entry-00029.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-message --tap
```


| Case | Result |
|---|---|
| <code>/message/fd</code> | PASS |
| <code>/message/zero-iter</code> | PASS |
| <code>/message/array/array</code> | PASS |
| <code>/message/array/dict</code> | PASS |
| <code>/message/array/variant</code> | PASS |
| <code>/message/valid/byteswap-fd-index</code> | PASS |
| <code>/message/valid/minimal</code> | PASS |
| <code>/message/invalid/boolean-has-no-value</code> | PASS |
| <code>/message/invalid/fixed-array-not-divisible</code> | PASS |
| <code>/message/invalid/issue418</code> | PASS |
| <code>/message/invalid/mis-nested-sig</code> | PASS |
| <code>/message/invalid/truncated-variant-sig</code> | PASS |
| <code>/message/invalid/zero-length-variant-sig</code> | PASS |

<a id="on-31"></a>

### 31. test-misc-internals.test

**PASS** · exit 0 · 15 TAP results · 7 passed, 8 skipped · UID 2000 · <code>entry-00030.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>misc</code> | PASS |
| <code>TAP 3</code> | SKIP |
| <code>address</code> | PASS |
| <code>TAP 5</code> | SKIP |
| <code>server</code> | PASS |
| <code>TAP 7</code> | SKIP |
| <code>signature</code> | PASS |
| <code>TAP 9</code> | SKIP |
| <code>mem-pool</code> | PASS |
| <code>TAP 11</code> | SKIP |
| <code>list</code> | PASS |
| <code>TAP 13</code> | SKIP |
| <code>userdb</code> | PASS |
| <code>TAP 15</code> | SKIP |

<a id="on-32"></a>

### 32. test-misc-internals_with_config.test

**PASS** · exit 0 · 15 TAP results · 7 passed, 8 skipped · UID 2000 · <code>entry-00031.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-misc-internals --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>misc</code> | PASS |
| <code>TAP 3</code> | SKIP |
| <code>address</code> | PASS |
| <code>TAP 5</code> | SKIP |
| <code>server</code> | PASS |
| <code>TAP 7</code> | SKIP |
| <code>signature</code> | PASS |
| <code>TAP 9</code> | SKIP |
| <code>mem-pool</code> | PASS |
| <code>TAP 11</code> | SKIP |
| <code>list</code> | PASS |
| <code>TAP 13</code> | SKIP |
| <code>userdb</code> | PASS |
| <code>TAP 15</code> | SKIP |

<a id="on-33"></a>

### 33. test-monitor.test

**PASS** · exit 0 · 19 TAP results · 13 passed, 6 skipped · UID 2000 · <code>entry-00032.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-monitor --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/monitor/invalid</code> | PASS |
| <code>/monitor/become</code> | PASS |
| <code>/monitor/broadcast</code> | PASS |
| <code>/monitor/forbidden-broadcast</code> | SKIP |
| <code>/monitor/forbidden-name-owner-changed</code> | SKIP |
| <code>/monitor/unicast-signal</code> | PASS |
| <code>/monitor/forbidden</code> | SKIP |
| <code>/monitor/method-call</code> | PASS |
| <code>/monitor/forbidden-method</code> | SKIP |
| <code>/monitor/forbidden-reply</code> | SKIP |
| <code>/monitor/dbus-daemon</code> | PASS |
| <code>/monitor/selective</code> | PASS |
| <code>/monitor/well-known-destination</code> | PASS |
| <code>/monitor/unique-destination</code> | PASS |
| <code>/monitor/wildcard</code> | PASS |
| <code>/monitor/no-rule</code> | PASS |
| <code>/monitor/eavesdrop</code> | PASS |
| <code>/monitor/no-eavesdrop</code> | PASS |
| <code>/monitor/activation</code> | SKIP |

<a id="on-34"></a>

### 34. test-monitor_with_config.test

**PASS** · exit 0 · 19 TAP results · 19 passed · UID 2000 · <code>entry-00033.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-monitor --tap
```


| Case | Result |
|---|---|
| <code>/monitor/invalid</code> | PASS |
| <code>/monitor/become</code> | PASS |
| <code>/monitor/broadcast</code> | PASS |
| <code>/monitor/forbidden-broadcast</code> | PASS |
| <code>/monitor/forbidden-name-owner-changed</code> | PASS |
| <code>/monitor/unicast-signal</code> | PASS |
| <code>/monitor/forbidden</code> | PASS |
| <code>/monitor/method-call</code> | PASS |
| <code>/monitor/forbidden-method</code> | PASS |
| <code>/monitor/forbidden-reply</code> | PASS |
| <code>/monitor/dbus-daemon</code> | PASS |
| <code>/monitor/selective</code> | PASS |
| <code>/monitor/well-known-destination</code> | PASS |
| <code>/monitor/unique-destination</code> | PASS |
| <code>/monitor/wildcard</code> | PASS |
| <code>/monitor/no-rule</code> | PASS |
| <code>/monitor/eavesdrop</code> | PASS |
| <code>/monitor/no-eavesdrop</code> | PASS |
| <code>/monitor/activation</code> | PASS |

<a id="on-35"></a>

### 35. test-printf.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00034.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-printf --tap
```


| Case | Result |
|---|---|
| <code>TAP 1</code> | PASS |
| <code>TAP 2</code> | PASS |
| <code>TAP 3</code> | PASS |
| <code>TAP 4</code> | PASS |
| <code>TAP 5</code> | PASS |
| <code>TAP 6</code> | PASS |
| <code>TAP 7</code> | PASS |
| <code>TAP 8</code> | PASS |

<a id="on-36"></a>

### 36. test-printf_with_config.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00035.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-printf --tap
```


| Case | Result |
|---|---|
| <code>TAP 1</code> | PASS |
| <code>TAP 2</code> | PASS |
| <code>TAP 3</code> | PASS |
| <code>TAP 4</code> | PASS |
| <code>TAP 5</code> | PASS |
| <code>TAP 6</code> | PASS |
| <code>TAP 7</code> | PASS |
| <code>TAP 8</code> | PASS |

<a id="on-37"></a>

### 37. test-refs.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00036.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-refs --tap
```


| Case | Result |
|---|---|
| <code>/refs/connection</code> | PASS |
| <code>/refs/message</code> | PASS |
| <code>/refs/pending-call</code> | PASS |
| <code>/refs/server</code> | PASS |

<a id="on-38"></a>

### 38. test-refs_with_config.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00037.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-refs --tap
```


| Case | Result |
|---|---|
| <code>/refs/connection</code> | PASS |
| <code>/refs/message</code> | PASS |
| <code>/refs/pending-call</code> | PASS |
| <code>/refs/server</code> | PASS |

<a id="on-39"></a>

### 39. test-relay.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00038.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-relay --tap
```


| Case | Result |
|---|---|
| <code>/connect/tcp</code> | PASS |
| <code>/connect/unix</code> | PASS |
| <code>/relay/tcp</code> | PASS |
| <code>/relay/unix</code> | PASS |
| <code>/call/tcp</code> | PASS |
| <code>/call/unix</code> | PASS |
| <code>/limit/tcp</code> | PASS |
| <code>/limit/unix</code> | PASS |

<a id="on-40"></a>

### 40. test-relay_with_config.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00039.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-relay --tap
```


| Case | Result |
|---|---|
| <code>/connect/tcp</code> | PASS |
| <code>/connect/unix</code> | PASS |
| <code>/relay/tcp</code> | PASS |
| <code>/relay/unix</code> | PASS |
| <code>/call/tcp</code> | PASS |
| <code>/call/unix</code> | PASS |
| <code>/limit/tcp</code> | PASS |
| <code>/limit/unix</code> | PASS |

<a id="on-41"></a>

### 41. test-sd-activation.test

**PASS** · exit 0 · 8 TAP results · 8 skipped · UID 2000 · <code>entry-00040.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-sd-activation --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/sd-activation/activation</code> | SKIP |
| <code>/sd-activation/uae</code> | SKIP |
| <code>/sd-activation/deny-send/com.example.SendDenied</code> | SKIP |
| <code>/sd-activation/deny-send/com.example.SendPrefixDenied</code> | SKIP |
| <code>/sd-activation/deny-send/com.example.SendPrefixDenied.internal</code> | SKIP |
| <code>/sd-activation/deny-receive/com.example.ReceiveDenied</code> | SKIP |
| <code>/sd-activation/transient-services/later</code> | SKIP |
| <code>/sd-activation/transient-services/in-advance</code> | SKIP |

<a id="on-42"></a>

### 42. test-sd-activation_with_config.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00041.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sd-activation --tap
```


| Case | Result |
|---|---|
| <code>/sd-activation/activation</code> | PASS |
| <code>/sd-activation/uae</code> | PASS |
| <code>/sd-activation/deny-send/com.example.SendDenied</code> | PASS |
| <code>/sd-activation/deny-send/com.example.SendPrefixDenied</code> | PASS |
| <code>/sd-activation/deny-send/com.example.SendPrefixDenied.internal</code> | PASS |
| <code>/sd-activation/deny-receive/com.example.ReceiveDenied</code> | PASS |
| <code>/sd-activation/transient-services/later</code> | PASS |
| <code>/sd-activation/transient-services/in-advance</code> | PASS |

<a id="on-43"></a>

### 43. test-server-oom.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00042.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-server-oom --tap
```


| Case | Result |
|---|---|
| <code>/server/new-tcp</code> | PASS |
| <code>/server/new-nonce-tcp</code> | PASS |
| <code>/server/new-tcp-star</code> | PASS |
| <code>/server/new-tcp-v4</code> | PASS |
| <code>/server/unix</code> | PASS |

<a id="on-44"></a>

### 44. test-server-oom_with_config.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00043.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-server-oom --tap
```


| Case | Result |
|---|---|
| <code>/server/new-tcp</code> | PASS |
| <code>/server/new-nonce-tcp</code> | PASS |
| <code>/server/new-tcp-star</code> | PASS |
| <code>/server/new-tcp-v4</code> | PASS |
| <code>/server/unix</code> | PASS |

<a id="on-45"></a>

### 45. test-shell.test

**PASS** · exit 0 · 11 TAP results · 11 passed · UID 2000 · <code>entry-00044.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-shell --tap
```


| Case | Result |
|---|---|
| <code>TAP 1</code> | PASS |
| <code>TAP 2</code> | PASS |
| <code>TAP 3</code> | PASS |
| <code>TAP 4</code> | PASS |
| <code>TAP 5</code> | PASS |
| <code>TAP 6</code> | PASS |
| <code>TAP 7</code> | PASS |
| <code>TAP 8</code> | PASS |
| <code>TAP 9</code> | PASS |
| <code>TAP 10</code> | PASS |
| <code>TAP 11</code> | PASS |

<a id="on-46"></a>

### 46. test-shell_with_config.test

**PASS** · exit 0 · 11 TAP results · 11 passed · UID 2000 · <code>entry-00045.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-shell --tap
```


| Case | Result |
|---|---|
| <code>TAP 1</code> | PASS |
| <code>TAP 2</code> | PASS |
| <code>TAP 3</code> | PASS |
| <code>TAP 4</code> | PASS |
| <code>TAP 5</code> | PASS |
| <code>TAP 6</code> | PASS |
| <code>TAP 7</code> | PASS |
| <code>TAP 8</code> | PASS |
| <code>TAP 9</code> | PASS |
| <code>TAP 10</code> | PASS |
| <code>TAP 11</code> | PASS |

<a id="on-47"></a>

### 47. test-strings.test

**PASS** · exit 0 · 3 TAP results · 1 passed, 2 skipped · UID 2000 · <code>entry-00046.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-strings --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>skip_blank</code> | PASS |
| <code>TAP 3</code> | SKIP |

<a id="on-48"></a>

### 48. test-strings_with_config.test

**PASS** · exit 0 · 3 TAP results · 1 passed, 2 skipped · UID 2000 · <code>entry-00047.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-strings --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>TAP 1</code> | SKIP |
| <code>skip_blank</code> | PASS |
| <code>TAP 3</code> | SKIP |

<a id="on-49"></a>

### 49. test-syntax.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00048.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-syntax --tap
```


| Case | Result |
|---|---|
| <code>/syntax/path</code> | PASS |
| <code>/syntax/interface</code> | PASS |
| <code>/syntax/error</code> | PASS |
| <code>/syntax/member</code> | PASS |
| <code>/syntax/bus-name</code> | PASS |
| <code>/syntax/signature</code> | PASS |
| <code>/syntax/single-signature</code> | PASS |
| <code>/syntax/utf8</code> | PASS |

<a id="on-50"></a>

### 50. test-syntax_with_config.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00049.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syntax --tap
```


| Case | Result |
|---|---|
| <code>/syntax/path</code> | PASS |
| <code>/syntax/interface</code> | PASS |
| <code>/syntax/error</code> | PASS |
| <code>/syntax/member</code> | PASS |
| <code>/syntax/bus-name</code> | PASS |
| <code>/syntax/signature</code> | PASS |
| <code>/syntax/single-signature</code> | PASS |
| <code>/syntax/utf8</code> | PASS |

<a id="on-51"></a>

### 51. test-sysdeps.test

**PASS** · exit 0 · 6 TAP results · 5 passed, 1 skipped · UID 2000 · <code>entry-00050.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-sysdeps --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/sysdeps/command_for_pid</code> | SKIP |
| <code>/sysdeps/close_all</code> | PASS |
| <code>/sysdeps/poll_invalid</code> | PASS |
| <code>/sysdeps/poll_high_fd</code> | PASS |
| <code>/sysdeps/poll_negative</code> | PASS |
| <code>/sysdeps/set_all_close_on_exec</code> | PASS |

<a id="on-52"></a>

### 52. test-sysdeps_with_config.test

**PASS** · exit 0 · 6 TAP results · 6 passed · UID 2000 · <code>entry-00051.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-sysdeps --tap
```


| Case | Result |
|---|---|
| <code>/sysdeps/command_for_pid</code> | PASS |
| <code>/sysdeps/close_all</code> | PASS |
| <code>/sysdeps/poll_invalid</code> | PASS |
| <code>/sysdeps/poll_high_fd</code> | PASS |
| <code>/sysdeps/poll_negative</code> | PASS |
| <code>/sysdeps/set_all_close_on_exec</code> | PASS |

<a id="on-53"></a>

### 53. test-syslog.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00052.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-syslog --tap
```


| Case | Result |
|---|---|
| <code>/syslog/normal</code> | PASS |

<a id="on-54"></a>

### 54. test-syslog_with_config.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00053.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-syslog --tap
```


| Case | Result |
|---|---|
| <code>/syslog/normal</code> | PASS |

<a id="on-55"></a>

### 55. test-uid-permissions.test

**PASS** · exit 0 · 4 TAP results · 4 skipped · UID 2000 · <code>entry-00054.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-uid-permissions --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/uid-permissions/uae/other</code> | SKIP |
| <code>/uid-permissions/monitor/root</code> | SKIP |
| <code>/uid-permissions/monitor/messagebus</code> | SKIP |
| <code>/uid-permissions/monitor/other</code> | SKIP |

<a id="on-56"></a>

### 56. test-uid-permissions_with_config.test

**PASS** · exit 0 · 4 TAP results · 4 skipped · UID 2000 · <code>entry-00055.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-uid-permissions --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/uid-permissions/uae/other</code> | SKIP |
| <code>/uid-permissions/monitor/root</code> | SKIP |
| <code>/uid-permissions/monitor/messagebus</code> | SKIP |
| <code>/uid-permissions/monitor/other</code> | SKIP |

<a id="on-57"></a>

### 57. test-userdb.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00056.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-userdb --tap
```


| Case | Result |
|---|---|
| <code>/userdb/groups_from_uid</code> | PASS |

<a id="on-58"></a>

### 58. test-userdb_with_config.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00057.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-userdb --tap
```


| Case | Result |
|---|---|
| <code>/userdb/groups_from_uid</code> | PASS |

<a id="on-59"></a>

### 59. test-variant.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00058.log</code>

```sh
env /usr/libexec/installed-tests/dbus/test-variant --tap
```


| Case | Result |
|---|---|
| <code>/variant/simple</code> | PASS |
| <code>/variant/oom</code> | PASS |

<a id="on-60"></a>

### 60. test-variant_with_config.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00059.log</code>

```sh
env DBUS_TEST_EXEC=/usr/libexec/installed-tests/dbus DBUS_TEST_DATA=/usr/libexec/installed-tests/dbus/data /usr/libexec/installed-tests/dbus/test-variant --tap
```


| Case | Result |
|---|---|
| <code>/variant/simple</code> | PASS |
| <code>/variant/oom</code> | PASS |

<a id="on-61"></a>

### 61. manual-authz

**BLOCKED** · not run

Installed path · <code>/usr/libexec/installed-tests/dbus/manual-authz</code>

Upstream manual D-Bus integration diagnostic requires the upstream infinite authorization server has no finite self-check; clients with selected distinct UIDs, an authorization-policy scenario and an external allow/deny oracle are required.

<a id="on-62"></a>

### 62. manual-backtrace

**PASS** · exit 0 · UID 2000 · <code>entry-00061.log</code>

```sh
/usr/libexec/installed-tests/dbus/manual-backtrace
```

<a id="on-63"></a>

### 63. manual-dir-iter

**PASS** · exit 0 · UID 2000 · <code>entry-00062.log</code>

```sh
/usr/libexec/installed-tests/dbus/manual-dir-iter /usr/libexec/installed-tests/dbus/data
```

<a id="on-64"></a>

### 64. manual-tcp

**PASS** · exit 0 · UID 2000 · <code>entry-00063.log</code>

```sh
python3 -c 'import subprocess,sys;rc=0
for f in ["ipv4","ipv6"]:
 print("ADDRESS FAMILY",f,flush=True);r=subprocess.run([sys.argv[1],f]);rc=rc or r.returncode
sys.exit(rc)' /usr/libexec/installed-tests/dbus/manual-tcp
```

<a id="on-65"></a>

### 65. manual-test-thread-blocking

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00064.log</code>

```sh
/usr/libexec/installed-tests/dbus/manual-test-thread-blocking
```


| Case | Result |
|---|---|
| <code>/thread-blocking</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/dbus-1.16.6-2.1.nor.it20261201on.x86_64.rpm /bundle/rpms/dbus-common-1.16.6-2.1.nor.it20261201on.noarch.rpm /bundle/rpms/dbus-tools-1.16.6-2.1.nor.it20261201on.x86_64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus dbus-common dbus-tools
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V dbus dbus-common dbus-tools
```

**smoke-0** · exit 0

```sh
/usr/bin/dbus-run-session -- /usr/bin/dbus-send --session --print-reply --dest=org.freedesktop.DBus /org/freedesktop/DBus org.freedesktop.DBus.ListNames
```

</details>


<a id="command-1"></a><a id="command-10"></a><a id="command-11"></a><a id="command-12"></a><a id="command-13"></a><a id="command-14"></a><a id="command-15"></a><a id="command-16"></a><a id="command-17"></a><a id="command-18"></a><a id="command-19"></a><a id="command-2"></a><a id="command-20"></a><a id="command-21"></a><a id="command-22"></a><a id="command-23"></a><a id="command-24"></a><a id="command-25"></a><a id="command-26"></a><a id="command-27"></a><a id="command-28"></a><a id="command-29"></a><a id="command-3"></a><a id="command-30"></a><a id="command-31"></a><a id="command-32"></a><a id="command-33"></a><a id="command-34"></a><a id="command-35"></a><a id="command-36"></a><a id="command-37"></a><a id="command-38"></a><a id="command-39"></a><a id="command-4"></a><a id="command-40"></a><a id="command-41"></a><a id="command-42"></a><a id="command-43"></a><a id="command-44"></a><a id="command-45"></a><a id="command-46"></a><a id="command-47"></a><a id="command-48"></a><a id="command-49"></a><a id="command-5"></a><a id="command-50"></a><a id="command-51"></a><a id="command-52"></a><a id="command-53"></a><a id="command-54"></a><a id="command-55"></a><a id="command-56"></a><a id="command-57"></a><a id="command-58"></a><a id="command-59"></a><a id="command-6"></a><a id="command-60"></a><a id="command-61"></a><a id="command-62"></a><a id="command-63"></a><a id="command-64"></a><a id="command-7"></a><a id="command-8"></a><a id="command-9"></a>

[Earlier command references](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/dbus/x86_64-commands-and-output.md). These historical records are excluded from the current counts.
