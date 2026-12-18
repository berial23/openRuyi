# glib-networking 2.80.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for glib-networking 2.80.1, disabled by default. The macro controls `-Dinstalled_tests` and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 3 passed; 1 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 3 passed; 1 passed with upstream skips |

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
| data-or-configuration | 62 | 62 |
| descriptor | 4 | 4 |
| descriptor-program | 4 | 4 |
| helper | 4 | 4 |
| loadable-library-or-configuration | 1 | 1 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/glib-networking/certificate-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/connection-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/environment-libproxy — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/file-database-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-alternative.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-ocsp.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-roots-bad.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-roots.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-verisign-sha1.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/chain-with-verisign-md2.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/chain.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-fullchain.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-password-enckey.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-password.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-future.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-past.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/create-files.sh — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/garbage.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/non-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/old-ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/old-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/root-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-oscp-req.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-self.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/client.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/intermediate-ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/old-ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server-intermediate.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server-muststaple.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-certificate-test.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-chain-with-new-root.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-test-database.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/mock-pkcs11.so — loadable-library-or-configuration — owner glib-networking
/usr/share/installed-tests/glib-networking/certificate-gnutls.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/connection-gnutls.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/environment-libproxy.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/file-database-gnutls.test — descriptor — owner glib-networking
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/glib-networking/certificate-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/connection-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/environment-libproxy — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/file-database-gnutls — descriptor-program — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-alternative.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-ocsp.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-roots-bad.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-roots.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca-verisign-sha1.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/chain-with-verisign-md2.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/chain.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-fullchain.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-password-enckey.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key-password.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key.p12 — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-future.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client-past.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/client2.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/create-files.sh — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/garbage.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/intermediate-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/non-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/old-ca-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/old-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/root-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-intermediate.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-and-key.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-oscp-req.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server-self.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.csr.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.der — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/server.pem — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/client.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/intermediate-ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/old-ca.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server-intermediate.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server-muststaple.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/ssl/server.conf — data-or-configuration — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-certificate-test.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-chain-with-new-root.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/files/update-test-database.py — helper — owner glib-networking
/usr/libexec/installed-tests/glib-networking/mock-pkcs11.so — loadable-library-or-configuration — owner glib-networking
/usr/share/installed-tests/glib-networking/certificate-gnutls.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/connection-gnutls.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/environment-libproxy.test — descriptor — owner glib-networking
/usr/share/installed-tests/glib-networking/file-database-gnutls.test — descriptor — owner glib-networking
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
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
  "currenthead": "cb5db0a2968b84442f7d91f346f9be20ee547f65",
  "currenttree": "660b2823b02488fa402f296039f8fd2b8568cac9",
  "testedhead": "35989da30c2ec04755951f4fd799422e8ae87d41",
  "testedtree": "660b2823b02488fa402f296039f8fd2b8568cac9",
  "spec_sha256": "599ebb2eef09150202e824229b5b1519c55872e8c20eaab2e1e305cb4bc4e959",
  "input_equivalent": true
}
```

