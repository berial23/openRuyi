# libsoup · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `-Dinstalled_tests=true`, libsoup installs 36 HTTP test programs, their descriptors and fixtures.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – | – |
| x86_64 | 1 (on) | 36 | 562 | 541 | 21 | 0 |
| riscv64 | 0 (off) | 0 | – | – | – | – |
| riscv64 | 1 (on) | 36 | 562 | 541 | 21 | 0 |

All 36 programs passed on both architectures. The multithreaded tests skipped 13 cases because Apache was unavailable. The NTLM tests skipped 8 because `ntlm_auth` was missing.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

## 1. cache-test · 7 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/cache-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sf0036a48e5cb6bfc6ae266d4ff8f9169
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of cache tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db714b0 for GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db71ef0 for GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db69fe0 and GSocketClientAsyncConnectData 0x7f7f6c001b00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db74b50 for GSocketClientAsyncConnectData 0x7f7f6c001b00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db69fe0 and GSocketClientAsyncConnectData 0x556d9db71400
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db71510 for GSocketClientAsyncConnectData 0x556d9db71400
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a0a0 and GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db71f50 for GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /cache/basics
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db7c030 and GSocketClientAsyncConnectData 0x556d9db76810
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db62720 for GSocketClientAsyncConnectData 0x556d9db76810
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db7c570 and GSocketClientAsyncConnectData 0x556d9db71e50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 2 /cache/cancellation
# Bug Reference: https://bugzilla.gnome.org/682527
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db7a0e0 and GSocketClientAsyncConnectData 0x556d9db71e50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db65620 for GSocketClientAsyncConnectData 0x556d9db71e50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /cache/refcounting
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db64d80 and GSocketClientAsyncConnectData 0x556d9db76810
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db65740 for GSocketClientAsyncConnectData 0x556d9db76810
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /cache/headers
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db7ca70 and GSocketClientAsyncConnectData 0x556d9db63ff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db5df50 for GSocketClientAsyncConnectData 0x556d9db63ff0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 5 /cache/leaks
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db7d2b0 and GSocketClientAsyncConnectData 0x556d9db74e60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db680f0 for GSocketClientAsyncConnectData 0x556d9db74e60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /cache/metrics
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f6c003c30 and GSocketClientAsyncConnectData 0x7f7f6c003990
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f64003340 and GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f640032c0 for GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f6c003b70 for GSocketClientAsyncConnectData 0x7f7f6c003990
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c004c20 and GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68004ba0 and GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68004b20 for GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c004ba0 for GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68003a60 and GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68002380 for GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c003be0 and GSocketClientAsyncConnectData 0x7f7f5c003030
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c007d10 for GSocketClientAsyncConnectData 0x7f7f5c003030
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 7 /cache/threads
# End of cache tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/cache/basics` | Store and reuse a cached response | PASS |
| `/cache/cancellation` | Cancel a cache request | PASS |
| `/cache/refcounting` | Check object reference counts | PASS |
| `/cache/headers` | Handle HTTP cache headers | PASS |
| `/cache/leaks` | Detect leaked cache objects | PASS |
| `/cache/metrics` | Record cache request metrics | PASS |
| `/cache/threads` | Access the cache from multiple threads | PASS |

## 2. chunk-io-test · 1 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sbb0bebb50c486298e2d16c3da4231002
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
ok 1 /chunk-io
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/chunk-io` | Read and write chunked HTTP bodies | PASS |

## 3. coding-test · 11 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/coding-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S60219cb189713b31f5b15d3a1f12d4a9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..11
# Start of coding tests
# Start of message tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /coding/message/plain
ok 2 /coding/message/gzip
ok 3 /coding/message/deflate
ok 4 /coding/message/deflate-raw
# Bug Reference: https://bugzilla.gnome.org/697527
ok 5 /coding/message/empty
# Start of gzip tests
ok 6 /coding/message/gzip/metrics
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 7 /coding/message/gzip/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 8 /coding/message/gzip/bad-server
# End of gzip tests
# Start of deflate tests
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 9 /coding/message/deflate/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 10 /coding/message/deflate/bad-server
# End of deflate tests
# Start of deflate-raw tests
# Bug Reference: https://bugzilla.gnome.org/613361
ok 11 /coding/message/deflate-raw/bad-server
# End of deflate-raw tests
# End of message tests
# End of coding tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/coding/message/plain` | Read an uncompressed body | PASS |
| `/coding/message/gzip` | Decode gzip content | PASS |
| `/coding/message/deflate` | Decode deflate content | PASS |
| `/coding/message/deflate-raw` | Decode raw deflate content | PASS |
| `/coding/message/empty` | Handle an empty response | PASS |
| `/coding/message/gzip/metrics` | Track gzip transfer metrics | PASS |
| `/coding/message/gzip/with-junk` | Handle trailing bytes after gzip data | PASS |
| `/coding/message/gzip/bad-server` | Handle a malformed gzip response | PASS |
| `/coding/message/deflate/with-junk` | Handle trailing bytes after deflate data | PASS |
| `/coding/message/deflate/bad-server` | Handle a malformed deflate response | PASS |
| `/coding/message/deflate-raw/bad-server` | Handle a malformed raw deflate response | PASS |

## 4. context-test · 2 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/context-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S13ff99ee3ff719b3e5624a1dd146643a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of context tests
# Start of blocking tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f4acc00f730 and GSocketClientAsyncConnectData 0x7f4acc018340
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f4acc010e60 for GSocketClientAsyncConnectData 0x7f4acc018340
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /context/blocking/thread-default
# End of blocking tests
# Start of nested tests
ok 2 /context/nested/thread-default
# End of nested tests
# End of context tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/context/blocking/thread-default` | Block on the thread’s default main context | PASS |
| `/context/nested/thread-default` | Run a nested loop on the thread’s default context | PASS |

## 5. continue-test · 12 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/continue-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sf55fab003e5185e58c9e2bedba5dfb73
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of continue tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47efe7d0 and GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f03300 for GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /continue/unauth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0b960 and GSocketClientAsyncConnectData 0x55af47efbff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef6880 for GSocketClientAsyncConnectData 0x55af47efbff0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /continue/unauth_long_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0d3e0 and GSocketClientAsyncConnectData 0x55af47f0b170
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef9a50 for GSocketClientAsyncConnectData 0x55af47f0b170
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /continue/unauth_short_expect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0dda0 and GSocketClientAsyncConnectData 0x55af47efe670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef9ab0 for GSocketClientAsyncConnectData 0x55af47efe670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /continue/unauth_long_expect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0e760 and GSocketClientAsyncConnectData 0x55af47f053b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0bd70 for GSocketClientAsyncConnectData 0x55af47f053b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 5 /continue/auth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f08040 and GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef5b50 for GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /continue/auth_long_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f720 and GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47eecbb0 for GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 7 /continue/auth_short_expect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f06c00 and GSocketClientAsyncConnectData 0x55af47f0a850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0eac0 for GSocketClientAsyncConnectData 0x55af47f0a850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 8 /continue/auth_long_expect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47ef8a60 and GSocketClientAsyncConnectData 0x55af47efb880
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef60e0 for GSocketClientAsyncConnectData 0x55af47efb880
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47ef8760 and GSocketClientAsyncConnectData 0x55af47f048f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47efd7f0 for GSocketClientAsyncConnectData 0x55af47f048f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 9 /continue/auth_short_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f11820 and GSocketClientAsyncConnectData 0x55af47f05e60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f07370 for GSocketClientAsyncConnectData 0x55af47f05e60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f11520 and GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0ba70 for GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /continue/auth_long_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f121e0 and GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0c0c0 for GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0e590 and GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef60e0 for GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /continue/auth_short_expect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f850 and GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f07030 for GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f550 and GSocketClientAsyncConnectData 0x55af47f061d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0a2a0 for GSocketClientAsyncConnectData 0x55af47f061d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 12 /continue/auth_long_expect_pass
# End of continue tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/continue/unauth_short_noexpect_nopass` | Send a short body without 100-continue to an open endpoint | PASS |
| `/continue/unauth_long_noexpect_nopass` | Send a long body without 100-continue to an open endpoint | PASS |
| `/continue/unauth_short_expect_nopass` | Send a short body with 100-continue to an open endpoint | PASS |
| `/continue/unauth_long_expect_nopass` | Send a long body with 100-continue to an open endpoint | PASS |
| `/continue/auth_short_noexpect_nopass` | Send a short body without 100-continue without credentials | PASS |
| `/continue/auth_long_noexpect_nopass` | Send a long body without 100-continue without credentials | PASS |
| `/continue/auth_short_expect_nopass` | Send a short body with 100-continue without credentials | PASS |
| `/continue/auth_long_expect_nopass` | Send a long body with 100-continue without credentials | PASS |
| `/continue/auth_short_noexpect_pass` | Send a short body without 100-continue with credentials | PASS |
| `/continue/auth_long_noexpect_pass` | Send a long body without 100-continue with credentials | PASS |
| `/continue/auth_short_expect_pass` | Send a short body with 100-continue with credentials | PASS |
| `/continue/auth_long_expect_pass` | Send a long body with 100-continue with credentials | PASS |

## 6. cookies-test · 33 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/cookies-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S72007a0192971c328634a6ee2ee0fc8c
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..33
# Start of cookies tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /cookies/accept-policy
# Bug Reference: https://bugzilla.gnome.org/792130
ok 2 /cookies/accept-policy-subdomains
# Bug Reference: https://bugzilla.gnome.org/678753
ok 3 /cookies/parsing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5638cbdf9bb0 and GSocketClientAsyncConnectData 0x5638cbdd3c40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5638cbdf3330 for GSocketClientAsyncConnectData 0x5638cbdd3c40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /cookies/remove-feature
ok 5 /cookies/secure-cookies
ok 6 /cookies/prefix
ok 7 /cookies/threads
# Start of parsing tests
ok 8 /cookies/parsing/no-path-null-origin
ok 9 /cookies/parsing/max-age-int32-overflow
ok 10 /cookies/parsing/max-age-long-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /cookies/parsing/int32-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/459
ok 12 /cookies/parsing/invalid-timezone
ok 13 /cookies/parsing/equal-nullpath
ok 14 /cookies/parsing/control-characters
ok 15 /cookies/parsing/name-value-max-size
# End of parsing tests
# Start of get-cookies tests
ok 16 /cookies/get-cookies/empty-host
# End of get-cookies tests
# Start of db-jar tests
ok 17 /cookies/db-jar/init-failure
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 18 /cookies/db-jar/persistence
# Start of persistence tests
ok 19 /cookies/db-jar/persistence/max-size-default
# Start of max-size-storage tests
ok 20 /cookies/db-jar/persistence/max-size-storage/0
ok 21 /cookies/db-jar/persistence/max-size-storage/1
ok 22 /cookies/db-jar/persistence/max-size-storage/2
# End of max-size-storage tests
# Start of max-size-storage-at-object-creation tests
ok 23 /cookies/db-jar/persistence/max-size-storage-at-object-creation/0
ok 24 /cookies/db-jar/persistence/max-size-storage-at-object-creation/1
ok 25 /cookies/db-jar/persistence/max-size-storage-at-object-creation/2
# End of max-size-storage-at-object-creation tests
# Start of max-size-values tests
ok 26 /cookies/db-jar/persistence/max-size-values/0
ok 27 /cookies/db-jar/persistence/max-size-values/1
ok 28 /cookies/db-jar/persistence/max-size-values/2
ok 29 /cookies/db-jar/persistence/max-size-values/3
# End of max-size-values tests
# Start of max-size-notify tests
ok 30 /cookies/db-jar/persistence/max-size-notify/0
ok 31 /cookies/db-jar/persistence/max-size-notify/1
ok 32 /cookies/db-jar/persistence/max-size-notify/2
ok 33 /cookies/db-jar/persistence/max-size-notify/3
# End of max-size-notify tests
# End of persistence tests
# End of db-jar tests
# End of cookies tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/cookies/accept-policy` | Apply cookie acceptance rules | PASS |
| `/cookies/accept-policy-subdomains` | Apply rules to subdomains | PASS |
| `/cookies/parsing` | Parse cookie attributes | PASS |
| `/cookies/remove-feature` | Detach cookie handling from a session | PASS |
| `/cookies/secure-cookies` | Restrict secure cookies to secure requests | PASS |
| `/cookies/prefix` | Enforce cookie name prefixes | PASS |
| `/cookies/threads` | Access a cookie jar across threads | PASS |
| `/cookies/parsing/no-path-null-origin` | Parse without a path or origin | PASS |
| `/cookies/parsing/max-age-int32-overflow` | Handle Max-Age beyond the 32-bit range | PASS |
| `/cookies/parsing/max-age-long-overflow` | Handle Max-Age beyond the long integer range | PASS |
| `/cookies/parsing/int32-overflow` | Handle an integer overflow while parsing | PASS |
| `/cookies/parsing/invalid-timezone` | Handle an invalid expiry time zone | PASS |
| `/cookies/parsing/equal-nullpath` | Compare cookies with a missing path | PASS |
| `/cookies/parsing/control-characters` | Handle control characters in cookies | PASS |
| `/cookies/parsing/name-value-max-size` | Enforce the name and value size limit | PASS |
| `/cookies/get-cookies/empty-host` | Look up cookies for an empty host | PASS |
| `/cookies/db-jar/init-failure` | Handle a cookie database startup failure | PASS |
| `/cookies/db-jar/persistence` | Reload saved cookies | PASS |
| `/cookies/db-jar/persistence/max-size-default` | Check the default storage limit | PASS |
| `/cookies/db-jar/persistence/max-size-storage/0` | Check the stored cookie limit (variant 0) | PASS |
| `/cookies/db-jar/persistence/max-size-storage/1` | Check the stored cookie limit (variant 1) | PASS |
| `/cookies/db-jar/persistence/max-size-storage/2` | Check the stored cookie limit (variant 2) | PASS |
| `/cookies/db-jar/persistence/max-size-storage-at-object-creation/0` | Set the storage limit at creation (variant 0) | PASS |
| `/cookies/db-jar/persistence/max-size-storage-at-object-creation/1` | Set the storage limit at creation (variant 1) | PASS |
| `/cookies/db-jar/persistence/max-size-storage-at-object-creation/2` | Set the storage limit at creation (variant 2) | PASS |
| `/cookies/db-jar/persistence/max-size-values/0` | Check allowed size limits (variant 0) | PASS |
| `/cookies/db-jar/persistence/max-size-values/1` | Check allowed size limits (variant 1) | PASS |
| `/cookies/db-jar/persistence/max-size-values/2` | Check allowed size limits (variant 2) | PASS |
| `/cookies/db-jar/persistence/max-size-values/3` | Check allowed size limits (variant 3) | PASS |
| `/cookies/db-jar/persistence/max-size-notify/0` | Check size change notifications (variant 0) | PASS |
| `/cookies/db-jar/persistence/max-size-notify/1` | Check size change notifications (variant 1) | PASS |
| `/cookies/db-jar/persistence/max-size-notify/2` | Check size change notifications (variant 2) | PASS |
| `/cookies/db-jar/persistence/max-size-notify/3` | Check size change notifications (variant 3) | PASS |

## 7. date-test · 87 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/date-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sc50246e89e517ebe26cdc563e8b8bef8
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..87
# Start of date tests
# Start of good tests
ok 1 /date/good/Sat, 06 Nov 2004 08:09:07 GMT
ok 2 /date/good/Sat, 06-Nov-2004 08:09:07 GMT
# End of good tests
# Start of ok tests
ok 3 /date/ok/Sat, 06 Nov 2004 08:09:07 GMT
ok 4 /date/ok/Sat, 6 Nov 2004 08:09:07 GMT
ok 5 /date/ok/Sat,  6 Nov 2004 08:09:07 GMT
ok 6 /date/ok/Sat, 06 Nov 2004 08:09:07
ok 7 /date/ok/06 Nov 2004 08:09:07 GMT
# Bug Reference: https://bugzilla.gnome.org/644048
ok 8 /date/ok/SAT, 06 NOV 2004 08:09:07 +1000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 9 /date/ok/Sat, 06-Nov-2004 08:09:07 -10000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 10 /date/ok/Sat, 06-Nov-2004 08:09:07 +01:30
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /date/ok/Sat, 06-Nov-2004 08:09:07 +0:180
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 12 /date/ok/Sat, 06-Nov-2004 08:09:07 +100:100
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 13 /date/ok/Sat, 06-Nov-2004 08:09:07 Z
ok 14 /date/ok/Saturday, 06-Nov-04 08:09:07 GMT
ok 15 /date/ok/Saturday, 6-Nov-04 08:09:07 GMT
ok 16 /date/ok/Saturday,  6-Nov-04 08:09:07 GMT
ok 17 /date/ok/Saturday, 06-Nov-104 08:09:07 GMT
ok 18 /date/ok/Saturday, 06-Nov-2004 08:09:07 GMT
ok 19 /date/ok/Saturday, 6-Nov-2004 08:09:07 GMT
ok 20 /date/ok/Saturday,  6-Nov-2004 08:09:07 GMT
ok 21 /date/ok/Saturday, 06-Nov-04 08:09:07
ok 22 /date/ok/06-Nov-04 08:09:07 GMT
ok 23 /date/ok/Sat Nov  6 08:09:07 2004
ok 24 /date/ok/Sat Nov 06 08:09:07 2004
ok 25 /date/ok/Sat Nov 6 08:09:07 2004
ok 26 /date/ok/Sat Nov  6 08:09:07 2004 GMT
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 27 /date/ok/Sat Nov 6 08:09:07 2004 NoZone
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 28 /date/ok/Sat Nov 6 08:09:07 2004 UTC
ok 29 /date/ok/Sat, 06-Nov-2004 08:09:07 GMT
ok 30 /date/ok/Sat, 6-Nov-2004 08:09:07 GMT
ok 31 /date/ok/Sat,  6-Nov-2004 08:09:07 GMT
ok 32 /date/ok/Sat, 06-Nov-2004 08:09:07
ok 33 /date/ok/Sat, 06-Nov-04 08:09:07 GMT
ok 34 /date/ok/Sat, 6-Nov-04 08:09:07 GMT
ok 35 /date/ok/Sat,  6-Nov-04 08:09:07 GMT
ok 36 /date/ok/Sat, 06-Nov-104 08:09:07 GMT
ok 37 /date/ok/Sat, 06-Nov-04 08:09:07
ok 38 /date/ok/Sat 06-Nov-2004  08:9:07
ok 39 /date/ok/Saturday, 06-Nov-04 8:9:07 GMT
ok 40 /date/ok/Sat, 06 Nov 2004 08:09:7 GMT
# End of ok tests
# Start of bad tests
ok 41 /date/bad/, 06 Nov 2004 08:09:07 GMT
ok 42 /date/bad/Sat, Nov 2004 08:09:07 GMT
ok 43 /date/bad/Sat, 06 2004 08:09:07 GMT
ok 44 /date/bad/Sat, 06 Nov 08:09:07 GMT
ok 45 /date/bad/Sat, 06 Nov 2004 :09:07 GMT
ok 46 /date/bad/Sat, 06 Nov 2004 09:07 GMT
ok 47 /date/bad/Sat, 06 Nov 2004 08::07 GMT
ok 48 /date/bad/Sat, 06 Nov 2004 08:09: GMT
ok 49 /date/bad/, 06-Nov-04 08:09:07 GMT
ok 50 /date/bad/Saturday, -Nov-04 08:09:07 GMT
ok 51 /date/bad/Saturday, Nov-04 08:09:07 GMT
ok 52 /date/bad/Saturday, 06-04 08:09:07 GMT
ok 53 /date/bad/Saturday, 06--04 08:09:07 GMT
ok 54 /date/bad/Saturday, 06-Nov- 08:09:07 GMT
ok 55 /date/bad/Saturday, 06-Nov 08:09:07 GMT
ok 56 /date/bad/Saturday, 06-Nov-04 :09:07 GMT
ok 57 /date/bad/Saturday, 06-Nov-04 09:07 GMT
ok 58 /date/bad/Saturday, 06-Nov-04 08::07 GMT
ok 59 /date/bad/Saturday, 06-Nov-04 08:09: GMT
ok 60 /date/bad/Nov  6 08:09:07 2004
ok 61 /date/bad/Sat  6 08:09:07 2004
ok 62 /date/bad/Sat Nov 08:09:07 2004
ok 63 /date/bad/Sat Nov  6 :09:07 2004
ok 64 /date/bad/Sat Nov  6 09:07 2004
ok 65 /date/bad/Sat Nov  6 08::07 2004
ok 66 /date/bad/Sat Nov  6 08:09: 2004
ok 67 /date/bad/Sat Nov  6 08:09:07
ok 68 /date/bad/Sat Nov  6 08:09:07 GMT 2004
ok 69 /date/bad/Sat, 00-Nov-2004 08:09:07 GMT
ok 70 /date/bad/Sat, 32-Nov-2004 08:09:07 GMT
ok 71 /date/bad/Sat, 06-Nov-0 08:09:07 GMT
ok 72 /date/bad/Sat, 06-Nov-9999 08:09:07 GMT
ok 73 /date/bad/Sat, 06-Nov-2004 0-1:09:07 GMT
ok 74 /date/bad/(Sat), Nov  6 -1:09:07 2004
ok 75 /date/bad/Sat, 06-Nov-2004 24:09:07 GMT
ok 76 /date/bad/Sat, 06-Nov-2004 08:-1:07 GMT
ok 77 /date/bad/Sat, 06-Nov-2004 08:60:07 GMT
ok 78 /date/bad/Sat, 06-Nov-2004 08:09:-10 GMT
ok 79 /date/bad/Sat, 06-Nov-2004 08:09:60 GMT
ok 80 /date/bad/Sat, 06-Nov-71 08:09:99 UTC
ok 81 /date/bad/Sat, 31-Feb-2004 08:09:07 UTC
# libsoup-DEBUG: Unsupported format passed to soup_date_time_new_from_http_string(): 2004-11-06T08:09:07Z
ok 82 /date/bad/2004-11-06T08:09:07Z
# End of bad tests
# Start of conversions tests
ok 83 /date/conversions/Sat, 06 Nov 2004 08:09:07 GMT
ok 84 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0000
ok 85 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0430
ok 86 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0430
ok 87 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0000
# End of conversions tests
# End of date tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/date/good/Sat, 06 Nov 2004 08:09:07 GMT` | Parse a standard HTTP date | PASS |
| `/date/good/Sat, 06-Nov-2004 08:09:07 GMT` | Parse a standard HTTP date | PASS |
| `/date/ok/Sat, 06 Nov 2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 6 Nov 2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat,  6 Nov 2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06 Nov 2004 08:09:07` | Accept this date format variant | PASS |
| `/date/ok/06 Nov 2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/SAT, 06 NOV 2004 08:09:07 +1000` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 -10000` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 +01:30` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 +0:180` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 +100:100` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 Z` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 06-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 6-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday,  6-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 06-Nov-104 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 06-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 6-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday,  6-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 06-Nov-04 08:09:07` | Accept this date format variant | PASS |
| `/date/ok/06-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov  6 08:09:07 2004` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov 06 08:09:07 2004` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov 6 08:09:07 2004` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov  6 08:09:07 2004 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov 6 08:09:07 2004 NoZone` | Accept this date format variant | PASS |
| `/date/ok/Sat Nov 6 08:09:07 2004 UTC` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 6-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat,  6-Nov-2004 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-2004 08:09:07` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 6-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat,  6-Nov-04 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-104 08:09:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06-Nov-04 08:09:07` | Accept this date format variant | PASS |
| `/date/ok/Sat 06-Nov-2004  08:9:07` | Accept this date format variant | PASS |
| `/date/ok/Saturday, 06-Nov-04 8:9:07 GMT` | Accept this date format variant | PASS |
| `/date/ok/Sat, 06 Nov 2004 08:09:7 GMT` | Accept this date format variant | PASS |
| `/date/bad/, 06 Nov 2004 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, Nov 2004 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 2004 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 Nov 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 Nov 2004 :09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 Nov 2004 09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 Nov 2004 08::07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06 Nov 2004 08:09: GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/, 06-Nov-04 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, -Nov-04 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, Nov-04 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-04 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06--04 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov- 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov-04 :09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov-04 09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov-04 08::07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Saturday, 06-Nov-04 08:09: GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Nov  6 08:09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat  6 08:09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov 08:09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 :09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 08::07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 08:09: 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 08:09:07` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat Nov  6 08:09:07 GMT 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 00-Nov-2004 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 32-Nov-2004 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-0 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-9999 08:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 0-1:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/(Sat), Nov  6 -1:09:07 2004` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 24:09:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 08:-1:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 08:60:07 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 08:09:-10 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-2004 08:09:60 GMT` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 06-Nov-71 08:09:99 UTC` | Reject this invalid HTTP date | PASS |
| `/date/bad/Sat, 31-Feb-2004 08:09:07 UTC` | Reject this invalid HTTP date | PASS |
| `/date/bad/2004-11-06T08:09:07Z` | Reject this invalid HTTP date | PASS |
| `/date/conversions/Sat, 06 Nov 2004 08:09:07 GMT` | Convert the date with its time zone | PASS |
| `/date/conversions/Sat, 6 Nov 2004 08:09:07 +0000` | Convert the date with its time zone | PASS |
| `/date/conversions/Sat, 6 Nov 2004 08:09:07 +0430` | Convert the date with its time zone | PASS |
| `/date/conversions/Sat, 6 Nov 2004 08:09:07 -0430` | Convert the date with its time zone | PASS |
| `/date/conversions/Sat, 6 Nov 2004 08:09:07 -0000` | Convert the date with its time zone | PASS |

## 8. decompressor-test · 8 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S68354dc3acec1c4d96e94551ce767aea
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..8
# Start of brotli tests
ok 1 /brotli/basic
ok 2 /brotli/corrupt
ok 3 /brotli/reset
ok 4 /brotli/truncated
# End of brotli tests
# Start of zstd tests
ok 5 /zstd/basic
ok 6 /zstd/corrupt
ok 7 /zstd/reset
ok 8 /zstd/truncated
# End of zstd tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/brotli/basic` | Decompress a valid Brotli stream | PASS |
| `/brotli/corrupt` | Detect corrupt Brotli data | PASS |
| `/brotli/reset` | Reset the Brotli decoder | PASS |
| `/brotli/truncated` | Handle a truncated Brotli stream | PASS |
| `/zstd/basic` | Decompress a valid Zstandard stream | PASS |
| `/zstd/corrupt` | Detect corrupt Zstandard data | PASS |
| `/zstd/reset` | Reset the Zstandard decoder | PASS |
| `/zstd/truncated` | Handle a truncated Zstandard stream | PASS |

## 9. forms-test · 6 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/forms-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S3a6fdd0fec611416eb9d0e464c58d799
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..6
# Start of forms tests
ok 1 /forms/decode
ok 2 /forms/decodemultipart
# Start of hello tests
ok 3 /forms/hello/curl
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 4 /forms/hello/libsoup
# End of hello tests
# Start of md5 tests
ok 5 /forms/md5/curl
# Bug Reference: https://bugzilla.gnome.org/601640
ok 6 /forms/md5/libsoup
# End of md5 tests
# End of forms tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/forms/decode` | Decode an encoded form | PASS |
| `/forms/decodemultipart` | Decode a multipart form | PASS |
| `/forms/hello/curl` | Submit the greeting form with curl | PASS |
| `/forms/hello/libsoup` | Submit the greeting form with libsoup | PASS |
| `/forms/md5/curl` | Submit the checksum form with curl | PASS |
| `/forms/md5/libsoup` | Submit the checksum form with libsoup | PASS |

## 10. header-parsing-test · 12 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sf0f37c0e51e1244b1c9380ed328f57bb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of header-parsing tests
ok 1 /header-parsing/request
ok 2 /header-parsing/response
ok 3 /header-parsing/qvalue
ok 4 /header-parsing/param-list
# Bug Reference: https://bugzilla.gnome.org/641280
ok 5 /header-parsing/content-disposition
# Bug Reference: https://bugzilla.gnome.org/576760
# Bug Reference: https://bugzilla.gnome.org/577630
ok 6 /header-parsing/content-type
# Bug Reference: https://bugzilla.gnome.org/577728
ok 7 /header-parsing/append-param
ok 8 /header-parsing/bad
ok 9 /header-parsing/case-sensitive
ok 10 /header-parsing/append-duplicate-host
ok 11 /header-parsing/append-duplicate-content-length
ok 12 /header-parsing/content-length
# End of header-parsing tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/header-parsing/request` | Parse request headers | PASS |
| `/header-parsing/response` | Parse response headers | PASS |
| `/header-parsing/qvalue` | Read quality factors | PASS |
| `/header-parsing/param-list` | Split header parameters | PASS |
| `/header-parsing/content-disposition` | Parse Content-Disposition | PASS |
| `/header-parsing/content-type` | Parse Content-Type | PASS |
| `/header-parsing/append-param` | Append a header parameter | PASS |
| `/header-parsing/bad` | Handle malformed headers | PASS |
| `/header-parsing/case-sensitive` | Check case sensitivity | PASS |
| `/header-parsing/append-duplicate-host` | Handle duplicate Host headers | PASS |
| `/header-parsing/append-duplicate-content-length` | Handle duplicate Content-Length headers | PASS |
| `/header-parsing/content-length` | Parse the body length | PASS |

## 11. hsts-db-test · 3 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S41dd79a62ba0aa8372eae00667e369f9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of hsts-db tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts-db/basic
ok 2 /hsts-db/subdomains
ok 3 /hsts-db/large-max-age
# End of hsts-db tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/hsts-db/basic` | Persist an HSTS policy | PASS |
| `/hsts-db/subdomains` | Store a policy covering subdomains | PASS |
| `/hsts-db/large-max-age` | Store a long policy lifetime | PASS |

## 12. hsts-test · 25 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S3b471e06bfbe59f4062257d786ecd538
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..25
# Start of hsts tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts/case-insensitive-header
ok 2 /hsts/basic
ok 3 /hsts/expire
# slow test /hsts/expire executed in 3.01 secs
ok 4 /hsts/delete
ok 5 /hsts/replace
# slow test /hsts/replace executed in 3.01 secs
ok 6 /hsts/update
# slow test /hsts/update executed in 4.02 secs
ok 7 /hsts/set_and_delete
ok 8 /hsts/no_hsts_header
ok 9 /hsts/persistency
ok 10 /hsts/subdomains
ok 11 /hsts/superdomain
ok 12 /hsts/multiple-headers
# slow test /hsts/multiple-headers executed in 2.01 secs
ok 13 /hsts/insecure-sts
ok 14 /hsts/missing-values
ok 15 /hsts/invalid-values
ok 16 /hsts/extra-values
ok 17 /hsts/duplicated-directives
ok 18 /hsts/case-insensitive-directives
ok 19 /hsts/optional-quotations
ok 20 /hsts/ip-address
ok 21 /hsts/utf8-address
ok 22 /hsts/session-policy
ok 23 /hsts/idna-addresses
ok 24 /hsts/get-domains
ok 25 /hsts/get-policies
# End of hsts tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/hsts/case-insensitive-header` | Recognize mixed-case header names | PASS |
| `/hsts/basic` | Enforce HTTPS for a known host | PASS |
| `/hsts/expire` | Expire an old policy | PASS |
| `/hsts/delete` | Delete a policy | PASS |
| `/hsts/replace` | Replace a policy | PASS |
| `/hsts/update` | Refresh a policy | PASS |
| `/hsts/set_and_delete` | Set and then remove a policy | PASS |
| `/hsts/no_hsts_header` | Handle a missing policy header | PASS |
| `/hsts/persistency` | Retain a persistent policy | PASS |
| `/hsts/subdomains` | Apply a policy to subdomains | PASS |
| `/hsts/superdomain` | Check the effect on parent domains | PASS |
| `/hsts/multiple-headers` | Handle multiple policy headers | PASS |
| `/hsts/insecure-sts` | Handle a policy sent over HTTP | PASS |
| `/hsts/missing-values` | Handle missing directive values | PASS |
| `/hsts/invalid-values` | Handle invalid directive values | PASS |
| `/hsts/extra-values` | Handle extra directive values | PASS |
| `/hsts/duplicated-directives` | Handle duplicate directives | PASS |
| `/hsts/case-insensitive-directives` | Recognize mixed-case directives | PASS |
| `/hsts/optional-quotations` | Parse quoted values | PASS |
| `/hsts/ip-address` | Check rules for IP addresses | PASS |
| `/hsts/utf8-address` | Handle a UTF-8 host name | PASS |
| `/hsts/session-policy` | Apply a session policy | PASS |
| `/hsts/idna-addresses` | Handle internationalized domains | PASS |
| `/hsts/get-domains` | List covered domains | PASS |
| `/hsts/get-policies` | List stored policies | PASS |

## 13. http2-body-stream-test · 3 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S892ff06f53b4b149efcaca3be203e423
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of body_stream tests
ok 1 /body_stream/large_data
# slow test /body_stream/large_data executed in 3.65 secs
ok 2 /body_stream/multiple_chunks
ok 3 /body_stream/skip_async
# End of body_stream tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/body_stream/large_data` | Read a large HTTP/2 body | PASS |
| `/body_stream/multiple_chunks` | Read multiple body chunks | PASS |
| `/body_stream/skip_async` | Skip bytes asynchronously | PASS |

## 14. http2-test · 40 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sf2387be349db982a6f856f0fce851f89
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..40
# Start of http2 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541e5ce0 and GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541e1e60 for GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Conn (0) = 0x55f1541e38f0
# Conn (1) = 0x55f1541e38f0
# Conn (2) = 0x55f1541e38f0
# Conn (3) = 0x55f1541e38f0
# Conn (4) = 0x55f1541e38f0
# Conn (5) = 0x55f1541e38f0
# Conn (6) = 0x55f1541e38f0
# Conn (7) = 0x55f1541e38f0
# Conn (8) = 0x55f1541e38f0
# Conn (9) = 0x55f1541e38f0
# Conn (10) = 0x55f1541e38f0
# Conn (11) = 0x55f1541e38f0
# Conn (12) = 0x55f1541e38f0
# Conn (13) = 0x55f1541e38f0
# Conn (14) = 0x55f1541e38f0
# Conn (15) = 0x55f1541e38f0
# Conn (16) = 0x55f1541e38f0
# Conn (17) = 0x55f1541e38f0
# Conn (18) = 0x55f1541e38f0
# Conn (19) = 0x55f1541e38f0
# Conn (20) = 0x55f1541e38f0
# Conn (21) = 0x55f1541e38f0
# Conn (22) = 0x55f1541e38f0
# Conn (23) = 0x55f1541e38f0
# Conn (24) = 0x55f1541e38f0
# Conn (25) = 0x55f1541e38f0
# Conn (26) = 0x55f1541e38f0
# Conn (27) = 0x55f1541e38f0
# Conn (28) = 0x55f1541e38f0
# Conn (29) = 0x55f1541e38f0
# Conn (30) = 0x55f1541e38f0
# Conn (31) = 0x55f1541e38f0
# Conn (32) = 0x55f1541e38f0
# Conn (33) = 0x55f1541e38f0
# Conn (34) = 0x55f1541e38f0
# Conn (35) = 0x55f1541e38f0
# Conn (36) = 0x55f1541e38f0
# Conn (37) = 0x55f1541e38f0
# Conn (38) = 0x55f1541e38f0
# Conn (39) = 0x55f1541e38f0
# Conn (40) = 0x55f1541e38f0
# Conn (41) = 0x55f1541e38f0
# Conn (42) = 0x55f1541e38f0
# Conn (43) = 0x55f1541e38f0
# Conn (44) = 0x55f1541e38f0
# Conn (45) = 0x55f1541e38f0
# Conn (46) = 0x55f1541e38f0
# Conn (47) = 0x55f1541e38f0
# Conn (48) = 0x55f1541e38f0
# Conn (49) = 0x55f1541e38f0
# Conn (50) = 0x55f1541e38f0
# Conn (51) = 0x55f1541e38f0
# Conn (52) = 0x55f1541e38f0
# Conn (53) = 0x55f1541e38f0
# Conn (54) = 0x55f1541e38f0
# Conn (55) = 0x55f1541e38f0
# Conn (56) = 0x55f1541e38f0
# Conn (57) = 0x55f1541e38f0
# Conn (58) = 0x55f1541e38f0
# Conn (59) = 0x55f1541e38f0
# Conn (60) = 0x55f1541e38f0
# Conn (61) = 0x55f1541e38f0
# Conn (62) = 0x55f1541e38f0
# Conn (63) = 0x55f1541e38f0
# Conn (64) = 0x55f1541e38f0
# Conn (65) = 0x55f1541e38f0
# Conn (66) = 0x55f1541e38f0
# Conn (67) = 0x55f1541e38f0
# Conn (68) = 0x55f1541e38f0
# Conn (69) = 0x55f1541e38f0
# Conn (70) = 0x55f1541e38f0
# Conn (71) = 0x55f1541e38f0
# Conn (72) = 0x55f1541e38f0
# Conn (73) = 0x55f1541e38f0
# Conn (74) = 0x55f1541e38f0
# Conn (75) = 0x55f1541e38f0
# Conn (76) = 0x55f1541e38f0
# Conn (77) = 0x55f1541e38f0
# Conn (78) = 0x55f1541e38f0
# Conn (79) = 0x55f1541e38f0
# Conn (80) = 0x55f1541e38f0
# Conn (81) = 0x55f1541e38f0
# Conn (82) = 0x55f1541e38f0
# Conn (83) = 0x55f1541e38f0
# Conn (84) = 0x55f1541e38f0
# Conn (85) = 0x55f1541e38f0
# Conn (86) = 0x55f1541e38f0
# Conn (87) = 0x55f1541e38f0
# Conn (88) = 0x55f1541e38f0
# Conn (89) = 0x55f1541e38f0
# Conn (90) = 0x55f1541e38f0
# Conn (91) = 0x55f1541e38f0
# Conn (92) = 0x55f1541e38f0
# Conn (93) = 0x55f1541e38f0
# Conn (94) = 0x55f1541e38f0
# Conn (95) = 0x55f1541e38f0
# Conn (96) = 0x55f1541e38f0
# Conn (97) = 0x55f1541e38f0
# Conn (98) = 0x55f1541e38f0
# Conn (99) = 0x55f1541e38f0
# Conn (100) = 0x55f1541e38f0
ok 1 /http2/connections
# slow test /http2/connections executed in 2.15 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154192e80 and GSocketClientAsyncConnectData 0x55f1542ada40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154182790 for GSocketClientAsyncConnectData 0x55f1542ada40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541e14a0 and GSocketClientAsyncConnectData 0x7f740c0067b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154193f20 for GSocketClientAsyncConnectData 0x7f740c0067b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /http2/misdirected_request
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154989240 and GSocketClientAsyncConnectData 0x55f154177b70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1549437c0 for GSocketClientAsyncConnectData 0x55f154177b70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /http2/logging
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154903a20 and GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154193b80 for GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /http2/preconnect
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15493df00 and GSocketClientAsyncConnectData 0x55f1541e4dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154910c60 for GSocketClientAsyncConnectData 0x55f1541e4dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 5 /http2/cancellation
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1549494c0 and GSocketClientAsyncConnectData 0x55f154928b10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541e2770 for GSocketClientAsyncConnectData 0x55f154928b10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /http2/cancellation-after-send
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15496ce50 and GSocketClientAsyncConnectData 0x55f1549443c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154193b80 for GSocketClientAsyncConnectData 0x55f1549443c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 7 /http2/invalid-header
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154934fd0 and GSocketClientAsyncConnectData 0x55f1549167e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15425ed10 for GSocketClientAsyncConnectData 0x55f1549167e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 8 /http2/timeout
# slow test /http2/timeout executed in 2.02 secs
ok 9 /http2/connection-closed
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15493fb30 and GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1549041d0 for GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /http2/broken-pseudo-header
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154989780 and GSocketClientAsyncConnectData 0x55f154918800
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154935270 for GSocketClientAsyncConnectData 0x55f154918800
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /http2/server-disconnect-on-got-headers
# Start of basic tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154988b50 and GSocketClientAsyncConnectData 0x55f15418ddc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154935270 for GSocketClientAsyncConnectData 0x55f15418ddc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 12 /http2/basic/async
ok 13 /http2/basic/sync
# End of basic tests
# Start of no_content tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541882e0 and GSocketClientAsyncConnectData 0x55f154194410
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154185140 for GSocketClientAsyncConnectData 0x55f154194410
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /http2/no_content/async
# End of no_content tests
# Start of large tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154928f40 and GSocketClientAsyncConnectData 0x55f15425c8d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1549350f0 for GSocketClientAsyncConnectData 0x55f15425c8d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /http2/large/async
ok 16 /http2/large/sync
# End of large tests
# Start of multiplexing tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154988340 and GSocketClientAsyncConnectData 0x55f1549443c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1549620b0 for GSocketClientAsyncConnectData 0x55f1549443c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /http2/multiplexing/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15493fd70 and GSocketClientAsyncConnectData 0x55f154918800
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1549041d0 for GSocketClientAsyncConnectData 0x55f154918800
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /http2/multiplexing/sync
# End of multiplexing tests
# Start of post tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1549899c0 and GSocketClientAsyncConnectData 0x55f15425c8d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154935270 for GSocketClientAsyncConnectData 0x55f15425c8d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /http2/post/async
ok 20 /http2/post/sync
# Start of large tests
ok 21 /http2/post/large/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154988280 and GSocketClientAsyncConnectData 0x55f154916530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154922ba0 for GSocketClientAsyncConnectData 0x55f154916530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /http2/post/large/async
# End of large tests
# Start of blocked tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154928e80 and GSocketClientAsyncConnectData 0x55f154939490
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154910c60 for GSocketClientAsyncConnectData 0x55f154939490
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /http2/post/blocked/async
# End of blocked tests
# Start of file tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154961c90 and GSocketClientAsyncConnectData 0x55f1548fec30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154192fa0 for GSocketClientAsyncConnectData 0x55f1548fec30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 24 /http2/post/file/async
# End of file tests
# End of post tests
# Start of paused tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154928700 and GSocketClientAsyncConnectData 0x55f1541938b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15498f890 for GSocketClientAsyncConnectData 0x55f1541938b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Authenticate request
# Authenticating
ok 25 /http2/paused/async
# slow test /http2/paused/async executed in 0.52 secs
# End of paused tests
# Start of flow-control tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15493fbf0 and GSocketClientAsyncConnectData 0x55f154949730
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154188220 for GSocketClientAsyncConnectData 0x55f154949730
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 26 /http2/flow-control/buffer-size
# slow test /http2/flow-control/buffer-size executed in 0.69 secs
# Start of large tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1549003a0 and GSocketClientAsyncConnectData 0x55f154194090
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154905ff0 for GSocketClientAsyncConnectData 0x55f154194090
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 27 /http2/flow-control/large/async
ok 28 /http2/flow-control/large/sync
# End of large tests
# Start of multiplex tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f15426b8e0 and GSocketClientAsyncConnectData 0x55f1541e5ca0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f154935270 for GSocketClientAsyncConnectData 0x55f1541e5ca0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 29 /http2/flow-control/multiplex/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f154980ca0 and GSocketClientAsyncConnectData 0x55f154916530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15426b820 for GSocketClientAsyncConnectData 0x55f154916530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 30 /http2/flow-control/multiplex/sync
# End of multiplex tests
# End of flow-control tests
# Start of metrics tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541d1570 and GSocketClientAsyncConnectData 0x55f15492f490
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15490c020 for GSocketClientAsyncConnectData 0x55f15492f490
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 31 /http2/metrics/size
ok 32 /http2/metrics/time
# End of metrics tests
# Start of invalid-header-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541d52b0 and GSocketClientAsyncConnectData 0x55f1541a4670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15492bb60 for GSocketClientAsyncConnectData 0x55f1541a4670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 33 /http2/invalid-header-received/async
ok 34 /http2/invalid-header-received/sync
# End of invalid-header-received tests
# Start of invalid-header-rfc9113-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c8b70 and GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541a9a80 for GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 35 /http2/invalid-header-rfc9113-received/async
ok 36 /http2/invalid-header-rfc9113-received/sync
# End of invalid-header-rfc9113-received tests
# Start of sniffer tests
# Start of with-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541a3380 and GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541c3d10 for GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 37 /http2/sniffer/with-sniffer/async
ok 38 /http2/sniffer/with-sniffer/sync
# End of with-sniffer tests
# Start of no-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c5e20 and GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541d44d0 for GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 39 /http2/sniffer/no-sniffer/async
ok 40 /http2/sniffer/no-sniffer/sync
# End of no-sniffer tests
# End of sniffer tests
# End of http2 tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/http2/connections` | Manage HTTP/2 connections | PASS |
| `/http2/misdirected_request` | Handle a misdirected request | PASS |
| `/http2/logging` | Log HTTP/2 messages | PASS |
| `/http2/preconnect` | Open a connection in advance | PASS |
| `/http2/cancellation` | Cancel a request | PASS |
| `/http2/cancellation-after-send` | Cancel after sending | PASS |
| `/http2/invalid-header` | Handle an invalid header | PASS |
| `/http2/timeout` | Enforce request timeouts | PASS |
| `/http2/connection-closed` | Handle a closed connection | PASS |
| `/http2/broken-pseudo-header` | Handle malformed pseudo-headers | PASS |
| `/http2/server-disconnect-on-got-headers` | Handle disconnect after headers | PASS |
| `/http2/basic/async` | Send an asynchronous request | PASS |
| `/http2/basic/sync` | Send a synchronous request | PASS |
| `/http2/no_content/async` | Handle an empty response asynchronously | PASS |
| `/http2/large/async` | Read a large response asynchronously | PASS |
| `/http2/large/sync` | Read a large response synchronously | PASS |
| `/http2/multiplexing/async` | Multiplex asynchronous requests | PASS |
| `/http2/multiplexing/sync` | Multiplex synchronous requests | PASS |
| `/http2/post/async` | Post data asynchronously | PASS |
| `/http2/post/sync` | Post data synchronously | PASS |
| `/http2/post/large/sync` | Post a large body synchronously | PASS |
| `/http2/post/large/async` | Post a large body asynchronously | PASS |
| `/http2/post/blocked/async` | Handle a blocked upload | PASS |
| `/http2/post/file/async` | Upload a file asynchronously | PASS |
| `/http2/paused/async` | Pause asynchronous I/O | PASS |
| `/http2/flow-control/buffer-size` | Check flow-control buffer sizing | PASS |
| `/http2/flow-control/large/async` | Apply flow control to a large asynchronous transfer | PASS |
| `/http2/flow-control/large/sync` | Apply flow control to a large synchronous transfer | PASS |
| `/http2/flow-control/multiplex/async` | Control multiple asynchronous streams | PASS |
| `/http2/flow-control/multiplex/sync` | Control multiple synchronous streams | PASS |
| `/http2/metrics/size` | Measure transfer sizes | PASS |
| `/http2/metrics/time` | Measure transfer timing | PASS |
| `/http2/invalid-header-received/async` | Handle invalid headers asynchronously | PASS |
| `/http2/invalid-header-received/sync` | Handle invalid headers synchronously | PASS |
| `/http2/invalid-header-rfc9113-received/async` | Check RFC 9113 headers asynchronously | PASS |
| `/http2/invalid-header-rfc9113-received/sync` | Check RFC 9113 headers synchronously | PASS |
| `/http2/sniffer/with-sniffer/async` | Detect content type asynchronously | PASS |
| `/http2/sniffer/with-sniffer/sync` | Detect content type synchronously | PASS |
| `/http2/sniffer/no-sniffer/async` | Read asynchronously with detection disabled | PASS |
| `/http2/sniffer/no-sniffer/sync` | Read synchronously with detection disabled | PASS |

## 15. logger-test · 7 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/logger-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S5bc44ffcc48006aec0f860ff9e8f3afb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of logger tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /logger/minimal
ok 2 /logger/headers
ok 3 /logger/body
ok 4 /logger/filters
ok 5 /logger/cookies
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x558bebce42e0 and GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558bebcca2e0 for GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /logger/preconnect
ok 7 /logger/long-invalid-body-length
# slow test /logger/long-invalid-body-length executed in 84.96 secs
# End of logger tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/logger/minimal` | Log a minimal request | PASS |
| `/logger/headers` | Log HTTP headers | PASS |
| `/logger/body` | Log body data | PASS |
| `/logger/filters` | Apply log filters | PASS |
| `/logger/cookies` | Handle cookies in log output | PASS |
| `/logger/preconnect` | Log a preconnection | PASS |
| `/logger/long-invalid-body-length` | Handle a large invalid body length | PASS |

## 16. misc-test · 19 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/misc-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sbb490280ae73ba0bf2e309dc98185054
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..19
# Start of misc tests
# Bug Reference: https://bugzilla.gnome.org/792173
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /misc/bigheader
# Bug Reference: https://bugzilla.gnome.org/539803
ok 2 /misc/host
# Bug Reference: https://bugzilla.gnome.org/559054
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd037d0 and GSocketClientAsyncConnectData 0x55650cca25d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccfa330 for GSocketClientAsyncConnectData 0x55650cca25d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /misc/msg-reuse
# Bug Reference: https://bugzilla.gnome.org/602547
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
ok 4 /misc/accept-language
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd071b0 and GSocketClientAsyncConnectData 0x55650cd06500
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccff980 for GSocketClientAsyncConnectData 0x55650cd06500
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd016d0 and GSocketClientAsyncConnectData 0x55650cca5440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cc9c810 for GSocketClientAsyncConnectData 0x55650cca5440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 5 /misc/cancel-after-send-request
ok 6 /misc/msg-flags
ok 7 /misc/connection-id
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca6cc0 and GSocketClientAsyncConnectData 0x55650cd03be0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cca34c0 for GSocketClientAsyncConnectData 0x55650cd03be0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca69c0 and GSocketClientAsyncConnectData 0x55650cd04570
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccaa230 for GSocketClientAsyncConnectData 0x55650cd04570
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 8 /misc/remote-address
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd083b0 and GSocketClientAsyncConnectData 0x55650cc99450
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cca51c0 for GSocketClientAsyncConnectData 0x55650cc99450
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd05530 and GSocketClientAsyncConnectData 0x55650cd07680
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cca51c0 for GSocketClientAsyncConnectData 0x55650cd07680
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 9 /misc/new-request-on-redirect
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd08ef0 and GSocketClientAsyncConnectData 0x55650cc9bfc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccff980 for GSocketClientAsyncConnectData 0x55650cc9bfc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd08d70 and GSocketClientAsyncConnectData 0x55650cd039a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd03420 for GSocketClientAsyncConnectData 0x55650cd039a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /misc/new-request-on-conflict
ok 11 /misc/invalid-utf8-headers
ok 12 /misc/io-pollable
# Start of callback-unref tests
# Bug Reference: https://bugzilla.gnome.org/533473
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd06c80 and GSocketClientAsyncConnectData 0x55650cca6c10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd04200 for GSocketClientAsyncConnectData 0x55650cca6c10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Connection attempt failed: Connection refused
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration completed (out of addresses)
# GLib-GIO-DEBUG: GSocketClient: Address enumeration failed: (null)
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Could not connect to 127.0.0.1: Connection refused
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca46c0 and GSocketClientAsyncConnectData 0x55650cd00130
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd08fe0 for GSocketClientAsyncConnectData 0x55650cd00130
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Connection attempt failed: Connection refused
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration completed (out of addresses)
# GLib-GIO-DEBUG: GSocketClient: Address enumeration failed: (null)
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Could not connect to 127.0.0.1: Connection refused
ok 13 /misc/callback-unref/msg
# End of callback-unref tests
# Start of early-abort tests
# Bug Reference: https://bugzilla.gnome.org/596074
# Bug Reference: https://bugzilla.gnome.org/618641
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09b50 and GSocketClientAsyncConnectData 0x55650cc91960
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca4300 and GSocketClientAsyncConnectData 0x55650cd07680
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
# Bug Reference: https://bugzilla.gnome.org/668098
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca6b00 and GSocketClientAsyncConnectData 0x55650cca9e70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd07800 for GSocketClientAsyncConnectData 0x55650cca9e70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /misc/early-abort/msg
# End of early-abort tests
# Start of cancel-while-reading tests
# Bug Reference: https://bugzilla.gnome.org/637741
# Bug Reference: https://bugzilla.gnome.org/676038
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd00b90 and GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd076f0 for GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /misc/cancel-while-reading/msg
# Start of req tests
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09ca0 and GSocketClientAsyncConnectData 0x55650cc9bfc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 16 /misc/cancel-while-reading/req/immediate
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca6a50 and GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd09880 for GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /misc/cancel-while-reading/req/delayed
# Bug Reference: https://bugzilla.gnome.org/637039
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09d60 and GSocketClientAsyncConnectData 0x55650cca9e70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 18 /misc/cancel-while-reading/req/preemptive
# End of req tests
# End of cancel-while-reading tests
# Start of response tests
# Start of informational tests
ok 19 /misc/response/informational/content-length
# End of informational tests
# End of response tests
# End of misc tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/misc/bigheader` | Read a large header | PASS |
| `/misc/host` | Handle the Host header | PASS |
| `/misc/msg-reuse` | Reuse a message | PASS |
| `/misc/accept-language` | Set the preferred language | PASS |
| `/misc/cancel-after-send-request` | Cancel after sending a request | PASS |
| `/misc/msg-flags` | Check message flags | PASS |
| `/misc/connection-id` | Identify the connection | PASS |
| `/misc/remote-address` | Report the remote address | PASS |
| `/misc/new-request-on-redirect` | Create a new request on redirect | PASS |
| `/misc/new-request-on-conflict` | Create a new request on conflict | PASS |
| `/misc/invalid-utf8-headers` | Handle non-UTF-8 headers | PASS |
| `/misc/io-pollable` | Poll the I/O stream | PASS |
| `/misc/callback-unref/msg` | Release a message in a callback | PASS |
| `/misc/early-abort/msg` | Abort a message early | PASS |
| `/misc/cancel-while-reading/msg` | Cancel a message during a read | PASS |
| `/misc/cancel-while-reading/req/immediate` | Cancel a request immediately during a read | PASS |
| `/misc/cancel-while-reading/req/delayed` | Delay cancellation during a read | PASS |
| `/misc/cancel-while-reading/req/preemptive` | Cancel a request preemptively | PASS |
| `/misc/response/informational/content-length` | Handle Content-Length in an informational response | PASS |

## 17. multipart-test · 9 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/multipart-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S259bd7c82821178fda7ff8602ace63c4
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..9
# Start of multipart tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d120 and GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558688245790 for GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /multipart/no
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823ca60 and GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824abd0 for GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multipart/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d660 and GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5586882494b0 for GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multipart/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d5a0 and GSocketClientAsyncConnectData 0x7f3f4c002ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824ab70 for GSocketClientAsyncConnectData 0x7f3f4c002ed0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /multipart/async-small-reads
ok 5 /multipart/bounds-good
ok 6 /multipart/bounds-bad
ok 7 /multipart/bounds-bad-2
ok 8 /multipart/bounds-bad-3
ok 9 /multipart/too-large
# End of multipart tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/multipart/no` | Handle a non-multipart response | PASS |
| `/multipart/sync` | Read parts synchronously | PASS |
| `/multipart/async` | Read parts asynchronously | PASS |
| `/multipart/async-small-reads` | Read small chunks asynchronously | PASS |
| `/multipart/bounds-good` | Recognize valid boundaries | PASS |
| `/multipart/bounds-bad` | Handle an invalid boundary | PASS |
| `/multipart/bounds-bad-2` | Handle a second invalid boundary form | PASS |
| `/multipart/bounds-bad-3` | Handle a third invalid boundary form | PASS |
| `/multipart/too-large` | Check multipart size limits | PASS |

## 18. multithread-test · 21 cases · 8 passed, 13 skipped

```sh
/usr/libexec/installed-tests/libsoup-3.0/multithread-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S1186f671abda013a5632a0b5d2398ae2
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..21
# Start of multithread tests
ok 1 /multithread/no-main-context # SKIP apache is not available
# Start of basic tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ecdd00 and GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7ff4800035b0 and GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed7410 for GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7ff480004680 for GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multithread/basic/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ede1a0 and GSocketClientAsyncConnectData 0x557838ed79d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed8310 for GSocketClientAsyncConnectData 0x557838ed79d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multithread/basic/sync
# End of basic tests
# Start of basic-ssl tests
ok 4 /multithread/basic-ssl/async # SKIP apache is not available
ok 5 /multithread/basic-ssl/sync # SKIP apache is not available
# End of basic-ssl tests
# Start of basic-proxy tests
ok 6 /multithread/basic-proxy/async # SKIP apache is not available
ok 7 /multithread/basic-proxy/sync # SKIP apache is not available
# End of basic-proxy tests
# Start of basic-no-main-thread tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7ff474001520 and GSocketClientAsyncConnectData 0x557838ec2af0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7ff474002260 for GSocketClientAsyncConnectData 0x557838ec2af0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7ff4780015e0 and GSocketClientAsyncConnectData 0x7ff478000ef0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7ff478001ef0 for GSocketClientAsyncConnectData 0x7ff478000ef0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 8 /multithread/basic-no-main-thread/async
ok 9 /multithread/basic-no-main-thread/sync
# End of basic-no-main-thread tests
# Start of basic-ssl-proxy tests
ok 10 /multithread/basic-ssl-proxy/async # SKIP apache is not available
ok 11 /multithread/basic-ssl-proxy/sync # SKIP apache is not available
# End of basic-ssl-proxy tests
# Start of basic-http2 tests
ok 12 /multithread/basic-http2/async # SKIP apache is not available
ok 13 /multithread/basic-http2/sync # SKIP apache is not available
# End of basic-http2 tests
# Start of basic-no-main-thread-http2 tests
ok 14 /multithread/basic-no-main-thread-http2/async # SKIP apache is not available
ok 15 /multithread/basic-no-main-thread-http2/sync # SKIP apache is not available
# End of basic-no-main-thread-http2 tests
# Start of basic-max-conns tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec8740 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1c20 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /multithread/basic-max-conns/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee0d00 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1b30 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /multithread/basic-max-conns/sync
# End of basic-max-conns tests
# Start of connections tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec4200 and GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed1850 for GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /multithread/connections/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee66b0 and GSocketClientAsyncConnectData 0x557838ece3c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ee6650 for GSocketClientAsyncConnectData 0x557838ece3c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /multithread/connections/sync
# End of connections tests
# Start of connections-http2 tests
ok 20 /multithread/connections-http2/async # SKIP apache is not available
ok 21 /multithread/connections-http2/sync # SKIP apache is not available
# End of connections-http2 tests
# End of multithread tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/multithread/no-main-context` | Run without a main context | **SKIP** · Apache unavailable |
| `/multithread/basic/async` | Test an HTTP request asynchronously | PASS |
| `/multithread/basic/sync` | Test an HTTP request synchronously | PASS |
| `/multithread/basic-ssl/async` | Test a TLS request asynchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-ssl/sync` | Test a TLS request synchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-proxy/async` | Test a proxied request asynchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-proxy/sync` | Test a proxied request synchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-no-main-thread/async` | Test a request without the main thread asynchronously | PASS |
| `/multithread/basic-no-main-thread/sync` | Test a request without the main thread synchronously | PASS |
| `/multithread/basic-ssl-proxy/async` | Test a proxied TLS request asynchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-ssl-proxy/sync` | Test a proxied TLS request synchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-http2/async` | Test an HTTP/2 request asynchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-http2/sync` | Test an HTTP/2 request synchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-no-main-thread-http2/async` | Test HTTP/2 without the main thread asynchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-no-main-thread-http2/sync` | Test HTTP/2 without the main thread synchronously | **SKIP** · Apache unavailable |
| `/multithread/basic-max-conns/async` | Test connection limits asynchronously | PASS |
| `/multithread/basic-max-conns/sync` | Test connection limits synchronously | PASS |
| `/multithread/connections/async` | Test connection handling asynchronously | PASS |
| `/multithread/connections/sync` | Test connection handling synchronously | PASS |
| `/multithread/connections-http2/async` | Test HTTP/2 connection handling asynchronously | **SKIP** · Apache unavailable |
| `/multithread/connections-http2/sync` | Test HTTP/2 connection handling synchronously | **SKIP** · Apache unavailable |

## 19. no-ssl-test · 1 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S83710c7dcbb915b8c8d8ba4ab491cf87
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyTlsBackend) for ‘gio-tls-backend’
1..1
# Start of no-ssl tests
# Bug Reference: https://bugzilla.gnome.org/700518
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /no-ssl/request-error
# End of no-ssl tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/no-ssl/request-error` | Report the request error when TLS is unavailable | PASS |

## 20. ntlm-test · 22 cases · 14 passed, 8 skipped

```sh
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sfa44fa10dcb8a15bf51b633a9b830dce
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..22
# Start of ntlm tests
# Bug Reference: https://bugzilla.gnome.org/693222
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /ntlm/retry
ok 2 /ntlm/long-password
# Start of builtin tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 3 /ntlm/builtin/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 4 /ntlm/builtin/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 5 /ntlm/builtin/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 6 /ntlm/builtin/basic
# End of builtin tests
# Start of winbind tests
ok 7 /ntlm/winbind/none # SKIP /usr/bin/ntlm_auth is not available
ok 8 /ntlm/winbind/alice # SKIP /usr/bin/ntlm_auth is not available
ok 9 /ntlm/winbind/bob # SKIP /usr/bin/ntlm_auth is not available
ok 10 /ntlm/winbind/basic # SKIP /usr/bin/ntlm_auth is not available
# End of winbind tests
# Start of fallback tests
ok 11 /ntlm/fallback/none # SKIP /usr/bin/ntlm_auth is not available
ok 12 /ntlm/fallback/alice # SKIP /usr/bin/ntlm_auth is not available
ok 13 /ntlm/fallback/bob # SKIP /usr/bin/ntlm_auth is not available
ok 14 /ntlm/fallback/basic # SKIP /usr/bin/ntlm_auth is not available
# End of fallback tests
# Start of ssp tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 15 /ntlm/ssp/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 16 /ntlm/ssp/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 17 /ntlm/ssp/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 18 /ntlm/ssp/basic
# End of ssp tests
# Start of v2 tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 19 /ntlm/v2/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 20 /ntlm/v2/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 21 /ntlm/v2/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 22 /ntlm/v2/basic
# End of v2 tests
# End of ntlm tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/ntlm/retry` | Retry NTLM authentication | PASS |
| `/ntlm/long-password` | Handle a long password | PASS |
| `/ntlm/builtin/none` | Test built-in NTLM without credentials | PASS |
| `/ntlm/builtin/alice` | Test built-in NTLM as Alice | PASS |
| `/ntlm/builtin/bob` | Test built-in NTLM as Bob | PASS |
| `/ntlm/builtin/basic` | Test built-in NTLM with Basic authentication | PASS |
| `/ntlm/winbind/none` | Test Winbind without credentials | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/winbind/alice` | Test Winbind as Alice | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/winbind/bob` | Test Winbind as Bob | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/winbind/basic` | Test Winbind with Basic authentication | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/fallback/none` | Test authentication fallback without credentials | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/fallback/alice` | Test authentication fallback as Alice | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/fallback/bob` | Test authentication fallback as Bob | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/fallback/basic` | Test authentication fallback with Basic authentication | **SKIP** · `ntlm_auth` unavailable |
| `/ntlm/ssp/none` | Test NTLMSSP without credentials | PASS |
| `/ntlm/ssp/alice` | Test NTLMSSP as Alice | PASS |
| `/ntlm/ssp/bob` | Test NTLMSSP as Bob | PASS |
| `/ntlm/ssp/basic` | Test NTLMSSP with Basic authentication | PASS |
| `/ntlm/v2/none` | Test NTLMv2 without credentials | PASS |
| `/ntlm/v2/alice` | Test NTLMv2 as Alice | PASS |
| `/ntlm/v2/bob` | Test NTLMv2 as Bob | PASS |
| `/ntlm/v2/basic` | Test NTLMv2 with Basic authentication | PASS |

## 21. range-test · 1 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/range-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sd1ee5befacba199ced6c2a6fcffd1f55
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of ranges tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b6944a1960 and GSocketClientAsyncConnectData 0x55b6944b2940
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b6944b70b0 for GSocketClientAsyncConnectData 0x55b6944b2940
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /ranges/libsoup
# End of ranges tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/ranges/libsoup` | Request a byte range with libsoup | PASS |

## 22. redirect-test · 29 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/redirect-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S2e431d54bbbcdb523ac729bbd6710934
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of redirect tests
# Start of msg tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6774d0 and GSocketClientAsyncConnectData 0x56129e67ba10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e680110 for GSocketClientAsyncConnectData 0x56129e67ba10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /redirect/msg/0-GET-301
ok 2 /redirect/msg/1-GET-302
ok 3 /redirect/msg/2-GET-303
ok 4 /redirect/msg/3-GET-307
ok 5 /redirect/msg/4-GET-308
# Bug Reference: https://bugzilla.gnome.org/551190
ok 6 /redirect/msg/5-HEAD-301
# Bug Reference: https://bugzilla.gnome.org/551190
ok 7 /redirect/msg/6-HEAD-302
# Bug Reference: https://bugzilla.gnome.org/600830
ok 8 /redirect/msg/7-HEAD-303
# Bug Reference: https://bugzilla.gnome.org/551190
ok 9 /redirect/msg/8-HEAD-307
# Bug Reference: https://bugzilla.gnome.org/551190
ok 10 /redirect/msg/9-HEAD-308
ok 11 /redirect/msg/10-GET-300
ok 12 /redirect/msg/11-GET-304
ok 13 /redirect/msg/12-GET-305
ok 14 /redirect/msg/13-GET-306
# Bug Reference: https://bugzilla.gnome.org/551190
ok 15 /redirect/msg/14-HEAD-300
# Bug Reference: https://bugzilla.gnome.org/551190
ok 16 /redirect/msg/15-HEAD-304
# Bug Reference: https://bugzilla.gnome.org/551190
ok 17 /redirect/msg/16-HEAD-305
# Bug Reference: https://bugzilla.gnome.org/551190
ok 18 /redirect/msg/17-HEAD-306
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6777d0 and GSocketClientAsyncConnectData 0x56129e62c270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e678a10 for GSocketClientAsyncConnectData 0x56129e62c270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /redirect/msg/18-GET-301
# Bug Reference: https://bugzilla.gnome.org/551190
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676990 and GSocketClientAsyncConnectData 0x56129e677a10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e67b390 for GSocketClientAsyncConnectData 0x56129e677a10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 20 /redirect/msg/19-HEAD-301
# Bug Reference: https://bugzilla.gnome.org/586692
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e677590 and GSocketClientAsyncConnectData 0x56129e67b880
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e679080 for GSocketClientAsyncConnectData 0x56129e67b880
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 21 /redirect/msg/20-POST-301
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e67b390 for GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /redirect/msg/21-POST-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e677110 and GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e678f60 for GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /redirect/msg/22-POST-303
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e62c100 for GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 24 /redirect/msg/23-POST-307
# Bug Reference: https://bugzilla.gnome.org/566530
ok 25 /redirect/msg/24-GET-302
# Bug Reference: https://bugzilla.gnome.org/528882
ok 26 /redirect/msg/25-GET-302
ok 27 /redirect/msg/26-GET-302
# Bug Reference: https://bugzilla.gnome.org/604383
ok 28 /redirect/msg/27-GET-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6768d0 and GSocketClientAsyncConnectData 0x56129e682540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e684d50 for GSocketClientAsyncConnectData 0x56129e682540
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 29 /redirect/msg/28-GET-302
# End of msg tests
# End of redirect tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/redirect/msg/0-GET-301` | Check how GET handles HTTP 301 | PASS |
| `/redirect/msg/1-GET-302` | Check how GET handles HTTP 302 | PASS |
| `/redirect/msg/2-GET-303` | Check how GET handles HTTP 303 | PASS |
| `/redirect/msg/3-GET-307` | Check how GET handles HTTP 307 | PASS |
| `/redirect/msg/4-GET-308` | Check how GET handles HTTP 308 | PASS |
| `/redirect/msg/5-HEAD-301` | Check how HEAD handles HTTP 301 | PASS |
| `/redirect/msg/6-HEAD-302` | Check how HEAD handles HTTP 302 | PASS |
| `/redirect/msg/7-HEAD-303` | Check how HEAD handles HTTP 303 | PASS |
| `/redirect/msg/8-HEAD-307` | Check how HEAD handles HTTP 307 | PASS |
| `/redirect/msg/9-HEAD-308` | Check how HEAD handles HTTP 308 | PASS |
| `/redirect/msg/10-GET-300` | Check how GET handles HTTP 300 | PASS |
| `/redirect/msg/11-GET-304` | Check how GET handles HTTP 304 | PASS |
| `/redirect/msg/12-GET-305` | Check how GET handles HTTP 305 | PASS |
| `/redirect/msg/13-GET-306` | Check how GET handles HTTP 306 | PASS |
| `/redirect/msg/14-HEAD-300` | Check how HEAD handles HTTP 300 | PASS |
| `/redirect/msg/15-HEAD-304` | Check how HEAD handles HTTP 304 | PASS |
| `/redirect/msg/16-HEAD-305` | Check how HEAD handles HTTP 305 | PASS |
| `/redirect/msg/17-HEAD-306` | Check how HEAD handles HTTP 306 | PASS |
| `/redirect/msg/18-GET-301` | Check how GET handles HTTP 301 | PASS |
| `/redirect/msg/19-HEAD-301` | Check how HEAD handles HTTP 301 | PASS |
| `/redirect/msg/20-POST-301` | Check how POST handles HTTP 301 | PASS |
| `/redirect/msg/21-POST-302` | Check how POST handles HTTP 302 | PASS |
| `/redirect/msg/22-POST-303` | Check how POST handles HTTP 303 | PASS |
| `/redirect/msg/23-POST-307` | Check how POST handles HTTP 307 | PASS |
| `/redirect/msg/24-GET-302` | Check how GET handles HTTP 302 | PASS |
| `/redirect/msg/25-GET-302` | Check how GET handles HTTP 302 | PASS |
| `/redirect/msg/26-GET-302` | Check how GET handles HTTP 302 | PASS |
| `/redirect/msg/27-GET-302` | Check how GET handles HTTP 302 | PASS |
| `/redirect/msg/28-GET-302` | Check how GET handles HTTP 302 | PASS |

## 23. request-body-test · 18 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/request-body-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S1c415625cdb45e6b59d90ffd0275783f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..18
# Start of request-body tests
# Start of sync tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /request-body/sync/stream
ok 2 /request-body/sync/bytes
ok 3 /request-body/sync/restart-stream
ok 4 /request-body/sync/restart-bytes
ok 5 /request-body/sync/large
ok 6 /request-body/sync/empty
ok 7 /request-body/sync/no-content-type-stream
ok 8 /request-body/sync/no-content-type-bytes
ok 9 /request-body/sync/null
# End of sync tests
# Start of async tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5571149270f0 and GSocketClientAsyncConnectData 0x5571149326e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557114930440 for GSocketClientAsyncConnectData 0x5571149326e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /request-body/async/stream
ok 11 /request-body/async/bytes
ok 12 /request-body/async/restart-stream
ok 13 /request-body/async/restart-bytes
ok 14 /request-body/async/large
ok 15 /request-body/async/empty
ok 16 /request-body/async/no-content-type-stream
ok 17 /request-body/async/no-content-type-bytes
ok 18 /request-body/async/null
# End of async tests
# End of request-body tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/request-body/sync/stream` | Send a body stream synchronously | PASS |
| `/request-body/sync/bytes` | Send a byte buffer synchronously | PASS |
| `/request-body/sync/restart-stream` | Restart a streamed upload synchronously | PASS |
| `/request-body/sync/restart-bytes` | Restart a byte upload synchronously | PASS |
| `/request-body/sync/large` | Send a large body synchronously | PASS |
| `/request-body/sync/empty` | Send an empty body synchronously | PASS |
| `/request-body/sync/no-content-type-stream` | Stream without a content type synchronously | PASS |
| `/request-body/sync/no-content-type-bytes` | Send bytes without a content type synchronously | PASS |
| `/request-body/sync/null` | Send a null body synchronously | PASS |
| `/request-body/async/stream` | Send a body stream asynchronously | PASS |
| `/request-body/async/bytes` | Send a byte buffer asynchronously | PASS |
| `/request-body/async/restart-stream` | Restart a streamed upload asynchronously | PASS |
| `/request-body/async/restart-bytes` | Restart a byte upload asynchronously | PASS |
| `/request-body/async/large` | Send a large body asynchronously | PASS |
| `/request-body/async/empty` | Send an empty body asynchronously | PASS |
| `/request-body/async/no-content-type-stream` | Stream without a content type asynchronously | PASS |
| `/request-body/async/no-content-type-bytes` | Send bytes without a content type asynchronously | PASS |
| `/request-body/async/null` | Send a null body asynchronously | PASS |

## 24. samesite-test · 16 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/samesite-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sab0021774d8eac19efc0635d5eb76c5e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..16
# Start of same-site tests
ok 1 /same-site/top-level-to-same-site
ok 2 /same-site/top-level-to-same-site-js
ok 3 /same-site/cross-top-level-to-same-site
ok 4 /same-site/cross-top-level-to-same-site-js
ok 5 /same-site/top-level
ok 6 /same-site/top-level-js
ok 7 /same-site/cross-top-level
ok 8 /same-site/cross-top-level-js
ok 9 /same-site/cross-unsafe-method-top-level-js
ok 10 /same-site/cross-basic
ok 11 /same-site/cross-basic-js
ok 12 /same-site/cross-unsafe-method
ok 13 /same-site/cross-unsafe-method-js
ok 14 /same-site/cross-unsafe-method-top-level
ok 15 /same-site/unsafe-method
ok 16 /same-site/unsafe-method-js
# End of same-site tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/same-site/top-level-to-same-site` | Check top-level navigation to the same site | PASS |
| `/same-site/top-level-to-same-site-js` | Check the same navigation in JavaScript | PASS |
| `/same-site/cross-top-level-to-same-site` | Check cross-site navigation back to the same site | PASS |
| `/same-site/cross-top-level-to-same-site-js` | Check that navigation in JavaScript | PASS |
| `/same-site/top-level` | Apply rules to top-level navigation | PASS |
| `/same-site/top-level-js` | Check top-level JavaScript access | PASS |
| `/same-site/cross-top-level` | Check cross-site top-level navigation | PASS |
| `/same-site/cross-top-level-js` | Check cross-site top-level JavaScript access | PASS |
| `/same-site/cross-unsafe-method-top-level-js` | Check a cross-site unsafe top-level method in JavaScript | PASS |
| `/same-site/cross-basic` | Apply rules to a cross-site request | PASS |
| `/same-site/cross-basic-js` | Check cross-site JavaScript access | PASS |
| `/same-site/cross-unsafe-method` | Check an unsafe cross-site method | PASS |
| `/same-site/cross-unsafe-method-js` | Check an unsafe cross-site method in JavaScript | PASS |
| `/same-site/cross-unsafe-method-top-level` | Check an unsafe cross-site top-level method | PASS |
| `/same-site/unsafe-method` | Check an unsafe method | PASS |
| `/same-site/unsafe-method-js` | Check an unsafe method in JavaScript | PASS |

## 25. server-auth-test · 12 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S0ae418719f8f03debea3cc00dcf4556f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of server-auth tests
# Start of none tests
ok 1 /server-auth/none/bad-user
# Start of good-user tests
ok 2 /server-auth/none/good-user/bad-password
ok 3 /server-auth/none/good-user/good-password
# End of good-user tests
# End of none tests
# Start of basic tests
ok 4 /server-auth/basic/bad-user
# Start of good-user tests
ok 5 /server-auth/basic/good-user/bad-password
ok 6 /server-auth/basic/good-user/good-password
# End of good-user tests
# End of basic tests
# Start of digest tests
ok 7 /server-auth/digest/bad-user
# Start of good-user tests
ok 8 /server-auth/digest/good-user/bad-password
ok 9 /server-auth/digest/good-user/good-password
# End of good-user tests
# End of digest tests
# Start of basic+digest tests
ok 10 /server-auth/basic+digest/bad-user
# Start of good-user tests
ok 11 /server-auth/basic+digest/good-user/bad-password
ok 12 /server-auth/basic+digest/good-user/good-password
# End of good-user tests
# End of basic+digest tests
# End of server-auth tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/server-auth/none/bad-user` | Test an open endpoint with an unknown user | PASS |
| `/server-auth/none/good-user/bad-password` | Test an open endpoint with a wrong password | PASS |
| `/server-auth/none/good-user/good-password` | Test an open endpoint with valid credentials | PASS |
| `/server-auth/basic/bad-user` | Test Basic auth with an unknown user | PASS |
| `/server-auth/basic/good-user/bad-password` | Test Basic auth with a wrong password | PASS |
| `/server-auth/basic/good-user/good-password` | Test Basic auth with valid credentials | PASS |
| `/server-auth/digest/bad-user` | Test Digest auth with an unknown user | PASS |
| `/server-auth/digest/good-user/bad-password` | Test Digest auth with a wrong password | PASS |
| `/server-auth/digest/good-user/good-password` | Test Digest auth with valid credentials | PASS |
| `/server-auth/basic+digest/bad-user` | Test Basic and Digest auth with an unknown user | PASS |
| `/server-auth/basic+digest/good-user/bad-password` | Test Basic and Digest auth with a wrong password | PASS |
| `/server-auth/basic+digest/good-user/good-password` | Test Basic and Digest auth with valid credentials | PASS |

## 26. server-mem-limit-test · 1 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S13d38f63ea5aad2e8fadae74628dcd85
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of server-mem tests
# Bug Reference: https://bugzilla.gnome.org/428
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server-mem/range-overlaps
# slow test /server-mem/range-overlaps executed in 0.79 secs
# End of server-mem tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/server-mem/range-overlaps` | Limit memory use for overlapping ranges | PASS |

## 27. server-test · 20 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S350f98ed07a25bead8d9762bdf231001
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..20
# Start of server tests
# Bug Reference: https://bugzilla.gnome.org/590751
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server/OPTIONS *
# Bug Reference: https://bugzilla.gnome.org/667635
ok 2 /server/..-in-path
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/262
ok 3 /server/invalid-percent-encoding-paths
# Bug Reference: https://bugzilla.gnome.org/666399
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893c70a0 and GSocketClientAsyncConnectData 0x55f0893c4d60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893d23f0 for GSocketClientAsyncConnectData 0x55f0893c4d60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /server/ipv6
ok 5 /server/idle-connection-closed
ok 6 /server/chunked
ok 7 /server/multiple-content-length
# Start of multi tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b3b1a0 and GSocketClientAsyncConnectData 0x55f089b3b480
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893d2c90 for GSocketClientAsyncConnectData 0x55f089b3b480
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b23400 and GSocketClientAsyncConnectData 0x55f089b55f20
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e3ee0 for GSocketClientAsyncConnectData 0x55f089b55f20
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 8 /server/multi/port
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893c85a0 and GSocketClientAsyncConnectData 0x55f0893c8880
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e8560 for GSocketClientAsyncConnectData 0x55f0893c8880
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893c6080 and GSocketClientAsyncConnectData 0x55f08945dcc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f089aea5c0 for GSocketClientAsyncConnectData 0x55f08945dcc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 9 /server/multi/scheme
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b56350 and GSocketClientAsyncConnectData 0x55f089b2dac0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f089a2bea0 for GSocketClientAsyncConnectData 0x55f089b2dac0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b23400 and GSocketClientAsyncConnectData 0x55f089af1cc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893c7c00 for GSocketClientAsyncConnectData 0x55f089af1cc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /server/multi/family
# End of multi tests
# Start of import tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893e67c0 and GSocketClientAsyncConnectData 0x55f089b2dac0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e8560 for GSocketClientAsyncConnectData 0x55f089b2dac0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /server/import/gsocket
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893e49b0 and GSocketClientAsyncConnectData 0x55f0893da2f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893d94a0 for GSocketClientAsyncConnectData 0x55f0893da2f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 12 /server/import/fd
# End of import tests
# Start of accept tests
ok 13 /server/accept/iostream
# End of accept tests
# Start of fail tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089463730 and GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f089b520e0 for GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /server/fail/404
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b234c0 and GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893dad90 for GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /server/fail/500
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893e48f0 and GSocketClientAsyncConnectData 0x55f089b52a40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e4fa0 for GSocketClientAsyncConnectData 0x55f089b52a40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /server/fail/500-pause
# End of fail tests
# Start of early tests
ok 17 /server/early/stream
ok 18 /server/early/respond
ok 19 /server/early/multi
# End of early tests
# Start of steal tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7fa4f0003d50 and GSocketClientAsyncConnectData 0x7fa4f0003b10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7fa4f0003cd0 for GSocketClientAsyncConnectData 0x7fa4f0003b10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 20 /server/steal/CONNECT
# End of steal tests
# End of server tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/server/OPTIONS *` | Handle OPTIONS * | PASS |
| `/server/..-in-path` | Handle parent directory components | PASS |
| `/server/invalid-percent-encoding-paths` | Handle invalid percent encoding | PASS |
| `/server/ipv6` | Accept IPv6 connections | PASS |
| `/server/idle-connection-closed` | Close idle connections | PASS |
| `/server/chunked` | Process chunked data | PASS |
| `/server/multiple-content-length` | Handle repeated Content-Length headers | PASS |
| `/server/multi/port` | Listen on multiple ports | PASS |
| `/server/multi/scheme` | Serve multiple URI schemes | PASS |
| `/server/multi/family` | Support multiple address families | PASS |
| `/server/import/gsocket` | Import a GSocket | PASS |
| `/server/import/fd` | Import a file descriptor | PASS |
| `/server/accept/iostream` | Accept an I/O stream | PASS |
| `/server/fail/404` | Return a 404 response | PASS |
| `/server/fail/500` | Return a 500 response | PASS |
| `/server/fail/500-pause` | Pause a 500 response | PASS |
| `/server/early/stream` | Stream an early reply | PASS |
| `/server/early/respond` | Respond early to a request | PASS |
| `/server/early/multi` | Handle multiple early requests | PASS |
| `/server/steal/CONNECT` | Take over a CONNECT connection | PASS |

## 28. session-test · 7 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/session-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S59a776d61bcc8564cc8c469404cd948b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of session tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /session/SoupSession
# Bug Reference: https://bugzilla.gnome.org/696277
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c2e0 and GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5bbb0 for GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c820 and GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e65520 for GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6a9f0 and GSocketClientAsyncConnectData 0x55b258e58300
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e65580 for GSocketClientAsyncConnectData 0x55b258e58300
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /session/priority
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6dea0 and GSocketClientAsyncConnectData 0x55b258e57d00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e674c0 for GSocketClientAsyncConnectData 0x55b258e57d00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6e3e0 and GSocketClientAsyncConnectData 0x55b258e57d70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e57c60 for GSocketClientAsyncConnectData 0x55b258e57d70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6d720 and GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5a110 for GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /session/priority-change
# Bug Reference: https://bugzilla.gnome.org/708696
ok 4 /session/property
ok 5 /session/features
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259577790 and GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b2595cb960 and GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259587300 and GSocketClientAsyncConnectData 0x55b259593f80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b2595a14f0 for GSocketClientAsyncConnectData 0x55b259593f80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /session/queue-order
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
ok 7 /session/user-agent
# End of session tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/session/SoupSession` | Create and use a session | PASS |
| `/session/priority` | Schedule messages by priority | PASS |
| `/session/priority-change` | Change a queued priority | PASS |
| `/session/property` | Set session properties | PASS |
| `/session/features` | Manage session features | PASS |
| `/session/queue-order` | Check queue ordering | PASS |
| `/session/user-agent` | Set the User-Agent header | PASS |

## 29. sniffing-test · 38 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Scaca97bd2929d9ac6af7e4c266b24094
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..38
# Start of sniffing tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55fa4fd0e0f0 and GSocketClientAsyncConnectData 0x55fa4fd129b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55fa4fd17070 for GSocketClientAsyncConnectData 0x55fa4fd129b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /sniffing/nosniff
ok 2 /sniffing/multiple-headers
ok 3 /sniffing/parameters
# Bug Reference: https://bugzilla.gnome.org/574773
ok 4 /sniffing/disabled
ok 5 /sniffing/whitespace
# Start of signals tests
ok 6 /sniffing/signals/no-sniffer
ok 7 /sniffing/signals/with-sniffer
# End of signals tests
# Start of apache-bug tests
ok 8 /sniffing/apache-bug/binary
ok 9 /sniffing/apache-bug/text
# End of apache-bug tests
# Start of type tests
ok 10 /sniffing/type/gif
ok 11 /sniffing/type/mbox
ok 12 /sniffing/type/html-in-text-context
ok 13 /sniffing/type/text-binary
ok 14 /sniffing/type/html-binary
ok 15 /sniffing/type/ps
ok 16 /sniffing/type/unknown-html
ok 17 /sniffing/type/unknown-gif
ok 18 /sniffing/type/unknown-mbox
ok 19 /sniffing/type/unknown-empty
ok 20 /sniffing/type/unknown-binary
ok 21 /sniffing/type/unknown-leading-space
ok 22 /sniffing/type/unknown-xml
ok 23 /sniffing/type/xml
ok 24 /sniffing/type/xml+xml
ok 25 /sniffing/type/application-xml
# Start of html tests
ok 26 /sniffing/type/html/html
ok 27 /sniffing/type/html/rss
ok 28 /sniffing/type/html/atom
ok 29 /sniffing/type/html/rdf
# End of html tests
# Start of image tests
ok 30 /sniffing/type/image/gif
ok 31 /sniffing/type/image/png
ok 32 /sniffing/type/image/jpeg
ok 33 /sniffing/type/image/webp
# End of image tests
# Start of audio tests
ok 34 /sniffing/type/audio/wav
ok 35 /sniffing/type/audio/aiff
ok 36 /sniffing/type/audio/ogg
# End of audio tests
# Start of video tests
ok 37 /sniffing/type/video/webm
ok 38 /sniffing/type/video/mp4
# End of video tests
# End of type tests
# End of sniffing tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/sniffing/nosniff` | Honor the nosniff directive | PASS |
| `/sniffing/multiple-headers` | Handle multiple type headers | PASS |
| `/sniffing/parameters` | Parse content type parameters | PASS |
| `/sniffing/disabled` | Disable type detection | PASS |
| `/sniffing/whitespace` | Handle whitespace during detection | PASS |
| `/sniffing/signals/no-sniffer` | Emit signals without a sniffer | PASS |
| `/sniffing/signals/with-sniffer` | Emit signals with a sniffer | PASS |
| `/sniffing/apache-bug/binary` | Check the Apache binary data regression | PASS |
| `/sniffing/apache-bug/text` | Check the Apache text data regression | PASS |
| `/sniffing/type/gif` | Identify GIF data | PASS |
| `/sniffing/type/mbox` | Recognize a mailbox file | PASS |
| `/sniffing/type/html-in-text-context` | Handle HTML in a text context | PASS |
| `/sniffing/type/text-binary` | Distinguish binary data from text | PASS |
| `/sniffing/type/html-binary` | Handle binary data labeled HTML | PASS |
| `/sniffing/type/ps` | Identify PostScript | PASS |
| `/sniffing/type/unknown-html` | Detect HTML with unknown type | PASS |
| `/sniffing/type/unknown-gif` | Detect GIF with unknown type | PASS |
| `/sniffing/type/unknown-mbox` | Detect mailbox data with unknown type | PASS |
| `/sniffing/type/unknown-empty` | Handle empty unknown content | PASS |
| `/sniffing/type/unknown-binary` | Detect binary data with unknown type | PASS |
| `/sniffing/type/unknown-leading-space` | Ignore leading whitespace during detection | PASS |
| `/sniffing/type/unknown-xml` | Detect XML with unknown type | PASS |
| `/sniffing/type/xml` | Recognize XML | PASS |
| `/sniffing/type/xml+xml` | Recognize an XML media type suffix | PASS |
| `/sniffing/type/application-xml` | Handle application/xml | PASS |
| `/sniffing/type/html/html` | Identify HTML content | PASS |
| `/sniffing/type/html/rss` | Detect an RSS feed | PASS |
| `/sniffing/type/html/atom` | Detect an Atom feed | PASS |
| `/sniffing/type/html/rdf` | Detect RDF content | PASS |
| `/sniffing/type/image/gif` | Identify a GIF image | PASS |
| `/sniffing/type/image/png` | Identify a PNG image | PASS |
| `/sniffing/type/image/jpeg` | Identify a JPEG image | PASS |
| `/sniffing/type/image/webp` | Identify a WebP image | PASS |
| `/sniffing/type/audio/wav` | Identify WAV audio | PASS |
| `/sniffing/type/audio/aiff` | Identify AIFF audio | PASS |
| `/sniffing/type/audio/ogg` | Identify Ogg audio | PASS |
| `/sniffing/type/video/webm` | Identify WebM video | PASS |
| `/sniffing/type/video/mp4` | Identify MP4 video | PASS |

## 30. ssl-test · 7 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/ssl-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S07faa28d47cbd46efd427d9c99b2507f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem - Success.
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-key.pem - Success.
1..7
# Start of ssl tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04ab5c590 and GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab643e0 for GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2b9070 and GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b274880 for GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /ssl/tls-interaction
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2a9030 and GSocketClientAsyncConnectData 0x55e04b2a96c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2d2b70 for GSocketClientAsyncConnectData 0x55e04b2a96c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b280590 and GSocketClientAsyncConnectData 0x55e04b270720
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab66220 for GSocketClientAsyncConnectData 0x55e04b270720
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b278e40 and GSocketClientAsyncConnectData 0x55e04abdea00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2b0140 for GSocketClientAsyncConnectData 0x55e04abdea00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04abdb830 and GSocketClientAsyncConnectData 0x55e04b282ef0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2b9250 for GSocketClientAsyncConnectData 0x55e04b282ef0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2b6990 and GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab64fc0 for GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04abe2330 and GSocketClientAsyncConnectData 0x55e04ab5b790
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b272f60 for GSocketClientAsyncConnectData 0x55e04ab5b790
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f509c011c20 and GSocketClientAsyncConnectData 0x55e04b26ff40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab5e4c0 for GSocketClientAsyncConnectData 0x55e04b26ff40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2afc70 and GSocketClientAsyncConnectData 0x7f509000d3f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f509c014fe0 for GSocketClientAsyncConnectData 0x7f509000d3f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2ab3e0 and GSocketClientAsyncConnectData 0x7f509c003e60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f50900011a0 for GSocketClientAsyncConnectData 0x7f509c003e60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Running PKCS#11 tests
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b278e40 and GSocketClientAsyncConnectData 0x55e04abda400
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f509c014fe0 for GSocketClientAsyncConnectData 0x55e04abda400
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f509001b320 and GSocketClientAsyncConnectData 0x55e04ab5b790
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2ba5e0 for GSocketClientAsyncConnectData 0x55e04ab5b790
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f509001b320 and GSocketClientAsyncConnectData 0x55e04b27f720
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f509c014fe0 for GSocketClientAsyncConnectData 0x55e04b27f720
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
ok 2 /ssl/tls-interaction-msg
# Start of tls-interaction tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2983a0 and GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab606b0 for GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2a1440 and GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2a1990 for GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b280930 and GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2d3d30 for GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b29e000 and GSocketClientAsyncConnectData 0x55e04b2a0dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2b0310 for GSocketClientAsyncConnectData 0x55e04b2a0dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
ok 3 /ssl/tls-interaction/preconnect
# End of tls-interaction tests
# Start of strictness tests
# Start of strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 4 /ssl/strictness/strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 5 /ssl/strictness/strict/without-ca
# End of strict tests
# Start of non-strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 6 /ssl/strictness/non-strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 7 /ssl/strictness/non-strict/without-ca
# End of non-strict tests
# End of strictness tests
# End of ssl tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/ssl/tls-interaction` | Exercise TLS interaction callbacks | PASS |
| `/ssl/tls-interaction-msg` | Use a message-specific TLS interaction | PASS |
| `/ssl/tls-interaction/preconnect` | Interact during TLS preconnection | PASS |
| `/ssl/strictness/strict/with-ca` | Enforce strict checks with a CA | PASS |
| `/ssl/strictness/strict/without-ca` | Enforce strict checks without a CA | PASS |
| `/ssl/strictness/non-strict/with-ca` | Use relaxed checks with a CA | PASS |
| `/ssl/strictness/non-strict/without-ca` | Use relaxed checks without a CA | PASS |

## 31. streaming-test · 4 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/streaming-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sb4dc9e0d01f2d9d86ce0bf57f9a90807
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..4
# Start of streaming tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f079160 and GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f081440 for GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /streaming/chunked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f089a60 and GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084080 for GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /streaming/content-length
# Bug Reference: https://bugzilla.gnome.org/572153
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f08c110 and GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084020 for GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /streaming/eof
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f084410 and GSocketClientAsyncConnectData 0x55e49f08c460
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f07a9d0 for GSocketClientAsyncConnectData 0x55e49f08c460
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /streaming/skip
# End of streaming tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/streaming/chunked` | Read a chunked stream | PASS |
| `/streaming/content-length` | Stop at the declared body length | PASS |
| `/streaming/eof` | Read until end of stream | PASS |
| `/streaming/skip` | Skip part of a stream | PASS |

## 32. timeout-test · 4 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/timeout-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S8101879ce6b8823d07de556092346be9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9405b0 and GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9473a0 for GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
1..4
# Start of timeout tests
# Start of http tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958080 and GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df956940 for GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958980 and GSocketClientAsyncConnectData 0x5594df956640
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df954ea0 for GSocketClientAsyncConnectData 0x5594df956640
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df957d80 and GSocketClientAsyncConnectData 0x5594df954320
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9555b0 for GSocketClientAsyncConnectData 0x5594df954320
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958080 and GSocketClientAsyncConnectData 0x5594df956cd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df952cb0 for GSocketClientAsyncConnectData 0x5594df956cd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /timeout/http/async
# slow test /timeout/http/async executed in 1.01 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df961660 and GSocketClientAsyncConnectData 0x5594df92db00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9531a0 for GSocketClientAsyncConnectData 0x5594df92db00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df961f60 and GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9531a0 for GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /timeout/http/sync
# slow test /timeout/http/sync executed in 1.01 secs
# End of http tests
# Start of https tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df96de00 and GSocketClientAsyncConnectData 0x5594df95edf0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df95b700 for GSocketClientAsyncConnectData 0x5594df95edf0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e009a930 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df94ada0 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e007d970 and GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e0098a40 for GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e00b49e0 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e00d8460 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /timeout/https/async
# slow test /timeout/https/async executed in 1.13 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df961030 and GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df937050 for GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9e1b70 and GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e007ab30 for GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /timeout/https/sync
# slow test /timeout/https/sync executed in 1.02 secs
# End of https tests
# End of timeout tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/timeout/http/async` | Time out asynchronous HTTP requests | PASS |
| `/timeout/http/sync` | Time out synchronous HTTP requests | PASS |
| `/timeout/https/async` | Time out asynchronous HTTPS requests | PASS |
| `/timeout/https/sync` | Time out synchronous HTTPS requests | PASS |

## 33. tld-test · 2 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/tld-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sd3ae5aab1c7971275a406943f47f5c4b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of tld tests
ok 1 /tld/inet
# Bug Reference: https://bugzilla.gnome.org/679230
# Bug Reference: https://bugzilla.gnome.org/681085
ok 2 /tld/non-inet
# End of tld tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/tld/inet` | Check internet domain suffixes | PASS |
| `/tld/non-inet` | Check non-internet names | PASS |

## 34. unix-socket-test · 1 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S725ae81bce2d30b7506d59bb50243753
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of unix-socket tests
ok 1 /unix-socket/load-uri
# End of unix-socket tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/unix-socket/load-uri` | Load a URI over a Unix socket | PASS |

## 35. uri-parsing-test · 5 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02S4c7d67a1a5e6350f87f510af7a81b2a9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..5
ok 1 /data
ok 2 /path_and_query
# Start of uri tests
ok 3 /uri/equality
ok 4 /uri/copy
ok 5 /uri/valid
# End of uri tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/data` | Parse a data URI | PASS |
| `/path_and_query` | Extract the path and query | PASS |
| `/uri/equality` | Compare URIs | PASS |
| `/uri/copy` | Copy a URI | PASS |
| `/uri/valid` | Validate URI syntax | PASS |

## 36. websocket-test · 68 passed

```sh
/usr/libexec/installed-tests/libsoup-3.0/websocket-test --tap
```

<details>
<summary>Command output · exit 0</summary>

```text
TAP version 14
# random seed: R02Sc11f90bc4138d46177400ec40ef30223
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..68
# Start of websocket tests
# Start of soup tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b8250 and GSocketClientAsyncConnectData 0x556aae0bc280
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c0360 for GSocketClientAsyncConnectData 0x556aae0bc280
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 1 /websocket/soup/handshake
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cab30 and GSocketClientAsyncConnectData 0x556aae0c54e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0ad7b0 for GSocketClientAsyncConnectData 0x556aae0c54e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 2 /websocket/soup/handshake-error
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cb8b0 and GSocketClientAsyncConnectData 0x556aae0c6610
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2500 for GSocketClientAsyncConnectData 0x556aae0c6610
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 20
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 3 /websocket/soup/send-client-to-server
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ccab0 and GSocketClientAsyncConnectData 0x556aae0b1af0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0b3e80 for GSocketClientAsyncConnectData 0x556aae0b1af0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 16
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 4 /websocket/soup/send-server-to-client
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cd230 and GSocketClientAsyncConnectData 0x556aae0a78b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0b2a10 for GSocketClientAsyncConnectData 0x556aae0a78b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 100010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 100000 payload
# libsoup-DEBUG: message: delivering 1 with 100000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 5 /websocket/soup/send-big-packets
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a6060 and GSocketClientAsyncConnectData 0x556aae0a80c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cd3f0 for GSocketClientAsyncConnectData 0x556aae0a80c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: client is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 6 /websocket/soup/send-exceeding-client-max-payload-size
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cd5d0 and GSocketClientAsyncConnectData 0x556aae0b76c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c0d90 for GSocketClientAsyncConnectData 0x556aae0b76c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: server is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 7 /websocket/soup/send-exceeding-server-max-payload-size
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cd8d0 and GSocketClientAsyncConnectData 0x556aae0a5e00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae09f330 for GSocketClientAsyncConnectData 0x556aae0a5e00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: client is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 8 /websocket/soup/send-exceeding-client-max-message-size
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8440 and GSocketClientAsyncConnectData 0x556aae0b6f90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0acd30 for GSocketClientAsyncConnectData 0x556aae0b6f90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: server is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 9 /websocket/soup/send-exceeding-server-max-message-size
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cd4d0 and GSocketClientAsyncConnectData 0x556aae0b2a60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a82a0 for GSocketClientAsyncConnectData 0x556aae0b2a60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 0 payload
# libsoup-DEBUG: message: delivering 1 with 0 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 2 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 2 with 0 payload
# libsoup-DEBUG: message: delivering 2 with 0 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 10 /websocket/soup/send-empty-packets
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce8e0 and GSocketClientAsyncConnectData 0x556aae0a59c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a50a0 for GSocketClientAsyncConnectData 0x556aae0a59c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 4 payload
# libsoup-DEBUG: received invalid non-UTF8 text data
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 11 /websocket/soup/send-bad-data
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cbc50 and GSocketClientAsyncConnectData 0x556aae0b7110
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a5bb0 for GSocketClientAsyncConnectData 0x556aae0b7110
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 10
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8930 and GSocketClientAsyncConnectData 0x556aae0a8300
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0af530 for GSocketClientAsyncConnectData 0x556aae0a8300
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce360 and GSocketClientAsyncConnectData 0x556aae07a000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0abb10 for GSocketClientAsyncConnectData 0x556aae07a000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a6940 and GSocketClientAsyncConnectData 0x556aae0c2100
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0b3e80 for GSocketClientAsyncConnectData 0x556aae0c2100
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 6
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 0 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cc360 and GSocketClientAsyncConnectData 0x556aae0c3a60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a6560 for GSocketClientAsyncConnectData 0x556aae0c3a60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 2999 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8870 and GSocketClientAsyncConnectData 0x556aae0c0610
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a9670 for GSocketClientAsyncConnectData 0x556aae0c0610
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 5000 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 12 /websocket/soup/close-clean-client
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a6bb0 and GSocketClientAsyncConnectData 0x556aae0b1830
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae09f330 for GSocketClientAsyncConnectData 0x556aae0b1830
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 10
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8b70 and GSocketClientAsyncConnectData 0x556aae0aa3d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0aeff0 for GSocketClientAsyncConnectData 0x556aae0aa3d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c84b0 and GSocketClientAsyncConnectData 0x556aae0b24d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c4120 for GSocketClientAsyncConnectData 0x556aae0b24d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b42f0 and GSocketClientAsyncConnectData 0x556aae0b2380
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae09f330 for GSocketClientAsyncConnectData 0x556aae0b2380
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 2
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 0 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a6bb0 and GSocketClientAsyncConnectData 0x556aae0b1830
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0aeff0 for GSocketClientAsyncConnectData 0x556aae0b1830
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 2999 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b42f0 and GSocketClientAsyncConnectData 0x556aae0a5c60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c4120 for GSocketClientAsyncConnectData 0x556aae0a5c60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 5000 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 13 /websocket/soup/close-clean-server
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cc720 and GSocketClientAsyncConnectData 0x556aae0b6e10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a6560 for GSocketClientAsyncConnectData 0x556aae0b6e10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 22
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 16 payload
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 20 payload
# libsoup-DEBUG: message: delivering 1 with 20 length
# libsoup-DEBUG: received control frame 8 with 16 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 14 /websocket/soup/message-after-closing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cdfd0 and GSocketClientAsyncConnectData 0x556aae0bb5c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0b2520 for GSocketClientAsyncConnectData 0x556aae0bb5c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 21
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 15 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 17
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 15 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 15 /websocket/soup/server-unref-connection-on-close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a5c60 and GSocketClientAsyncConnectData 0x556aae0accf0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a50a0 for GSocketClientAsyncConnectData 0x556aae0accf0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 16 /websocket/soup/protocol-negotiate
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cf150 and GSocketClientAsyncConnectData 0x556aae0c4e90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cc6c0 for GSocketClientAsyncConnectData 0x556aae0c4e90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /websocket/soup/protocol-mismatch
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b4470 and GSocketClientAsyncConnectData 0x556aae0a7640
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae09f330 for GSocketClientAsyncConnectData 0x556aae0a7640
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 18 /websocket/soup/protocol-server-any
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cf690 and GSocketClientAsyncConnectData 0x556aae0b1b00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0acd30 for GSocketClientAsyncConnectData 0x556aae0b1b00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 19 /websocket/soup/protocol-client-any
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8330 and GSocketClientAsyncConnectData 0x556aae0cb170
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a4f20 for GSocketClientAsyncConnectData 0x556aae0cb170
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: The client should always mask frames
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 20 /websocket/soup/server-receive-unmasked-frame
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cb950 and GSocketClientAsyncConnectData 0x556aae0b6e10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0af530 for GSocketClientAsyncConnectData 0x556aae0b6e10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 21 /websocket/soup/deflate-handshake
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce020 and GSocketClientAsyncConnectData 0x556aae072300
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8af0 for GSocketClientAsyncConnectData 0x556aae072300
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 22 /websocket/soup/deflate-disabled-in-message
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cebd0 and GSocketClientAsyncConnectData 0x556aae0cc530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cc530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 15
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 23 /websocket/soup/deflate-send-client-to-server
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a60e0 and GSocketClientAsyncConnectData 0x556aae0ca280
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0aeff0 for GSocketClientAsyncConnectData 0x556aae0ca280
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 11
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 24 /websocket/soup/deflate-send-server-to-client
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0d0190 and GSocketClientAsyncConnectData 0x556aae0a6360
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cebd0 for GSocketClientAsyncConnectData 0x556aae0a6360
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 117
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 100000 payload
# libsoup-DEBUG: message: delivering 1 with 100000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 988
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 994
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 25 /websocket/soup/deflate-send-big-packets
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0af1b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a50a0 for GSocketClientAsyncConnectData 0x556aae0af1b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 0 payload
# libsoup-DEBUG: message: delivering 1 with 0 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 2 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 2 with 0 payload
# libsoup-DEBUG: message: delivering 2 with 0 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 26 /websocket/soup/deflate-send-empty-packets
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0d0400 and GSocketClientAsyncConnectData 0x556aae0b82c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0a4680 for GSocketClientAsyncConnectData 0x556aae0b82c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 27 /websocket/soup/client-context
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b4170 and GSocketClientAsyncConnectData 0x556aae0c8080
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c9d40 for GSocketClientAsyncConnectData 0x556aae0c8080
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 28 /websocket/soup/cookies-in-request
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cf6d0 and GSocketClientAsyncConnectData 0x556aae0bb820
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0bb820
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 29 /websocket/soup/cookies-in-response
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a4c40 and GSocketClientAsyncConnectData 0x556aae0b3460
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0b36d0 for GSocketClientAsyncConnectData 0x556aae0b3460
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Connection attempt failed: Connection refused
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration completed (out of addresses)
# GLib-GIO-DEBUG: GSocketClient: Address enumeration failed: (null)
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Could not connect to 127.0.0.1: Connection refused
ok 30 /websocket/soup/connection-error
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0c7ac0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cb820 for GSocketClientAsyncConnectData 0x556aae0c7ac0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 31 /websocket/soup/bad-length-masked
# End of soup tests
# Start of direct tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a5910 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 20
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 32 /websocket/direct/send-client-to-server
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: ping libsoup-keepalive-1
# libsoup-DEBUG: sending ping message
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 9 frame of len 25
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 9 with 19 payload
# libsoup-DEBUG: received ping, responding
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 10 frame of len 21
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 10 with 19 payload
# libsoup-DEBUG: received pong message
# libsoup-DEBUG: ping libsoup-keepalive-2
# libsoup-DEBUG: sending ping message
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 9 frame of len 25
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 9 with 19 payload
# libsoup-DEBUG: received ping, responding
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 10 frame of len 21
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 10 with 19 payload
# libsoup-DEBUG: received keepalive pong
# libsoup-DEBUG: ping libsoup-keepalive-3
# libsoup-DEBUG: sending ping message
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 9 frame of len 25
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 9 with 19 payload
# libsoup-DEBUG: ping libsoup-keepalive-4
# libsoup-DEBUG: sending ping message
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 9 frame of len 25
# libsoup-DEBUG: expected pong never arrived; connection probably lost
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 9 with 19 payload
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 33 /websocket/direct/keepalive-pong-timeout
# slow test /websocket/direct/keepalive-pong-timeout executed in 4.43 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 16
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 34 /websocket/direct/send-server-to-client
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8850 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdb60 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 100010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 100000 payload
# libsoup-DEBUG: message: delivering 1 with 100000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 35 /websocket/direct/send-big-packets
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: client is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 36 /websocket/direct/send-exceeding-client-max-payload-size
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: server is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 37 /websocket/direct/send-exceeding-server-max-payload-size
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000010
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: client is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 38 /websocket/direct/send-exceeding-client-max-message-size
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 1000014
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: server is trying to frame of size 1000000 or greater, but max supported size is 131072
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: forcing close due to error
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 39 /websocket/direct/send-exceeding-server-max-message-size
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 0 payload
# libsoup-DEBUG: message: delivering 1 with 0 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 2 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 2 with 0 payload
# libsoup-DEBUG: message: delivering 2 with 0 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 40 /websocket/direct/send-empty-packets
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 4 payload
# libsoup-DEBUG: received invalid non-UTF8 text data
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 41 /websocket/direct/send-bad-data
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 10
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8850 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 6
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 0 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 2999 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 5000 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 42 /websocket/direct/close-clean-client
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8850 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 10
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 8 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 14
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 12 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 2
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 0 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8850 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 2999 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: Wrong closing code 5000 received
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 43 /websocket/direct/close-clean-server
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 22
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 16 payload
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 18
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 20 payload
# libsoup-DEBUG: message: delivering 1 with 20 length
# libsoup-DEBUG: received control frame 8 with 16 payload
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 44 /websocket/direct/message-after-closing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 8 frame of len 15
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 9 payload
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 45 /websocket/direct/close-after-close
ok 46 /websocket/direct/protocol-negotiate
ok 47 /websocket/direct/protocol-negotiate-case-sensitive
ok 48 /websocket/direct/protocol-mismatch
ok 49 /websocket/direct/protocol-server-any
ok 50 /websocket/direct/protocol-client-any
ok 51 /websocket/direct/invalid-protocols-ignored
ok 52 /websocket/direct/invalid-protocols-rejected
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received initial fragment frame 1 with 4 payload
# libsoup-DEBUG: received middle fragment frame with 4 payload
# libsoup-DEBUG: received last fragment frame with 5 payload
# libsoup-DEBUG: message: delivering 1 with 13 length
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 53 /websocket/direct/receive-fragmented
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 54 /websocket/direct/receive-invalid-encode-length-16
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdb60 for GSocketClientAsyncConnectData 0x556aae0cd6e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 55 /websocket/direct/receive-invalid-encode-length-64
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cd670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: A server must not mask any frames that it sends to the client.
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: A server must not mask any frames that it sends to the client.
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 56 /websocket/direct/client-receive-masked-frame
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: The client should always mask frames
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 57 /websocket/direct/server-receive-unmasked-frame
ok 58 /websocket/direct/deflate-negotiate
ok 59 /websocket/direct/deflate-disabled-in-message
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 22
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 15
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 60 /websocket/direct/deflate-send-client-to-server
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0a5910 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 18
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 14 payload
# libsoup-DEBUG: message: delivering 1 with 14 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 11
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 16 payload
# libsoup-DEBUG: message: delivering 1 with 16 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 61 /websocket/direct/deflate-send-server-to-client
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8d90 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 117
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 100000 payload
# libsoup-DEBUG: message: delivering 1 with 100000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 988
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 994
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 1000000 payload
# libsoup-DEBUG: message: delivering 1 with 1000000 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 62 /websocket/direct/deflate-send-big-packets
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8c10 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c5230 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 1 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 1 with 0 payload
# libsoup-DEBUG: message: delivering 1 with 0 length
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: queued 2 frame of len 2
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received frame 2 with 0 payload
# libsoup-DEBUG: message: delivering 2 with 0 length
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 63 /websocket/direct/deflate-send-empty-packets
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2e30 for GSocketClientAsyncConnectData 0x556aae0cef30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received initial fragment frame 1 with 4 payload
# libsoup-DEBUG: received middle fragment frame with 4 payload
# libsoup-DEBUG: received last fragment frame with 5 payload
# libsoup-DEBUG: message: delivering 1 with 13 length
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 64 /websocket/direct/deflate-receive-fragmented
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0cc000
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received initial fragment frame 1 with 4 payload
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 65 /websocket/direct/deflate-receive-fragmented-error
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8f10 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0cdc50 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received initial fragment frame 1 with 16 payload
# libsoup-DEBUG: received out of order initial message fragment
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: received message after close due to error was sent
# libsoup-DEBUG: received message after close due to error was sent
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 66 /websocket/direct/fragment-assembly-corruption
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0c8850 and GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0ce7d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 67 /websocket/direct/bad-length-masked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 68 /websocket/direct/bad-length-unmasked
# End of direct tests
# End of websocket tests
```

</details>

| Case | Purpose | Result |
|---|---|---|
| `/websocket/soup/handshake` | Complete the WebSocket handshake | PASS |
| `/websocket/soup/handshake-error` | Handle a failed handshake | PASS |
| `/websocket/soup/send-client-to-server` | Send a client message to the server | PASS |
| `/websocket/soup/send-server-to-client` | Send a server message to the client | PASS |
| `/websocket/soup/send-big-packets` | Transfer large packets | PASS |
| `/websocket/soup/send-exceeding-client-max-payload-size` | Exceed the client payload size limit | PASS |
| `/websocket/soup/send-exceeding-server-max-payload-size` | Exceed the server payload size limit | PASS |
| `/websocket/soup/send-exceeding-client-max-message-size` | Exceed the client message size limit | PASS |
| `/websocket/soup/send-exceeding-server-max-message-size` | Exceed the server message size limit | PASS |
| `/websocket/soup/send-empty-packets` | Transfer empty packets | PASS |
| `/websocket/soup/send-bad-data` | Handle malformed data | PASS |
| `/websocket/soup/close-clean-client` | Close cleanly from the client | PASS |
| `/websocket/soup/close-clean-server` | Close cleanly from the server | PASS |
| `/websocket/soup/message-after-closing` | Handle a message after shutdown starts | PASS |
| `/websocket/soup/server-unref-connection-on-close` | Release the server connection on close | PASS |
| `/websocket/soup/protocol-negotiate` | Negotiate a subprotocol | PASS |
| `/websocket/soup/protocol-mismatch` | Handle incompatible subprotocols | PASS |
| `/websocket/soup/protocol-server-any` | Negotiate with an unrestricted server | PASS |
| `/websocket/soup/protocol-client-any` | Negotiate with an unrestricted client | PASS |
| `/websocket/soup/server-receive-unmasked-frame` | Handle an unmasked frame at the server | PASS |
| `/websocket/soup/deflate-handshake` | Negotiate compression during the handshake | PASS |
| `/websocket/soup/deflate-disabled-in-message` | Disable compression for a message | PASS |
| `/websocket/soup/deflate-send-client-to-server` | Send a client message to the server with compression | PASS |
| `/websocket/soup/deflate-send-server-to-client` | Send a server message to the client with compression | PASS |
| `/websocket/soup/deflate-send-big-packets` | Transfer large packets with compression | PASS |
| `/websocket/soup/deflate-send-empty-packets` | Transfer empty packets with compression | PASS |
| `/websocket/soup/client-context` | Use the client’s main context | PASS |
| `/websocket/soup/cookies-in-request` | Send cookies in a handshake request | PASS |
| `/websocket/soup/cookies-in-response` | Receive cookies in a handshake response | PASS |
| `/websocket/soup/connection-error` | Report a connection error | PASS |
| `/websocket/soup/bad-length-masked` | Handle a malformed masked frame length | PASS |
| `/websocket/direct/send-client-to-server` | Send a client message to the server | PASS |
| `/websocket/direct/keepalive-pong-timeout` | Time out when a keepalive pong is missing | PASS |
| `/websocket/direct/send-server-to-client` | Send a server message to the client | PASS |
| `/websocket/direct/send-big-packets` | Transfer large packets | PASS |
| `/websocket/direct/send-exceeding-client-max-payload-size` | Exceed the client payload size limit | PASS |
| `/websocket/direct/send-exceeding-server-max-payload-size` | Exceed the server payload size limit | PASS |
| `/websocket/direct/send-exceeding-client-max-message-size` | Exceed the client message size limit | PASS |
| `/websocket/direct/send-exceeding-server-max-message-size` | Exceed the server message size limit | PASS |
| `/websocket/direct/send-empty-packets` | Transfer empty packets | PASS |
| `/websocket/direct/send-bad-data` | Handle malformed data | PASS |
| `/websocket/direct/close-clean-client` | Close cleanly from the client | PASS |
| `/websocket/direct/close-clean-server` | Close cleanly from the server | PASS |
| `/websocket/direct/message-after-closing` | Handle a message after shutdown starts | PASS |
| `/websocket/direct/close-after-close` | Handle repeated close calls | PASS |
| `/websocket/direct/protocol-negotiate` | Negotiate a subprotocol | PASS |
| `/websocket/direct/protocol-negotiate-case-sensitive` | Match subprotocol names by case | PASS |
| `/websocket/direct/protocol-mismatch` | Handle incompatible subprotocols | PASS |
| `/websocket/direct/protocol-server-any` | Negotiate with an unrestricted server | PASS |
| `/websocket/direct/protocol-client-any` | Negotiate with an unrestricted client | PASS |
| `/websocket/direct/invalid-protocols-ignored` | Ignore invalid subprotocols where permitted | PASS |
| `/websocket/direct/invalid-protocols-rejected` | Reject invalid subprotocols where required | PASS |
| `/websocket/direct/receive-fragmented` | Reassemble fragmented input | PASS |
| `/websocket/direct/receive-invalid-encode-length-16` | Handle an invalid 16-bit frame length | PASS |
| `/websocket/direct/receive-invalid-encode-length-64` | Handle an invalid 64-bit frame length | PASS |
| `/websocket/direct/client-receive-masked-frame` | Handle a masked frame at the client | PASS |
| `/websocket/direct/server-receive-unmasked-frame` | Handle an unmasked frame at the server | PASS |
| `/websocket/direct/deflate-negotiate` | Negotiate message compression | PASS |
| `/websocket/direct/deflate-disabled-in-message` | Disable compression for a message | PASS |
| `/websocket/direct/deflate-send-client-to-server` | Send a client message to the server with compression | PASS |
| `/websocket/direct/deflate-send-server-to-client` | Send a server message to the client with compression | PASS |
| `/websocket/direct/deflate-send-big-packets` | Transfer large packets with compression | PASS |
| `/websocket/direct/deflate-send-empty-packets` | Transfer empty packets with compression | PASS |
| `/websocket/direct/deflate-receive-fragmented` | Reassemble compressed fragments | PASS |
| `/websocket/direct/deflate-receive-fragmented-error` | Handle an error in compressed fragments | PASS |
| `/websocket/direct/fragment-assembly-corruption` | Detect corruption during fragment assembly | PASS |
| `/websocket/direct/bad-length-masked` | Handle a malformed masked frame length | PASS |
| `/websocket/direct/bad-length-unmasked` | Handle a malformed unmasked frame length | PASS |

<a id="on-1"></a><a id="on-2"></a><a id="on-3"></a><a id="on-4"></a><a id="on-5"></a><a id="on-6"></a><a id="on-7"></a><a id="on-8"></a><a id="on-9"></a><a id="on-10"></a><a id="on-11"></a><a id="on-12"></a><a id="on-13"></a><a id="on-14"></a><a id="on-15"></a><a id="on-16"></a><a id="on-17"></a><a id="on-18"></a><a id="on-19"></a><a id="on-20"></a><a id="on-21"></a><a id="on-22"></a><a id="on-23"></a><a id="on-24"></a><a id="on-25"></a><a id="on-26"></a><a id="on-27"></a><a id="on-28"></a><a id="on-29"></a><a id="on-30"></a><a id="on-31"></a><a id="on-32"></a><a id="on-33"></a><a id="on-34"></a><a id="on-35"></a><a id="on-36"></a>
