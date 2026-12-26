# libsoup 3.7.1 · riscv64

[Package](README.md) · [Scripts and logs](appendix.md) · [OBS](https://build.openruyi.cn/package/show/home:berial:installed-tests-20261126/libsoup)

Verify HTTP requests, streaming, authentication, caching and WebSocket handling.

Test environment · openRuyi Creek container on a SpacemiT K3 Pico-ITX running openRuyi Creek. OBS RPMs with openRuyi Base dependencies.

| Tests | Build | Install | Conditional files | Smoke | Installed tests |
|---|---|---|---|---|---|
| [OFF](#riscv64-off) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64/riscv64/libsoup/_log?nostream=1) | PASS | absent | PASS | No conditional tests |
| [ON](#riscv64-on) | [OBS pass](https://build.openruyi.cn/public/build/home:berial:installed-tests-20261126/riscv64-tests-on/riscv64/libsoup/_log?nostream=1) | PASS | present | PASS | 36 entries (36 passed) · 562 cases (541 passed, 21 skipped) |

Apache and ntlm_auth were unavailable, accounting for the 21 skips per architecture.

<a id="riscv64-off"></a>

## Tests OFF

Build-time checks · ok 36, fail 0.

[Build log](evidence/riscv64-off-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/libsoup/appendix.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201off.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
```

**dependency-check** · exit 0

```sh
dnf check
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

</details>

<a id="riscv64-on"></a>

## Tests ON

Build-time checks · ok 36, fail 0.

[Build log](evidence/riscv64-on-build.log.gz) · [Run scripts and logs](https://github.com/berial23/openRuyi/blob/55c8171fdb8f3a6b4a1a2d717c1652b0764bf41f/libsoup/appendix.md)

### Installed tests · ON

36 of 36 entries invoked. Case totals use individually reported results.

| Test item | Entry result | Cases | Case outcomes | Purpose |
|---|---|---:|---|---|
| [<code>cache-test.test</code>](#on-1) | PASS | 7 | 7 passed | Exercise HTTP caching |
| [<code>chunk-io-test.test</code>](#on-2) | PASS | 1 | 1 passed | Handle chunked HTTP bodies |
| [<code>coding-test.test</code>](#on-3) | PASS | 11 | 11 passed | Process content encodings |
| [<code>context-test.test</code>](#on-4) | PASS | 2 | 2 passed | Dispatch requests in a main context |
| [<code>continue-test.test</code>](#on-5) | PASS | 12 | 12 passed | Handle HTTP 100 Continue |
| [<code>cookies-test.test</code>](#on-6) | PASS | 33 | 33 passed | Store and send cookies |
| [<code>date-test.test</code>](#on-7) | PASS | 87 | 87 passed | Parse and format HTTP dates |
| [<code>decompressor-test.test</code>](#on-8) | PASS | 8 | 8 passed | Decompress response data |
| [<code>forms-test.test</code>](#on-9) | PASS | 6 | 6 passed | Process form submissions |
| [<code>header-parsing-test.test</code>](#on-10) | PASS | 12 | 12 passed | Parse HTTP headers |
| [<code>hsts-db-test.test</code>](#on-11) | PASS | 3 | 3 passed | Store HSTS policies |
| [<code>hsts-test.test</code>](#on-12) | PASS | 25 | 25 passed | Apply HSTS policies |
| [<code>http2-body-stream-test.test</code>](#on-13) | PASS | 3 | 3 passed | Stream HTTP/2 bodies |
| [<code>http2-test.test</code>](#on-14) | PASS | 40 | 40 passed | Exchange HTTP/2 messages |
| [<code>logger-test.test</code>](#on-15) | PASS | 7 | 7 passed | Log requests and responses |
| [<code>misc-test.test</code>](#on-16) | PASS | 19 | 19 passed | Exercise HTTP edge cases |
| [<code>multipart-test.test</code>](#on-17) | PASS | 9 | 9 passed | Parse multipart messages |
| [<code>multithread-test.test</code>](#on-18) | PASS | 21 | 8 passed, 13 skipped | Run requests across threads |
| [<code>no-ssl-test.test</code>](#on-19) | PASS | 1 | 1 passed | Handle missing TLS support |
| [<code>ntlm-test.test</code>](#on-20) | PASS | 22 | 14 passed, 8 skipped | Exercise NTLM authentication |
| [<code>range-test.test</code>](#on-21) | PASS | 1 | 1 passed | Process byte-range requests |
| [<code>redirect-test.test</code>](#on-22) | PASS | 29 | 29 passed | Follow HTTP redirects |
| [<code>request-body-test.test</code>](#on-23) | PASS | 18 | 18 passed | Send request data |
| [<code>samesite-test.test</code>](#on-24) | PASS | 16 | 16 passed | Apply SameSite cookie rules |
| [<code>server-auth-test.test</code>](#on-25) | PASS | 12 | 12 passed | Check server authentication |
| [<code>server-mem-limit-test.test</code>](#on-26) | PASS | 1 | 1 passed | Exercise server memory limits |
| [<code>server-test.test</code>](#on-27) | PASS | 20 | 20 passed | Handle server requests |
| [<code>session-test.test</code>](#on-28) | PASS | 7 | 7 passed | Manage HTTP sessions |
| [<code>sniffing-test.test</code>](#on-29) | PASS | 38 | 38 passed | Identify response content types |
| [<code>ssl-test.test</code>](#on-30) | PASS | 7 | 7 passed | Negotiate TLS for HTTP |
| [<code>streaming-test.test</code>](#on-31) | PASS | 4 | 4 passed | Stream HTTP responses |
| [<code>timeout-test.test</code>](#on-32) | PASS | 4 | 4 passed | Enforce request timeouts |
| [<code>tld-test.test</code>](#on-33) | PASS | 2 | 2 passed | Check top-level domain handling |
| [<code>unix-socket-test.test</code>](#on-34) | PASS | 1 | 1 passed | Exchange HTTP over Unix sockets |
| [<code>uri-parsing-test.test</code>](#on-35) | PASS | 5 | 5 passed | Parse request URIs |
| [<code>websocket-test.test</code>](#on-36) | PASS | 68 | 68 passed | Exchange WebSocket messages |

Cases share the command and process exit shown above them unless listed individually.

<a id="on-1"></a>

### 1. cache-test.test

**PASS** · exit 0 · 7 TAP results · 7 passed · UID 2000 · <code>entry-00000.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/cache-test --tap
```


| Case | Result |
|---|---|
| <code>/cache/basics</code> | PASS |
| <code>/cache/cancellation</code> | PASS |
| <code>/cache/refcounting</code> | PASS |
| <code>/cache/headers</code> | PASS |
| <code>/cache/leaks</code> | PASS |
| <code>/cache/metrics</code> | PASS |
| <code>/cache/threads</code> | PASS |

<a id="on-2"></a>

### 2. chunk-io-test.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00001.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test --tap
```


| Case | Result |
|---|---|
| <code>/chunk-io</code> | PASS |

<a id="on-3"></a>

### 3. coding-test.test

**PASS** · exit 0 · 11 TAP results · 11 passed · UID 2000 · <code>entry-00002.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/coding-test --tap
```


| Case | Result |
|---|---|
| <code>/coding/message/plain</code> | PASS |
| <code>/coding/message/gzip</code> | PASS |
| <code>/coding/message/deflate</code> | PASS |
| <code>/coding/message/deflate-raw</code> | PASS |
| <code>/coding/message/empty</code> | PASS |
| <code>/coding/message/gzip/metrics</code> | PASS |
| <code>/coding/message/gzip/with-junk</code> | PASS |
| <code>/coding/message/gzip/bad-server</code> | PASS |
| <code>/coding/message/deflate/with-junk</code> | PASS |
| <code>/coding/message/deflate/bad-server</code> | PASS |
| <code>/coding/message/deflate-raw/bad-server</code> | PASS |

<a id="on-4"></a>

### 4. context-test.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00003.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/context-test --tap
```


| Case | Result |
|---|---|
| <code>/context/blocking/thread-default</code> | PASS |
| <code>/context/nested/thread-default</code> | PASS |

<a id="on-5"></a>

### 5. continue-test.test

**PASS** · exit 0 · 12 TAP results · 12 passed · UID 2000 · <code>entry-00004.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/continue-test --tap
```


| Case | Result |
|---|---|
| <code>/continue/unauth_short_noexpect_nopass</code> | PASS |
| <code>/continue/unauth_long_noexpect_nopass</code> | PASS |
| <code>/continue/unauth_short_expect_nopass</code> | PASS |
| <code>/continue/unauth_long_expect_nopass</code> | PASS |
| <code>/continue/auth_short_noexpect_nopass</code> | PASS |
| <code>/continue/auth_long_noexpect_nopass</code> | PASS |
| <code>/continue/auth_short_expect_nopass</code> | PASS |
| <code>/continue/auth_long_expect_nopass</code> | PASS |
| <code>/continue/auth_short_noexpect_pass</code> | PASS |
| <code>/continue/auth_long_noexpect_pass</code> | PASS |
| <code>/continue/auth_short_expect_pass</code> | PASS |
| <code>/continue/auth_long_expect_pass</code> | PASS |

<a id="on-6"></a>

### 6. cookies-test.test

**PASS** · exit 0 · 33 TAP results · 33 passed · UID 2000 · <code>entry-00005.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/cookies-test --tap
```


| Case | Result |
|---|---|
| <code>/cookies/accept-policy</code> | PASS |
| <code>/cookies/accept-policy-subdomains</code> | PASS |
| <code>/cookies/parsing</code> | PASS |
| <code>/cookies/remove-feature</code> | PASS |
| <code>/cookies/secure-cookies</code> | PASS |
| <code>/cookies/prefix</code> | PASS |
| <code>/cookies/threads</code> | PASS |
| <code>/cookies/parsing/no-path-null-origin</code> | PASS |
| <code>/cookies/parsing/max-age-int32-overflow</code> | PASS |
| <code>/cookies/parsing/max-age-long-overflow</code> | PASS |
| <code>/cookies/parsing/int32-overflow</code> | PASS |
| <code>/cookies/parsing/invalid-timezone</code> | PASS |
| <code>/cookies/parsing/equal-nullpath</code> | PASS |
| <code>/cookies/parsing/control-characters</code> | PASS |
| <code>/cookies/parsing/name-value-max-size</code> | PASS |
| <code>/cookies/get-cookies/empty-host</code> | PASS |
| <code>/cookies/db-jar/init-failure</code> | PASS |
| <code>/cookies/db-jar/persistence</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-default</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage/0</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage/1</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage/2</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage-at-object-creation/0</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage-at-object-creation/1</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-storage-at-object-creation/2</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-values/0</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-values/1</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-values/2</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-values/3</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-notify/0</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-notify/1</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-notify/2</code> | PASS |
| <code>/cookies/db-jar/persistence/max-size-notify/3</code> | PASS |

<a id="on-7"></a>

### 7. date-test.test

**PASS** · exit 0 · 87 TAP results · 87 passed · UID 2000 · <code>entry-00006.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/date-test --tap
```


Case results · [1–87](cases/riscv64-on-7-1.md)

<a id="on-8"></a>

### 8. decompressor-test.test

**PASS** · exit 0 · 8 TAP results · 8 passed · UID 2000 · <code>entry-00007.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test --tap
```


| Case | Result |
|---|---|
| <code>/brotli/basic</code> | PASS |
| <code>/brotli/corrupt</code> | PASS |
| <code>/brotli/reset</code> | PASS |
| <code>/brotli/truncated</code> | PASS |
| <code>/zstd/basic</code> | PASS |
| <code>/zstd/corrupt</code> | PASS |
| <code>/zstd/reset</code> | PASS |
| <code>/zstd/truncated</code> | PASS |

<a id="on-9"></a>

### 9. forms-test.test

**PASS** · exit 0 · 6 TAP results · 6 passed · UID 2000 · <code>entry-00008.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/forms-test --tap
```


| Case | Result |
|---|---|
| <code>/forms/decode</code> | PASS |
| <code>/forms/decodemultipart</code> | PASS |
| <code>/forms/hello/curl</code> | PASS |
| <code>/forms/hello/libsoup</code> | PASS |
| <code>/forms/md5/curl</code> | PASS |
| <code>/forms/md5/libsoup</code> | PASS |

<a id="on-10"></a>

### 10. header-parsing-test.test

**PASS** · exit 0 · 12 TAP results · 12 passed · UID 2000 · <code>entry-00009.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test --tap
```


| Case | Result |
|---|---|
| <code>/header-parsing/request</code> | PASS |
| <code>/header-parsing/response</code> | PASS |
| <code>/header-parsing/qvalue</code> | PASS |
| <code>/header-parsing/param-list</code> | PASS |
| <code>/header-parsing/content-disposition</code> | PASS |
| <code>/header-parsing/content-type</code> | PASS |
| <code>/header-parsing/append-param</code> | PASS |
| <code>/header-parsing/bad</code> | PASS |
| <code>/header-parsing/case-sensitive</code> | PASS |
| <code>/header-parsing/append-duplicate-host</code> | PASS |
| <code>/header-parsing/append-duplicate-content-length</code> | PASS |
| <code>/header-parsing/content-length</code> | PASS |

<a id="on-11"></a>

### 11. hsts-db-test.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00010.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test --tap
```


| Case | Result |
|---|---|
| <code>/hsts-db/basic</code> | PASS |
| <code>/hsts-db/subdomains</code> | PASS |
| <code>/hsts-db/large-max-age</code> | PASS |

<a id="on-12"></a>

### 12. hsts-test.test

**PASS** · exit 0 · 25 TAP results · 25 passed · UID 2000 · <code>entry-00011.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-test --tap
```


| Case | Result |
|---|---|
| <code>/hsts/case-insensitive-header</code> | PASS |
| <code>/hsts/basic</code> | PASS |
| <code>/hsts/expire</code> | PASS |
| <code>/hsts/delete</code> | PASS |
| <code>/hsts/replace</code> | PASS |
| <code>/hsts/update</code> | PASS |
| <code>/hsts/set_and_delete</code> | PASS |
| <code>/hsts/no_hsts_header</code> | PASS |
| <code>/hsts/persistency</code> | PASS |
| <code>/hsts/subdomains</code> | PASS |
| <code>/hsts/superdomain</code> | PASS |
| <code>/hsts/multiple-headers</code> | PASS |
| <code>/hsts/insecure-sts</code> | PASS |
| <code>/hsts/missing-values</code> | PASS |
| <code>/hsts/invalid-values</code> | PASS |
| <code>/hsts/extra-values</code> | PASS |
| <code>/hsts/duplicated-directives</code> | PASS |
| <code>/hsts/case-insensitive-directives</code> | PASS |
| <code>/hsts/optional-quotations</code> | PASS |
| <code>/hsts/ip-address</code> | PASS |
| <code>/hsts/utf8-address</code> | PASS |
| <code>/hsts/session-policy</code> | PASS |
| <code>/hsts/idna-addresses</code> | PASS |
| <code>/hsts/get-domains</code> | PASS |
| <code>/hsts/get-policies</code> | PASS |

<a id="on-13"></a>

### 13. http2-body-stream-test.test

**PASS** · exit 0 · 3 TAP results · 3 passed · UID 2000 · <code>entry-00012.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test --tap
```


| Case | Result |
|---|---|
| <code>/body_stream/large_data</code> | PASS |
| <code>/body_stream/multiple_chunks</code> | PASS |
| <code>/body_stream/skip_async</code> | PASS |

<a id="on-14"></a>

### 14. http2-test.test

**PASS** · exit 0 · 40 TAP results · 40 passed · UID 2000 · <code>entry-00013.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-test --tap
```


| Case | Result |
|---|---|
| <code>/http2/connections</code> | PASS |
| <code>/http2/misdirected_request</code> | PASS |
| <code>/http2/logging</code> | PASS |
| <code>/http2/preconnect</code> | PASS |
| <code>/http2/cancellation</code> | PASS |
| <code>/http2/cancellation-after-send</code> | PASS |
| <code>/http2/invalid-header</code> | PASS |
| <code>/http2/timeout</code> | PASS |
| <code>/http2/connection-closed</code> | PASS |
| <code>/http2/broken-pseudo-header</code> | PASS |
| <code>/http2/server-disconnect-on-got-headers</code> | PASS |
| <code>/http2/basic/async</code> | PASS |
| <code>/http2/basic/sync</code> | PASS |
| <code>/http2/no_content/async</code> | PASS |
| <code>/http2/large/async</code> | PASS |
| <code>/http2/large/sync</code> | PASS |
| <code>/http2/multiplexing/async</code> | PASS |
| <code>/http2/multiplexing/sync</code> | PASS |
| <code>/http2/post/async</code> | PASS |
| <code>/http2/post/sync</code> | PASS |
| <code>/http2/post/large/sync</code> | PASS |
| <code>/http2/post/large/async</code> | PASS |
| <code>/http2/post/blocked/async</code> | PASS |
| <code>/http2/post/file/async</code> | PASS |
| <code>/http2/paused/async</code> | PASS |
| <code>/http2/flow-control/buffer-size</code> | PASS |
| <code>/http2/flow-control/large/async</code> | PASS |
| <code>/http2/flow-control/large/sync</code> | PASS |
| <code>/http2/flow-control/multiplex/async</code> | PASS |
| <code>/http2/flow-control/multiplex/sync</code> | PASS |
| <code>/http2/metrics/size</code> | PASS |
| <code>/http2/metrics/time</code> | PASS |
| <code>/http2/invalid-header-received/async</code> | PASS |
| <code>/http2/invalid-header-received/sync</code> | PASS |
| <code>/http2/invalid-header-rfc9113-received/async</code> | PASS |
| <code>/http2/invalid-header-rfc9113-received/sync</code> | PASS |
| <code>/http2/sniffer/with-sniffer/async</code> | PASS |
| <code>/http2/sniffer/with-sniffer/sync</code> | PASS |
| <code>/http2/sniffer/no-sniffer/async</code> | PASS |
| <code>/http2/sniffer/no-sniffer/sync</code> | PASS |

<a id="on-15"></a>

### 15. logger-test.test

**PASS** · exit 0 · 7 TAP results · 7 passed · UID 2000 · <code>entry-00014.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/logger-test --tap
```


| Case | Result |
|---|---|
| <code>/logger/minimal</code> | PASS |
| <code>/logger/headers</code> | PASS |
| <code>/logger/body</code> | PASS |
| <code>/logger/filters</code> | PASS |
| <code>/logger/cookies</code> | PASS |
| <code>/logger/preconnect</code> | PASS |
| <code>/logger/long-invalid-body-length</code> | PASS |

<a id="on-16"></a>

### 16. misc-test.test

**PASS** · exit 0 · 19 TAP results · 19 passed · UID 2000 · <code>entry-00015.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/misc-test --tap
```


| Case | Result |
|---|---|
| <code>/misc/bigheader</code> | PASS |
| <code>/misc/host</code> | PASS |
| <code>/misc/msg-reuse</code> | PASS |
| <code>/misc/accept-language</code> | PASS |
| <code>/misc/cancel-after-send-request</code> | PASS |
| <code>/misc/msg-flags</code> | PASS |
| <code>/misc/connection-id</code> | PASS |
| <code>/misc/remote-address</code> | PASS |
| <code>/misc/new-request-on-redirect</code> | PASS |
| <code>/misc/new-request-on-conflict</code> | PASS |
| <code>/misc/invalid-utf8-headers</code> | PASS |
| <code>/misc/io-pollable</code> | PASS |
| <code>/misc/callback-unref/msg</code> | PASS |
| <code>/misc/early-abort/msg</code> | PASS |
| <code>/misc/cancel-while-reading/msg</code> | PASS |
| <code>/misc/cancel-while-reading/req/immediate</code> | PASS |
| <code>/misc/cancel-while-reading/req/delayed</code> | PASS |
| <code>/misc/cancel-while-reading/req/preemptive</code> | PASS |
| <code>/misc/response/informational/content-length</code> | PASS |

<a id="on-17"></a>

### 17. multipart-test.test

**PASS** · exit 0 · 9 TAP results · 9 passed · UID 2000 · <code>entry-00016.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/multipart-test --tap
```


| Case | Result |
|---|---|
| <code>/multipart/no</code> | PASS |
| <code>/multipart/sync</code> | PASS |
| <code>/multipart/async</code> | PASS |
| <code>/multipart/async-small-reads</code> | PASS |
| <code>/multipart/bounds-good</code> | PASS |
| <code>/multipart/bounds-bad</code> | PASS |
| <code>/multipart/bounds-bad-2</code> | PASS |
| <code>/multipart/bounds-bad-3</code> | PASS |
| <code>/multipart/too-large</code> | PASS |

<a id="on-18"></a>

### 18. multithread-test.test

**PASS** · exit 0 · 21 TAP results · 8 passed, 13 skipped · UID 2000 · <code>entry-00017.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/multithread-test --tap
```

Apache was unavailable, so 13 multithreaded HTTP cases were skipped.


| Case | Result |
|---|---|
| <code>/multithread/no-main-context</code> | SKIP |
| <code>/multithread/basic/async</code> | PASS |
| <code>/multithread/basic/sync</code> | PASS |
| <code>/multithread/basic-ssl/async</code> | SKIP |
| <code>/multithread/basic-ssl/sync</code> | SKIP |
| <code>/multithread/basic-proxy/async</code> | SKIP |
| <code>/multithread/basic-proxy/sync</code> | SKIP |
| <code>/multithread/basic-no-main-thread/async</code> | PASS |
| <code>/multithread/basic-no-main-thread/sync</code> | PASS |
| <code>/multithread/basic-ssl-proxy/async</code> | SKIP |
| <code>/multithread/basic-ssl-proxy/sync</code> | SKIP |
| <code>/multithread/basic-http2/async</code> | SKIP |
| <code>/multithread/basic-http2/sync</code> | SKIP |
| <code>/multithread/basic-no-main-thread-http2/async</code> | SKIP |
| <code>/multithread/basic-no-main-thread-http2/sync</code> | SKIP |
| <code>/multithread/basic-max-conns/async</code> | PASS |
| <code>/multithread/basic-max-conns/sync</code> | PASS |
| <code>/multithread/connections/async</code> | PASS |
| <code>/multithread/connections/sync</code> | PASS |
| <code>/multithread/connections-http2/async</code> | SKIP |
| <code>/multithread/connections-http2/sync</code> | SKIP |

<a id="on-19"></a>

### 19. no-ssl-test.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00018.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test --tap
```


| Case | Result |
|---|---|
| <code>/no-ssl/request-error</code> | PASS |

<a id="on-20"></a>

### 20. ntlm-test.test

**PASS** · exit 0 · 22 TAP results · 14 passed, 8 skipped · UID 2000 · <code>entry-00019.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test --tap
```

Eight authentication cases require /usr/bin/ntlm_auth, which was unavailable.


| Case | Result |
|---|---|
| <code>/ntlm/retry</code> | PASS |
| <code>/ntlm/long-password</code> | PASS |
| <code>/ntlm/builtin/none</code> | PASS |
| <code>/ntlm/builtin/alice</code> | PASS |
| <code>/ntlm/builtin/bob</code> | PASS |
| <code>/ntlm/builtin/basic</code> | PASS |
| <code>/ntlm/winbind/none</code> | SKIP |
| <code>/ntlm/winbind/alice</code> | SKIP |
| <code>/ntlm/winbind/bob</code> | SKIP |
| <code>/ntlm/winbind/basic</code> | SKIP |
| <code>/ntlm/fallback/none</code> | SKIP |
| <code>/ntlm/fallback/alice</code> | SKIP |
| <code>/ntlm/fallback/bob</code> | SKIP |
| <code>/ntlm/fallback/basic</code> | SKIP |
| <code>/ntlm/ssp/none</code> | PASS |
| <code>/ntlm/ssp/alice</code> | PASS |
| <code>/ntlm/ssp/bob</code> | PASS |
| <code>/ntlm/ssp/basic</code> | PASS |
| <code>/ntlm/v2/none</code> | PASS |
| <code>/ntlm/v2/alice</code> | PASS |
| <code>/ntlm/v2/bob</code> | PASS |
| <code>/ntlm/v2/basic</code> | PASS |

<a id="on-21"></a>

### 21. range-test.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00020.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/range-test --tap
```


| Case | Result |
|---|---|
| <code>/ranges/libsoup</code> | PASS |

<a id="on-22"></a>

### 22. redirect-test.test

**PASS** · exit 0 · 29 TAP results · 29 passed · UID 2000 · <code>entry-00021.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/redirect-test --tap
```


| Case | Result |
|---|---|
| <code>/redirect/msg/0-GET-301</code> | PASS |
| <code>/redirect/msg/1-GET-302</code> | PASS |
| <code>/redirect/msg/2-GET-303</code> | PASS |
| <code>/redirect/msg/3-GET-307</code> | PASS |
| <code>/redirect/msg/4-GET-308</code> | PASS |
| <code>/redirect/msg/5-HEAD-301</code> | PASS |
| <code>/redirect/msg/6-HEAD-302</code> | PASS |
| <code>/redirect/msg/7-HEAD-303</code> | PASS |
| <code>/redirect/msg/8-HEAD-307</code> | PASS |
| <code>/redirect/msg/9-HEAD-308</code> | PASS |
| <code>/redirect/msg/10-GET-300</code> | PASS |
| <code>/redirect/msg/11-GET-304</code> | PASS |
| <code>/redirect/msg/12-GET-305</code> | PASS |
| <code>/redirect/msg/13-GET-306</code> | PASS |
| <code>/redirect/msg/14-HEAD-300</code> | PASS |
| <code>/redirect/msg/15-HEAD-304</code> | PASS |
| <code>/redirect/msg/16-HEAD-305</code> | PASS |
| <code>/redirect/msg/17-HEAD-306</code> | PASS |
| <code>/redirect/msg/18-GET-301</code> | PASS |
| <code>/redirect/msg/19-HEAD-301</code> | PASS |
| <code>/redirect/msg/20-POST-301</code> | PASS |
| <code>/redirect/msg/21-POST-302</code> | PASS |
| <code>/redirect/msg/22-POST-303</code> | PASS |
| <code>/redirect/msg/23-POST-307</code> | PASS |
| <code>/redirect/msg/24-GET-302</code> | PASS |
| <code>/redirect/msg/25-GET-302</code> | PASS |
| <code>/redirect/msg/26-GET-302</code> | PASS |
| <code>/redirect/msg/27-GET-302</code> | PASS |
| <code>/redirect/msg/28-GET-302</code> | PASS |

<a id="on-23"></a>

### 23. request-body-test.test

**PASS** · exit 0 · 18 TAP results · 18 passed · UID 2000 · <code>entry-00022.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/request-body-test --tap
```


| Case | Result |
|---|---|
| <code>/request-body/sync/stream</code> | PASS |
| <code>/request-body/sync/bytes</code> | PASS |
| <code>/request-body/sync/restart-stream</code> | PASS |
| <code>/request-body/sync/restart-bytes</code> | PASS |
| <code>/request-body/sync/large</code> | PASS |
| <code>/request-body/sync/empty</code> | PASS |
| <code>/request-body/sync/no-content-type-stream</code> | PASS |
| <code>/request-body/sync/no-content-type-bytes</code> | PASS |
| <code>/request-body/sync/null</code> | PASS |
| <code>/request-body/async/stream</code> | PASS |
| <code>/request-body/async/bytes</code> | PASS |
| <code>/request-body/async/restart-stream</code> | PASS |
| <code>/request-body/async/restart-bytes</code> | PASS |
| <code>/request-body/async/large</code> | PASS |
| <code>/request-body/async/empty</code> | PASS |
| <code>/request-body/async/no-content-type-stream</code> | PASS |
| <code>/request-body/async/no-content-type-bytes</code> | PASS |
| <code>/request-body/async/null</code> | PASS |

<a id="on-24"></a>

### 24. samesite-test.test

**PASS** · exit 0 · 16 TAP results · 16 passed · UID 2000 · <code>entry-00023.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/samesite-test --tap
```


| Case | Result |
|---|---|
| <code>/same-site/top-level-to-same-site</code> | PASS |
| <code>/same-site/top-level-to-same-site-js</code> | PASS |
| <code>/same-site/cross-top-level-to-same-site</code> | PASS |
| <code>/same-site/cross-top-level-to-same-site-js</code> | PASS |
| <code>/same-site/top-level</code> | PASS |
| <code>/same-site/top-level-js</code> | PASS |
| <code>/same-site/cross-top-level</code> | PASS |
| <code>/same-site/cross-top-level-js</code> | PASS |
| <code>/same-site/cross-unsafe-method-top-level-js</code> | PASS |
| <code>/same-site/cross-basic</code> | PASS |
| <code>/same-site/cross-basic-js</code> | PASS |
| <code>/same-site/cross-unsafe-method</code> | PASS |
| <code>/same-site/cross-unsafe-method-js</code> | PASS |
| <code>/same-site/cross-unsafe-method-top-level</code> | PASS |
| <code>/same-site/unsafe-method</code> | PASS |
| <code>/same-site/unsafe-method-js</code> | PASS |

<a id="on-25"></a>

### 25. server-auth-test.test

**PASS** · exit 0 · 12 TAP results · 12 passed · UID 2000 · <code>entry-00024.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test --tap
```


| Case | Result |
|---|---|
| <code>/server-auth/none/bad-user</code> | PASS |
| <code>/server-auth/none/good-user/bad-password</code> | PASS |
| <code>/server-auth/none/good-user/good-password</code> | PASS |
| <code>/server-auth/basic/bad-user</code> | PASS |
| <code>/server-auth/basic/good-user/bad-password</code> | PASS |
| <code>/server-auth/basic/good-user/good-password</code> | PASS |
| <code>/server-auth/digest/bad-user</code> | PASS |
| <code>/server-auth/digest/good-user/bad-password</code> | PASS |
| <code>/server-auth/digest/good-user/good-password</code> | PASS |
| <code>/server-auth/basic+digest/bad-user</code> | PASS |
| <code>/server-auth/basic+digest/good-user/bad-password</code> | PASS |
| <code>/server-auth/basic+digest/good-user/good-password</code> | PASS |

<a id="on-26"></a>

### 26. server-mem-limit-test.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00025.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test --tap
```


| Case | Result |
|---|---|
| <code>/server-mem/range-overlaps</code> | PASS |

<a id="on-27"></a>

### 27. server-test.test

**PASS** · exit 0 · 20 TAP results · 20 passed · UID 2000 · <code>entry-00026.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-test --tap
```


| Case | Result |
|---|---|
| <code>/server/OPTIONS *</code> | PASS |
| <code>/server/..-in-path</code> | PASS |
| <code>/server/invalid-percent-encoding-paths</code> | PASS |
| <code>/server/ipv6</code> | PASS |
| <code>/server/idle-connection-closed</code> | PASS |
| <code>/server/chunked</code> | PASS |
| <code>/server/multiple-content-length</code> | PASS |
| <code>/server/multi/port</code> | PASS |
| <code>/server/multi/scheme</code> | PASS |
| <code>/server/multi/family</code> | PASS |
| <code>/server/import/gsocket</code> | PASS |
| <code>/server/import/fd</code> | PASS |
| <code>/server/accept/iostream</code> | PASS |
| <code>/server/fail/404</code> | PASS |
| <code>/server/fail/500</code> | PASS |
| <code>/server/fail/500-pause</code> | PASS |
| <code>/server/early/stream</code> | PASS |
| <code>/server/early/respond</code> | PASS |
| <code>/server/early/multi</code> | PASS |
| <code>/server/steal/CONNECT</code> | PASS |

<a id="on-28"></a>

### 28. session-test.test

**PASS** · exit 0 · 7 TAP results · 7 passed · UID 2000 · <code>entry-00027.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/session-test --tap
```


| Case | Result |
|---|---|
| <code>/session/SoupSession</code> | PASS |
| <code>/session/priority</code> | PASS |
| <code>/session/priority-change</code> | PASS |
| <code>/session/property</code> | PASS |
| <code>/session/features</code> | PASS |
| <code>/session/queue-order</code> | PASS |
| <code>/session/user-agent</code> | PASS |

<a id="on-29"></a>

### 29. sniffing-test.test

**PASS** · exit 0 · 38 TAP results · 38 passed · UID 2000 · <code>entry-00028.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test --tap
```


| Case | Result |
|---|---|
| <code>/sniffing/nosniff</code> | PASS |
| <code>/sniffing/multiple-headers</code> | PASS |
| <code>/sniffing/parameters</code> | PASS |
| <code>/sniffing/disabled</code> | PASS |
| <code>/sniffing/whitespace</code> | PASS |
| <code>/sniffing/signals/no-sniffer</code> | PASS |
| <code>/sniffing/signals/with-sniffer</code> | PASS |
| <code>/sniffing/apache-bug/binary</code> | PASS |
| <code>/sniffing/apache-bug/text</code> | PASS |
| <code>/sniffing/type/gif</code> | PASS |
| <code>/sniffing/type/mbox</code> | PASS |
| <code>/sniffing/type/html-in-text-context</code> | PASS |
| <code>/sniffing/type/text-binary</code> | PASS |
| <code>/sniffing/type/html-binary</code> | PASS |
| <code>/sniffing/type/ps</code> | PASS |
| <code>/sniffing/type/unknown-html</code> | PASS |
| <code>/sniffing/type/unknown-gif</code> | PASS |
| <code>/sniffing/type/unknown-mbox</code> | PASS |
| <code>/sniffing/type/unknown-empty</code> | PASS |
| <code>/sniffing/type/unknown-binary</code> | PASS |
| <code>/sniffing/type/unknown-leading-space</code> | PASS |
| <code>/sniffing/type/unknown-xml</code> | PASS |
| <code>/sniffing/type/xml</code> | PASS |
| <code>/sniffing/type/xml+xml</code> | PASS |
| <code>/sniffing/type/application-xml</code> | PASS |
| <code>/sniffing/type/html/html</code> | PASS |
| <code>/sniffing/type/html/rss</code> | PASS |
| <code>/sniffing/type/html/atom</code> | PASS |
| <code>/sniffing/type/html/rdf</code> | PASS |
| <code>/sniffing/type/image/gif</code> | PASS |
| <code>/sniffing/type/image/png</code> | PASS |
| <code>/sniffing/type/image/jpeg</code> | PASS |
| <code>/sniffing/type/image/webp</code> | PASS |
| <code>/sniffing/type/audio/wav</code> | PASS |
| <code>/sniffing/type/audio/aiff</code> | PASS |
| <code>/sniffing/type/audio/ogg</code> | PASS |
| <code>/sniffing/type/video/webm</code> | PASS |
| <code>/sniffing/type/video/mp4</code> | PASS |

<a id="on-30"></a>

### 30. ssl-test.test

**PASS** · exit 0 · 7 TAP results · 7 passed · UID 2000 · <code>entry-00029.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/ssl-test --tap
```


| Case | Result |
|---|---|
| <code>/ssl/tls-interaction</code> | PASS |
| <code>/ssl/tls-interaction-msg</code> | PASS |
| <code>/ssl/tls-interaction/preconnect</code> | PASS |
| <code>/ssl/strictness/strict/with-ca</code> | PASS |
| <code>/ssl/strictness/strict/without-ca</code> | PASS |
| <code>/ssl/strictness/non-strict/with-ca</code> | PASS |
| <code>/ssl/strictness/non-strict/without-ca</code> | PASS |

<a id="on-31"></a>

### 31. streaming-test.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00030.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/streaming-test --tap
```


| Case | Result |
|---|---|
| <code>/streaming/chunked</code> | PASS |
| <code>/streaming/content-length</code> | PASS |
| <code>/streaming/eof</code> | PASS |
| <code>/streaming/skip</code> | PASS |

<a id="on-32"></a>

### 32. timeout-test.test

**PASS** · exit 0 · 4 TAP results · 4 passed · UID 2000 · <code>entry-00031.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/timeout-test --tap
```


| Case | Result |
|---|---|
| <code>/timeout/http/async</code> | PASS |
| <code>/timeout/http/sync</code> | PASS |
| <code>/timeout/https/async</code> | PASS |
| <code>/timeout/https/sync</code> | PASS |

<a id="on-33"></a>

### 33. tld-test.test

**PASS** · exit 0 · 2 TAP results · 2 passed · UID 2000 · <code>entry-00032.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/tld-test --tap
```


| Case | Result |
|---|---|
| <code>/tld/inet</code> | PASS |
| <code>/tld/non-inet</code> | PASS |

<a id="on-34"></a>

### 34. unix-socket-test.test

**PASS** · exit 0 · 1 TAP results · 1 passed · UID 2000 · <code>entry-00033.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test --tap
```


| Case | Result |
|---|---|
| <code>/unix-socket/load-uri</code> | PASS |

<a id="on-35"></a>

### 35. uri-parsing-test.test

**PASS** · exit 0 · 5 TAP results · 5 passed · UID 2000 · <code>entry-00034.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test --tap
```


| Case | Result |
|---|---|
| <code>/data</code> | PASS |
| <code>/path_and_query</code> | PASS |
| <code>/uri/equality</code> | PASS |
| <code>/uri/copy</code> | PASS |
| <code>/uri/valid</code> | PASS |

<a id="on-36"></a>

### 36. websocket-test.test

**PASS** · exit 0 · 68 TAP results · 68 passed · UID 2000 · <code>entry-00035.log</code>

```sh
/usr/libexec/installed-tests/libsoup-3.0/websocket-test --tap
```


Case results · [1–68](cases/riscv64-on-36-1.md)


<details>
<summary>Installation, verification and smoke commands</summary>

**install** · exit 0

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201on.riscv64.rpm
```

**installed-nevra** · exit 0

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
```

**dependency-check** · exit 0

```sh
dnf check
```

**rpm-verify** · exit 0

```sh
rpm -V libsoup
```

**smoke-0** · exit 0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

</details>
