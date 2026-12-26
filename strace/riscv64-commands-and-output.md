# strace 6.19 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/strace)

Compare decoded system calls, options and diagnostics with the installed test expectations.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/strace/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/strace/_log?nostream=1) | PASS | present | PASS | 1,467 entries (1,211 passed, 6 failed, 250 skipped) |

The six failed stack-trace scripts require a feature missing from the existing build.

<a id="riscv64-off"></a>

## Tests OFF

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/strace/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/strace-6.19-8.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' strace
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
strace -V
```

</details>

<a id="riscv64-on"></a>

## Tests ON

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/strace/appendix.md)

### Installed tests · ON

1467 of 1,467 entries invoked. Only entry results were reported.

| Entry result | Entries | Commands, results and reasons |
|---|---:|---|
| FAIL | 6 | [1–6](riscv64-on-fail-1.md) |
| SKIP | 250 | [1–85](riscv64-on-skip-1.md) · [86–170](riscv64-on-skip-2.md) · [171–250](riscv64-on-skip-3.md) |
| PASS | 1211 | [1–85](riscv64-on-pass-1.md) · [86–170](riscv64-on-pass-2.md) · [171–255](riscv64-on-pass-3.md) · [256–340](riscv64-on-pass-4.md) · [341–425](riscv64-on-pass-5.md) · [426–510](riscv64-on-pass-6.md) · [511–595](riscv64-on-pass-7.md) · [596–680](riscv64-on-pass-8.md) · [681–765](riscv64-on-pass-9.md) · [766–850](riscv64-on-pass-10.md) · [851–935](riscv64-on-pass-11.md) · [936–1020](riscv64-on-pass-12.md) · [1021–1105](riscv64-on-pass-13.md) · [1106–1190](riscv64-on-pass-14.md) · [1191–1211](riscv64-on-pass-15.md) |


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "SIZEOF_KERNEL_LONG_T": "8",
  "SIZEOF_LONG": "8",
  "STRACE": "/usr/bin/strace",
  "STRACE_ARCH": "riscv64",
  "STRACE_NATIVE_ARCH": "riscv64",
  "TIMEOUT_DURATION": "300",
  "srcdir": "/tmp/tester/strace-source-support"
}
```

</details>


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/strace-6.19-8.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' strace
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V strace
```

**smoke-0** · exit 0

```sh
strace -V
```

</details>
