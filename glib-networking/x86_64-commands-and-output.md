# glib-networking · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `-Dinstalled_tests=true`, GLib Networking installs the GnuTLS and proxy tests.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 4 | 91 | 90 | 1 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 4 | 91 | 90 | 1 | 0 |

All four programs passed on both architectures. The TLS connection test skipped the unsupported `tls-unique` channel binding.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<a id="on-1"></a>

## 1. certificate-gnutls.test · 29 passed

Load and inspect TLS certificates.

```sh
env /usr/libexec/installed-tests/glib-networking/certificate-gnutls
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S7bbd2929912a1a4587964ecc1a2bc77e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of tls tests
# Start of gnutls tests
# Start of certificate tests
ok 1 /tls/gnutls/certificate/create-pem
ok 2 /tls/gnutls/certificate/create-der
ok 3 /tls/gnutls/certificate/create-with-key-pem
ok 4 /tls/gnutls/certificate/create-with-key-der
ok 5 /tls/gnutls/certificate/create-with-issuer
ok 6 /tls/gnutls/certificate/create-with-garbage-input
ok 7 /tls/gnutls/certificate/private-key
ok 8 /tls/gnutls/certificate/pkcs11
ok 9 /tls/gnutls/certificate/private-key-pkcs11
ok 10 /tls/gnutls/certificate/create-chain
ok 11 /tls/gnutls/certificate/create-no-chain
ok 12 /tls/gnutls/certificate/create-list
ok 13 /tls/gnutls/certificate/create-list-bad
ok 14 /tls/gnutls/certificate/verify-good
ok 15 /tls/gnutls/certificate/verify-bad-identity
ok 16 /tls/gnutls/certificate/verify-bad-ca
ok 17 /tls/gnutls/certificate/verify-bad-before
ok 18 /tls/gnutls/certificate/verify-bad-expired
ok 19 /tls/gnutls/certificate/verify-bad-combo
ok 20 /tls/gnutls/certificate/is-same
ok 21 /tls/gnutls/certificate/not-valid-before
ok 22 /tls/gnutls/certificate/not-valid-after
ok 23 /tls/gnutls/certificate/subject-name
ok 24 /tls/gnutls/certificate/issuer-name
ok 25 /tls/gnutls/certificate/dns-names
ok 26 /tls/gnutls/certificate/ip-addresses
# Start of pkcs12 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 27 /tls/gnutls/certificate/pkcs12/basic
ok 28 /tls/gnutls/certificate/pkcs12/password
ok 29 /tls/gnutls/certificate/pkcs12/encrypted
# End of pkcs12 tests
# End of certificate tests
# End of gnutls tests
# End of tls tests
```

</details>

| Case | Result |
|---|---|
| `/tls/gnutls/certificate/create-pem` | PASS |
| `/tls/gnutls/certificate/create-der` | PASS |
| `/tls/gnutls/certificate/create-with-key-pem` | PASS |
| `/tls/gnutls/certificate/create-with-key-der` | PASS |
| `/tls/gnutls/certificate/create-with-issuer` | PASS |
| `/tls/gnutls/certificate/create-with-garbage-input` | PASS |
| `/tls/gnutls/certificate/private-key` | PASS |
| `/tls/gnutls/certificate/pkcs11` | PASS |
| `/tls/gnutls/certificate/private-key-pkcs11` | PASS |
| `/tls/gnutls/certificate/create-chain` | PASS |
| `/tls/gnutls/certificate/create-no-chain` | PASS |
| `/tls/gnutls/certificate/create-list` | PASS |
| `/tls/gnutls/certificate/create-list-bad` | PASS |
| `/tls/gnutls/certificate/verify-good` | PASS |
| `/tls/gnutls/certificate/verify-bad-identity` | PASS |
| `/tls/gnutls/certificate/verify-bad-ca` | PASS |
| `/tls/gnutls/certificate/verify-bad-before` | PASS |
| `/tls/gnutls/certificate/verify-bad-expired` | PASS |
| `/tls/gnutls/certificate/verify-bad-combo` | PASS |
| `/tls/gnutls/certificate/is-same` | PASS |
| `/tls/gnutls/certificate/not-valid-before` | PASS |
| `/tls/gnutls/certificate/not-valid-after` | PASS |
| `/tls/gnutls/certificate/subject-name` | PASS |
| `/tls/gnutls/certificate/issuer-name` | PASS |
| `/tls/gnutls/certificate/dns-names` | PASS |
| `/tls/gnutls/certificate/ip-addresses` | PASS |
| `/tls/gnutls/certificate/pkcs12/basic` | PASS |
| `/tls/gnutls/certificate/pkcs12/password` | PASS |
| `/tls/gnutls/certificate/pkcs12/encrypted` | PASS |

<a id="on-2"></a>

## 2. connection-gnutls.test · 47 cases · 46 passed, 1 skipped

Negotiate and use TLS connections.

```sh
env /usr/libexec/installed-tests/glib-networking/connection-gnutls
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S060e8285406fe31cec1a88d454f35254
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..47
# Start of tls tests
# Start of gnutls tests
# Start of connection tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# pxbackend-DEBUG: px_config_sysconfig_set_config_file: Could not read file /etc/sysconfig/proxy
# pxbackend-DEBUG: Active config plugins:
# pxbackend-DEBUG:  - config-env
# pxbackend-DEBUG:  - config-xdp
# pxbackend-DEBUG:  - config-sysconfig
# GLib-GIO-DEBUG: Failed to initialize portal (GNetworkMonitorPortal) for gio-network-monitor: Not using portals
# GLib-GIO-DEBUG: Failed to initialize networkmanager (GNetworkMonitorNM) for gio-network-monitor: Could not connect: No such file or directory
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation netlink (GNetworkMonitorNetlink) for ‘gio-network-monitor’
# pxbackend-DEBUG: px_manager_constructed: Up and running
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation libproxy (GLibproxyResolver) for ‘gio-proxy-resolver’
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:37783 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 1 /tls/gnutls/connection/basic
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41661 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 2 /tls/gnutls/connection/verified
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:34479 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 3 /tls/gnutls/connection/verified-chain
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:35347 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 4 /tls/gnutls/connection/verified-chain-with-redundant-root-cert
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42877 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 5 /tls/gnutls/connection/verified-chain-with-duplicate-server-cert
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38879 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 6 /tls/gnutls/connection/verified-unordered-chain
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:39889 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 7 /tls/gnutls/connection/verified-chain-with-alternative-ca-cert
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42723 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 8 /tls/gnutls/connection/invalid-chain-with-alternative-ca-cert
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:35245 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:35245 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 9 /tls/gnutls/connection/client-auth
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40863 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40863 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 10 /tls/gnutls/connection/client-auth-rehandshake
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45455 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45455 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 11 /tls/gnutls/connection/client-auth-failure
# Bug Reference: http://bugzilla.gnome.org/793712
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:34691 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 12 /tls/gnutls/connection/client-auth-fail-missing-client-private-key
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43405 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 13 /tls/gnutls/connection/client-auth-request-cert
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:35283 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 14 /tls/gnutls/connection/client-auth-request-fail
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41121 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 15 /tls/gnutls/connection/client-auth-request-none
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:46485 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:46485 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 16 /tls/gnutls/connection/client-auth-pkcs11
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:46035 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 17 /tls/gnutls/connection/no-database
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40255 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 18 /tls/gnutls/connection/failed
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f35ef08fb0 and GSocketClientAsyncConnectData 0x55f35eecb790
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40499 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f77c00107b0 for GSocketClientAsyncConnectData 0x55f35eecb790
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting TLS handshake
# GLib-GIO-DEBUG: GSocketClient: TLS handshake succeeded
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /tls/gnutls/connection/socket-client
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f35eedc440 and GSocketClientAsyncConnectData 0x55f35eef5220
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33111 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f77c0005420 for GSocketClientAsyncConnectData 0x55f35eef5220
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting TLS handshake
# GLib-GIO-DEBUG: GSocketClient: TLS handshake failed: Unacceptable TLS certificate
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration completed (out of addresses)
# GLib-GIO-DEBUG: GSocketClient: Address enumeration failed: (null)
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Unacceptable TLS certificate
ok 20 /tls/gnutls/connection/socket-client-failed
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f35eea7ba0 and GSocketClientAsyncConnectData 0x7f77c0009cc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:35793 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f77c0013440 for GSocketClientAsyncConnectData 0x7f77c0009cc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting TLS handshake
# GLib-GIO-DEBUG: GSocketClient: TLS handshake succeeded
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 21 /tls/gnutls/connection/read-time-out-then-write
# slow test /tls/gnutls/connection/read-time-out-then-write executed in 1.02 secs
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45235 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 22 /tls/gnutls/connection/simultaneous-async
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45987 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 23 /tls/gnutls/connection/simultaneous-sync
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:39971 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 24 /tls/gnutls/connection/simultaneous-async-rehandshake
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43357 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 25 /tls/gnutls/connection/simultaneous-sync-rehandshake
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40219 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 26 /tls/gnutls/connection/close-immediately
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f77b4017430 and GSocketClientAsyncConnectData 0x7f77c0001b90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41701 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f77b000e380 for GSocketClientAsyncConnectData 0x7f77c0001b90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting TLS handshake
# GLib-GIO-DEBUG: GSocketClient: TLS handshake succeeded
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f35ef984a0 and GSocketClientAsyncConnectData 0x7f77c0001b90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41723 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f77b000f160 for GSocketClientAsyncConnectData 0x7f77c0001b90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting TLS handshake
# GLib-GIO-DEBUG: GSocketClient: TLS handshake succeeded
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 27 /tls/gnutls/connection/unclean-close-by-server
# Bug Reference: http://bugzilla.gnome.org/710691
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:36607 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 28 /tls/gnutls/connection/async-implicit-handshake
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:44317 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 29 /tls/gnutls/connection/output-stream-close
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:44429 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 30 /tls/gnutls/connection/garbage-database
# Bug Reference: http://bugzilla.gnome.org/792219
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33451 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 31 /tls/gnutls/connection/readwrite-after-connection-destroyed
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:40381 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 32 /tls/gnutls/connection/sync-op-during-handshake
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33983 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 33 /tls/gnutls/connection/socket-timeout
# slow test /tls/gnutls/connection/socket-timeout executed in 1.53 secs
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:37095 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41255 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 34 /tls/gnutls/connection/missing-server-identity
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:44599 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 35 /tls/gnutls/connection/peer-certificate-notify
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43523 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 36 /tls/gnutls/connection/tls-info
# Start of session tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 37 /tls/gnutls/connection/session/resume_multiple_times
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 38 /tls/gnutls/connection/session/reuse_ten_minute_expiry
# End of session tests
# Start of alpn tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 39 /tls/gnutls/connection/alpn/match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41739 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 40 /tls/gnutls/connection/alpn/no-match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41019 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 41 /tls/gnutls/connection/alpn/client-only
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 42 /tls/gnutls/connection/alpn/server-only
# End of alpn tests
# Start of binding tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43485 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 43 /tls/gnutls/connection/binding/match-tls-unique # SKIP tls-unique is not supported
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45923 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 44 /tls/gnutls/connection/binding/match-tls-server-end-point
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33139 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 45 /tls/gnutls/connection/binding/match-tls-exporter
# End of binding tests
# Start of oscp tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45087 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 46 /tls/gnutls/connection/oscp/must-staple
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42915 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 47 /tls/gnutls/connection/oscp/must-staple-intermediate-certificate
# End of oscp tests
# End of connection tests
# End of gnutls tests
# End of tls tests
```

</details>

The TLS backend did not support the tls-unique binding, so that case was skipped.

| Case | Result |
|---|---|
| `/tls/gnutls/connection/basic` | PASS |
| `/tls/gnutls/connection/verified` | PASS |
| `/tls/gnutls/connection/verified-chain` | PASS |
| `/tls/gnutls/connection/verified-chain-with-redundant-root-cert` | PASS |
| `/tls/gnutls/connection/verified-chain-with-duplicate-server-cert` | PASS |
| `/tls/gnutls/connection/verified-unordered-chain` | PASS |
| `/tls/gnutls/connection/verified-chain-with-alternative-ca-cert` | PASS |
| `/tls/gnutls/connection/invalid-chain-with-alternative-ca-cert` | PASS |
| `/tls/gnutls/connection/client-auth` | PASS |
| `/tls/gnutls/connection/client-auth-rehandshake` | PASS |
| `/tls/gnutls/connection/client-auth-failure` | PASS |
| `/tls/gnutls/connection/client-auth-fail-missing-client-private-key` | PASS |
| `/tls/gnutls/connection/client-auth-request-cert` | PASS |
| `/tls/gnutls/connection/client-auth-request-fail` | PASS |
| `/tls/gnutls/connection/client-auth-request-none` | PASS |
| `/tls/gnutls/connection/client-auth-pkcs11` | PASS |
| `/tls/gnutls/connection/no-database` | PASS |
| `/tls/gnutls/connection/failed` | PASS |
| `/tls/gnutls/connection/socket-client` | PASS |
| `/tls/gnutls/connection/socket-client-failed` | PASS |
| `/tls/gnutls/connection/read-time-out-then-write` | PASS |
| `/tls/gnutls/connection/simultaneous-async` | PASS |
| `/tls/gnutls/connection/simultaneous-sync` | PASS |
| `/tls/gnutls/connection/simultaneous-async-rehandshake` | PASS |
| `/tls/gnutls/connection/simultaneous-sync-rehandshake` | PASS |
| `/tls/gnutls/connection/close-immediately` | PASS |
| `/tls/gnutls/connection/unclean-close-by-server` | PASS |
| `/tls/gnutls/connection/async-implicit-handshake` | PASS |
| `/tls/gnutls/connection/output-stream-close` | PASS |
| `/tls/gnutls/connection/garbage-database` | PASS |
| `/tls/gnutls/connection/readwrite-after-connection-destroyed` | PASS |
| `/tls/gnutls/connection/sync-op-during-handshake` | PASS |
| `/tls/gnutls/connection/socket-timeout` | PASS |
| `/tls/gnutls/connection/missing-server-identity` | PASS |
| `/tls/gnutls/connection/peer-certificate-notify` | PASS |
| `/tls/gnutls/connection/tls-info` | PASS |
| `/tls/gnutls/connection/session/resume_multiple_times` | PASS |
| `/tls/gnutls/connection/session/reuse_ten_minute_expiry` | PASS |
| `/tls/gnutls/connection/alpn/match` | PASS |
| `/tls/gnutls/connection/alpn/no-match` | PASS |
| `/tls/gnutls/connection/alpn/client-only` | PASS |
| `/tls/gnutls/connection/alpn/server-only` | PASS |
| `/tls/gnutls/connection/binding/match-tls-unique` | SKIP · tls-unique is not supported |
| `/tls/gnutls/connection/binding/match-tls-server-end-point` | PASS |
| `/tls/gnutls/connection/binding/match-tls-exporter` | PASS |
| `/tls/gnutls/connection/oscp/must-staple` | PASS |
| `/tls/gnutls/connection/oscp/must-staple-intermediate-certificate` | PASS |

<a id="on-3"></a>

## 3. environment-libproxy.test · 3 passed

Resolve proxies from environment settings.

```sh
env GIO_PROXY_TEST_NAME=libproxy /usr/libexec/installed-tests/glib-networking/environment-libproxy
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sc10d92a6db5c0817510f199aa96be5dc
1..3
# Start of proxy tests
# Start of environment tests
ok 1 /proxy/environment/uri
ok 2 /proxy/environment/socks
ok 3 /proxy/environment/ignore
# End of environment tests
# End of proxy tests
```

</details>

| Case | Result |
|---|---|
| `/proxy/environment/uri` | PASS |
| `/proxy/environment/socks` | PASS |
| `/proxy/environment/ignore` | PASS |

<a id="on-4"></a>

## 4. file-database-gnutls.test · 12 passed

Verify certificates against a trust file.

```sh
env /usr/libexec/installed-tests/glib-networking/file-database-gnutls
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S70f712e595d2ccdf190f88091c243515
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of tls tests
# Start of gnutls tests
# Start of backend tests
ok 1 /tls/gnutls/backend/default-database-is-singleton
# End of backend tests
# Start of database tests
ok 2 /tls/gnutls/database/verify-good
ok 3 /tls/gnutls/database/verify-bad-identity
ok 4 /tls/gnutls/database/verify-bad-ca
ok 5 /tls/gnutls/database/verify-bad-before
ok 6 /tls/gnutls/database/verify-bad-expired
ok 7 /tls/gnutls/database/verify-bad-combo
ok 8 /tls/gnutls/database/verify-with-incorrect-root-in-chain
# End of database tests
# Start of file-database tests
ok 9 /tls/gnutls/file-database/anchors-property
ok 10 /tls/gnutls/file-database/lookup-certificates-issued-by
ok 11 /tls/gnutls/file-database/test-handle
ok 12 /tls/gnutls/file-database/test-handle-invalid
# End of file-database tests
# End of gnutls tests
# End of tls tests
```

</details>

| Case | Result |
|---|---|
| `/tls/gnutls/backend/default-database-is-singleton` | PASS |
| `/tls/gnutls/database/verify-good` | PASS |
| `/tls/gnutls/database/verify-bad-identity` | PASS |
| `/tls/gnutls/database/verify-bad-ca` | PASS |
| `/tls/gnutls/database/verify-bad-before` | PASS |
| `/tls/gnutls/database/verify-bad-expired` | PASS |
| `/tls/gnutls/database/verify-bad-combo` | PASS |
| `/tls/gnutls/database/verify-with-incorrect-root-in-chain` | PASS |
| `/tls/gnutls/file-database/anchors-property` | PASS |
| `/tls/gnutls/file-database/lookup-certificates-issued-by` | PASS |
| `/tls/gnutls/file-database/test-handle` | PASS |
| `/tls/gnutls/file-database/test-handle-invalid` | PASS |
