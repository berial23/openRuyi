# websocket-test.test · 1–68

[Back to the test item](../riscv64-commands-and-output.md#on-36)

One invocation produced these results. Its exit status was <code>0</code>.

```sh
/usr/libexec/installed-tests/libsoup-3.0/websocket-test --tap
```

68 passed.

| Case | Result |
|---|---|
| <code>/websocket/soup/handshake</code> | PASS |
| <code>/websocket/soup/handshake-error</code> | PASS |
| <code>/websocket/soup/send-client-to-server</code> | PASS |
| <code>/websocket/soup/send-server-to-client</code> | PASS |
| <code>/websocket/soup/send-big-packets</code> | PASS |
| <code>/websocket/soup/send-exceeding-client-max-payload-size</code> | PASS |
| <code>/websocket/soup/send-exceeding-server-max-payload-size</code> | PASS |
| <code>/websocket/soup/send-exceeding-client-max-message-size</code> | PASS |
| <code>/websocket/soup/send-exceeding-server-max-message-size</code> | PASS |
| <code>/websocket/soup/send-empty-packets</code> | PASS |
| <code>/websocket/soup/send-bad-data</code> | PASS |
| <code>/websocket/soup/close-clean-client</code> | PASS |
| <code>/websocket/soup/close-clean-server</code> | PASS |
| <code>/websocket/soup/message-after-closing</code> | PASS |
| <code>/websocket/soup/server-unref-connection-on-close</code> | PASS |
| <code>/websocket/soup/protocol-negotiate</code> | PASS |
| <code>/websocket/soup/protocol-mismatch</code> | PASS |
| <code>/websocket/soup/protocol-server-any</code> | PASS |
| <code>/websocket/soup/protocol-client-any</code> | PASS |
| <code>/websocket/soup/server-receive-unmasked-frame</code> | PASS |
| <code>/websocket/soup/deflate-handshake</code> | PASS |
| <code>/websocket/soup/deflate-disabled-in-message</code> | PASS |
| <code>/websocket/soup/deflate-send-client-to-server</code> | PASS |
| <code>/websocket/soup/deflate-send-server-to-client</code> | PASS |
| <code>/websocket/soup/deflate-send-big-packets</code> | PASS |
| <code>/websocket/soup/deflate-send-empty-packets</code> | PASS |
| <code>/websocket/soup/client-context</code> | PASS |
| <code>/websocket/soup/cookies-in-request</code> | PASS |
| <code>/websocket/soup/cookies-in-response</code> | PASS |
| <code>/websocket/soup/connection-error</code> | PASS |
| <code>/websocket/soup/bad-length-masked</code> | PASS |
| <code>/websocket/direct/send-client-to-server</code> | PASS |
| <code>/websocket/direct/keepalive-pong-timeout</code> | PASS |
| <code>/websocket/direct/send-server-to-client</code> | PASS |
| <code>/websocket/direct/send-big-packets</code> | PASS |
| <code>/websocket/direct/send-exceeding-client-max-payload-size</code> | PASS |
| <code>/websocket/direct/send-exceeding-server-max-payload-size</code> | PASS |
| <code>/websocket/direct/send-exceeding-client-max-message-size</code> | PASS |
| <code>/websocket/direct/send-exceeding-server-max-message-size</code> | PASS |
| <code>/websocket/direct/send-empty-packets</code> | PASS |
| <code>/websocket/direct/send-bad-data</code> | PASS |
| <code>/websocket/direct/close-clean-client</code> | PASS |
| <code>/websocket/direct/close-clean-server</code> | PASS |
| <code>/websocket/direct/message-after-closing</code> | PASS |
| <code>/websocket/direct/close-after-close</code> | PASS |
| <code>/websocket/direct/protocol-negotiate</code> | PASS |
| <code>/websocket/direct/protocol-negotiate-case-sensitive</code> | PASS |
| <code>/websocket/direct/protocol-mismatch</code> | PASS |
| <code>/websocket/direct/protocol-server-any</code> | PASS |
| <code>/websocket/direct/protocol-client-any</code> | PASS |
| <code>/websocket/direct/invalid-protocols-ignored</code> | PASS |
| <code>/websocket/direct/invalid-protocols-rejected</code> | PASS |
| <code>/websocket/direct/receive-fragmented</code> | PASS |
| <code>/websocket/direct/receive-invalid-encode-length-16</code> | PASS |
| <code>/websocket/direct/receive-invalid-encode-length-64</code> | PASS |
| <code>/websocket/direct/client-receive-masked-frame</code> | PASS |
| <code>/websocket/direct/server-receive-unmasked-frame</code> | PASS |
| <code>/websocket/direct/deflate-negotiate</code> | PASS |
| <code>/websocket/direct/deflate-disabled-in-message</code> | PASS |
| <code>/websocket/direct/deflate-send-client-to-server</code> | PASS |
| <code>/websocket/direct/deflate-send-server-to-client</code> | PASS |
| <code>/websocket/direct/deflate-send-big-packets</code> | PASS |
| <code>/websocket/direct/deflate-send-empty-packets</code> | PASS |
| <code>/websocket/direct/deflate-receive-fragmented</code> | PASS |
| <code>/websocket/direct/deflate-receive-fragmented-error</code> | PASS |
| <code>/websocket/direct/fragment-assembly-corruption</code> | PASS |
| <code>/websocket/direct/bad-length-masked</code> | PASS |
| <code>/websocket/direct/bad-length-unmasked</code> | PASS |
