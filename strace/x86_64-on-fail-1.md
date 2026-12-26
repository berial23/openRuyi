# strace · x86_64 · ON · FAIL

[Return to the architecture report](x86_64-commands-and-output.md) · [Scripts and logs](appendix.md)

Each row records one installed syscall test. The script checks the decoding or behavior named in its filename.

| Script | Actual command | Result | Exit | Log |
|---|---|---|---:|---|
| <code>linkat--secontext.gen.test</code> | <code>sh /usr/libexec/strace/tests/linkat--secontext.gen.test</code> | FAIL | 1 | <code>supplements/supplement07/entry-00000.log</code> |
| <code>linkat--secontext_full.gen.test</code> | <code>sh /usr/libexec/strace/tests/linkat--secontext_full.gen.test</code> | FAIL | 1 | <code>supplements/supplement07/entry-00001.log</code> |
| <code>strace-k-demangle.test</code> | <code>sh /usr/libexec/strace/tests/strace-k-demangle.test</code> | FAIL | 1 | <code>entry-01339.log</code> |
| <code>strace-k-p.test</code> | <code>sh /usr/libexec/strace/tests/strace-k-p.test</code> | FAIL | 1 | <code>entry-01340.log</code> |
| <code>strace-k-with-depth-limit.test</code> | <code>sh /usr/libexec/strace/tests/strace-k-with-depth-limit.test</code> | FAIL | 1 | <code>entry-01341.log</code> |
| <code>strace-k.test</code> | <code>sh /usr/libexec/strace/tests/strace-k.test</code> | FAIL | 1 | <code>entry-01342.log</code> |
| <code>strace-kk-p.test</code> | <code>sh /usr/libexec/strace/tests/strace-kk-p.test</code> | FAIL | 1 | <code>entry-01343.log</code> |
| <code>strace-kk.test</code> | <code>sh /usr/libexec/strace/tests/strace-kk.test</code> | FAIL | 1 | <code>entry-01344.log</code> |
