# kpipewire · riscv64 · Installed test tools and capture prerequisites

**Installed tests · 3 entries (3 limited)**

All three tools were installed. Live capture requires a Wayland session, a PipeWire stream and source selection. The container lacked these prerequisites.

**Build-time tests** · With `-DBUILD_TESTING=ON`, `%check` went from 0 to 3 CTest targets. `TestEncoder`, `TestAudioEncoder` and `mediamonitortest` all passed in a D-Bus session.

<details>
<summary>Build-time commands and results · OFF and ON</summary>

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
