# gcab 1.6 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/gcab)

Read, extract and write cabinet archives, including malformed or signed inputs.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/gcab/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/gcab/_log?nostream=1) | PASS | present | PASS | 1 entry (1 passed) · 13 cases (13 passed) |

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 1, fail 0.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/gcab/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201off.riscv64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
gcab --version
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 1, fail 0.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/gcab/appendix.md)

### Installed tests · ON

1 of 1 entry invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes |
|---|---|---:|---|
| [<code>gcab-self-test.test</code>](#on-1) | PASS | 13 | 13 passed |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "G_TEST_BUILDDIR": "/usr/libexec/installed-tests/libgcab-1.0",
  "G_TEST_SRCDIR": "/usr/libexec/installed-tests/libgcab-1.0"
}
```

</details>

<a id="on-1"></a>

### 1. gcab-self-test.test

**PASS** · exit 0 · 13 TAP results · 13 passed · E1 · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/libgcab-1.0/gcab-self-test --tap
```


| Case | Result | Purpose |
|---|---|---|
| <code>/GCab/file</code> | PASS | Check the cabinet file object. |
| <code>/GCab/folder</code> | PASS | Check folder creation in an archive. |
| <code>/GCab/folder{path}</code> | PASS | Check folder path handling. |
| <code>/GCab/cabinet</code> | PASS | Check basic cabinet operations. |
| <code>/GCab/cabinet{error-not-seekable}</code> | PASS | Check rejection of non-seekable input. |
| <code>/GCab/cabinet{error-not-loaded}</code> | PASS | Check operations before loading an archive. |
| <code>/GCab/cabinet{error-no-folders}</code> | PASS | Check the missing-folder error. |
| <code>/GCab/cabinet{error-cves}</code> | PASS | Check the supplied malformed CAB regression files. |
| <code>/GCab/cabinet{load}</code> | PASS | Load cabinet fixtures with different compression settings. |
| <code>/GCab/cabinet{write}</code> | PASS | Write cabinet fixtures and check the output. |
| <code>/GCab/cabinet{blob}</code> | PASS | Read cabinet data from memory. |
| <code>/GCab/cabinet{signature}</code> | PASS | Inspect the signed cabinet fixture. |
| <code>/GCab/cabinet{allowed-compression}</code> | PASS | Check allowed compression methods. |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/gcab-1.6-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/gcab-libs-1.6-3.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' gcab gcab-libs
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V gcab gcab-libs
```

**smoke-0** · exit 0

```sh
gcab --version
```

</details>
