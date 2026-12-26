# kpipewire 6.8.2 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/kpipewire)

Exercise desktop capture, recording and portal-based screen sharing.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/kpipewire/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/kpipewire/_log?nostream=1) | PASS | present | PASS | 3 entries (3 limited) |

Each recorder needs a live desktop capture session, a PipeWire stream and permission to select a source.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/kpipewire/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kpipewire
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libKPipeWire.so.6'"'"'); print("library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 3.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/kpipewire/appendix.md)

### Installed tests · ON

0 of 3 entries invoked. Only entry results were reported.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>kpipewireheadlesstest</code>](#on-1) | BLOCKED | — | — | Test capture without the recorder UI |
| [<code>recordme</code>](#on-2) | BLOCKED | — | — | Record a PipeWire source |
| [<code>xdp-recordme</code>](#on-3) | BLOCKED | — | — | Select a source through the desktop portal |

<a id="on-1"></a>

### 1. kpipewireheadlesstest

**BLOCKED** · not run

Installed path · <code>/usr/bin/kpipewireheadlesstest</code>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.

<a id="on-2"></a>

### 2. recordme

**BLOCKED** · not run

Installed path · <code>/usr/bin/recordme</code>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.

<a id="on-3"></a>

### 3. xdp-recordme

**BLOCKED** · not run

Installed path · <code>/usr/bin/xdp-recordme</code>

Live recording entry requires an active Wayland desktop session; --help is not counted as test execution.


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/kpipewire-6.8.2-6.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' kpipewire
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V kpipewire
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libKPipeWire.so.6'"'"'); print("library load OK")'
```

</details>
