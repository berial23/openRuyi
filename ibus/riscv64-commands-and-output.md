# ibus · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With the switch on, `--enable-install-tests` installs the input method tests and `--enable-dconf` enables the dconf settings backend.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 16 | 54 | 53 | 1 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 16 | 54 | 50 | 4 | 0 |

On each architecture, 14 entries passed. The layout test skipped its checks because `setxkbmap` was missing, and the desktop runner required a graphical login. The compose tests skipped cases that used the `en_US` compose table.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "GTK_IM_MODULE": "ibus",
    "XMODIFIERS": "@im=ibus",
    "GDK_BACKEND": "x11",
    "DISPLAY": ":99"
  }
}
```

</details>

<a id="on-1"></a>

## 1. ibus-bus.test · 16 passed

Exercise the input method bus.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-bus /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S5d441f7abc771c307f6da380459b0448
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..16
# Start of ibus tests
ok 1 /ibus/list-engines
ok 2 /ibus/list-active-engines
ok 3 /ibus/create-input-context-async
ok 4 /ibus/get-engines-by-names
ok 5 /ibus/get-address
ok 6 /ibus/get-current-input-context
ok 7 /ibus/get-engines
ok 8 /ibus/get-global-engine
ok 9 /ibus/set-preload-engines
# DEBUG: start
# DEBUG: request name returned 1: 
# DEBUG: got ownership
# DEBUG: ibus_bus_request_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=, new=:1.7
# DEBUG: ibus_bus_name_has_owner_async_finish: OK
# DEBUG: ibus_bus_name_get_name_owner_async_finish: OK
# DEBUG: ibus_bus_release_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=:1.7, new=
# DEBUG: ibus_bus_add_match_finish: OK
# DEBUG: ibus_bus_remove_match_finish: OK
# DEBUG: ibus_bus_current_input_context_finish: OK
# DEBUG: ibus_bus_list_engines_finish: OK
# DEBUG: ibus_bus_list_active_engines_finish: OK
# DEBUG: ibus_bus_get_use_sys_layout_finish: OK
# DEBUG: ibus_bus_get_use_global_engine_finish: OK
# DEBUG: ibus_bus_is_global_engine_enabled_finish: OK
# DEBUG: ibus_bus_set_global_engine_finish: OK
# DEBUG: ibus_bus_get_global_engine_finish: OK
# DEBUG: ibus_bus_preload_engines_async_finish: OK
# DEBUG: finish_get_address_async: OK
# DEBUG: finish_get_current_input_context_async: OK
# DEBUG: finish_get_engines_async: OK
# DEBUG: finish_get_prop_global_engine_async: OK
# DEBUG: finish_set_preload_engines_async: OK
# DEBUG: ibus_bus_exit_finish: OK socket file: monitored
# IBUS-DEBUG: _connection_closed_cb: Underlying GIOStream returned 0 bytes on an async read
# DEBUG: IBus socket file is deleted
# DEBUG: IBus socket file is created
# DEBUG: IBus socket file is changed
ok 10 /ibus/async-apis
# slow test /ibus/async-apis executed in 2.23 secs
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
ok 14 /ibus/bus-new-async/create-input-context-async
ok 15 /ibus/bus-new-async/get-engines-by-names
# DEBUG: start
ok 16 /ibus/bus-new-async/async-apis
# End of bus-new-async tests
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/list-engines` | PASS |
| `/ibus/list-active-engines` | PASS |
| `/ibus/create-input-context-async` | PASS |
| `/ibus/get-engines-by-names` | PASS |
| `/ibus/get-address` | PASS |
| `/ibus/get-current-input-context` | PASS |
| `/ibus/get-engines` | PASS |
| `/ibus/get-global-engine` | PASS |
| `/ibus/set-preload-engines` | PASS |
| `/ibus/async-apis` | PASS |
| `/ibus/bus-new-async` | PASS |
| `/ibus/bus-new-async/list-engines` | PASS |
| `/ibus/bus-new-async/list-active-engines` | PASS |
| `/ibus/bus-new-async/create-input-context-async` | PASS |
| `/ibus/bus-new-async/get-engines-by-names` | PASS |
| `/ibus/bus-new-async/async-apis` | PASS |

<a id="on-2"></a>

## 2. ibus-compose-locales.test · 12 cases · 9 passed, 3 skipped

Load locale-specific compose tables. Three cases were skipped because the locale uses the `en_US` compose table.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output (.gz)](output/riscv64-on-2.log.gz)

```text
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=182 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S3c51af4669acd579b38eec1a4b60b1c7
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin2 # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
# Finished LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
ls: cannot access '*.cache': No such file or directory
# Starting LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S9ca995671b39adeeeba7c3c9fc4cda16
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
# Finished LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
ls: cannot access '*.cache': No such file or directory
# Starting LANG=pt_BR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S876985e1db33e0ae1334e92a26912f97
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
# Finished LANG=pt_BR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
ls: cannot access '*.cache': No such file or directory
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.basic /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S70c39b1b5196de37fbec809cada1ff26
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# IBUS-DEBUG: Deleting same compose output for same sequence.
# {U+1EDC, } {U+1EDC, }
# 
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00007 \x1b[0;32mPASS\x1b[0m expected: 1EDC typed: 1EDC
# IBUS-WARNING: Not found alternative character of compose key 0x100FDD5
# 00002/00007 \x1b[0;32mPASS\x1b[0m expected: 2070 typed: 2070
# 00003/00007 \x1b[0;32mPASS\x1b[0m expected: 01DF typed: 01DF
# 00004/00007 \x1b[0;32mPASS\x1b[0m expected: 04DC typed: 04DC
# 00005/00007 \x1b[0;32mPASS\x1b[0m expected: 04DD typed: 04DD
# 00006/00007 \x1b[0;32mPASS\x1b[0m expected: 01DF typed: 01DF
# 00007/00007 \x1b[0;32mPASS\x1b[0m expected: 01DF typed: 01DF
# 00001/00007 \x1b[0;32mPASS\x1b[0m expected: 17B6[2] typed: 17B6
# 00002/00007 \x1b[0;32mPASS\x1b[0m expected: 17C4[4] typed: 17C4
# 00003/00007 \x1b[0;32mPASS\x1b[0m expected: 0043[7] typed: 0043
# 00004/00007 \x1b[0;32mPASS\x1b[0m expected: 0063[10] typed: 0063
# 00005/00007 \x1b[0;32mPASS\x1b[0m expected: 0644[12] typed: 0644
# 00006/00007 \x1b[0;32mPASS\x1b[0m expected: 0644[14] typed: 0644
# 00007/00007 \x1b[0;32mPASS\x1b[0m expected: 1D1D2[15] typed: 1D1D2
ok 2 /ibus-compose/C.UTF-8:ibus-compose.basic:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.basic /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f3327f6.cache
# Starting LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02Sc4709935ab8e81d2cbfb44398c5d69ee
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00002 \x1b[0;32mPASS\x1b[0m expected: 04DC typed: 04DC
# 00002/00002 \x1b[0;32mPASS\x1b[0m expected: 04DD typed: 04DD
# 00001/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00002/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00003/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00004/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00005/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 00006/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00007/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00008/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/C.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S97b25ffd2f26aefd2cb123815b679b51
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# IBUS-DEBUG: Deleting same compose output for same sequence.
# {U+61, } {U+61, }
# 
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00009 \x1b[0;32mPASS\x1b[0m expected: 0061 typed: 0061
# 00002/00009 \x1b[0;32mPASS\x1b[0m expected: 222D typed: 222D
# 00003/00009 \x1b[0;32mPASS\x1b[0m expected: 222C typed: 222C
# 00004/00009 \x1b[0;32mPASS\x1b[0m expected: 222B typed: 222B
# 00005/00009 \x1b[0;32mPASS\x1b[0m expected: 264C typed: 264C
# 00006/00009 \x1b[0;32mPASS\x1b[0m expected: 2230 typed: 2230
# 00007/00009 \x1b[0;32mPASS\x1b[0m expected: 222F typed: 222F
# 00008/00009 \x1b[0;32mPASS\x1b[0m expected: 222E typed: 222E
# 00009/00009 \x1b[0;32mPASS\x1b[0m expected: 264D typed: 264D
# 00001/00003 \x1b[0;32mPASS\x1b[0m expected: 1F5FC[1] typed: 1F5FC
# 00002/00003 \x1b[0;32mPASS\x1b[0m expected: 0028[6] typed: 0028
# 00003/00003 \x1b[0;32mPASS\x1b[0m expected: 002A[55] typed: 002A
ok 2 /ibus-compose/C.UTF-8:ibus-compose.emoji:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f6ff528.cache
```

</details>

| Case | Result |
|---|---|
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8::ibus-compose.usmin2` | SKIP · Your locale uses en_US compose table. |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8::ibus-compose.usmin` | SKIP · Your locale uses en_US compose table. |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8::ibus-compose.usmin` | SKIP · Your locale uses en_US compose table. |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8:ibus-compose.basic:` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8:ibus-compose.basic2:ibus-compose.usmin` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8:ibus-compose.emoji:` | PASS |

<a id="on-3"></a>

## 3. ibus-config.test · 2 passed

Read and write settings.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-config /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=307 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S397594c5633e6b852b8eb4303a3aa96e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=315 comm="/usr/libexec/ibus-dconf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'ca.desrt.dconf'
ok 2 /ibus/config-set-get
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/create-config-async` | PASS |
| `/ibus/config-set-get` | PASS |

<a id="on-4"></a>

## 4. ibus-configservice.test · 1 passed

Expose settings through the service.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-configservice /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=357 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sd1d226dc02d2f9bbdc1297e1e23bdfb1
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/configservice
# slow test /ibus/configservice executed in 1.01 secs
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/configservice` | PASS |

<a id="on-5"></a>

## 5. ibus-engine-switch.test · 5 passed

Change input engines.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=402 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S7e5075fd657c919db5bc79221f039214
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..5
# Start of ibus tests
# Start of engine-switch tests
# Test on (null)
ok 1 /ibus/engine-switch/test-init
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# Initial engine name: (null)
ok 2 /ibus/engine-switch/global-engine
ok 3 /ibus/engine-switch/context-engine
ok 4 /ibus/engine-switch/context-engine-set-by-global
ok 5 /ibus/engine-switch/context-engine-set-by-focus
# End of engine-switch tests
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/engine-switch/test-init` | PASS |
| `/ibus/engine-switch/global-engine` | PASS |
| `/ibus/engine-switch/context-engine` | PASS |
| `/ibus/engine-switch/context-engine-set-by-global` | PASS |
| `/ibus/engine-switch/context-engine-set-by-focus` | PASS |

<a id="on-6"></a>

## 6. ibus-factory.test · 1 passed

Create an input method engine.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-factory /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=451 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S2558e413630bfc63f35633f5fb16b6c1
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.00 secs
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/factory` | PASS |

<a id="on-7"></a>

## 7. ibus-inputcontext-create.test · 2 passed

Create an input context.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=496 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sbf41b8d9d9df06f0d301d178a9e2c294
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/input_context_async_create_success
# DEBUG: error = The connection is closed
ok 2 /ibus/input_context_async_create_failed
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/input_context_async_create_success` | PASS |
| `/ibus/input_context_async_create_failed` | PASS |

<a id="on-8"></a>

## 8. ibus-inputcontext.test · 2 passed

Use an input context.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=542 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sf87a6f7de9b22c508410b85b81284c86
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# DEBUG: Use 'dummy' for testing.
ok 1 /ibus/input_context
# DEBUG: start
# DEBUG: ibus_context_get_engine_async_finish: OK
# DEBUG: ibus_context_process_key_event_async_finish: OK
ok 2 /ibus/input_context_async_with_callback
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/input_context` | PASS |
| `/ibus/input_context_async_with_callback` | PASS |

<a id="on-9"></a>

## 9. ibus-keynames.test · 1 passed

Resolve key names.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-keynames /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=587 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S26c3aa8c6f0831fd50309795e0cda069
1..1
# Start of ibus tests
ok 1 /ibus/keyname
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/keyname` | PASS |

<a id="on-10"></a>

## 10. ibus-registry.test · 1 passed

Inspect registered components.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-registry /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=629 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdc9362419aa727455a5e565d850e4f62
1..1
ok 1 /ibus-registry
```

</details>

| Case | Result |
|---|---|
| `/ibus-registry` | PASS |

<a id="on-11"></a>

## 11. ibus-serializable.test · 7 passed

Serialize IBus objects.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-serializable /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=671 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S3f1fb8bc4822db18fb5e6901efd687a2
1..7
# Start of ibus tests
ok 1 /ibus/varianttypeinfo
ok 2 /ibus/attrlist
ok 3 /ibus/text
ok 4 /ibus/enginedesc
ok 5 /ibus/lookuptable
ok 6 /ibus/property
ok 7 /ibus/attachment
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/varianttypeinfo` | PASS |
| `/ibus/attrlist` | PASS |
| `/ibus/text` | PASS |
| `/ibus/enginedesc` | PASS |
| `/ibus/lookuptable` | PASS |
| `/ibus/property` | PASS |
| `/ibus/attachment` | PASS |

<a id="on-12"></a>

## 12. ibus-share.test · 1 passed

Check shared IBus helpers.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-share /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=713 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S1690f74beea1030a4e5a7997cbb95e8e
1..1
# Start of ibus tests
ok 1 /ibus/marchine-id
# End of ibus tests
```

</details>

| Case | Result |
|---|---|
| `/ibus/marchine-id` | PASS |

<a id="on-13"></a>

## 13. ibus-util.test · 1 passed

Exercise utility functions.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-util /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=755 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdddc2882ab1e62a7048751b184f3e2d6
1..1
ok 1 /ibus-util
```

</details>

| Case | Result |
|---|---|
| `/ibus-util` | PASS |

<a id="on-14"></a>

## 14. xkb-latin-layouts.test · SKIP

The layout check needs `setxkbmap`, which was unavailable in the container. The runner returned 77 to mark the skip.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 77</summary>

```text
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=797 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
which: no setxkbmap in (/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin)
# skip No setxkbmap
```

</details>

# skip No setxkbmap

<a id="on-15"></a>

## 15. ibus-desktop-testing-runner · BLOCKED

Run desktop input scenarios.

Not run. Requires a desktop login session.

<a id="on-16"></a>

## 16. ibus-compose · 2 cases · 1 passed, 1 skipped

Check compose key sequences. The locale uses the `en_US` compose table, so one locale-specific check was skipped.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=841 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S88eb6830e0fbed5e3273a33a545ed14d
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8:: # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
```

</details>

| Case | Result |
|---|---|
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/C.UTF-8::` | SKIP · Your locale uses en_US compose table. |
