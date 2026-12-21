# libdrm 2.4.134 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for libdrm 2.4.134, disabled by default. RPMs were built and installed with tests ON and OFF on both x86_64 and riscv64. The macro controls `-Dinstall-test-programs` and the test-program file list in the main package. Existing `-Dtests=true` build-time checks remain enabled in both modes.

This page shows conclusions, environments, file names and every command/result. The individual-command documents retain the original detailed output excerpts, one document per architecture. Long lists expand in place; no archive download is needed.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (native openRuyi container rpmbuild) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| x86_64 | ON | PASS (native openRuyi container rpmbuild) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Optional test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 15 hardware prerequisites missing; 3 passed; 1 manual interaction required |

<a id="findings"></a>

## Findings and limits

All four builds and installations passed. Each ON profile completed drmdevice, modeprint and modetest; 15 entries require compatible DRM/GPU devices and drivers, and the manual proptest entry requires an operator-selected DRM object, property and value. These prerequisites were unavailable in the isolated containers.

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
| Test program or descriptor | 19 | 19 | Independent test programs / installed test entries |

<details>
<summary>Both architectures: identical installed path lists — every installed file name</summary>

### Test program or descriptor (19)

```text
/usr/bin/amdgpu_stress
/usr/bin/drmdevice
/usr/bin/etnaviv_2d_test
/usr/bin/etnaviv_bo_cache_test
/usr/bin/etnaviv_cmd_stream_test
/usr/bin/exynos_fimg2d_event
/usr/bin/exynos_fimg2d_perf
/usr/bin/exynos_fimg2d_test
/usr/bin/modeprint
/usr/bin/modetest
/usr/bin/proptest
/usr/bin/tegra-gr2d-fill
/usr/bin/tegra-openclose
/usr/bin/tegra-syncpt-timeout
/usr/bin/tegra-syncpt-wait
/usr/bin/tegra-vic-blit
/usr/bin/tegra-vic-clear
/usr/bin/tegra-vic-flip
/usr/bin/vbltest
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
  '_sourcedir /bundle/libdrm' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/libdrm/libdrm.spec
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
  /bundle/rpms/libdrm-2.4.134-1.nor.it20261211off.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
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
  '_sourcedir /bundle/libdrm' \
  --define \
  '_smp_build_ncpus 2' \
  /bundle/libdrm/libdrm.spec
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
  /bundle/rpms/libdrm-2.4.134-1.nor.it20261211on.x86_64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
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
  /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201off.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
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
  /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201on.riscv64.rpm
```

Exit: **0**.

### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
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

[PR #2099](https://github.com/openRuyi-Project/openRuyi/pull/2099) · [Package source](https://github.com/berial23/openRuyi/tree/fc22ac1a4561443d22af57972facd005439bad05/SPECS/libdrm) · [Source identity](../artifacts/libdrm/source.json)
