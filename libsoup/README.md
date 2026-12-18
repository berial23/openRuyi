# libsoup 3.7.1 — installation validation

Add `%bcond tests 0` to make upstream test installation optional for libsoup 3.7.1, disabled by default. The macro controls `-Dinstalled_tests`, conditional test dependencies and the installed-test file lists. Existing package layout and build-time check commands are preserved.

<a id="results"></a>

## Final results

| Architecture | Tests | Build | Install / file check / smoke | Installed test outcome |
|---|---|---|---|---|
| x86_64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| x86_64 | ON | PASS (OBS) | PASS / PASS / PASS | 34 passed; 2 passed with upstream skips |
| riscv64 | OFF | PASS (OBS) | PASS / PASS_ABSENT / PASS | Macro-controlled test payload absent, verified |
| riscv64 | ON | PASS (OBS) | PASS / PASS / PASS | 34 passed; 2 passed with upstream skips |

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
| data-or-configuration | 11 | 11 |
| descriptor | 36 | 36 |
| descriptor-program | 36 | 36 |
| helper | 2 | 2 |
| loadable-library-or-configuration | 2 | 2 |

<details>
<summary>x86_64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/libsoup-3.0/cache-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/coding-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.br — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.zst — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.br — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.zst — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/uncompressed.txt — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/context-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/continue-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/cookies-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/date-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/forms-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/hsts-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/http2-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/index.txt — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/libtest-utils.so — loadable-library-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/logger-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/misc-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/mock-pkcs11.so — loadable-library-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/multipart-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/multithread-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test-helper — helper — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/range-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/redirect-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/request-body-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/samesite-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/session-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/soup-tests.gresource — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ssl-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/streaming-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-cert-2.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-cert.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-key-2.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-key.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/timeout-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/tld-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/websocket-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ws-test-helper — helper — owner libsoup
/usr/share/installed-tests/libsoup-3.0/cache-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/chunk-io-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/coding-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/context-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/continue-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/cookies-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/date-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/decompressor-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/forms-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/header-parsing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/hsts-db-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/hsts-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/http2-body-stream-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/http2-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/logger-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/misc-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/multipart-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/multithread-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/no-ssl-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/ntlm-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/range-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/redirect-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/request-body-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/samesite-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-auth-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-mem-limit-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/session-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/sniffing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/ssl-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/streaming-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/timeout-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/tld-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/unix-socket-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/uri-parsing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/websocket-test.test — descriptor — owner libsoup
```

</details>

<details>
<summary>riscv64 — every installed test/support file name and role</summary>

```text
/usr/libexec/installed-tests/libsoup-3.0/cache-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/coding-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.br — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.zst — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.br — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.zst — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/compressed-data/uncompressed.txt — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/context-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/continue-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/cookies-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/date-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/forms-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/hsts-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/http2-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/index.txt — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/libtest-utils.so — loadable-library-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/logger-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/misc-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/mock-pkcs11.so — loadable-library-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/multipart-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/multithread-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test-helper — helper — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/range-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/redirect-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/request-body-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/samesite-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/server-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/session-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/soup-tests.gresource — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ssl-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/streaming-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-cert-2.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-cert.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-key-2.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/test-key.pem — data-or-configuration — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/timeout-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/tld-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/websocket-test — descriptor-program — owner libsoup
/usr/libexec/installed-tests/libsoup-3.0/ws-test-helper — helper — owner libsoup
/usr/share/installed-tests/libsoup-3.0/cache-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/chunk-io-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/coding-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/context-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/continue-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/cookies-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/date-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/decompressor-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/forms-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/header-parsing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/hsts-db-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/hsts-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/http2-body-stream-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/http2-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/logger-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/misc-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/multipart-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/multithread-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/no-ssl-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/ntlm-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/range-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/redirect-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/request-body-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/samesite-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-auth-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-mem-limit-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/server-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/session-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/sniffing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/ssl-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/streaming-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/timeout-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/tld-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/unix-socket-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/uri-parsing-test.test — descriptor — owner libsoup
/usr/share/installed-tests/libsoup-3.0/websocket-test.test — descriptor — owner libsoup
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="x86_64-on"></a>

### x86_64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-off"></a>

### riscv64 tests OFF

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

<a id="riscv64-on"></a>

### riscv64 tests ON

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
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
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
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
  "currenthead": "2f40a298114467fb389431298dfa83410f0ad85e",
  "currenttree": "085d32d19145b4afcec21bccf335e39181ce116b",
  "testedhead": "9aeeb48c79fe6dffcddfcec3decfc33ff6814c14",
  "testedtree": "085d32d19145b4afcec21bccf335e39181ce116b",
  "spec_sha256": "e7cbe7dc79cccbb08e9aa159279c1a7293ec60bbfaa04adec972b0e41515964b",
  "input_equivalent": true
}
```

