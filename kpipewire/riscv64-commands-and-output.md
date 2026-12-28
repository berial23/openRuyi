# kpipewire · riscv64 · Installed test tools and capture prerequisites

**3 entries (3 limited)**

All three tools were installed. Live capture requires a Wayland session, a PipeWire stream and permission to select a source. The container lacked these prerequisites, so none of the capture tests ran.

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
