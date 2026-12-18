# json-glib 1.10.8 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for json-glib 1.10.8, disabled by default. The macro controls `-Dtests` and `-Dinstalled_tests` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 14 passed |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 14 passed |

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
| data-or-configuration | 3 | 3 |
| descriptor | 14 | 14 |
| descriptor-program | 14 | 14 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/json-glib-1.0/array — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/boxed — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/builder — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/generator — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/gvariant — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/invalid — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/invalid.json — data-or-configuration — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/node — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/object — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/parser — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/path — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/reader — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-full — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/skip-bom.json — data-or-configuration — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/stream-load.json — data-or-configuration — owner json-glib
/usr/share/installed-tests/json-glib-1.0/array.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/boxed.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/builder.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/generator.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/gvariant.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/invalid.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/node.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/object.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/parser.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/path.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/reader.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-complex.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-full.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-simple.test — descriptor — owner json-glib
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/json-glib-1.0/array — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/boxed — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/builder — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/generator — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/gvariant — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/invalid — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/invalid.json — data-or-configuration — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/node — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/object — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/parser — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/path — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/reader — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-full — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple — descriptor-program — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/skip-bom.json — data-or-configuration — owner json-glib
/usr/libexec/installed-tests/json-glib-1.0/stream-load.json — data-or-configuration — owner json-glib
/usr/share/installed-tests/json-glib-1.0/array.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/boxed.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/builder.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/generator.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/gvariant.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/invalid.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/node.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/object.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/parser.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/path.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/reader.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-complex.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-full.test — descriptor — owner json-glib
/usr/share/installed-tests/json-glib-1.0/serialize-simple.test — descriptor — owner json-glib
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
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
  "currenthead": "8d741672565974f32c1829506758d4d6971ed61b",
  "currenttree": "a81b0878f5b5128e8a6c9556af615159d36ea00d",
  "testedhead": "594c15259ada66226ac2e4d7b46e0b44cda21c72",
  "testedtree": "a81b0878f5b5128e8a6c9556af615159d36ea00d",
  "spec_sha256": "28ce6c5e22981d29814f55cfc96a8d8ce6a255b8ba333986967dd1ed5b0c8a2c",
  "input_equivalent": true
}
```

