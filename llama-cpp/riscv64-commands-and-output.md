# llama-cpp 1.2.0 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/llama-cpp)

Exercise installed model, tokenizer, sampling and backend test programs.

> **Rebased candidate · OBS revision 4.** These results cover the local candidate `f08063d5ec`. The PR still points to `ee4af27a34`. [Earlier report](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/llama-cpp/README.md)

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/llama-cpp/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/llama-cpp/_log?nostream=1) | IN PROGRESS | — | — | IN PROGRESS |
| [ROCm OFF](#rocm-riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/llama-cpp:rocm/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ROCm ON](#rocm-riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/llama-cpp:rocm/_log?nostream=1) | IN PROGRESS | — | — | IN PROGRESS |

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 57.

[Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-1.2.0-1.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 57.

**Awaiting the installation record.**

[Build log](evidence/riscv64-on-build.log.gz)

<a id="rocm-riscv64-off"></a>

## Tests ROCm OFF

Build-time checks · 100% tests passed out of 56.

[Build log](evidence/rocm-riscv64-off-build.log.gz) · [Run archive](evidence/rocm-riscv64-off-run.tar.gz) · [install.log](evidence/rocm-riscv64-off-install.log.gz) · [container.log](evidence/rocm-riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/llama-cpp-rocm-1.2.0-1.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' llama-cpp-rocm
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
/usr/bin/llama-cli --version
```

</details>

<a id="rocm-riscv64-on"></a>

## Tests ROCm ON

Build-time checks · 100% tests passed out of 56.

**Awaiting the installation record.**

[Build log](evidence/rocm-riscv64-on-build.log.gz)
