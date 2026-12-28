# kpipewire · riscv64 · Installed test tools and capture prerequisites

`build-tests` · With `-DBUILD_TESTING=ON`, `%check` runs `TestEncoder`, `TestAudioEncoder` and `mediamonitortest` in a D-Bus session.

| Arch | `%bcond tests` | `%check` targets | Added | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | 0 | 0 | 0 |
| x86_64 | 1 (on) | 3 | 3 | 3 | 0 | 0 |
| riscv64 | 0 (off) | 0 | – | 0 | 0 | 0 |
| riscv64 | 1 (on) | 3 | 3 | 3 | 0 | 0 |

<details>
<summary>Commands and results of build-tests</summary>

```text
Tests OFF
+ bash -c run_ctest
No tests were found!!!

Tests ON
+ dbus-run-session -- bash -c run_ctest
1/3 Test #2: TestAudioEncoder .................   Passed    0.23 sec
2/3 Test #1: TestEncoder ......................   Passed    0.35 sec
3/3 Test #3: mediamonitortest .................   Passed    1.35 sec
100% tests passed out of 3
```

</details>

**Installed tests** · With `-DINSTALL_TESTS=ON`, KPipeWire installs `kpipewireheadlesstest`, `recordme` and `xdp-recordme`.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed | Blocked |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 3 | 0 | 0 | 0 | 3 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 3 | 0 | 0 | 0 | 3 |

All three tools were installed. Live capture was blocked on both architectures because the containers lacked a Wayland session, an active PipeWire stream and access to source selection.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

<a id="on-1"></a>

## 1. kpipewireheadlesstest · BLOCKED

Test capture without the recorder UI.

Not run. Headless capture still requires a stream from a running Wayland session.

<a id="on-2"></a>

## 2. recordme · BLOCKED

Record a PipeWire source.

Not run. Recording requires an active PipeWire source in a desktop session.

<a id="on-3"></a>

## 3. xdp-recordme · BLOCKED

Select a source through the desktop portal.

Not run. Source selection requires a live desktop portal and user permission.
