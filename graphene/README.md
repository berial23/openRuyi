# graphene 1.10.8 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for graphene 1.10.8, disabled by default. The macro controls `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 19 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 19 passed |

<a id="findings"></a>

## Findings and limits

No failure or prerequisite-limited outcome is recorded in the selected completed profiles.

<a id="environment"></a>

## Environment

| Environment | x86_64 | riscv64 |
|---|---|---|
| Test container | openRuyi Creek | openRuyi Creek |
| Host | Fedora Linux 44 (Workstation Edition) | openRuyi Creek |
| Platform | VMware VM | SpacemiT K3 Pico-ITX |

<a id="installed-files"></a>

## Installed test files

| File role | x86_64 | riscv64 |
|---|---:|---:|
| descriptor | 19 | 19 |
| descriptor-program | 19 | 19 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/graphene-1.0/box — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/euler — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/frustum — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/introspection.py — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/matrix — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/plane — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/point — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/point3d — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/quad — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/quaternion — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/ray — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/rect — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/simd — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/size — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/sphere — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/triangle — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec2 — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec3 — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec4 — descriptor-program — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/box.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/euler.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/frustum.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/introspection.py.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/matrix.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/plane.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/point.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/point3d.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/quad.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/quaternion.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/ray.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/rect.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/simd.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/size.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/sphere.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/triangle.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec2.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec3.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec4.test — descriptor — owner graphene-devel
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/graphene-1.0/box — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/euler — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/frustum — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/introspection.py — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/matrix — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/plane — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/point — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/point3d — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/quad — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/quaternion — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/ray — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/rect — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/simd — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/size — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/sphere — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/triangle — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec2 — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec3 — descriptor-program — owner graphene-devel
/usr/libexec/installed-tests/graphene-1.0/vec4 — descriptor-program — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/box.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/euler.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/frustum.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/introspection.py.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/matrix.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/plane.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/point.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/point3d.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/quad.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/quaternion.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/ray.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/rect.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/simd.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/size.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/sphere.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/triangle.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec2.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec3.test — descriptor — owner graphene-devel
/usr/share/installed-tests/graphene-1.0/vec4.test — descriptor — owner graphene-devel
```

</details>

<a id="build"></a>
<a id="installation"></a>

## Build, installation and smoke commands

<details>
<summary>Recorded installation and smoke commands for all four configurations</summary>

<a id="x86_64-off"></a>

### x86_64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/graphene-devel-1.10.8-4.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene graphene-devel
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201on.riscv64.rpm /bundle/rpms/graphene-devel-1.10.8-4.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene graphene-devel
```

Exit: 0.

```sh
dnf check
```

Exit: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

</details>

<a id="test-results"></a>

## Installed-test commands and results

- **x86_64:** [every command, argument and output](x86_64-commands-and-output.md).
- **riscv64:** [every command, argument and output](riscv64-commands-and-output.md).

The per-entry prerequisites and skip output are retained in the linked logs.

## Saved scripts and logs

[Actual scripts, configuration, complete original logs and input identities](appendix.md).

<a id="source-and-artifacts"></a>

## Source binding

```json
{
  "currentbase": "68cefa7f59840545a2415866c66c2ff55e86046d",
  "currenthead": "190ee3f3c684099034e57cb31cf9fe5069f12091",
  "currenttree": "dada560317df15ee2bc7bb0444da80edbbbb6f7a",
  "testedhead": "db1cd778e8f91e3ce8499223e8a3ecc377ea52ec",
  "testedtree": "dada560317df15ee2bc7bb0444da80edbbbb6f7a",
  "spec_sha256": "e41aa0b5d383c8f9001e17d14dc701a4fefd866a2ff80c4569edbf86ab4f1afd",
  "input_equivalent": true
}
```

