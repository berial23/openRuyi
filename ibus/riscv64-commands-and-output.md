# ibus 1.5.35 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/ibus)

Check the input bus, configuration, composition, engines and keyboard layouts.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/ibus/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/ibus/_log?nostream=1) | PASS | present | PASS | 16 entries (14 passed, 1 skipped, 1 limited) · 54 cases (50 passed, 4 skipped) |

The layout test needs setxkbmap. The desktop runner requires a graphical login session.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/ibus/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201off.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
ibus version
```

</details>

<a id="riscv64-on"></a>

## Tests ON

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/ibus/appendix.md)

### Installed tests · ON

15 of 16 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>ibus-bus.test</code>](#on-1) | PASS | 16 | 16 passed | Exercise the input method bus |
| [<code>ibus-compose-locales.test</code>](#on-2) | PASS | 12 | 9 passed, 3 skipped | Load locale-specific compose tables |
| [<code>ibus-config.test</code>](#on-3) | PASS | 2 | 2 passed | Read and write settings |
| [<code>ibus-configservice.test</code>](#on-4) | PASS | 1 | 1 passed | Expose settings through the service |
| [<code>ibus-engine-switch.test</code>](#on-5) | PASS | 5 | 5 passed | Change input engines |
| [<code>ibus-factory.test</code>](#on-6) | PASS | 1 | 1 passed | Create an input method engine |
| [<code>ibus-inputcontext-create.test</code>](#on-7) | PASS | 2 | 2 passed | Create an input context |
| [<code>ibus-inputcontext.test</code>](#on-8) | PASS | 2 | 2 passed | Use an input context |
| [<code>ibus-keynames.test</code>](#on-9) | PASS | 1 | 1 passed | Resolve key names |
| [<code>ibus-registry.test</code>](#on-10) | PASS | 1 | 1 passed | Inspect registered components |
| [<code>ibus-serializable.test</code>](#on-11) | PASS | 7 | 7 passed | Serialize IBus objects |
| [<code>ibus-share.test</code>](#on-12) | PASS | 1 | 1 passed | Check shared IBus helpers |
| [<code>ibus-util.test</code>](#on-13) | PASS | 1 | 1 passed | Exercise utility functions |
| [<code>xkb-latin-layouts.test</code>](#on-14) | SKIP | — | — | Verify Latin keyboard layouts |
| [<code>ibus-desktop-testing-runner</code>](#on-15) | BLOCKED | — | — | Run desktop input scenarios |
| [<code>ibus-compose</code>](#on-16) | PASS | 2 | 1 passed, 1 skipped | Check compose key sequences |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "DISPLAY": ":99",
  "GDK_BACKEND": "x11",
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus"
}
```

</details>

<a id="on-1"></a>

### 1. ibus-bus.test

**PASS** · exit 0 · 16 TAP results · 16 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-bus /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/list-engines</code> | PASS |
| <code>/ibus/list-active-engines</code> | PASS |
| <code>/ibus/create-input-context-async</code> | PASS |
| <code>/ibus/get-engines-by-names</code> | PASS |
| <code>/ibus/get-address</code> | PASS |
| <code>/ibus/get-current-input-context</code> | PASS |
| <code>/ibus/get-engines</code> | PASS |
| <code>/ibus/get-global-engine</code> | PASS |
| <code>/ibus/set-preload-engines</code> | PASS |
| <code>/ibus/async-apis</code> | PASS |
| <code>/ibus/bus-new-async</code> | PASS |
| <code>/ibus/bus-new-async/list-engines</code> | PASS |
| <code>/ibus/bus-new-async/list-active-engines</code> | PASS |
| <code>/ibus/bus-new-async/create-input-context-async</code> | PASS |
| <code>/ibus/bus-new-async/get-engines-by-names</code> | PASS |
| <code>/ibus/bus-new-async/async-apis</code> | PASS |

<a id="on-2"></a>

### 2. ibus-compose-locales.test

**PASS** · exit 0 · 12 TAP results · 9 passed, 3 skipped · E1 · UID 2000 · <code>entry-00001.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/share/installed-tests/ibus --tap
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8::ibus-compose.usmin2</code> | SKIP |
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8::ibus-compose.usmin</code> | SKIP |
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8::ibus-compose.usmin</code> | SKIP |
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8:ibus-compose.basic:</code> | PASS |
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8:ibus-compose.basic2:ibus-compose.usmin</code> | PASS |
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8:ibus-compose.emoji:</code> | PASS |

<a id="on-3"></a>

### 3. ibus-config.test

**PASS** · exit 0 · 2 TAP results · 2 passed · E1 · UID 2000 · <code>entry-00002.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-config /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/create-config-async</code> | PASS |
| <code>/ibus/config-set-get</code> | PASS |

<a id="on-4"></a>

### 4. ibus-configservice.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00003.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-configservice /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/configservice</code> | PASS |

<a id="on-5"></a>

### 5. ibus-engine-switch.test

**PASS** · exit 0 · 5 TAP results · 5 passed · E1 · UID 2000 · <code>entry-00004.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/engine-switch/test-init</code> | PASS |
| <code>/ibus/engine-switch/global-engine</code> | PASS |
| <code>/ibus/engine-switch/context-engine</code> | PASS |
| <code>/ibus/engine-switch/context-engine-set-by-global</code> | PASS |
| <code>/ibus/engine-switch/context-engine-set-by-focus</code> | PASS |

<a id="on-6"></a>

### 6. ibus-factory.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00005.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-factory /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/factory</code> | PASS |

<a id="on-7"></a>

### 7. ibus-inputcontext-create.test

**PASS** · exit 0 · 2 TAP results · 2 passed · E1 · UID 2000 · <code>entry-00006.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/input_context_async_create_success</code> | PASS |
| <code>/ibus/input_context_async_create_failed</code> | PASS |

<a id="on-8"></a>

### 8. ibus-inputcontext.test

**PASS** · exit 0 · 2 TAP results · 2 passed · E1 · UID 2000 · <code>entry-00007.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/input_context</code> | PASS |
| <code>/ibus/input_context_async_with_callback</code> | PASS |

<a id="on-9"></a>

### 9. ibus-keynames.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00008.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-keynames /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/keyname</code> | PASS |

<a id="on-10"></a>

### 10. ibus-registry.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00009.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-registry /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus-registry</code> | PASS |

<a id="on-11"></a>

### 11. ibus-serializable.test

**PASS** · exit 0 · 7 TAP results · 7 passed · E1 · UID 2000 · <code>entry-00010.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-serializable /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/varianttypeinfo</code> | PASS |
| <code>/ibus/attrlist</code> | PASS |
| <code>/ibus/text</code> | PASS |
| <code>/ibus/enginedesc</code> | PASS |
| <code>/ibus/lookuptable</code> | PASS |
| <code>/ibus/property</code> | PASS |
| <code>/ibus/attachment</code> | PASS |

<a id="on-12"></a>

### 12. ibus-share.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00011.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-share /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus/marchine-id</code> | PASS |

<a id="on-13"></a>

### 13. ibus-util.test

**PASS** · exit 0 · 1 TAP results · 1 passed · E1 · UID 2000 · <code>entry-00012.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-util /usr/share/installed-tests/ibus --tap
```


| Case | Result |
|---|---|
| <code>/ibus-util</code> | PASS |

<a id="on-14"></a>

### 14. xkb-latin-layouts.test

**SKIP** · exit 77 · E1 · UID 2000 · <code>entry-00013.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/installed-tests/ibus --tap
```

The upstream runner skipped this entry.

<a id="on-15"></a>

### 15. ibus-desktop-testing-runner

**BLOCKED** · not run

Installed path · <code>/usr/bin/ibus-desktop-testing-runner</code>

Desktop integration runner needs an actual desktop/autostart session; private Xvfb compose tests are accounted separately.

<a id="on-16"></a>

### 16. ibus-compose

**PASS** · exit 0 · 2 TAP results · 1 passed, 1 skipped · E1 · UID 2000 · <code>entry-00015.log</code>

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose
```

The runner completed with skips. The skipped paths remain unverified.


| Case | Result |
|---|---|
| <code>/ibus-compose/test-init</code> | PASS |
| <code>/ibus-compose/C.UTF-8::</code> | SKIP |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/ibus-devel-1.5.35-1.1.nor.it20261201on.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus ibus-devel
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V ibus ibus-devel
```

**smoke-0** · exit 0

```sh
ibus version
```

</details>
