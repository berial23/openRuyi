# ibus · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With the switch on, `--enable-install-tests` installs the input method tests and `--enable-dconf` enables the dconf settings backend. The tests ran without `ibus-devel`, PyGObject, or the IBus typelib on both architectures.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 16 | 54 | 53 | 1 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 16 | 54 | 50 | 4 | 0 |

On each architecture, 14 entries passed. The layout test skipped its checks because `setxkbmap` was missing, and the desktop runner required a graphical login. The compose tests skipped cases that used the `en_US` compose table.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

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
dbus-daemon[162]: [session uid=2000 pid=162 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=164 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[162]: [session uid=2000 pid=162 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S5505dd6f62e6e163a8d1d94ca7ce9abc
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
# slow test /ibus/async-apis executed in 1.57 secs
dbus-daemon[162]: [session uid=2000 pid=162 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=164 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[162]: [session uid=2000 pid=162 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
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

## 2. ibus-compose-locales.test · 12 passed

Load locale-specific compose tables.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0 · escaped or normalized</summary>

[Full output and verification logs (.zip)](evidence/ibus-obs-r7.zip)

```text
dbus-daemon[233]: [session uid=2000 pid=233 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=235 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[233]: [session uid=2000 pid=233 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02Sbb23a5a98877546ed7a282ad1e73c956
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
# 00001/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEF typed: 1FEF
# 00002/01903 \x1b[0;32mPASS\x1b[0m expected: 0060 typed: 0060
# 00003/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBA typed: 1FBA
# 00004/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC8 typed: 1FC8
# 00005/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCA typed: 1FCA
# 00006/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDA typed: 1FDA
# 00007/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF8 typed: 1FF8
# 00008/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEA typed: 1FEA
# 00009/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFA typed: 1FFA
# 00010/01903 \x1b[0;32mPASS\x1b[0m expected: 1F70 typed: 1F70
# 00011/01903 \x1b[0;32mPASS\x1b[0m expected: 1F72 typed: 1F72
# 00012/01903 \x1b[0;32mPASS\x1b[0m expected: 1F74 typed: 1F74
# 00013/01903 \x1b[0;32mPASS\x1b[0m expected: 1F76 typed: 1F76
# 00014/01903 \x1b[0;32mPASS\x1b[0m expected: 1F78 typed: 1F78
# 00015/01903 \x1b[0;32mPASS\x1b[0m expected: 1F7A typed: 1F7A
# 00016/01903 \x1b[0;32mPASS\x1b[0m expected: 1F7C typed: 1F7C
# 00017/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEF typed: 1FEF
# 00018/01903 \x1b[0;32mPASS\x1b[0m expected: 1FED typed: 1FED
# 00019/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD2 typed: 1FD2
# 00020/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE2 typed: 1FE2
# 00021/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDD typed: 1FDD
# 00022/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 00023/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 00024/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 00025/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 00026/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 00027/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 00028/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 00029/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 00030/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 00031/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 00032/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 00033/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 00034/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 00035/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 00036/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00037/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00038/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00039/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00040/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00041/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00042/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB2 typed: 1FB2
# 00043/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC2 typed: 1FC2
# 00044/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF2 typed: 1FF2
# 00045/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00046/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00047/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00048/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00049/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00050/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00051/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00052/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00053/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00054/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00055/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00056/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00057/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00058/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00059/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00060/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00061/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00062/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00063/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00064/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00065/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00066/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00067/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00068/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00069/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCD typed: 1FCD
# 00070/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 00071/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 00072/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 00073/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 00074/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 00075/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 00076/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 00077/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 00078/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 00079/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 00080/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 00081/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 00082/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 00083/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00084/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00085/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00086/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00087/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00088/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00089/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCD typed: 1FCD
# 00090/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 00091/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 00092/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 00093/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 00094/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 00095/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 00096/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 00097/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 00098/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 00099/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 00100/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 00101/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 00102/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 00103/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00104/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00105/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00106/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00107/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00108/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00109/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDD typed: 1FDD
# 00110/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 00111/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 00112/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 00113/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 00114/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 00115/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 00116/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 00117/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 00118/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 00119/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 00120/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 00121/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 00122/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 00123/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 00124/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00125/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00126/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00127/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00128/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00129/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00130/01903 \x1b[0;32mPASS\x1b[0m expected: 0384 typed: 0384
# 00131/01903 \x1b[0;32mPASS\x1b[0m expected: 00B7 typed: 00B7
# 00132/01903 \x1b[0;32mPASS\x1b[0m expected: 00AB typed: 00AB
# 00133/01903 \x1b[0;32mPASS\x1b[0m expected: 00BB typed: 00BB
# 00134/01903 \x1b[0;32mPASS\x1b[0m expected: 00B4 typed: 00B4
# 00135/01903 \x1b[0;32mPASS\x1b[0m expected: 0386 typed: 0386
# 00136/01903 \x1b[0;32mPASS\x1b[0m expected: 0388 typed: 0388
# 00137/01903 \x1b[0;32mPASS\x1b[0m expected: 0389 typed: 0389
# 00138/01903 \x1b[0;32mPASS\x1b[0m expected: 038A typed: 038A
# 00139/01903 \x1b[0;32mPASS\x1b[0m expected: 038C typed: 038C
# 00140/01903 \x1b[0;32mPASS\x1b[0m expected: 038E typed: 038E
# 00141/01903 \x1b[0;32mPASS\x1b[0m expected: 038F typed: 038F
# 00142/01903 \x1b[0;32mPASS\x1b[0m expected: 03AC typed: 03AC
# 00143/01903 \x1b[0;32mPASS\x1b[0m expected: 03AD typed: 03AD
# 00144/01903 \x1b[0;32mPASS\x1b[0m expected: 03AE typed: 03AE
# 00145/01903 \x1b[0;32mPASS\x1b[0m expected: 03AF typed: 03AF
# 00146/01903 \x1b[0;32mPASS\x1b[0m expected: 03CC typed: 03CC
# 00147/01903 \x1b[0;32mPASS\x1b[0m expected: 03CD typed: 03CD
# 00148/01903 \x1b[0;32mPASS\x1b[0m expected: 03CE typed: 03CE
# 00149/01903 \x1b[0;32mPASS\x1b[0m expected: 0384 typed: 0384
# 00150/01903 \x1b[0;32mPASS\x1b[0m expected: 0385 typed: 0385
# 00151/01903 \x1b[0;32mPASS\x1b[0m expected: 0390 typed: 0390
# 00152/01903 \x1b[0;32mPASS\x1b[0m expected: 03B0 typed: 03B0
# 00153/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDE typed: 1FDE
# 00154/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 00155/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 00156/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 00157/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 00158/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 00159/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 00160/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 00161/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 00162/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 00163/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 00164/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 00165/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 00166/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 00167/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 00168/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00169/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00170/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00171/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00172/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00173/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00174/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB4 typed: 1FB4
# 00175/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC4 typed: 1FC4
# 00176/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF4 typed: 1FF4
# 00177/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00178/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00179/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00180/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00181/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00182/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00183/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00184/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00185/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00186/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00187/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00188/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00189/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00190/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00191/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00192/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00193/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00194/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00195/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00196/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00197/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00198/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00199/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00200/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00201/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCE typed: 1FCE
# 00202/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 00203/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 00204/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 00205/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 00206/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 00207/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 00208/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 00209/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 00210/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 00211/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 00212/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 00213/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 00214/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 00215/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00216/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00217/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00218/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00219/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00220/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00221/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCE typed: 1FCE
# 00222/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 00223/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 00224/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 00225/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 00226/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 00227/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 00228/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 00229/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 00230/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 00231/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 00232/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 00233/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 00234/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 00235/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00236/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00237/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00238/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00239/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00240/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00241/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDE typed: 1FDE
# 00242/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 00243/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 00244/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 00245/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 00246/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 00247/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 00248/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 00249/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 00250/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 00251/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 00252/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 00253/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 00254/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 00255/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 00256/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00257/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00258/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00259/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00260/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00261/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00262/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC0 typed: 1FC0
# 00263/01903 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00264/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB6 typed: 1FB6
# 00265/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC6 typed: 1FC6
# 00266/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD6 typed: 1FD6
# 00267/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE6 typed: 1FE6
# 00268/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF6 typed: 1FF6
# 00269/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC0 typed: 1FC0
# 00270/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC1 typed: 1FC1
# 00271/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD7 typed: 1FD7
# 00272/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE7 typed: 1FE7
# 00273/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDF typed: 1FDF
# 00274/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 00275/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 00276/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 00277/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 00278/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 00279/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 00280/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 00281/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 00282/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 00283/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 00284/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00285/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00286/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00287/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00288/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00289/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00290/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB7 typed: 1FB7
# 00291/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC7 typed: 1FC7
# 00292/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF7 typed: 1FF7
# 00293/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00294/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00295/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00296/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00297/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00298/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00299/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00300/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00301/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00302/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00303/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00304/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00305/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00306/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00307/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00308/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00309/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00310/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00311/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00312/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00313/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00314/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00315/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00316/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00317/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCF typed: 1FCF
# 00318/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 00319/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 00320/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 00321/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 00322/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 00323/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 00324/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 00325/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 00326/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 00327/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00328/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00329/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00330/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00331/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00332/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00333/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCF typed: 1FCF
# 00334/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 00335/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 00336/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 00337/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 00338/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 00339/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 00340/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 00341/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 00342/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 00343/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00344/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00345/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00346/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00347/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00348/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00349/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDF typed: 1FDF
# 00350/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 00351/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 00352/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 00353/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 00354/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 00355/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 00356/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 00357/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 00358/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 00359/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 00360/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00361/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00362/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00363/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00364/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00365/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00366/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 00367/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB9 typed: 1FB9
# 00368/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD9 typed: 1FD9
# 00369/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE9 typed: 1FE9
# 00370/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB1 typed: 1FB1
# 00371/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD1 typed: 1FD1
# 00372/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE1 typed: 1FE1
# 00373/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 00374/01903 \x1b[0;32mPASS\x1b[0m expected: 02D8 typed: 02D8
# 00375/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB8 typed: 1FB8
# 00376/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD8 typed: 1FD8
# 00377/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE8 typed: 1FE8
# 00378/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB0 typed: 1FB0
# 00379/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD0 typed: 1FD0
# 00380/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE0 typed: 1FE0
# 00381/01903 \x1b[0;32mPASS\x1b[0m expected: 02D8 typed: 02D8
# 00382/01903 \x1b[0;32mPASS\x1b[0m expected: 00A8 typed: 00A8
# 00383/01903 \x1b[0;32mPASS\x1b[0m expected: 00B7 typed: 00B7
# 00384/01903 \x1b[0;32mPASS\x1b[0m expected: 00AB typed: 00AB
# 00385/01903 \x1b[0;32mPASS\x1b[0m expected: 00BB typed: 00BB
# 00386/01903 \x1b[0;32mPASS\x1b[0m expected: 03AA typed: 03AA
# 00387/01903 \x1b[0;32mPASS\x1b[0m expected: 03AB typed: 03AB
# 00388/01903 \x1b[0;32mPASS\x1b[0m expected: 03CA typed: 03CA
# 00389/01903 \x1b[0;32mPASS\x1b[0m expected: 03CB typed: 03CB
# 00390/01903 \x1b[0;32mPASS\x1b[0m expected: 1FED typed: 1FED
# 00391/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD2 typed: 1FD2
# 00392/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE2 typed: 1FE2
# 00393/01903 \x1b[0;32mPASS\x1b[0m expected: 0385 typed: 0385
# 00394/01903 \x1b[0;32mPASS\x1b[0m expected: 0390 typed: 0390
# 00395/01903 \x1b[0;32mPASS\x1b[0m expected: 03B0 typed: 03B0
# 00396/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC1 typed: 1FC1
# 00397/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD7 typed: 1FD7
# 00398/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE7 typed: 1FE7
# 00399/01903 \x1b[0;32mPASS\x1b[0m expected: 00A8 typed: 00A8
# 00400/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFE typed: 1FFE
# 00401/01903 \x1b[0;32mPASS\x1b[0m expected: 1F09 typed: 1F09
# 00402/01903 \x1b[0;32mPASS\x1b[0m expected: 1F19 typed: 1F19
# 00403/01903 \x1b[0;32mPASS\x1b[0m expected: 1F29 typed: 1F29
# 00404/01903 \x1b[0;32mPASS\x1b[0m expected: 1F39 typed: 1F39
# 00405/01903 \x1b[0;32mPASS\x1b[0m expected: 1F49 typed: 1F49
# 00406/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEC typed: 1FEC
# 00407/01903 \x1b[0;32mPASS\x1b[0m expected: 1F59 typed: 1F59
# 00408/01903 \x1b[0;32mPASS\x1b[0m expected: 1F69 typed: 1F69
# 00409/01903 \x1b[0;32mPASS\x1b[0m expected: 1F01 typed: 1F01
# 00410/01903 \x1b[0;32mPASS\x1b[0m expected: 1F11 typed: 1F11
# 00411/01903 \x1b[0;32mPASS\x1b[0m expected: 1F21 typed: 1F21
# 00412/01903 \x1b[0;32mPASS\x1b[0m expected: 1F31 typed: 1F31
# 00413/01903 \x1b[0;32mPASS\x1b[0m expected: 1F41 typed: 1F41
# 00414/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE5 typed: 1FE5
# 00415/01903 \x1b[0;32mPASS\x1b[0m expected: 1F51 typed: 1F51
# 00416/01903 \x1b[0;32mPASS\x1b[0m expected: 1F61 typed: 1F61
# 00417/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDD typed: 1FDD
# 00418/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 00419/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 00420/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 00421/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 00422/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 00423/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 00424/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 00425/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 00426/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 00427/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 00428/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 00429/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 00430/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 00431/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 00432/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00433/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00434/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00435/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00436/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00437/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00438/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDE typed: 1FDE
# 00439/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 00440/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 00441/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 00442/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 00443/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 00444/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 00445/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 00446/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 00447/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 00448/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 00449/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 00450/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 00451/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 00452/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 00453/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00454/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00455/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00456/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00457/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00458/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00459/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDF typed: 1FDF
# 00460/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 00461/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 00462/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 00463/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 00464/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 00465/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 00466/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 00467/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 00468/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 00469/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 00470/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00471/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00472/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00473/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00474/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00475/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00476/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFE typed: 1FFE
# 00477/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 00478/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 00479/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 00480/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 00481/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 00482/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 00483/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00484/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00485/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00486/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00487/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00488/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00489/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00490/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00491/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00492/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00493/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00494/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00495/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00496/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00497/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00498/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00499/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00500/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00501/01903 \x1b[0;32mPASS\x1b[0m expected: 037A typed: 037A
# 00502/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBE typed: 1FBE
# 00503/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBC typed: 1FBC
# 00504/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCC typed: 1FCC
# 00505/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFC typed: 1FFC
# 00506/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB3 typed: 1FB3
# 00507/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC3 typed: 1FC3
# 00508/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF3 typed: 1FF3
# 00509/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB2 typed: 1FB2
# 00510/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC2 typed: 1FC2
# 00511/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF2 typed: 1FF2
# 00512/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00513/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00514/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00515/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00516/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00517/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00518/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00519/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00520/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00521/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00522/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00523/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00524/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00525/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00526/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00527/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00528/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00529/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00530/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00531/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00532/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00533/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00534/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00535/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00536/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB4 typed: 1FB4
# 00537/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC4 typed: 1FC4
# 00538/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF4 typed: 1FF4
# 00539/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00540/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00541/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00542/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00543/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00544/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00545/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00546/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00547/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00548/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00549/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00550/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00551/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00552/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00553/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00554/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00555/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00556/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00557/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00558/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00559/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00560/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00561/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00562/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00563/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB7 typed: 1FB7
# 00564/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC7 typed: 1FC7
# 00565/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF7 typed: 1FF7
# 00566/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00567/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00568/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00569/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00570/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00571/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00572/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00573/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00574/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00575/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00576/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00577/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00578/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00579/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00580/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00581/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00582/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00583/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00584/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00585/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00586/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00587/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00588/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00589/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00590/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 00591/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 00592/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 00593/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 00594/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 00595/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 00596/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00597/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00598/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00599/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00600/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00601/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00602/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00603/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00604/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00605/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00606/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00607/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00608/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00609/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00610/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00611/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00612/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00613/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00614/01903 \x1b[0;32mPASS\x1b[0m expected: 037A typed: 037A
# 00615/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 00616/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 00617/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 00618/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 00619/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 00620/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 00621/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00622/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00623/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00624/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00625/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00626/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00627/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00628/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00629/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00630/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00631/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00632/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00633/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00634/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00635/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00636/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00637/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00638/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00639/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 00640/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 00641/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 00642/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 00643/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 00644/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 00645/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00646/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00647/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00648/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00649/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00650/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00651/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00652/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00653/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00654/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00655/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00656/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00657/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00658/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00659/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00660/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00661/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00662/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00663/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 00664/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 00665/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 00666/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 00667/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 00668/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 00669/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00670/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00671/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00672/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00673/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00674/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00675/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00676/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00677/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00678/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00679/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00680/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00681/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00682/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00683/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00684/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00685/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00686/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00687/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBF typed: 1FBF
# 00688/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBD typed: 1FBD
# 00689/01903 \x1b[0;32mPASS\x1b[0m expected: 1F08 typed: 1F08
# 00690/01903 \x1b[0;32mPASS\x1b[0m expected: 1F18 typed: 1F18
# 00691/01903 \x1b[0;32mPASS\x1b[0m expected: 1F28 typed: 1F28
# 00692/01903 \x1b[0;32mPASS\x1b[0m expected: 1F38 typed: 1F38
# 00693/01903 \x1b[0;32mPASS\x1b[0m expected: 1F48 typed: 1F48
# 00694/01903 \x1b[0;32mPASS\x1b[0m expected: 1F68 typed: 1F68
# 00695/01903 \x1b[0;32mPASS\x1b[0m expected: 1F00 typed: 1F00
# 00696/01903 \x1b[0;32mPASS\x1b[0m expected: 1F10 typed: 1F10
# 00697/01903 \x1b[0;32mPASS\x1b[0m expected: 1F20 typed: 1F20
# 00698/01903 \x1b[0;32mPASS\x1b[0m expected: 1F30 typed: 1F30
# 00699/01903 \x1b[0;32mPASS\x1b[0m expected: 1F40 typed: 1F40
# 00700/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE4 typed: 1FE4
# 00701/01903 \x1b[0;32mPASS\x1b[0m expected: 1F50 typed: 1F50
# 00702/01903 \x1b[0;32mPASS\x1b[0m expected: 1F60 typed: 1F60
# 00703/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCD typed: 1FCD
# 00704/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 00705/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 00706/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 00707/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 00708/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 00709/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 00710/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 00711/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 00712/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 00713/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 00714/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 00715/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 00716/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 00717/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00718/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00719/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00720/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00721/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00722/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00723/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCE typed: 1FCE
# 00724/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 00725/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 00726/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 00727/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 00728/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 00729/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 00730/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 00731/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 00732/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 00733/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 00734/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 00735/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 00736/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 00737/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00738/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00739/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00740/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00741/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00742/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00743/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCF typed: 1FCF
# 00744/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 00745/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 00746/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 00747/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 00748/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 00749/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 00750/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 00751/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 00752/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 00753/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00754/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00755/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00756/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00757/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00758/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00759/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 00760/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 00761/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 00762/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 00763/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 00764/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 00765/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00766/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00767/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00768/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00769/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00770/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00771/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00772/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00773/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00774/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00775/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00776/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00777/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00778/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00779/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00780/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00781/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00782/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00783/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBF typed: 1FBF
# 00784/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBF typed: 1FBF
# 00785/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBD typed: 1FBD
# 00786/01903 \x1b[0;32mPASS\x1b[0m expected: 1F08 typed: 1F08
# 00787/01903 \x1b[0;32mPASS\x1b[0m expected: 1F18 typed: 1F18
# 00788/01903 \x1b[0;32mPASS\x1b[0m expected: 1F28 typed: 1F28
# 00789/01903 \x1b[0;32mPASS\x1b[0m expected: 1F38 typed: 1F38
# 00790/01903 \x1b[0;32mPASS\x1b[0m expected: 1F48 typed: 1F48
# 00791/01903 \x1b[0;32mPASS\x1b[0m expected: 1F68 typed: 1F68
# 00792/01903 \x1b[0;32mPASS\x1b[0m expected: 1F00 typed: 1F00
# 00793/01903 \x1b[0;32mPASS\x1b[0m expected: 1F10 typed: 1F10
# 00794/01903 \x1b[0;32mPASS\x1b[0m expected: 1F20 typed: 1F20
# 00795/01903 \x1b[0;32mPASS\x1b[0m expected: 1F30 typed: 1F30
# 00796/01903 \x1b[0;32mPASS\x1b[0m expected: 1F40 typed: 1F40
# 00797/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE4 typed: 1FE4
# 00798/01903 \x1b[0;32mPASS\x1b[0m expected: 1F50 typed: 1F50
# 00799/01903 \x1b[0;32mPASS\x1b[0m expected: 1F60 typed: 1F60
# 00800/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCD typed: 1FCD
# 00801/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 00802/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 00803/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 00804/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 00805/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 00806/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 00807/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 00808/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 00809/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 00810/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 00811/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 00812/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 00813/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 00814/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00815/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00816/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00817/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00818/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00819/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00820/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCE typed: 1FCE
# 00821/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 00822/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 00823/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 00824/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 00825/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 00826/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 00827/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 00828/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 00829/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 00830/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 00831/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 00832/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 00833/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 00834/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00835/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00836/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00837/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00838/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00839/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00840/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCF typed: 1FCF
# 00841/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 00842/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 00843/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 00844/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 00845/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 00846/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 00847/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 00848/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 00849/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 00850/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00851/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00852/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00853/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00854/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00855/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00856/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 00857/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 00858/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 00859/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 00860/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 00861/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 00862/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 00863/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 00864/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 00865/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 00866/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 00867/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 00868/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 00869/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 00870/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 00871/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 00872/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 00873/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 00874/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 00875/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 00876/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 00877/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 00878/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 00879/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 00880/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBF typed: 1FBF
# 00881/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFE typed: 1FFE
# 00882/01903 \x1b[0;32mPASS\x1b[0m expected: 1F09 typed: 1F09
# 00883/01903 \x1b[0;32mPASS\x1b[0m expected: 1F19 typed: 1F19
# 00884/01903 \x1b[0;32mPASS\x1b[0m expected: 1F29 typed: 1F29
# 00885/01903 \x1b[0;32mPASS\x1b[0m expected: 1F39 typed: 1F39
# 00886/01903 \x1b[0;32mPASS\x1b[0m expected: 1F49 typed: 1F49
# 00887/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEC typed: 1FEC
# 00888/01903 \x1b[0;32mPASS\x1b[0m expected: 1F59 typed: 1F59
# 00889/01903 \x1b[0;32mPASS\x1b[0m expected: 1F69 typed: 1F69
# 00890/01903 \x1b[0;32mPASS\x1b[0m expected: 1F01 typed: 1F01
# 00891/01903 \x1b[0;32mPASS\x1b[0m expected: 1F11 typed: 1F11
# 00892/01903 \x1b[0;32mPASS\x1b[0m expected: 1F21 typed: 1F21
# 00893/01903 \x1b[0;32mPASS\x1b[0m expected: 1F31 typed: 1F31
# 00894/01903 \x1b[0;32mPASS\x1b[0m expected: 1F41 typed: 1F41
# 00895/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE5 typed: 1FE5
# 00896/01903 \x1b[0;32mPASS\x1b[0m expected: 1F51 typed: 1F51
# 00897/01903 \x1b[0;32mPASS\x1b[0m expected: 1F61 typed: 1F61
# 00898/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDD typed: 1FDD
# 00899/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 00900/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 00901/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 00902/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 00903/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 00904/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 00905/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 00906/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 00907/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 00908/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 00909/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 00910/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 00911/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 00912/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 00913/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00914/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00915/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00916/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00917/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00918/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00919/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDE typed: 1FDE
# 00920/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 00921/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 00922/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 00923/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 00924/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 00925/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 00926/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 00927/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 00928/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 00929/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 00930/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 00931/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 00932/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 00933/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 00934/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00935/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00936/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00937/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00938/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00939/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00940/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDF typed: 1FDF
# 00941/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 00942/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 00943/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 00944/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 00945/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 00946/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 00947/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 00948/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 00949/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 00950/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 00951/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00952/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00953/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00954/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00955/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00956/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00957/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFE typed: 1FFE
# 00958/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 00959/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 00960/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 00961/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 00962/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 00963/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 00964/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 00965/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 00966/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 00967/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 00968/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 00969/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 00970/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 00971/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 00972/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 00973/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 00974/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 00975/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 00976/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 00977/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 00978/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 00979/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 00980/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 00981/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 00982/01903 \x1b[0;32mPASS\x1b[0m expected: 00A0 typed: 00A0
# 00983/01903 \x1b[0;32mPASS\x1b[0m expected: 0027 typed: 0027
# 00984/01903 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00985/01903 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00986/01903 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00987/01903 \x1b[0;32mPASS\x1b[0m expected: 0060 typed: 0060
# 00988/01903 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00989/01903 \x1b[0;32mPASS\x1b[0m expected: 00A1 typed: 00A1
# 00990/01903 \x1b[0;32mPASS\x1b[0m expected: 203D typed: 203D
# 00991/01903 \x1b[0;32mPASS\x1b[0m expected: 00B6 typed: 00B6
# 00992/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 00993/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 00994/01903 \x1b[0;32mPASS\x1b[0m expected: 00B6 typed: 00B6
# 00995/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 00996/01903 \x1b[0;32mPASS\x1b[0m expected: 00A8 typed: 00A8
# 00997/01903 \x1b[0;32mPASS\x1b[0m expected: 0385 typed: 0385
# 00998/01903 \x1b[0;32mPASS\x1b[0m expected: 0390 typed: 0390
# 00999/01903 \x1b[0;32mPASS\x1b[0m expected: 03B0 typed: 03B0
# 01000/01903 \x1b[0;32mPASS\x1b[0m expected: 00C4 typed: 00C4
# 01001/01903 \x1b[0;32mPASS\x1b[0m expected: 00CB typed: 00CB
# 01002/01903 \x1b[0;32mPASS\x1b[0m expected: 00CF typed: 00CF
# 01003/01903 \x1b[0;32mPASS\x1b[0m expected: 00D6 typed: 00D6
# 01004/01903 \x1b[0;32mPASS\x1b[0m expected: 00DC typed: 00DC
# 01005/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD2 typed: 1FD2
# 01006/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE2 typed: 1FE2
# 01007/01903 \x1b[0;32mPASS\x1b[0m expected: 00E4 typed: 00E4
# 01008/01903 \x1b[0;32mPASS\x1b[0m expected: 00EB typed: 00EB
# 01009/01903 \x1b[0;32mPASS\x1b[0m expected: 00EF typed: 00EF
# 01010/01903 \x1b[0;32mPASS\x1b[0m expected: 00F6 typed: 00F6
# 01011/01903 \x1b[0;32mPASS\x1b[0m expected: 00FC typed: 00FC
# 01012/01903 \x1b[0;32mPASS\x1b[0m expected: 00FF typed: 00FF
# 01013/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD7 typed: 1FD7
# 01014/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE7 typed: 1FE7
# 01015/01903 \x1b[0;32mPASS\x1b[0m expected: 03AA typed: 03AA
# 01016/01903 \x1b[0;32mPASS\x1b[0m expected: 03AB typed: 03AB
# 01017/01903 \x1b[0;32mPASS\x1b[0m expected: 03CA typed: 03CA
# 01018/01903 \x1b[0;32mPASS\x1b[0m expected: 03CB typed: 03CB
# 01019/01903 \x1b[0;32mPASS\x1b[0m expected: 0027 typed: 0027
# 01020/01903 \x1b[0;32mPASS\x1b[0m expected: 0385 typed: 0385
# 01021/01903 \x1b[0;32mPASS\x1b[0m expected: 0390 typed: 0390
# 01022/01903 \x1b[0;32mPASS\x1b[0m expected: 03B0 typed: 03B0
# 01023/01903 \x1b[0;32mPASS\x1b[0m expected: 00B4 typed: 00B4
# 01024/01903 \x1b[0;32mPASS\x1b[0m expected: 2018 typed: 2018
# 01025/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01026/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01027/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01028/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01029/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01030/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01031/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 01032/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 01033/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 01034/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 01035/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 01036/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 01037/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 01038/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 01039/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 01040/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 01041/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 01042/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 01043/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 01044/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 01045/01903 \x1b[0;32mPASS\x1b[0m expected: 2019 typed: 2019
# 01046/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01047/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01048/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01049/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01050/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01051/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01052/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 01053/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 01054/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 01055/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 01056/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 01057/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 01058/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 01059/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 01060/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 01061/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 01062/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 01063/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 01064/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 01065/01903 \x1b[0;32mPASS\x1b[0m expected: 00C1 typed: 00C1
# 01066/01903 \x1b[0;32mPASS\x1b[0m expected: 00C9 typed: 00C9
# 01067/01903 \x1b[0;32mPASS\x1b[0m expected: 00CD typed: 00CD
# 01068/01903 \x1b[0;32mPASS\x1b[0m expected: 00D3 typed: 00D3
# 01069/01903 \x1b[0;32mPASS\x1b[0m expected: 00DA typed: 00DA
# 01070/01903 \x1b[0;32mPASS\x1b[0m expected: 00DD typed: 00DD
# 01071/01903 \x1b[0;32mPASS\x1b[0m expected: 00E1 typed: 00E1
# 01072/01903 \x1b[0;32mPASS\x1b[0m expected: 00E9 typed: 00E9
# 01073/01903 \x1b[0;32mPASS\x1b[0m expected: 00ED typed: 00ED
# 01074/01903 \x1b[0;32mPASS\x1b[0m expected: 00F3 typed: 00F3
# 01075/01903 \x1b[0;32mPASS\x1b[0m expected: 00FA typed: 00FA
# 01076/01903 \x1b[0;32mPASS\x1b[0m expected: 00FD typed: 00FD
# 01077/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01078/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01079/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01080/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01081/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01082/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01083/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01084/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01085/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01086/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01087/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01088/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01089/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB4 typed: 1FB4
# 01090/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC4 typed: 1FC4
# 01091/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF4 typed: 1FF4
# 01092/01903 \x1b[0;32mPASS\x1b[0m expected: 0386 typed: 0386
# 01093/01903 \x1b[0;32mPASS\x1b[0m expected: 0388 typed: 0388
# 01094/01903 \x1b[0;32mPASS\x1b[0m expected: 0389 typed: 0389
# 01095/01903 \x1b[0;32mPASS\x1b[0m expected: 038A typed: 038A
# 01096/01903 \x1b[0;32mPASS\x1b[0m expected: 038C typed: 038C
# 01097/01903 \x1b[0;32mPASS\x1b[0m expected: 038E typed: 038E
# 01098/01903 \x1b[0;32mPASS\x1b[0m expected: 038F typed: 038F
# 01099/01903 \x1b[0;32mPASS\x1b[0m expected: 03AC typed: 03AC
# 01100/01903 \x1b[0;32mPASS\x1b[0m expected: 03AD typed: 03AD
# 01101/01903 \x1b[0;32mPASS\x1b[0m expected: 03AE typed: 03AE
# 01102/01903 \x1b[0;32mPASS\x1b[0m expected: 03AF typed: 03AF
# 01103/01903 \x1b[0;32mPASS\x1b[0m expected: 03CC typed: 03CC
# 01104/01903 \x1b[0;32mPASS\x1b[0m expected: 03CD typed: 03CD
# 01105/01903 \x1b[0;32mPASS\x1b[0m expected: 03CE typed: 03CE
# 01106/01903 \x1b[0;32mPASS\x1b[0m expected: 005B typed: 005B
# 01107/01903 \x1b[0;32mPASS\x1b[0m expected: 007B typed: 007B
# 01108/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01109/01903 \x1b[0;32mPASS\x1b[0m expected: 00AE typed: 00AE
# 01110/01903 \x1b[0;32mPASS\x1b[0m expected: 005D typed: 005D
# 01111/01903 \x1b[0;32mPASS\x1b[0m expected: 007D typed: 007D
# 01112/01903 \x1b[0;32mPASS\x1b[0m expected: 00B0 typed: 00B0
# 01113/01903 \x1b[0;32mPASS\x1b[0m expected: 00C5 typed: 00C5
# 01114/01903 \x1b[0;32mPASS\x1b[0m expected: 00E5 typed: 00E5
# 01115/01903 \x1b[0;32mPASS\x1b[0m expected: 0023 typed: 0023
# 01116/01903 \x1b[0;32mPASS\x1b[0m expected: 00B1 typed: 00B1
# 01117/01903 \x1b[0;32mPASS\x1b[0m expected: 00B8 typed: 00B8
# 01118/01903 \x1b[0;32mPASS\x1b[0m expected: 00AC typed: 00AC
# 01119/01903 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 01120/01903 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 01121/01903 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 01122/01903 \x1b[0;32mPASS\x1b[0m expected: 007B typed: 007B
# 01123/01903 \x1b[0;32mPASS\x1b[0m expected: 007D typed: 007D
# 01124/01903 \x1b[0;32mPASS\x1b[0m expected: 00B1 typed: 00B1
# 01125/01903 \x1b[0;32mPASS\x1b[0m expected: 00AC typed: 00AC
# 01126/01903 \x1b[0;32mPASS\x1b[0m expected: 00AD typed: 00AD
# 01127/01903 \x1b[0;32mPASS\x1b[0m expected: 00F7 typed: 00F7
# 01128/01903 \x1b[0;32mPASS\x1b[0m expected: 00C3 typed: 00C3
# 01129/01903 \x1b[0;32mPASS\x1b[0m expected: 00D0 typed: 00D0
# 01130/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01131/01903 \x1b[0;32mPASS\x1b[0m expected: 00D1 typed: 00D1
# 01132/01903 \x1b[0;32mPASS\x1b[0m expected: 00D5 typed: 00D5
# 01133/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01134/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 01135/01903 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 01136/01903 \x1b[0;32mPASS\x1b[0m expected: 00F0 typed: 00F0
# 01137/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01138/01903 \x1b[0;32mPASS\x1b[0m expected: 00F1 typed: 00F1
# 01139/01903 \x1b[0;32mPASS\x1b[0m expected: 00F5 typed: 00F5
# 01140/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01141/01903 \x1b[0;32mPASS\x1b[0m expected: 00B7 typed: 00B7
# 01142/01903 \x1b[0;32mPASS\x1b[0m expected: 2026 typed: 2026
# 01143/01903 \x1b[0;32mPASS\x1b[0m expected: 2022 typed: 2022
# 01144/01903 \x1b[0;32mPASS\x1b[0m expected: 00B7 typed: 00B7
# 01145/01903 \x1b[0;32mPASS\x1b[0m expected: 0374 typed: 0374
# 01146/01903 \x1b[0;32mPASS\x1b[0m expected: 005C typed: 005C
# 01147/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01148/01903 \x1b[0;32mPASS\x1b[0m expected: 00D8 typed: 00D8
# 01149/01903 \x1b[0;32mPASS\x1b[0m expected: 00B5 typed: 00B5
# 01150/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01151/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01152/01903 \x1b[0;32mPASS\x1b[0m expected: 00F8 typed: 00F8
# 01153/01903 \x1b[0;32mPASS\x1b[0m expected: 00B5 typed: 00B5
# 01154/01903 \x1b[0;32mPASS\x1b[0m expected: 00B0 typed: 00B0
# 01155/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01156/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01157/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01158/01903 \x1b[0;32mPASS\x1b[0m expected: 00B0 typed: 00B0
# 01159/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01160/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01161/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01162/01903 \x1b[0;32mPASS\x1b[0m expected: 00BD typed: 00BD
# 01163/01903 \x1b[0;32mPASS\x1b[0m expected: 2153 typed: 2153
# 01164/01903 \x1b[0;32mPASS\x1b[0m expected: 00BC typed: 00BC
# 01165/01903 \x1b[0;32mPASS\x1b[0m expected: 2155 typed: 2155
# 01166/01903 \x1b[0;32mPASS\x1b[0m expected: 2159 typed: 2159
# 01167/01903 \x1b[0;32mPASS\x1b[0m expected: 215B typed: 215B
# 01168/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01169/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01170/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01171/01903 \x1b[0;32mPASS\x1b[0m expected: 2154 typed: 2154
# 01172/01903 \x1b[0;32mPASS\x1b[0m expected: 2156 typed: 2156
# 01173/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01174/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01175/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01176/01903 \x1b[0;32mPASS\x1b[0m expected: 00BE typed: 00BE
# 01177/01903 \x1b[0;32mPASS\x1b[0m expected: 2157 typed: 2157
# 01178/01903 \x1b[0;32mPASS\x1b[0m expected: 215C typed: 215C
# 01179/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01180/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01181/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01182/01903 \x1b[0;32mPASS\x1b[0m expected: 2158 typed: 2158
# 01183/01903 \x1b[0;32mPASS\x1b[0m expected: 215A typed: 215A
# 01184/01903 \x1b[0;32mPASS\x1b[0m expected: 215D typed: 215D
# 01185/01903 \x1b[0;32mPASS\x1b[0m expected: 215E typed: 215E
# 01186/01903 \x1b[0;32mPASS\x1b[0m expected: 00F7 typed: 00F7
# 01187/01903 \x1b[0;32mPASS\x1b[0m expected: 0387 typed: 0387
# 01188/01903 \x1b[0;32mPASS\x1b[0m expected: 037E typed: 037E
# 01189/01903 \x1b[0;32mPASS\x1b[0m expected: 2018 typed: 2018
# 01190/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01191/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01192/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01193/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01194/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01195/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01196/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0D typed: 1F0D
# 01197/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1D typed: 1F1D
# 01198/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2D typed: 1F2D
# 01199/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3D typed: 1F3D
# 01200/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4D typed: 1F4D
# 01201/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5D typed: 1F5D
# 01202/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6D typed: 1F6D
# 01203/01903 \x1b[0;32mPASS\x1b[0m expected: 1F05 typed: 1F05
# 01204/01903 \x1b[0;32mPASS\x1b[0m expected: 1F15 typed: 1F15
# 01205/01903 \x1b[0;32mPASS\x1b[0m expected: 1F25 typed: 1F25
# 01206/01903 \x1b[0;32mPASS\x1b[0m expected: 1F35 typed: 1F35
# 01207/01903 \x1b[0;32mPASS\x1b[0m expected: 1F45 typed: 1F45
# 01208/01903 \x1b[0;32mPASS\x1b[0m expected: 1F55 typed: 1F55
# 01209/01903 \x1b[0;32mPASS\x1b[0m expected: 1F65 typed: 1F65
# 01210/01903 \x1b[0;32mPASS\x1b[0m expected: 005C typed: 005C
# 01211/01903 \x1b[0;32mPASS\x1b[0m expected: 00AB typed: 00AB
# 01212/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01213/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01214/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01215/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01216/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01217/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01218/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 01219/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 01220/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 01221/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 01222/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 01223/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 01224/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 01225/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 01226/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 01227/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 01228/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 01229/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 01230/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 01231/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 01232/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01233/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01234/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01235/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01236/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01237/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01238/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01239/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01240/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01241/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01242/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01243/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01244/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01245/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01246/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01247/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01248/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01249/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01250/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 01251/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 01252/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 01253/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 01254/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 01255/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 01256/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01257/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01258/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01259/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01260/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01261/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01262/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 01263/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 01264/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 01265/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 01266/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 01267/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 01268/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 01269/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 01270/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 01271/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 01272/01903 \x1b[0;32mPASS\x1b[0m expected: 1F09 typed: 1F09
# 01273/01903 \x1b[0;32mPASS\x1b[0m expected: 1F19 typed: 1F19
# 01274/01903 \x1b[0;32mPASS\x1b[0m expected: 1F29 typed: 1F29
# 01275/01903 \x1b[0;32mPASS\x1b[0m expected: 1F39 typed: 1F39
# 01276/01903 \x1b[0;32mPASS\x1b[0m expected: 1F49 typed: 1F49
# 01277/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEC typed: 1FEC
# 01278/01903 \x1b[0;32mPASS\x1b[0m expected: 1F59 typed: 1F59
# 01279/01903 \x1b[0;32mPASS\x1b[0m expected: 1F69 typed: 1F69
# 01280/01903 \x1b[0;32mPASS\x1b[0m expected: 1F01 typed: 1F01
# 01281/01903 \x1b[0;32mPASS\x1b[0m expected: 1F11 typed: 1F11
# 01282/01903 \x1b[0;32mPASS\x1b[0m expected: 1F21 typed: 1F21
# 01283/01903 \x1b[0;32mPASS\x1b[0m expected: 1F31 typed: 1F31
# 01284/01903 \x1b[0;32mPASS\x1b[0m expected: 1F41 typed: 1F41
# 01285/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE5 typed: 1FE5
# 01286/01903 \x1b[0;32mPASS\x1b[0m expected: 1F51 typed: 1F51
# 01287/01903 \x1b[0;32mPASS\x1b[0m expected: 1F61 typed: 1F61
# 01288/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01289/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01290/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01291/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01292/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01293/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01294/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01295/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01296/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01297/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01298/01903 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 01299/01903 \x1b[0;32mPASS\x1b[0m expected: 2019 typed: 2019
# 01300/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01301/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01302/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01303/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01304/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01305/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01306/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0C typed: 1F0C
# 01307/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1C typed: 1F1C
# 01308/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2C typed: 1F2C
# 01309/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3C typed: 1F3C
# 01310/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4C typed: 1F4C
# 01311/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6C typed: 1F6C
# 01312/01903 \x1b[0;32mPASS\x1b[0m expected: 1F04 typed: 1F04
# 01313/01903 \x1b[0;32mPASS\x1b[0m expected: 1F14 typed: 1F14
# 01314/01903 \x1b[0;32mPASS\x1b[0m expected: 1F24 typed: 1F24
# 01315/01903 \x1b[0;32mPASS\x1b[0m expected: 1F34 typed: 1F34
# 01316/01903 \x1b[0;32mPASS\x1b[0m expected: 1F44 typed: 1F44
# 01317/01903 \x1b[0;32mPASS\x1b[0m expected: 1F54 typed: 1F54
# 01318/01903 \x1b[0;32mPASS\x1b[0m expected: 1F64 typed: 1F64
# 01319/01903 \x1b[0;32mPASS\x1b[0m expected: 00BB typed: 00BB
# 01320/01903 \x1b[0;32mPASS\x1b[0m expected: 00C2 typed: 00C2
# 01321/01903 \x1b[0;32mPASS\x1b[0m expected: 00CA typed: 00CA
# 01322/01903 \x1b[0;32mPASS\x1b[0m expected: 00CE typed: 00CE
# 01323/01903 \x1b[0;32mPASS\x1b[0m expected: 00D4 typed: 00D4
# 01324/01903 \x1b[0;32mPASS\x1b[0m expected: 00DB typed: 00DB
# 01325/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01326/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01327/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01328/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01329/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01330/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01331/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 01332/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 01333/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 01334/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 01335/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 01336/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 01337/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 01338/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 01339/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 01340/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 01341/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 01342/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 01343/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 01344/01903 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 01345/01903 \x1b[0;32mPASS\x1b[0m expected: 00EA typed: 00EA
# 01346/01903 \x1b[0;32mPASS\x1b[0m expected: 00EE typed: 00EE
# 01347/01903 \x1b[0;32mPASS\x1b[0m expected: 00F4 typed: 00F4
# 01348/01903 \x1b[0;32mPASS\x1b[0m expected: 00FB typed: 00FB
# 01349/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01350/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01351/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01352/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01353/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01354/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01355/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01356/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01357/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01358/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01359/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01360/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01361/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01362/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01363/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01364/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01365/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01366/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01367/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 01368/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 01369/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 01370/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 01371/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 01372/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 01373/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01374/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01375/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01376/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01377/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01378/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01379/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 01380/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 01381/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 01382/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 01383/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 01384/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 01385/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 01386/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 01387/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 01388/01903 \x1b[0;32mPASS\x1b[0m expected: 1F08 typed: 1F08
# 01389/01903 \x1b[0;32mPASS\x1b[0m expected: 1F18 typed: 1F18
# 01390/01903 \x1b[0;32mPASS\x1b[0m expected: 1F28 typed: 1F28
# 01391/01903 \x1b[0;32mPASS\x1b[0m expected: 1F38 typed: 1F38
# 01392/01903 \x1b[0;32mPASS\x1b[0m expected: 1F48 typed: 1F48
# 01393/01903 \x1b[0;32mPASS\x1b[0m expected: 1F68 typed: 1F68
# 01394/01903 \x1b[0;32mPASS\x1b[0m expected: 1F00 typed: 1F00
# 01395/01903 \x1b[0;32mPASS\x1b[0m expected: 1F10 typed: 1F10
# 01396/01903 \x1b[0;32mPASS\x1b[0m expected: 1F20 typed: 1F20
# 01397/01903 \x1b[0;32mPASS\x1b[0m expected: 1F30 typed: 1F30
# 01398/01903 \x1b[0;32mPASS\x1b[0m expected: 1F40 typed: 1F40
# 01399/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE4 typed: 1FE4
# 01400/01903 \x1b[0;32mPASS\x1b[0m expected: 1F50 typed: 1F50
# 01401/01903 \x1b[0;32mPASS\x1b[0m expected: 1F60 typed: 1F60
# 01402/01903 \x1b[0;32mPASS\x1b[0m expected: 203D typed: 203D
# 01403/01903 \x1b[0;32mPASS\x1b[0m expected: 00BF typed: 00BF
# 01404/01903 \x1b[0;32mPASS\x1b[0m expected: 00C4 typed: 00C4
# 01405/01903 \x1b[0;32mPASS\x1b[0m expected: 00C1 typed: 00C1
# 01406/01903 \x1b[0;32mPASS\x1b[0m expected: 00C5 typed: 00C5
# 01407/01903 \x1b[0;32mPASS\x1b[0m expected: 00C3 typed: 00C3
# 01408/01903 \x1b[0;32mPASS\x1b[0m expected: 00C2 typed: 00C2
# 01409/01903 \x1b[0;32mPASS\x1b[0m expected: 00C5 typed: 00C5
# 01410/01903 \x1b[0;32mPASS\x1b[0m expected: 00C6 typed: 00C6
# 01411/01903 \x1b[0;32mPASS\x1b[0m expected: 00C5 typed: 00C5
# 01412/01903 \x1b[0;32mPASS\x1b[0m expected: 0040 typed: 0040
# 01413/01903 \x1b[0;32mPASS\x1b[0m expected: 00C2 typed: 00C2
# 01414/01903 \x1b[0;32mPASS\x1b[0m expected: 00AA typed: 00AA
# 01415/01903 \x1b[0;32mPASS\x1b[0m expected: 00C0 typed: 00C0
# 01416/01903 \x1b[0;32mPASS\x1b[0m expected: 00C3 typed: 00C3
# 01417/01903 \x1b[0;32mPASS\x1b[0m expected: 00C4 typed: 00C4
# 01418/01903 \x1b[0;32mPASS\x1b[0m expected: 00C1 typed: 00C1
# 01419/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01420/01903 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 01421/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01422/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01423/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01424/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01425/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01426/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01427/01903 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 01428/01903 \x1b[0;32mPASS\x1b[0m expected: 00D0 typed: 00D0
# 01429/01903 \x1b[0;32mPASS\x1b[0m expected: 00CB typed: 00CB
# 01430/01903 \x1b[0;32mPASS\x1b[0m expected: 00C9 typed: 00C9
# 01431/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01432/01903 \x1b[0;32mPASS\x1b[0m expected: 00CA typed: 00CA
# 01433/01903 \x1b[0;32mPASS\x1b[0m expected: 00CA typed: 00CA
# 01434/01903 \x1b[0;32mPASS\x1b[0m expected: 00C8 typed: 00C8
# 01435/01903 \x1b[0;32mPASS\x1b[0m expected: 00CB typed: 00CB
# 01436/01903 \x1b[0;32mPASS\x1b[0m expected: 00C9 typed: 00C9
# 01437/01903 \x1b[0;32mPASS\x1b[0m expected: 00CF typed: 00CF
# 01438/01903 \x1b[0;32mPASS\x1b[0m expected: 00CD typed: 00CD
# 01439/01903 \x1b[0;32mPASS\x1b[0m expected: 00CE typed: 00CE
# 01440/01903 \x1b[0;32mPASS\x1b[0m expected: 00CE typed: 00CE
# 01441/01903 \x1b[0;32mPASS\x1b[0m expected: 00CC typed: 00CC
# 01442/01903 \x1b[0;32mPASS\x1b[0m expected: 00CF typed: 00CF
# 01443/01903 \x1b[0;32mPASS\x1b[0m expected: 00CD typed: 00CD
# 01444/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01445/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01446/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01447/01903 \x1b[0;32mPASS\x1b[0m expected: 00D1 typed: 00D1
# 01448/01903 \x1b[0;32mPASS\x1b[0m expected: 00D1 typed: 00D1
# 01449/01903 \x1b[0;32mPASS\x1b[0m expected: 00D6 typed: 00D6
# 01450/01903 \x1b[0;32mPASS\x1b[0m expected: 00D3 typed: 00D3
# 01451/01903 \x1b[0;32mPASS\x1b[0m expected: 00D5 typed: 00D5
# 01452/01903 \x1b[0;32mPASS\x1b[0m expected: 00D8 typed: 00D8
# 01453/01903 \x1b[0;32mPASS\x1b[0m expected: 00D4 typed: 00D4
# 01454/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01455/01903 \x1b[0;32mPASS\x1b[0m expected: 00AE typed: 00AE
# 01456/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01457/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01458/01903 \x1b[0;32mPASS\x1b[0m expected: 00D4 typed: 00D4
# 01459/01903 \x1b[0;32mPASS\x1b[0m expected: 00BA typed: 00BA
# 01460/01903 \x1b[0;32mPASS\x1b[0m expected: 00D2 typed: 00D2
# 01461/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01462/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01463/01903 \x1b[0;32mPASS\x1b[0m expected: 00D5 typed: 00D5
# 01464/01903 \x1b[0;32mPASS\x1b[0m expected: 00D6 typed: 00D6
# 01465/01903 \x1b[0;32mPASS\x1b[0m expected: 00D3 typed: 00D3
# 01466/01903 \x1b[0;32mPASS\x1b[0m expected: 00B6 typed: 00B6
# 01467/01903 \x1b[0;32mPASS\x1b[0m expected: 00AE typed: 00AE
# 01468/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01469/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01470/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01471/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01472/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01473/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01474/01903 \x1b[0;32mPASS\x1b[0m expected: 00DE typed: 00DE
# 01475/01903 \x1b[0;32mPASS\x1b[0m expected: 00DC typed: 00DC
# 01476/01903 \x1b[0;32mPASS\x1b[0m expected: 00DA typed: 00DA
# 01477/01903 \x1b[0;32mPASS\x1b[0m expected: 00B5 typed: 00B5
# 01478/01903 \x1b[0;32mPASS\x1b[0m expected: 00DB typed: 00DB
# 01479/01903 \x1b[0;32mPASS\x1b[0m expected: 00DB typed: 00DB
# 01480/01903 \x1b[0;32mPASS\x1b[0m expected: 00D9 typed: 00D9
# 01481/01903 \x1b[0;32mPASS\x1b[0m expected: 00DC typed: 00DC
# 01482/01903 \x1b[0;32mPASS\x1b[0m expected: 00DA typed: 00DA
# 01483/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01484/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01485/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01486/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01487/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01488/01903 \x1b[0;32mPASS\x1b[0m expected: 00DD typed: 00DD
# 01489/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01490/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01491/01903 \x1b[0;32mPASS\x1b[0m expected: 00DD typed: 00DD
# 01492/01903 \x1b[0;32mPASS\x1b[0m expected: 0375 typed: 0375
# 01493/01903 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 01494/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01495/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 01496/01903 \x1b[0;32mPASS\x1b[0m expected: 00B7 typed: 00B7
# 01497/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01498/01903 \x1b[0;32mPASS\x1b[0m expected: 00B0 typed: 00B0
# 01499/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01500/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01501/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01502/01903 \x1b[0;32mPASS\x1b[0m expected: 00C2 typed: 00C2
# 01503/01903 \x1b[0;32mPASS\x1b[0m expected: 00CA typed: 00CA
# 01504/01903 \x1b[0;32mPASS\x1b[0m expected: 00CE typed: 00CE
# 01505/01903 \x1b[0;32mPASS\x1b[0m expected: 00D4 typed: 00D4
# 01506/01903 \x1b[0;32mPASS\x1b[0m expected: 00DB typed: 00DB
# 01507/01903 \x1b[0;32mPASS\x1b[0m expected: 02D8 typed: 02D8
# 01508/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 01509/01903 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 01510/01903 \x1b[0;32mPASS\x1b[0m expected: 00EA typed: 00EA
# 01511/01903 \x1b[0;32mPASS\x1b[0m expected: 00EE typed: 00EE
# 01512/01903 \x1b[0;32mPASS\x1b[0m expected: 00F4 typed: 00F4
# 01513/01903 \x1b[0;32mPASS\x1b[0m expected: 00FB typed: 00FB
# 01514/01903 \x1b[0;32mPASS\x1b[0m expected: 00AA typed: 00AA
# 01515/01903 \x1b[0;32mPASS\x1b[0m expected: 00BA typed: 00BA
# 01516/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 01517/01903 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 01518/01903 \x1b[0;32mPASS\x1b[0m expected: 00AA typed: 00AA
# 01519/01903 \x1b[0;32mPASS\x1b[0m expected: 00BA typed: 00BA
# 01520/01903 \x1b[0;32mPASS\x1b[0m expected: 0060 typed: 0060
# 01521/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD2 typed: 1FD2
# 01522/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE2 typed: 1FE2
# 01523/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01524/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01525/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01526/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01527/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01528/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01529/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0B typed: 1F0B
# 01530/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1B typed: 1F1B
# 01531/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2B typed: 1F2B
# 01532/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3B typed: 1F3B
# 01533/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4B typed: 1F4B
# 01534/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5B typed: 1F5B
# 01535/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6B typed: 1F6B
# 01536/01903 \x1b[0;32mPASS\x1b[0m expected: 1F03 typed: 1F03
# 01537/01903 \x1b[0;32mPASS\x1b[0m expected: 1F13 typed: 1F13
# 01538/01903 \x1b[0;32mPASS\x1b[0m expected: 1F23 typed: 1F23
# 01539/01903 \x1b[0;32mPASS\x1b[0m expected: 1F33 typed: 1F33
# 01540/01903 \x1b[0;32mPASS\x1b[0m expected: 1F43 typed: 1F43
# 01541/01903 \x1b[0;32mPASS\x1b[0m expected: 1F53 typed: 1F53
# 01542/01903 \x1b[0;32mPASS\x1b[0m expected: 1F63 typed: 1F63
# 01543/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01544/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01545/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01546/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01547/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01548/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01549/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0A typed: 1F0A
# 01550/01903 \x1b[0;32mPASS\x1b[0m expected: 1F1A typed: 1F1A
# 01551/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2A typed: 1F2A
# 01552/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3A typed: 1F3A
# 01553/01903 \x1b[0;32mPASS\x1b[0m expected: 1F4A typed: 1F4A
# 01554/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6A typed: 1F6A
# 01555/01903 \x1b[0;32mPASS\x1b[0m expected: 1F02 typed: 1F02
# 01556/01903 \x1b[0;32mPASS\x1b[0m expected: 1F12 typed: 1F12
# 01557/01903 \x1b[0;32mPASS\x1b[0m expected: 1F22 typed: 1F22
# 01558/01903 \x1b[0;32mPASS\x1b[0m expected: 1F32 typed: 1F32
# 01559/01903 \x1b[0;32mPASS\x1b[0m expected: 1F42 typed: 1F42
# 01560/01903 \x1b[0;32mPASS\x1b[0m expected: 1F52 typed: 1F52
# 01561/01903 \x1b[0;32mPASS\x1b[0m expected: 1F62 typed: 1F62
# 01562/01903 \x1b[0;32mPASS\x1b[0m expected: 00C0 typed: 00C0
# 01563/01903 \x1b[0;32mPASS\x1b[0m expected: 00C8 typed: 00C8
# 01564/01903 \x1b[0;32mPASS\x1b[0m expected: 00CC typed: 00CC
# 01565/01903 \x1b[0;32mPASS\x1b[0m expected: 00D2 typed: 00D2
# 01566/01903 \x1b[0;32mPASS\x1b[0m expected: 00D9 typed: 00D9
# 01567/01903 \x1b[0;32mPASS\x1b[0m expected: 00E0 typed: 00E0
# 01568/01903 \x1b[0;32mPASS\x1b[0m expected: 00E8 typed: 00E8
# 01569/01903 \x1b[0;32mPASS\x1b[0m expected: 00EC typed: 00EC
# 01570/01903 \x1b[0;32mPASS\x1b[0m expected: 00F2 typed: 00F2
# 01571/01903 \x1b[0;32mPASS\x1b[0m expected: 00F9 typed: 00F9
# 01572/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01573/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01574/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01575/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01576/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01577/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01578/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01579/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01580/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01581/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01582/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01583/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01584/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB2 typed: 1FB2
# 01585/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC2 typed: 1FC2
# 01586/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF2 typed: 1FF2
# 01587/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBA typed: 1FBA
# 01588/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC8 typed: 1FC8
# 01589/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCA typed: 1FCA
# 01590/01903 \x1b[0;32mPASS\x1b[0m expected: 1FDA typed: 1FDA
# 01591/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF8 typed: 1FF8
# 01592/01903 \x1b[0;32mPASS\x1b[0m expected: 1FEA typed: 1FEA
# 01593/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFA typed: 1FFA
# 01594/01903 \x1b[0;32mPASS\x1b[0m expected: 1F70 typed: 1F70
# 01595/01903 \x1b[0;32mPASS\x1b[0m expected: 1F72 typed: 1F72
# 01596/01903 \x1b[0;32mPASS\x1b[0m expected: 1F74 typed: 1F74
# 01597/01903 \x1b[0;32mPASS\x1b[0m expected: 1F76 typed: 1F76
# 01598/01903 \x1b[0;32mPASS\x1b[0m expected: 1F78 typed: 1F78
# 01599/01903 \x1b[0;32mPASS\x1b[0m expected: 1F7A typed: 1F7A
# 01600/01903 \x1b[0;32mPASS\x1b[0m expected: 1F7C typed: 1F7C
# 01601/01903 \x1b[0;32mPASS\x1b[0m expected: 00E4 typed: 00E4
# 01602/01903 \x1b[0;32mPASS\x1b[0m expected: 00E1 typed: 00E1
# 01603/01903 \x1b[0;32mPASS\x1b[0m expected: 00E5 typed: 00E5
# 01604/01903 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 01605/01903 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 01606/01903 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 01607/01903 \x1b[0;32mPASS\x1b[0m expected: 00AA typed: 00AA
# 01608/01903 \x1b[0;32mPASS\x1b[0m expected: 00E0 typed: 00E0
# 01609/01903 \x1b[0;32mPASS\x1b[0m expected: 00E5 typed: 00E5
# 01610/01903 \x1b[0;32mPASS\x1b[0m expected: 00E6 typed: 00E6
# 01611/01903 \x1b[0;32mPASS\x1b[0m expected: 00E5 typed: 00E5
# 01612/01903 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 01613/01903 \x1b[0;32mPASS\x1b[0m expected: 00E4 typed: 00E4
# 01614/01903 \x1b[0;32mPASS\x1b[0m expected: 00E1 typed: 00E1
# 01615/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01616/01903 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 01617/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01618/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01619/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01620/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01621/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01622/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01623/01903 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 01624/01903 \x1b[0;32mPASS\x1b[0m expected: 00F0 typed: 00F0
# 01625/01903 \x1b[0;32mPASS\x1b[0m expected: 00EB typed: 00EB
# 01626/01903 \x1b[0;32mPASS\x1b[0m expected: 00E9 typed: 00E9
# 01627/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01628/01903 \x1b[0;32mPASS\x1b[0m expected: 00EA typed: 00EA
# 01629/01903 \x1b[0;32mPASS\x1b[0m expected: 00EA typed: 00EA
# 01630/01903 \x1b[0;32mPASS\x1b[0m expected: 00E8 typed: 00E8
# 01631/01903 \x1b[0;32mPASS\x1b[0m expected: 00EB typed: 00EB
# 01632/01903 \x1b[0;32mPASS\x1b[0m expected: 00E9 typed: 00E9
# 01633/01903 \x1b[0;32mPASS\x1b[0m expected: 00EF typed: 00EF
# 01634/01903 \x1b[0;32mPASS\x1b[0m expected: 00ED typed: 00ED
# 01635/01903 \x1b[0;32mPASS\x1b[0m expected: 00EE typed: 00EE
# 01636/01903 \x1b[0;32mPASS\x1b[0m expected: 00EE typed: 00EE
# 01637/01903 \x1b[0;32mPASS\x1b[0m expected: 00EC typed: 00EC
# 01638/01903 \x1b[0;32mPASS\x1b[0m expected: 00EF typed: 00EF
# 01639/01903 \x1b[0;32mPASS\x1b[0m expected: 00ED typed: 00ED
# 01640/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01641/01903 \x1b[0;32mPASS\x1b[0m expected: 00A3 typed: 00A3
# 01642/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01643/01903 \x1b[0;32mPASS\x1b[0m expected: 00F1 typed: 00F1
# 01644/01903 \x1b[0;32mPASS\x1b[0m expected: 00F1 typed: 00F1
# 01645/01903 \x1b[0;32mPASS\x1b[0m expected: 00F6 typed: 00F6
# 01646/01903 \x1b[0;32mPASS\x1b[0m expected: 00F3 typed: 00F3
# 01647/01903 \x1b[0;32mPASS\x1b[0m expected: 00F5 typed: 00F5
# 01648/01903 \x1b[0;32mPASS\x1b[0m expected: 00F8 typed: 00F8
# 01649/01903 \x1b[0;32mPASS\x1b[0m expected: 00F4 typed: 00F4
# 01650/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01651/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01652/01903 \x1b[0;32mPASS\x1b[0m expected: 00F4 typed: 00F4
# 01653/01903 \x1b[0;32mPASS\x1b[0m expected: 00BA typed: 00BA
# 01654/01903 \x1b[0;32mPASS\x1b[0m expected: 00F2 typed: 00F2
# 01655/01903 \x1b[0;32mPASS\x1b[0m expected: 00A9 typed: 00A9
# 01656/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01657/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01658/01903 \x1b[0;32mPASS\x1b[0m expected: 00F5 typed: 00F5
# 01659/01903 \x1b[0;32mPASS\x1b[0m expected: 00F6 typed: 00F6
# 01660/01903 \x1b[0;32mPASS\x1b[0m expected: 00F3 typed: 00F3
# 01661/01903 \x1b[0;32mPASS\x1b[0m expected: 00B6 typed: 00B6
# 01662/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01663/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01664/01903 \x1b[0;32mPASS\x1b[0m expected: 00B9 typed: 00B9
# 01665/01903 \x1b[0;32mPASS\x1b[0m expected: 00B2 typed: 00B2
# 01666/01903 \x1b[0;32mPASS\x1b[0m expected: 00B3 typed: 00B3
# 01667/01903 \x1b[0;32mPASS\x1b[0m expected: 00A7 typed: 00A7
# 01668/01903 \x1b[0;32mPASS\x1b[0m expected: 00DF typed: 00DF
# 01669/01903 \x1b[0;32mPASS\x1b[0m expected: 00FE typed: 00FE
# 01670/01903 \x1b[0;32mPASS\x1b[0m expected: 00FC typed: 00FC
# 01671/01903 \x1b[0;32mPASS\x1b[0m expected: 00FA typed: 00FA
# 01672/01903 \x1b[0;32mPASS\x1b[0m expected: 00B5 typed: 00B5
# 01673/01903 \x1b[0;32mPASS\x1b[0m expected: 00FB typed: 00FB
# 01674/01903 \x1b[0;32mPASS\x1b[0m expected: 00FB typed: 00FB
# 01675/01903 \x1b[0;32mPASS\x1b[0m expected: 00F9 typed: 00F9
# 01676/01903 \x1b[0;32mPASS\x1b[0m expected: 00FC typed: 00FC
# 01677/01903 \x1b[0;32mPASS\x1b[0m expected: 00FA typed: 00FA
# 01678/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01679/01903 \x1b[0;32mPASS\x1b[0m expected: 007C typed: 007C
# 01680/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01681/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01682/01903 \x1b[0;32mPASS\x1b[0m expected: 00A4 typed: 00A4
# 01683/01903 \x1b[0;32mPASS\x1b[0m expected: 00D7 typed: 00D7
# 01684/01903 \x1b[0;32mPASS\x1b[0m expected: 00FF typed: 00FF
# 01685/01903 \x1b[0;32mPASS\x1b[0m expected: 00FD typed: 00FD
# 01686/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01687/01903 \x1b[0;32mPASS\x1b[0m expected: 00A5 typed: 00A5
# 01688/01903 \x1b[0;32mPASS\x1b[0m expected: 00FF typed: 00FF
# 01689/01903 \x1b[0;32mPASS\x1b[0m expected: 00FD typed: 00FD
# 01690/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01691/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01692/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01693/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01694/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01695/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01696/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01697/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01698/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01699/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01700/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01701/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01702/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB4 typed: 1FB4
# 01703/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC4 typed: 1FC4
# 01704/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF4 typed: 1FF4
# 01705/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8D typed: 1F8D
# 01706/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9D typed: 1F9D
# 01707/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAD typed: 1FAD
# 01708/01903 \x1b[0;32mPASS\x1b[0m expected: 1F85 typed: 1F85
# 01709/01903 \x1b[0;32mPASS\x1b[0m expected: 1F95 typed: 1F95
# 01710/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA5 typed: 1FA5
# 01711/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01712/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01713/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01714/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01715/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01716/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01717/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01718/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01719/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01720/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01721/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01722/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01723/01903 \x1b[0;32mPASS\x1b[0m expected: 1F89 typed: 1F89
# 01724/01903 \x1b[0;32mPASS\x1b[0m expected: 1F99 typed: 1F99
# 01725/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA9 typed: 1FA9
# 01726/01903 \x1b[0;32mPASS\x1b[0m expected: 1F81 typed: 1F81
# 01727/01903 \x1b[0;32mPASS\x1b[0m expected: 1F91 typed: 1F91
# 01728/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA1 typed: 1FA1
# 01729/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8C typed: 1F8C
# 01730/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9C typed: 1F9C
# 01731/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAC typed: 1FAC
# 01732/01903 \x1b[0;32mPASS\x1b[0m expected: 1F84 typed: 1F84
# 01733/01903 \x1b[0;32mPASS\x1b[0m expected: 1F94 typed: 1F94
# 01734/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA4 typed: 1FA4
# 01735/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01736/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01737/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01738/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01739/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01740/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01741/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01742/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01743/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01744/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01745/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01746/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01747/01903 \x1b[0;32mPASS\x1b[0m expected: 1F88 typed: 1F88
# 01748/01903 \x1b[0;32mPASS\x1b[0m expected: 1F98 typed: 1F98
# 01749/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA8 typed: 1FA8
# 01750/01903 \x1b[0;32mPASS\x1b[0m expected: 1F80 typed: 1F80
# 01751/01903 \x1b[0;32mPASS\x1b[0m expected: 1F90 typed: 1F90
# 01752/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA0 typed: 1FA0
# 01753/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01754/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8B typed: 1F8B
# 01755/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9B typed: 1F9B
# 01756/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAB typed: 1FAB
# 01757/01903 \x1b[0;32mPASS\x1b[0m expected: 1F83 typed: 1F83
# 01758/01903 \x1b[0;32mPASS\x1b[0m expected: 1F93 typed: 1F93
# 01759/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA3 typed: 1FA3
# 01760/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8A typed: 1F8A
# 01761/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9A typed: 1F9A
# 01762/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAA typed: 1FAA
# 01763/01903 \x1b[0;32mPASS\x1b[0m expected: 1F82 typed: 1F82
# 01764/01903 \x1b[0;32mPASS\x1b[0m expected: 1F92 typed: 1F92
# 01765/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA2 typed: 1FA2
# 01766/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB2 typed: 1FB2
# 01767/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC2 typed: 1FC2
# 01768/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF2 typed: 1FF2
# 01769/01903 \x1b[0;32mPASS\x1b[0m expected: 00A2 typed: 00A2
# 01770/01903 \x1b[0;32mPASS\x1b[0m expected: 00A6 typed: 00A6
# 01771/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01772/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01773/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01774/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01775/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01776/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01777/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01778/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01779/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01780/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01781/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01782/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01783/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB7 typed: 1FB7
# 01784/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC7 typed: 1FC7
# 01785/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF7 typed: 1FF7
# 01786/01903 \x1b[0;32mPASS\x1b[0m expected: 1FBC typed: 1FBC
# 01787/01903 \x1b[0;32mPASS\x1b[0m expected: 1FCC typed: 1FCC
# 01788/01903 \x1b[0;32mPASS\x1b[0m expected: 1FFC typed: 1FFC
# 01789/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB3 typed: 1FB3
# 01790/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC3 typed: 1FC3
# 01791/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF3 typed: 1FF3
# 01792/01903 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 01793/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD7 typed: 1FD7
# 01794/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE7 typed: 1FE7
# 01795/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01796/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01797/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01798/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01799/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01800/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01801/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0F typed: 1F0F
# 01802/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2F typed: 1F2F
# 01803/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3F typed: 1F3F
# 01804/01903 \x1b[0;32mPASS\x1b[0m expected: 1F5F typed: 1F5F
# 01805/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6F typed: 1F6F
# 01806/01903 \x1b[0;32mPASS\x1b[0m expected: 1F07 typed: 1F07
# 01807/01903 \x1b[0;32mPASS\x1b[0m expected: 1F27 typed: 1F27
# 01808/01903 \x1b[0;32mPASS\x1b[0m expected: 1F37 typed: 1F37
# 01809/01903 \x1b[0;32mPASS\x1b[0m expected: 1F57 typed: 1F57
# 01810/01903 \x1b[0;32mPASS\x1b[0m expected: 1F67 typed: 1F67
# 01811/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01812/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01813/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01814/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01815/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01816/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01817/01903 \x1b[0;32mPASS\x1b[0m expected: 1F0E typed: 1F0E
# 01818/01903 \x1b[0;32mPASS\x1b[0m expected: 1F2E typed: 1F2E
# 01819/01903 \x1b[0;32mPASS\x1b[0m expected: 1F3E typed: 1F3E
# 01820/01903 \x1b[0;32mPASS\x1b[0m expected: 1F6E typed: 1F6E
# 01821/01903 \x1b[0;32mPASS\x1b[0m expected: 1F06 typed: 1F06
# 01822/01903 \x1b[0;32mPASS\x1b[0m expected: 1F26 typed: 1F26
# 01823/01903 \x1b[0;32mPASS\x1b[0m expected: 1F36 typed: 1F36
# 01824/01903 \x1b[0;32mPASS\x1b[0m expected: 1F56 typed: 1F56
# 01825/01903 \x1b[0;32mPASS\x1b[0m expected: 1F66 typed: 1F66
# 01826/01903 \x1b[0;32mPASS\x1b[0m expected: 00C3 typed: 00C3
# 01827/01903 \x1b[0;32mPASS\x1b[0m expected: 00D1 typed: 00D1
# 01828/01903 \x1b[0;32mPASS\x1b[0m expected: 00D5 typed: 00D5
# 01829/01903 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 01830/01903 \x1b[0;32mPASS\x1b[0m expected: 00F1 typed: 00F1
# 01831/01903 \x1b[0;32mPASS\x1b[0m expected: 00F5 typed: 00F5
# 01832/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8F typed: 1F8F
# 01833/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9F typed: 1F9F
# 01834/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAF typed: 1FAF
# 01835/01903 \x1b[0;32mPASS\x1b[0m expected: 1F87 typed: 1F87
# 01836/01903 \x1b[0;32mPASS\x1b[0m expected: 1F97 typed: 1F97
# 01837/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA7 typed: 1FA7
# 01838/01903 \x1b[0;32mPASS\x1b[0m expected: 1F8E typed: 1F8E
# 01839/01903 \x1b[0;32mPASS\x1b[0m expected: 1F9E typed: 1F9E
# 01840/01903 \x1b[0;32mPASS\x1b[0m expected: 1FAE typed: 1FAE
# 01841/01903 \x1b[0;32mPASS\x1b[0m expected: 1F86 typed: 1F86
# 01842/01903 \x1b[0;32mPASS\x1b[0m expected: 1F96 typed: 1F96
# 01843/01903 \x1b[0;32mPASS\x1b[0m expected: 1FA6 typed: 1FA6
# 01844/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB7 typed: 1FB7
# 01845/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC7 typed: 1FC7
# 01846/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF7 typed: 1FF7
# 01847/01903 \x1b[0;32mPASS\x1b[0m expected: 2015 typed: 2015
# 01848/01903 \x1b[0;32mPASS\x1b[0m expected: 1FB6 typed: 1FB6
# 01849/01903 \x1b[0;32mPASS\x1b[0m expected: 1FC6 typed: 1FC6
# 01850/01903 \x1b[0;32mPASS\x1b[0m expected: 1FD6 typed: 1FD6
# 01851/01903 \x1b[0;32mPASS\x1b[0m expected: 1FE6 typed: 1FE6
# 01852/01903 \x1b[0;32mPASS\x1b[0m expected: 1FF6 typed: 1FF6
# 01853/01903 \x1b[0;32mPASS\x1b[0m expected: 00C4 typed: 00C4
# 01854/01903 \x1b[0;32mPASS\x1b[0m expected: 00CB typed: 00CB
# 01855/01903 \x1b[0;32mPASS\x1b[0m expected: 00CF typed: 00CF
# 01856/01903 \x1b[0;32mPASS\x1b[0m expected: 00D6 typed: 00D6
# 01857/01903 \x1b[0;32mPASS\x1b[0m expected: 00DC typed: 00DC
# 01858/01903 \x1b[0;32mPASS\x1b[0m expected: 00E4 typed: 00E4
# 01859/01903 \x1b[0;32mPASS\x1b[0m expected: 00EB typed: 00EB
# 01860/01903 \x1b[0;32mPASS\x1b[0m expected: 00EF typed: 00EF
# 01861/01903 \x1b[0;32mPASS\x1b[0m expected: 00F6 typed: 00F6
# 01862/01903 \x1b[0;32mPASS\x1b[0m expected: 00FC typed: 00FC
# 01863/01903 \x1b[0;32mPASS\x1b[0m expected: 00FF typed: 00FF
# 01864/01903 \x1b[0;32mPASS\x1b[0m expected: 00C1 typed: 00C1
# 01865/01903 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 01866/01903 \x1b[0;32mPASS\x1b[0m expected: 00C9 typed: 00C9
# 01867/01903 \x1b[0;32mPASS\x1b[0m expected: 00CD typed: 00CD
# 01868/01903 \x1b[0;32mPASS\x1b[0m expected: 00D3 typed: 00D3
# 01869/01903 \x1b[0;32mPASS\x1b[0m expected: 00DA typed: 00DA
# 01870/01903 \x1b[0;32mPASS\x1b[0m expected: 00DD typed: 00DD
# 01871/01903 \x1b[0;32mPASS\x1b[0m expected: 00E1 typed: 00E1
# 01872/01903 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 01873/01903 \x1b[0;32mPASS\x1b[0m expected: 00E9 typed: 00E9
# 01874/01903 \x1b[0;32mPASS\x1b[0m expected: 00ED typed: 00ED
# 01875/01903 \x1b[0;32mPASS\x1b[0m expected: 00F3 typed: 00F3
# 01876/01903 \x1b[0;32mPASS\x1b[0m expected: 00FA typed: 00FA
# 01877/01903 \x1b[0;32mPASS\x1b[0m expected: 00FD typed: 00FD
# 01878/01903 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 01879/01903 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 01880/01903 \x1b[0;32mPASS\x1b[0m expected: 0386 typed: 0386
# 01881/01903 \x1b[0;32mPASS\x1b[0m expected: 20AF typed: 20AF
# 01882/01903 \x1b[0;32mPASS\x1b[0m expected: 20AF typed: 20AF
# 01883/01903 \x1b[0;32mPASS\x1b[0m expected: 0388 typed: 0388
# 01884/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01885/01903 \x1b[0;32mPASS\x1b[0m expected: 0389 typed: 0389
# 01886/01903 \x1b[0;32mPASS\x1b[0m expected: 03AA typed: 03AA
# 01887/01903 \x1b[0;32mPASS\x1b[0m expected: 038A typed: 038A
# 01888/01903 \x1b[0;32mPASS\x1b[0m expected: 038C typed: 038C
# 01889/01903 \x1b[0;32mPASS\x1b[0m expected: 03AB typed: 03AB
# 01890/01903 \x1b[0;32mPASS\x1b[0m expected: 038E typed: 038E
# 01891/01903 \x1b[0;32mPASS\x1b[0m expected: 038F typed: 038F
# 01892/01903 \x1b[0;32mPASS\x1b[0m expected: 03AC typed: 03AC
# 01893/01903 \x1b[0;32mPASS\x1b[0m expected: 20AF typed: 20AF
# 01894/01903 \x1b[0;32mPASS\x1b[0m expected: 20AF typed: 20AF
# 01895/01903 \x1b[0;32mPASS\x1b[0m expected: 03AD typed: 03AD
# 01896/01903 \x1b[0;32mPASS\x1b[0m expected: 20AC typed: 20AC
# 01897/01903 \x1b[0;32mPASS\x1b[0m expected: 03AE typed: 03AE
# 01898/01903 \x1b[0;32mPASS\x1b[0m expected: 03CA typed: 03CA
# 01899/01903 \x1b[0;32mPASS\x1b[0m expected: 03AF typed: 03AF
# 01900/01903 \x1b[0;32mPASS\x1b[0m expected: 03CC typed: 03CC
# 01901/01903 \x1b[0;32mPASS\x1b[0m expected: 03CB typed: 03CB
# 01902/01903 \x1b[0;32mPASS\x1b[0m expected: 03CD typed: 03CD
# 01903/01903 \x1b[0;32mPASS\x1b[0m expected: 03CE typed: 03CE
# 00001/00006 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00002/00006 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00003/00006 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00004/00006 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 00005/00006 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00006/00006 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/el_GR.UTF-8::ibus-compose.usmin2
# slow test /ibus-compose/el_GR.UTF-8::ibus-compose.usmin2 executed in 6,61 secs
# End of ibus-compose tests
# Finished LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean df6f0877.cache
# Starting LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02Scc100a77cb72c53710043ebd64733dea
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# IBUS-MESSAGE: System en_US Compose is already loaded /usr/share/X11/locale/en_US.UTF-8/Compose
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00354 \x1b[0;32mPASS\x1b[0m expected: 0060 typed: 0060
# 00002/00354 \x1b[0;32mPASS\x1b[0m expected: 00C0 typed: 00C0
# 00003/00354 \x1b[0;32mPASS\x1b[0m expected: 00C8 typed: 00C8
# 00004/00354 \x1b[0;32mPASS\x1b[0m expected: 00CC typed: 00CC
# 00005/00354 \x1b[0;32mPASS\x1b[0m expected: 00D2 typed: 00D2
# 00006/00354 \x1b[0;32mPASS\x1b[0m expected: 00D9 typed: 00D9
# 00007/00354 \x1b[0;32mPASS\x1b[0m expected: 1E80 typed: 1E80
# 00008/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF2 typed: 1EF2
# 00009/00354 \x1b[0;32mPASS\x1b[0m expected: 00E0 typed: 00E0
# 00010/00354 \x1b[0;32mPASS\x1b[0m expected: 00E8 typed: 00E8
# 00011/00354 \x1b[0;32mPASS\x1b[0m expected: 00EC typed: 00EC
# 00012/00354 \x1b[0;32mPASS\x1b[0m expected: 00F2 typed: 00F2
# 00013/00354 \x1b[0;32mPASS\x1b[0m expected: 00F9 typed: 00F9
# 00014/00354 \x1b[0;32mPASS\x1b[0m expected: 1E81 typed: 1E81
# 00015/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF3 typed: 1EF3
# 00016/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA6 typed: 1EA6
# 00017/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC0 typed: 1EC0
# 00018/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED2 typed: 1ED2
# 00019/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA7 typed: 1EA7
# 00020/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC1 typed: 1EC1
# 00021/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED3 typed: 1ED3
# 00022/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB0 typed: 1EB0
# 00023/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB1 typed: 1EB1
# 00024/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDC typed: 1EDC
# 00025/00354 \x1b[0;32mPASS\x1b[0m expected: 1EEA typed: 1EEA
# 00026/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDD typed: 1EDD
# 00027/00354 \x1b[0;32mPASS\x1b[0m expected: 1EEB typed: 1EEB
# 00028/00354 \x1b[0;32mPASS\x1b[0m expected: 00B4 typed: 00B4
# 00029/00354 \x1b[0;32mPASS\x1b[0m expected: 00C1 typed: 00C1
# 00030/00354 \x1b[0;32mPASS\x1b[0m expected: 0106 typed: 0106
# 00031/00354 \x1b[0;32mPASS\x1b[0m expected: 00C9 typed: 00C9
# 00032/00354 \x1b[0;32mPASS\x1b[0m expected: 00CD typed: 00CD
# 00033/00354 \x1b[0;32mPASS\x1b[0m expected: 0139 typed: 0139
# 00034/00354 \x1b[0;32mPASS\x1b[0m expected: 0143 typed: 0143
# 00035/00354 \x1b[0;32mPASS\x1b[0m expected: 00D3 typed: 00D3
# 00036/00354 \x1b[0;32mPASS\x1b[0m expected: 0154 typed: 0154
# 00037/00354 \x1b[0;32mPASS\x1b[0m expected: 015A typed: 015A
# 00038/00354 \x1b[0;32mPASS\x1b[0m expected: 00DA typed: 00DA
# 00039/00354 \x1b[0;32mPASS\x1b[0m expected: 1E82 typed: 1E82
# 00040/00354 \x1b[0;32mPASS\x1b[0m expected: 00DD typed: 00DD
# 00041/00354 \x1b[0;32mPASS\x1b[0m expected: 0179 typed: 0179
# 00042/00354 \x1b[0;32mPASS\x1b[0m expected: 00E1 typed: 00E1
# 00043/00354 \x1b[0;32mPASS\x1b[0m expected: 0107 typed: 0107
# 00044/00354 \x1b[0;32mPASS\x1b[0m expected: 00E9 typed: 00E9
# 00045/00354 \x1b[0;32mPASS\x1b[0m expected: 00ED typed: 00ED
# 00046/00354 \x1b[0;32mPASS\x1b[0m expected: 013A typed: 013A
# 00047/00354 \x1b[0;32mPASS\x1b[0m expected: 0144 typed: 0144
# 00048/00354 \x1b[0;32mPASS\x1b[0m expected: 00F3 typed: 00F3
# 00049/00354 \x1b[0;32mPASS\x1b[0m expected: 0155 typed: 0155
# 00050/00354 \x1b[0;32mPASS\x1b[0m expected: 015B typed: 015B
# 00051/00354 \x1b[0;32mPASS\x1b[0m expected: 00FA typed: 00FA
# 00052/00354 \x1b[0;32mPASS\x1b[0m expected: 1E83 typed: 1E83
# 00053/00354 \x1b[0;32mPASS\x1b[0m expected: 00FD typed: 00FD
# 00054/00354 \x1b[0;32mPASS\x1b[0m expected: 017A typed: 017A
# 00055/00354 \x1b[0;32mPASS\x1b[0m expected: 01FA typed: 01FA
# 00056/00354 \x1b[0;32mPASS\x1b[0m expected: 01FC typed: 01FC
# 00057/00354 \x1b[0;32mPASS\x1b[0m expected: 01FE typed: 01FE
# 00058/00354 \x1b[0;32mPASS\x1b[0m expected: 01FB typed: 01FB
# 00059/00354 \x1b[0;32mPASS\x1b[0m expected: 01FD typed: 01FD
# 00060/00354 \x1b[0;32mPASS\x1b[0m expected: 01FF typed: 01FF
# 00061/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA4 typed: 1EA4
# 00062/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBE typed: 1EBE
# 00063/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED0 typed: 1ED0
# 00064/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA5 typed: 1EA5
# 00065/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBF typed: 1EBF
# 00066/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED1 typed: 1ED1
# 00067/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAE typed: 1EAE
# 00068/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAF typed: 1EAF
# 00069/00354 \x1b[0;32mPASS\x1b[0m expected: 01FA typed: 01FA
# 00070/00354 \x1b[0;32mPASS\x1b[0m expected: 01FB typed: 01FB
# 00071/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDA typed: 1EDA
# 00072/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE8 typed: 1EE8
# 00073/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDB typed: 1EDB
# 00074/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE9 typed: 1EE9
# 00075/00354 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00076/00354 \x1b[0;32mPASS\x1b[0m expected: 00C2 typed: 00C2
# 00077/00354 \x1b[0;32mPASS\x1b[0m expected: 0108 typed: 0108
# 00078/00354 \x1b[0;32mPASS\x1b[0m expected: 00CA typed: 00CA
# 00079/00354 \x1b[0;32mPASS\x1b[0m expected: 011C typed: 011C
# 00080/00354 \x1b[0;32mPASS\x1b[0m expected: 0124 typed: 0124
# 00081/00354 \x1b[0;32mPASS\x1b[0m expected: 00CE typed: 00CE
# 00082/00354 \x1b[0;32mPASS\x1b[0m expected: 0134 typed: 0134
# 00083/00354 \x1b[0;32mPASS\x1b[0m expected: 00D4 typed: 00D4
# 00084/00354 \x1b[0;32mPASS\x1b[0m expected: 015C typed: 015C
# 00085/00354 \x1b[0;32mPASS\x1b[0m expected: 00DB typed: 00DB
# 00086/00354 \x1b[0;32mPASS\x1b[0m expected: 0174 typed: 0174
# 00087/00354 \x1b[0;32mPASS\x1b[0m expected: 0176 typed: 0176
# 00088/00354 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00089/00354 \x1b[0;32mPASS\x1b[0m expected: 0109 typed: 0109
# 00090/00354 \x1b[0;32mPASS\x1b[0m expected: 00EA typed: 00EA
# 00091/00354 \x1b[0;32mPASS\x1b[0m expected: 011D typed: 011D
# 00092/00354 \x1b[0;32mPASS\x1b[0m expected: 0125 typed: 0125
# 00093/00354 \x1b[0;32mPASS\x1b[0m expected: 00EE typed: 00EE
# 00094/00354 \x1b[0;32mPASS\x1b[0m expected: 0135 typed: 0135
# 00095/00354 \x1b[0;32mPASS\x1b[0m expected: 00F4 typed: 00F4
# 00096/00354 \x1b[0;32mPASS\x1b[0m expected: 015D typed: 015D
# 00097/00354 \x1b[0;32mPASS\x1b[0m expected: 00FB typed: 00FB
# 00098/00354 \x1b[0;32mPASS\x1b[0m expected: 0175 typed: 0175
# 00099/00354 \x1b[0;32mPASS\x1b[0m expected: 0177 typed: 0177
# 00100/00354 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00101/00354 \x1b[0;32mPASS\x1b[0m expected: 00C3 typed: 00C3
# 00102/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBC typed: 1EBC
# 00103/00354 \x1b[0;32mPASS\x1b[0m expected: 0128 typed: 0128
# 00104/00354 \x1b[0;32mPASS\x1b[0m expected: 00D1 typed: 00D1
# 00105/00354 \x1b[0;32mPASS\x1b[0m expected: 00D5 typed: 00D5
# 00106/00354 \x1b[0;32mPASS\x1b[0m expected: 0168 typed: 0168
# 00107/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF8 typed: 1EF8
# 00108/00354 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 00109/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBD typed: 1EBD
# 00110/00354 \x1b[0;32mPASS\x1b[0m expected: 0129 typed: 0129
# 00111/00354 \x1b[0;32mPASS\x1b[0m expected: 00F1 typed: 00F1
# 00112/00354 \x1b[0;32mPASS\x1b[0m expected: 00F5 typed: 00F5
# 00113/00354 \x1b[0;32mPASS\x1b[0m expected: 0169 typed: 0169
# 00114/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF9 typed: 1EF9
# 00115/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAA typed: 1EAA
# 00116/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC4 typed: 1EC4
# 00117/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED6 typed: 1ED6
# 00118/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAB typed: 1EAB
# 00119/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC5 typed: 1EC5
# 00120/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED7 typed: 1ED7
# 00121/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB4 typed: 1EB4
# 00122/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB5 typed: 1EB5
# 00123/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE0 typed: 1EE0
# 00124/00354 \x1b[0;32mPASS\x1b[0m expected: 1EEE typed: 1EEE
# 00125/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE1 typed: 1EE1
# 00126/00354 \x1b[0;32mPASS\x1b[0m expected: 1EEF typed: 1EEF
# 00127/00354 \x1b[0;32mPASS\x1b[0m expected: 00AF typed: 00AF
# 00128/00354 \x1b[0;32mPASS\x1b[0m expected: 0100 typed: 0100
# 00129/00354 \x1b[0;32mPASS\x1b[0m expected: 0112 typed: 0112
# 00130/00354 \x1b[0;32mPASS\x1b[0m expected: 012A typed: 012A
# 00131/00354 \x1b[0;32mPASS\x1b[0m expected: 014C typed: 014C
# 00132/00354 \x1b[0;32mPASS\x1b[0m expected: 016A typed: 016A
# 00133/00354 \x1b[0;32mPASS\x1b[0m expected: 0101 typed: 0101
# 00134/00354 \x1b[0;32mPASS\x1b[0m expected: 0113 typed: 0113
# 00135/00354 \x1b[0;32mPASS\x1b[0m expected: 012B typed: 012B
# 00136/00354 \x1b[0;32mPASS\x1b[0m expected: 014D typed: 014D
# 00137/00354 \x1b[0;32mPASS\x1b[0m expected: 016B typed: 016B
# 00138/00354 \x1b[0;32mPASS\x1b[0m expected: 01DE typed: 01DE
# 00139/00354 \x1b[0;32mPASS\x1b[0m expected: 01E2 typed: 01E2
# 00140/00354 \x1b[0;32mPASS\x1b[0m expected: 01DF typed: 01DF
# 00141/00354 \x1b[0;32mPASS\x1b[0m expected: 01E3 typed: 01E3
# 00142/00354 \x1b[0;32mPASS\x1b[0m expected: 01E0 typed: 01E0
# 00143/00354 \x1b[0;32mPASS\x1b[0m expected: 01E1 typed: 01E1
# 00144/00354 \x1b[0;32mPASS\x1b[0m expected: 01DE typed: 01DE
# 00145/00354 \x1b[0;32mPASS\x1b[0m expected: 01DF typed: 01DF
# 00146/00354 \x1b[0;32mPASS\x1b[0m expected: 01EC typed: 01EC
# 00147/00354 \x1b[0;32mPASS\x1b[0m expected: 01ED typed: 01ED
# 00148/00354 \x1b[0;32mPASS\x1b[0m expected: 02D8 typed: 02D8
# 00149/00354 \x1b[0;32mPASS\x1b[0m expected: 0102 typed: 0102
# 00150/00354 \x1b[0;32mPASS\x1b[0m expected: 0114 typed: 0114
# 00151/00354 \x1b[0;32mPASS\x1b[0m expected: 011E typed: 011E
# 00152/00354 \x1b[0;32mPASS\x1b[0m expected: 012C typed: 012C
# 00153/00354 \x1b[0;32mPASS\x1b[0m expected: 014E typed: 014E
# 00154/00354 \x1b[0;32mPASS\x1b[0m expected: 016C typed: 016C
# 00155/00354 \x1b[0;32mPASS\x1b[0m expected: 0103 typed: 0103
# 00156/00354 \x1b[0;32mPASS\x1b[0m expected: 0115 typed: 0115
# 00157/00354 \x1b[0;32mPASS\x1b[0m expected: 011F typed: 011F
# 00158/00354 \x1b[0;32mPASS\x1b[0m expected: 012D typed: 012D
# 00159/00354 \x1b[0;32mPASS\x1b[0m expected: 014F typed: 014F
# 00160/00354 \x1b[0;32mPASS\x1b[0m expected: 016D typed: 016D
# 00161/00354 \x1b[0;32mPASS\x1b[0m expected: 02D9 typed: 02D9
# 00162/00354 \x1b[0;32mPASS\x1b[0m expected: 0226 typed: 0226
# 00163/00354 \x1b[0;32mPASS\x1b[0m expected: 1E02 typed: 1E02
# 00164/00354 \x1b[0;32mPASS\x1b[0m expected: 010A typed: 010A
# 00165/00354 \x1b[0;32mPASS\x1b[0m expected: 1E0A typed: 1E0A
# 00166/00354 \x1b[0;32mPASS\x1b[0m expected: 0116 typed: 0116
# 00167/00354 \x1b[0;32mPASS\x1b[0m expected: 1E1E typed: 1E1E
# 00168/00354 \x1b[0;32mPASS\x1b[0m expected: 0120 typed: 0120
# 00169/00354 \x1b[0;32mPASS\x1b[0m expected: 0130 typed: 0130
# 00170/00354 \x1b[0;32mPASS\x1b[0m expected: 013F typed: 013F
# 00171/00354 \x1b[0;32mPASS\x1b[0m expected: 1E40 typed: 1E40
# 00172/00354 \x1b[0;32mPASS\x1b[0m expected: 1E56 typed: 1E56
# 00173/00354 \x1b[0;32mPASS\x1b[0m expected: 1E60 typed: 1E60
# 00174/00354 \x1b[0;32mPASS\x1b[0m expected: 1E6A typed: 1E6A
# 00175/00354 \x1b[0;32mPASS\x1b[0m expected: 017B typed: 017B
# 00176/00354 \x1b[0;32mPASS\x1b[0m expected: 0227 typed: 0227
# 00177/00354 \x1b[0;32mPASS\x1b[0m expected: 1E03 typed: 1E03
# 00178/00354 \x1b[0;32mPASS\x1b[0m expected: 010B typed: 010B
# 00179/00354 \x1b[0;32mPASS\x1b[0m expected: 1E0B typed: 1E0B
# 00180/00354 \x1b[0;32mPASS\x1b[0m expected: 0117 typed: 0117
# 00181/00354 \x1b[0;32mPASS\x1b[0m expected: 1E1F typed: 1E1F
# 00182/00354 \x1b[0;32mPASS\x1b[0m expected: 0121 typed: 0121
# 00183/00354 \x1b[0;32mPASS\x1b[0m expected: 0140 typed: 0140
# 00184/00354 \x1b[0;32mPASS\x1b[0m expected: 1E41 typed: 1E41
# 00185/00354 \x1b[0;32mPASS\x1b[0m expected: 1E57 typed: 1E57
# 00186/00354 \x1b[0;32mPASS\x1b[0m expected: 1E61 typed: 1E61
# 00187/00354 \x1b[0;32mPASS\x1b[0m expected: 1E6B typed: 1E6B
# 00188/00354 \x1b[0;32mPASS\x1b[0m expected: 017C typed: 017C
# 00189/00354 \x1b[0;32mPASS\x1b[0m expected: 1E9B typed: 1E9B
# 00190/00354 \x1b[0;32mPASS\x1b[0m expected: 00A8 typed: 00A8
# 00191/00354 \x1b[0;32mPASS\x1b[0m expected: 00C4 typed: 00C4
# 00192/00354 \x1b[0;32mPASS\x1b[0m expected: 00CB typed: 00CB
# 00193/00354 \x1b[0;32mPASS\x1b[0m expected: 00CF typed: 00CF
# 00194/00354 \x1b[0;32mPASS\x1b[0m expected: 00D6 typed: 00D6
# 00195/00354 \x1b[0;32mPASS\x1b[0m expected: 00DC typed: 00DC
# 00196/00354 \x1b[0;32mPASS\x1b[0m expected: 1E84 typed: 1E84
# 00197/00354 \x1b[0;32mPASS\x1b[0m expected: 0178 typed: 0178
# 00198/00354 \x1b[0;32mPASS\x1b[0m expected: 00E4 typed: 00E4
# 00199/00354 \x1b[0;32mPASS\x1b[0m expected: 00EB typed: 00EB
# 00200/00354 \x1b[0;32mPASS\x1b[0m expected: 00EF typed: 00EF
# 00201/00354 \x1b[0;32mPASS\x1b[0m expected: 00F6 typed: 00F6
# 00202/00354 \x1b[0;32mPASS\x1b[0m expected: 00FC typed: 00FC
# 00203/00354 \x1b[0;32mPASS\x1b[0m expected: 1E85 typed: 1E85
# 00204/00354 \x1b[0;32mPASS\x1b[0m expected: 00FF typed: 00FF
# 00205/00354 \x1b[0;32mPASS\x1b[0m expected: 02DA typed: 02DA
# 00206/00354 \x1b[0;32mPASS\x1b[0m expected: 00C5 typed: 00C5
# 00207/00354 \x1b[0;32mPASS\x1b[0m expected: 016E typed: 016E
# 00208/00354 \x1b[0;32mPASS\x1b[0m expected: 00E5 typed: 00E5
# 00209/00354 \x1b[0;32mPASS\x1b[0m expected: 016F typed: 016F
# 00210/00354 \x1b[0;32mPASS\x1b[0m expected: 02DD typed: 02DD
# 00211/00354 \x1b[0;32mPASS\x1b[0m expected: 0150 typed: 0150
# 00212/00354 \x1b[0;32mPASS\x1b[0m expected: 0170 typed: 0170
# 00213/00354 \x1b[0;32mPASS\x1b[0m expected: 0151 typed: 0151
# 00214/00354 \x1b[0;32mPASS\x1b[0m expected: 0171 typed: 0171
# 00215/00354 \x1b[0;32mPASS\x1b[0m expected: 02C7 typed: 02C7
# 00216/00354 \x1b[0;32mPASS\x1b[0m expected: 01CD typed: 01CD
# 00217/00354 \x1b[0;32mPASS\x1b[0m expected: 010C typed: 010C
# 00218/00354 \x1b[0;32mPASS\x1b[0m expected: 010E typed: 010E
# 00219/00354 \x1b[0;32mPASS\x1b[0m expected: 011A typed: 011A
# 00220/00354 \x1b[0;32mPASS\x1b[0m expected: 01E6 typed: 01E6
# 00221/00354 \x1b[0;32mPASS\x1b[0m expected: 021E typed: 021E
# 00222/00354 \x1b[0;32mPASS\x1b[0m expected: 01CF typed: 01CF
# 00223/00354 \x1b[0;32mPASS\x1b[0m expected: 01E8 typed: 01E8
# 00224/00354 \x1b[0;32mPASS\x1b[0m expected: 013D typed: 013D
# 00225/00354 \x1b[0;32mPASS\x1b[0m expected: 0147 typed: 0147
# 00226/00354 \x1b[0;32mPASS\x1b[0m expected: 01D1 typed: 01D1
# 00227/00354 \x1b[0;32mPASS\x1b[0m expected: 0158 typed: 0158
# 00228/00354 \x1b[0;32mPASS\x1b[0m expected: 0160 typed: 0160
# 00229/00354 \x1b[0;32mPASS\x1b[0m expected: 0164 typed: 0164
# 00230/00354 \x1b[0;32mPASS\x1b[0m expected: 01D3 typed: 01D3
# 00231/00354 \x1b[0;32mPASS\x1b[0m expected: 017D typed: 017D
# 00232/00354 \x1b[0;32mPASS\x1b[0m expected: 01CE typed: 01CE
# 00233/00354 \x1b[0;32mPASS\x1b[0m expected: 010D typed: 010D
# 00234/00354 \x1b[0;32mPASS\x1b[0m expected: 010F typed: 010F
# 00235/00354 \x1b[0;32mPASS\x1b[0m expected: 011B typed: 011B
# 00236/00354 \x1b[0;32mPASS\x1b[0m expected: 01E7 typed: 01E7
# 00237/00354 \x1b[0;32mPASS\x1b[0m expected: 021F typed: 021F
# 00238/00354 \x1b[0;32mPASS\x1b[0m expected: 01D0 typed: 01D0
# 00239/00354 \x1b[0;32mPASS\x1b[0m expected: 01E9 typed: 01E9
# 00240/00354 \x1b[0;32mPASS\x1b[0m expected: 013E typed: 013E
# 00241/00354 \x1b[0;32mPASS\x1b[0m expected: 0148 typed: 0148
# 00242/00354 \x1b[0;32mPASS\x1b[0m expected: 01D2 typed: 01D2
# 00243/00354 \x1b[0;32mPASS\x1b[0m expected: 0159 typed: 0159
# 00244/00354 \x1b[0;32mPASS\x1b[0m expected: 0161 typed: 0161
# 00245/00354 \x1b[0;32mPASS\x1b[0m expected: 0165 typed: 0165
# 00246/00354 \x1b[0;32mPASS\x1b[0m expected: 01D4 typed: 01D4
# 00247/00354 \x1b[0;32mPASS\x1b[0m expected: 017E typed: 017E
# 00248/00354 \x1b[0;32mPASS\x1b[0m expected: 01EE typed: 01EE
# 00249/00354 \x1b[0;32mPASS\x1b[0m expected: 01EF typed: 01EF
# 00250/00354 \x1b[0;32mPASS\x1b[0m expected: 00B8 typed: 00B8
# 00251/00354 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 00252/00354 \x1b[0;32mPASS\x1b[0m expected: 0122 typed: 0122
# 00253/00354 \x1b[0;32mPASS\x1b[0m expected: 0136 typed: 0136
# 00254/00354 \x1b[0;32mPASS\x1b[0m expected: 013B typed: 013B
# 00255/00354 \x1b[0;32mPASS\x1b[0m expected: 0145 typed: 0145
# 00256/00354 \x1b[0;32mPASS\x1b[0m expected: 0156 typed: 0156
# 00257/00354 \x1b[0;32mPASS\x1b[0m expected: 015E typed: 015E
# 00258/00354 \x1b[0;32mPASS\x1b[0m expected: 0162 typed: 0162
# 00259/00354 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 00260/00354 \x1b[0;32mPASS\x1b[0m expected: 0123 typed: 0123
# 00261/00354 \x1b[0;32mPASS\x1b[0m expected: 0137 typed: 0137
# 00262/00354 \x1b[0;32mPASS\x1b[0m expected: 013C typed: 013C
# 00263/00354 \x1b[0;32mPASS\x1b[0m expected: 0146 typed: 0146
# 00264/00354 \x1b[0;32mPASS\x1b[0m expected: 0157 typed: 0157
# 00265/00354 \x1b[0;32mPASS\x1b[0m expected: 015F typed: 015F
# 00266/00354 \x1b[0;32mPASS\x1b[0m expected: 0163 typed: 0163
# 00267/00354 \x1b[0;32mPASS\x1b[0m expected: 02DB typed: 02DB
# 00268/00354 \x1b[0;32mPASS\x1b[0m expected: 0104 typed: 0104
# 00269/00354 \x1b[0;32mPASS\x1b[0m expected: 0118 typed: 0118
# 00270/00354 \x1b[0;32mPASS\x1b[0m expected: 012E typed: 012E
# 00271/00354 \x1b[0;32mPASS\x1b[0m expected: 01EA typed: 01EA
# 00272/00354 \x1b[0;32mPASS\x1b[0m expected: 0172 typed: 0172
# 00273/00354 \x1b[0;32mPASS\x1b[0m expected: 0105 typed: 0105
# 00274/00354 \x1b[0;32mPASS\x1b[0m expected: 0119 typed: 0119
# 00275/00354 \x1b[0;32mPASS\x1b[0m expected: 012F typed: 012F
# 00276/00354 \x1b[0;32mPASS\x1b[0m expected: 01EB typed: 01EB
# 00277/00354 \x1b[0;32mPASS\x1b[0m expected: 0173 typed: 0173
# 00278/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA0 typed: 1EA0
# 00279/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB8 typed: 1EB8
# 00280/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECA typed: 1ECA
# 00281/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECC typed: 1ECC
# 00282/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE4 typed: 1EE4
# 00283/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF4 typed: 1EF4
# 00284/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA1 typed: 1EA1
# 00285/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB9 typed: 1EB9
# 00286/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECB typed: 1ECB
# 00287/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECD typed: 1ECD
# 00288/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE5 typed: 1EE5
# 00289/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF5 typed: 1EF5
# 00290/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAC typed: 1EAC
# 00291/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC6 typed: 1EC6
# 00292/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED8 typed: 1ED8
# 00293/00354 \x1b[0;32mPASS\x1b[0m expected: 1EAD typed: 1EAD
# 00294/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC7 typed: 1EC7
# 00295/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED9 typed: 1ED9
# 00296/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB6 typed: 1EB6
# 00297/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB7 typed: 1EB7
# 00298/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE2 typed: 1EE2
# 00299/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF0 typed: 1EF0
# 00300/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE3 typed: 1EE3
# 00301/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF1 typed: 1EF1
# 00302/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA2 typed: 1EA2
# 00303/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBA typed: 1EBA
# 00304/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC8 typed: 1EC8
# 00305/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECE typed: 1ECE
# 00306/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE6 typed: 1EE6
# 00307/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF6 typed: 1EF6
# 00308/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA3 typed: 1EA3
# 00309/00354 \x1b[0;32mPASS\x1b[0m expected: 1EBB typed: 1EBB
# 00310/00354 \x1b[0;32mPASS\x1b[0m expected: 0192 typed: 0192
# 00311/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC9 typed: 1EC9
# 00312/00354 \x1b[0;32mPASS\x1b[0m expected: 1ECF typed: 1ECF
# 00313/00354 \x1b[0;32mPASS\x1b[0m expected: 027C typed: 027C
# 00314/00354 \x1b[0;32mPASS\x1b[0m expected: 1EE7 typed: 1EE7
# 00315/00354 \x1b[0;32mPASS\x1b[0m expected: 1EF7 typed: 1EF7
# 00316/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA8 typed: 1EA8
# 00317/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC2 typed: 1EC2
# 00318/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED4 typed: 1ED4
# 00319/00354 \x1b[0;32mPASS\x1b[0m expected: 1EA9 typed: 1EA9
# 00320/00354 \x1b[0;32mPASS\x1b[0m expected: 1EC3 typed: 1EC3
# 00321/00354 \x1b[0;32mPASS\x1b[0m expected: 1ED5 typed: 1ED5
# 00322/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB2 typed: 1EB2
# 00323/00354 \x1b[0;32mPASS\x1b[0m expected: 1EB3 typed: 1EB3
# 00324/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDE typed: 1EDE
# 00325/00354 \x1b[0;32mPASS\x1b[0m expected: 1EEC typed: 1EEC
# 00326/00354 \x1b[0;32mPASS\x1b[0m expected: 1EDD typed: 1EDD
# 00327/00354 \x1b[0;32mPASS\x1b[0m expected: 1EED typed: 1EED
# 00328/00354 \x1b[0;32mPASS\x1b[0m expected: 01A0 typed: 01A0
# 00329/00354 \x1b[0;32mPASS\x1b[0m expected: 01AF typed: 01AF
# 00330/00354 \x1b[0;32mPASS\x1b[0m expected: 01A1 typed: 01A1
# 00331/00354 \x1b[0;32mPASS\x1b[0m expected: 01B0 typed: 01B0
# 00332/00354 \x1b[0;32mPASS\x1b[0m expected: 0110 typed: 0110
# 00333/00354 \x1b[0;32mPASS\x1b[0m expected: 01E4 typed: 01E4
# 00334/00354 \x1b[0;32mPASS\x1b[0m expected: 0126 typed: 0126
# 00335/00354 \x1b[0;32mPASS\x1b[0m expected: 0141 typed: 0141
# 00336/00354 \x1b[0;32mPASS\x1b[0m expected: 00D8 typed: 00D8
# 00337/00354 \x1b[0;32mPASS\x1b[0m expected: 0166 typed: 0166
# 00338/00354 \x1b[0;32mPASS\x1b[0m expected: 0111 typed: 0111
# 00339/00354 \x1b[0;32mPASS\x1b[0m expected: 01E5 typed: 01E5
# 00340/00354 \x1b[0;32mPASS\x1b[0m expected: 0127 typed: 0127
# 00341/00354 \x1b[0;32mPASS\x1b[0m expected: 0142 typed: 0142
# 00342/00354 \x1b[0;32mPASS\x1b[0m expected: 00F8 typed: 00F8
# 00343/00354 \x1b[0;32mPASS\x1b[0m expected: 0167 typed: 0167
# 00344/00354 \x1b[0;32mPASS\x1b[0m expected: 0218 typed: 0218
# 00345/00354 \x1b[0;32mPASS\x1b[0m expected: 021A typed: 021A
# 00346/00354 \x1b[0;32mPASS\x1b[0m expected: 0219 typed: 0219
# 00347/00354 \x1b[0;32mPASS\x1b[0m expected: 021B typed: 021B
# 00348/00354 \x1b[0;32mPASS\x1b[0m expected: 0149 typed: 0149
# 00349/00354 \x1b[0;32mPASS\x1b[0m expected: 0132 typed: 0132
# 00350/00354 \x1b[0;32mPASS\x1b[0m expected: FB01 typed: FB01
# 00351/00354 \x1b[0;32mPASS\x1b[0m expected: FB02 typed: FB02
# 00352/00354 \x1b[0;32mPASS\x1b[0m expected: 017F typed: 017F
# 00353/00354 \x1b[0;32mPASS\x1b[0m expected: 0133 typed: 0133
# 00354/00354 \x1b[0;32mPASS\x1b[0m expected: 1E9B typed: 1E9B
# 00001/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00002/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00003/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00004/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00005/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 00006/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00007/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00008/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/fi_FI.UTF-8::ibus-compose.usmin
# slow test /ibus-compose/fi_FI.UTF-8::ibus-compose.usmin executed in 1,37 secs
# End of ibus-compose tests
# Finished LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean fc4f06ab.cache
# Starting LANG=pt_BR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S74bab9d4c493add114c1b205d6b443ae
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# IBUS-MESSAGE: System en_US Compose is already loaded /usr/share/X11/locale/en_US.UTF-8/Compose
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00010 \x1b[0;32mPASS\x1b[0m expected: 00C7 typed: 00C7
# 00002/00010 \x1b[0;32mPASS\x1b[0m expected: 00E7 typed: 00E7
# 00003/00010 \x1b[0;32mPASS\x1b[0m expected: 301E typed: 301E
# 00004/00010 \x1b[0;32mPASS\x1b[0m expected: 301D typed: 301D
# 00005/00010 \x1b[0;32mPASS\x1b[0m expected: 03D3 typed: 03D3
# 00006/00010 \x1b[0;32mPASS\x1b[0m expected: 0228 typed: 0228
# 00007/00010 \x1b[0;32mPASS\x1b[0m expected: 0229 typed: 0229
# 00008/00010 \x1b[0;32mPASS\x1b[0m expected: 1E1C typed: 1E1C
# 00009/00010 \x1b[0;32mPASS\x1b[0m expected: 1E1D typed: 1E1D
# 00010/00010 \x1b[0;32mPASS\x1b[0m expected: 03D3 typed: 03D3
# 00001/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00002/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00003/00008 \x1b[0;32mPASS\x1b[0m expected: 005E typed: 005E
# 00004/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00005/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
# 00006/00008 \x1b[0;32mPASS\x1b[0m expected: 007E typed: 007E
# 00007/00008 \x1b[0;32mPASS\x1b[0m expected: 00E2 typed: 00E2
# 00008/00008 \x1b[0;32mPASS\x1b[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/pt_BR.UTF-8::ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=pt_BR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean ac78c0e5.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.basic /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S37856a0b75fa70d61d40a7ac5d0ef4b0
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
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.basic:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.basic /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f3327f6.cache
# Starting LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02Sad26063084633d7a7eb688c3f6371115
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
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02Sd4d85e2e2e839bfdef111c72d4a983c3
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
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.emoji:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f6ff528.cache
```

</details>

| Case | Result |
|---|---|
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/el_GR.UTF-8::ibus-compose.usmin2` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/fi_FI.UTF-8::ibus-compose.usmin` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/pt_BR.UTF-8::ibus-compose.usmin` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/en_US.UTF-8:ibus-compose.basic:` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/en_US.UTF-8:ibus-compose.basic2:ibus-compose.usmin` | PASS |
| `/ibus-compose/test-init` | PASS |
| `/ibus-compose/en_US.UTF-8:ibus-compose.emoji:` | PASS |

<a id="on-3"></a>

## 3. ibus-config.test · 2 passed

Read and write settings.

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-config /usr/share/installed-tests/ibus --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
dbus-daemon[361]: [session uid=2000 pid=361 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=363 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[361]: [session uid=2000 pid=361 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S60c29130f141062421dde456a1af3265
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[361]: [session uid=2000 pid=361 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=371 comm="/usr/libexec/ibus-dconf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[361]: [session uid=2000 pid=361 pidfd=5] Successfully activated service 'ca.desrt.dconf'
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
dbus-daemon[411]: [session uid=2000 pid=411 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=413 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[411]: [session uid=2000 pid=411 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S7a4e96915ab5f920b74f0befb5dae3c7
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
dbus-daemon[456]: [session uid=2000 pid=456 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=458 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[456]: [session uid=2000 pid=456 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sb64aae1f5eb15d842488525571e38816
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
dbus-daemon[505]: [session uid=2000 pid=505 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=507 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[505]: [session uid=2000 pid=505 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sf3ff09638b31a3daf61124feb9ece527
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.01 secs
# End of ibus tests

(ibus-portal:522): GLib-GIO-WARNING **: 03:18:48.463: Error releasing name org.freedesktop.portal.IBus: The connection is closed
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
dbus-daemon[550]: [session uid=2000 pid=550 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=552 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[550]: [session uid=2000 pid=550 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S00dc36b1ed1c0a0e8294fca84344eb77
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
dbus-daemon[596]: [session uid=2000 pid=596 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=598 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[596]: [session uid=2000 pid=596 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se3944002a353aa102f680d728fd9f97d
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
dbus-daemon[641]: [session uid=2000 pid=641 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=643 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[641]: [session uid=2000 pid=641 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sd09ee71ee49a73e71107405692b2f221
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
dbus-daemon[683]: [session uid=2000 pid=683 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=685 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[683]: [session uid=2000 pid=683 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S785f9bfee4d243cc753ec08aae17603e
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
dbus-daemon[726]: [session uid=2000 pid=726 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=728 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[726]: [session uid=2000 pid=726 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S992a167d40c9bb3f6f85e959f05c50b7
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
dbus-daemon[768]: [session uid=2000 pid=768 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=770 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[768]: [session uid=2000 pid=768 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S0d1bb97ff64b756db88998e0c95e2a22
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
dbus-daemon[810]: [session uid=2000 pid=810 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=812 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[810]: [session uid=2000 pid=810 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S9637883be6685eaa11ebb189fbce6292
1..1
ok 1 /ibus-util
# slow test /ibus-util executed in 0.55 secs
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
dbus-daemon[852]: [session uid=2000 pid=852 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=854 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[852]: [session uid=2000 pid=852 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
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
dbus-daemon[896]: [session uid=2000 pid=896 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=898 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[896]: [session uid=2000 pid=896 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se04c24e6cb1c6ee4c3bdac9f53606dca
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
