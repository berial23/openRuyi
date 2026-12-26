# glib-networking 2.80.1 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/glib-networking)

Verify TLS certificates, connections, trust databases and proxy discovery.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/glib-networking/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/glib-networking/_log?nostream=1) | PASS | present | PASS | 4 entries (4 passed) · 91 cases (90 passed, 1 skipped) |

The tls-unique channel binding was unsupported.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 5, fail 0.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/glib-networking/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 5, fail 0.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/glib-networking/appendix.md)

### Installed tests · ON

4 of 4 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>certificate-gnutls.test</code>](#on-1) | PASS | 29 | 29 passed | Load and inspect TLS certificates |
| [<code>connection-gnutls.test</code>](#on-2) | PASS | 47 | 46 passed, 1 skipped | Negotiate and use TLS connections |
| [<code>environment-libproxy.test</code>](#on-3) | PASS | 3 | 3 passed | Resolve proxies from environment settings |
| [<code>file-database-gnutls.test</code>](#on-4) | PASS | 12 | 12 passed | Verify certificates against a trust file |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. certificate-gnutls.test

**PASS** · exit 0 · 29 TAP results · 29 passed · UID 2000 · <code>entry-00000.log</code>

```sh
env /usr/libexec/installed-tests/glib-networking/certificate-gnutls
```


| Case | Result |
|---|---|
| <code>/tls/gnutls/certificate/create-pem</code> | PASS |
| <code>/tls/gnutls/certificate/create-der</code> | PASS |
| <code>/tls/gnutls/certificate/create-with-key-pem</code> | PASS |
| <code>/tls/gnutls/certificate/create-with-key-der</code> | PASS |
| <code>/tls/gnutls/certificate/create-with-issuer</code> | PASS |
| <code>/tls/gnutls/certificate/create-with-garbage-input</code> | PASS |
| <code>/tls/gnutls/certificate/private-key</code> | PASS |
| <code>/tls/gnutls/certificate/pkcs11</code> | PASS |
| <code>/tls/gnutls/certificate/private-key-pkcs11</code> | PASS |
| <code>/tls/gnutls/certificate/create-chain</code> | PASS |
| <code>/tls/gnutls/certificate/create-no-chain</code> | PASS |
| <code>/tls/gnutls/certificate/create-list</code> | PASS |
| <code>/tls/gnutls/certificate/create-list-bad</code> | PASS |
| <code>/tls/gnutls/certificate/verify-good</code> | PASS |
| <code>/tls/gnutls/certificate/verify-bad-identity</code> | PASS |
| <code>/tls/gnutls/certificate/verify-bad-ca</code> | PASS |
| <code>/tls/gnutls/certificate/verify-bad-before</code> | PASS |
| <code>/tls/gnutls/certificate/verify-bad-expired</code> | PASS |
| <code>/tls/gnutls/certificate/verify-bad-combo</code> | PASS |
| <code>/tls/gnutls/certificate/is-same</code> | PASS |
| <code>/tls/gnutls/certificate/not-valid-before</code> | PASS |
| <code>/tls/gnutls/certificate/not-valid-after</code> | PASS |
| <code>/tls/gnutls/certificate/subject-name</code> | PASS |
| <code>/tls/gnutls/certificate/issuer-name</code> | PASS |
| <code>/tls/gnutls/certificate/dns-names</code> | PASS |
| <code>/tls/gnutls/certificate/ip-addresses</code> | PASS |
| <code>/tls/gnutls/certificate/pkcs12/basic</code> | PASS |
| <code>/tls/gnutls/certificate/pkcs12/password</code> | PASS |
| <code>/tls/gnutls/certificate/pkcs12/encrypted</code> | PASS |

<a id="on-2"></a>

### 2. connection-gnutls.test

**PASS** · exit 0 · 47 TAP results · 46 passed, 1 skipped · UID 2000 · <code>entry-00001.log</code>

```sh
env /usr/libexec/installed-tests/glib-networking/connection-gnutls
```

The TLS backend did not support the tls-unique binding, so that case was skipped.


| Case | Result |
|---|---|
| <code>/tls/gnutls/connection/basic</code> | PASS |
| <code>/tls/gnutls/connection/verified</code> | PASS |
| <code>/tls/gnutls/connection/verified-chain</code> | PASS |
| <code>/tls/gnutls/connection/verified-chain-with-redundant-root-cert</code> | PASS |
| <code>/tls/gnutls/connection/verified-chain-with-duplicate-server-cert</code> | PASS |
| <code>/tls/gnutls/connection/verified-unordered-chain</code> | PASS |
| <code>/tls/gnutls/connection/verified-chain-with-alternative-ca-cert</code> | PASS |
| <code>/tls/gnutls/connection/invalid-chain-with-alternative-ca-cert</code> | PASS |
| <code>/tls/gnutls/connection/client-auth</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-rehandshake</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-failure</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-fail-missing-client-private-key</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-request-cert</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-request-fail</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-request-none</code> | PASS |
| <code>/tls/gnutls/connection/client-auth-pkcs11</code> | PASS |
| <code>/tls/gnutls/connection/no-database</code> | PASS |
| <code>/tls/gnutls/connection/failed</code> | PASS |
| <code>/tls/gnutls/connection/socket-client</code> | PASS |
| <code>/tls/gnutls/connection/socket-client-failed</code> | PASS |
| <code>/tls/gnutls/connection/read-time-out-then-write</code> | PASS |
| <code>/tls/gnutls/connection/simultaneous-async</code> | PASS |
| <code>/tls/gnutls/connection/simultaneous-sync</code> | PASS |
| <code>/tls/gnutls/connection/simultaneous-async-rehandshake</code> | PASS |
| <code>/tls/gnutls/connection/simultaneous-sync-rehandshake</code> | PASS |
| <code>/tls/gnutls/connection/close-immediately</code> | PASS |
| <code>/tls/gnutls/connection/unclean-close-by-server</code> | PASS |
| <code>/tls/gnutls/connection/async-implicit-handshake</code> | PASS |
| <code>/tls/gnutls/connection/output-stream-close</code> | PASS |
| <code>/tls/gnutls/connection/garbage-database</code> | PASS |
| <code>/tls/gnutls/connection/readwrite-after-connection-destroyed</code> | PASS |
| <code>/tls/gnutls/connection/sync-op-during-handshake</code> | PASS |
| <code>/tls/gnutls/connection/socket-timeout</code> | PASS |
| <code>/tls/gnutls/connection/missing-server-identity</code> | PASS |
| <code>/tls/gnutls/connection/peer-certificate-notify</code> | PASS |
| <code>/tls/gnutls/connection/tls-info</code> | PASS |
| <code>/tls/gnutls/connection/session/resume_multiple_times</code> | PASS |
| <code>/tls/gnutls/connection/session/reuse_ten_minute_expiry</code> | PASS |
| <code>/tls/gnutls/connection/alpn/match</code> | PASS |
| <code>/tls/gnutls/connection/alpn/no-match</code> | PASS |
| <code>/tls/gnutls/connection/alpn/client-only</code> | PASS |
| <code>/tls/gnutls/connection/alpn/server-only</code> | PASS |
| <code>/tls/gnutls/connection/binding/match-tls-unique</code> | SKIP |
| <code>/tls/gnutls/connection/binding/match-tls-server-end-point</code> | PASS |
| <code>/tls/gnutls/connection/binding/match-tls-exporter</code> | PASS |
| <code>/tls/gnutls/connection/oscp/must-staple</code> | PASS |
| <code>/tls/gnutls/connection/oscp/must-staple-intermediate-certificate</code> | PASS |

<a id="on-3"></a>

### 3. environment-libproxy.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00002.log</code>

```sh
env GIO_PROXY_TEST_NAME=libproxy /usr/libexec/installed-tests/glib-networking/environment-libproxy
```


| Case | Result |
|---|---|
| <code>/proxy/environment/uri</code> | PASS |
| <code>/proxy/environment/socks</code> | PASS |
| <code>/proxy/environment/ignore</code> | PASS |

<a id="on-4"></a>

### 4. file-database-gnutls.test

**PASS** · exit 0 · 12 TAP results · 12 passed · UID 2000 · <code>entry-00003.log</code>

```sh
env /usr/libexec/installed-tests/glib-networking/file-database-gnutls
```


| Case | Result |
|---|---|
| <code>/tls/gnutls/backend/default-database-is-singleton</code> | PASS |
| <code>/tls/gnutls/database/verify-good</code> | PASS |
| <code>/tls/gnutls/database/verify-bad-identity</code> | PASS |
| <code>/tls/gnutls/database/verify-bad-ca</code> | PASS |
| <code>/tls/gnutls/database/verify-bad-before</code> | PASS |
| <code>/tls/gnutls/database/verify-bad-expired</code> | PASS |
| <code>/tls/gnutls/database/verify-bad-combo</code> | PASS |
| <code>/tls/gnutls/database/verify-with-incorrect-root-in-chain</code> | PASS |
| <code>/tls/gnutls/file-database/anchors-property</code> | PASS |
| <code>/tls/gnutls/file-database/lookup-certificates-issued-by</code> | PASS |
| <code>/tls/gnutls/file-database/test-handle</code> | PASS |
| <code>/tls/gnutls/file-database/test-handle-invalid</code> | PASS |


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V glib-networking
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

</details>
