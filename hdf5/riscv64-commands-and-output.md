# hdf5 2.3.0 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/hdf5)

Exercise the HDF5 API and core file, group, dataset and attribute operations.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/hdf5/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/hdf5/_log?nostream=1) | PASS | present | PASS | 2 entries (2 passed) · 1,144 cases (1,082 passed, 62 skipped) |

The 62 skips per architecture came from the native VOL API suite.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · 100% tests passed out of 2730.

[Build log](evidence/riscv64-off-build.log.gz) · [Run archive](evidence/riscv64-off-run.tar.gz) · [install.log](evidence/riscv64-off-install.log.gz) · [container.log](evidence/riscv64-off-container.log.gz)


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.3.0-1.1.nor.it20261201off.riscv64.rpm /bundle/rpms/hdf5-devel-2.3.0-1.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5 hdf5-devel
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so.320'"'"'); print("HDF5 library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · 100% tests passed out of 2730.

[Build log](evidence/riscv64-on-build.log.gz) · [Run archive](evidence/riscv64-on-run.tar.gz) · [install.log](evidence/riscv64-on-install.log.gz) · [container.log](evidence/riscv64-on-container.log.gz)

### Installed tests · ON

2 of 2 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>h5_api_test</code>](#on-1) | PASS | 1142 | 1,080 passed, 62 skipped | Check public HDF5 APIs through the native VOL connector |
| [<code>testhdf5</code>](#on-2) | PASS | 2 | 2 passed | Run the core HDF5 regression driver |

Cases share the command and process exit shown above them unless listed individually.


<details>
<summary>Environment variables per invocation</summary>

E1

```json
{
  "srcdir": "/tmp/hdf5-source-data"
}
```

</details>

<a id="on-1"></a>

### 1. h5_api_test

**PASS** · exit 0 · 1142 HDF5 results · 1,080 passed, 62 skipped · E1 · <code>test-0001.log</code>

```sh
/usr/bin/h5_api_test
```

The native VOL run reported 1,080 API passes and 62 skips. None of the executed API cases failed.

The dataset string-encoding group prints an extra PASSED after the UTF-8 check (H5_api_dataset_test.c, line 8356). This group marker is excluded. Raw counters follow.

1081/1142 (94.66%) API tests passed with VOL connector 'native'

0/1142 (0.00%) API tests did not pass with VOL connector 'native'

62/1142 (5.43%) API tests were skipped with VOL connector 'native'


Case results · [1–950](cases/riscv64-on-1-1.md) · [951–1142](cases/riscv64-on-1-2.md)

<a id="on-2"></a>

### 2. testhdf5

**PASS** · exit 0 · 2 HDF5 results · 2 passed · E1 · <code>test-0000.log</code>

```sh
/usr/bin/testhdf5
```

The core runner lists 24 groups and reports overall success. Only individually marked outcomes count below.


| Case | Result |
|---|---|
| <code>Testing deserialization of malformed serialized selections</code> | PASS |
| <code>Testing serialization of hyperslab selection on a scalar extent</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**official-sources** · exit 0

```sh
dnf repolist
```

**install** · exit 0

```sh
dnf -y --repo=Base --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.3.0-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/hdf5-devel-2.3.0-1.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5 hdf5-devel
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V hdf5 hdf5-devel
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so'"'"'); print("HDF5 library load OK")'
```

</details>
