# strace · x86_64 · Record some test commands, actual outputs and results

**Installed tests · 1,467 entries (1,260 passed, 8 failed, 199 skipped)**

Six scripts require stack tracing, which is unavailable in this build. Two `linkat` scripts also failed while parsing SELinux contexts.

**Build-time tests** · `--enable-install-tests=yes` moves compilation of the test programs from `%check` to `%build`. Both settings ran the same 1,461 checks. 1,296 passed and 165 were skipped.

<a id="x86_64-off"></a>

<a id="x86_64-on"></a>

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "srcdir": "/tmp/tester/strace-source-support",
    "STRACE": "/usr/bin/strace",
    "TIMEOUT_DURATION": "300",
    "SIZEOF_LONG": "8",
    "SIZEOF_KERNEL_LONG_T": "8",
    "STRACE_ARCH": "x86_64",
    "STRACE_NATIVE_ARCH": "x86_64"
  }
}
```

</details>

| Result | Entries | Commands and output by entry |
|---|---:|---|
| FAIL | 8 | [1–8](details/x86_64-on-fail-1.md) |
| SKIP | 199 | [1–110](details/x86_64-on-skip-1.md) · [111–199](details/x86_64-on-skip-2.md) |
| PASS | 1260 | [1–110](details/x86_64-on-pass-1.md) · [111–220](details/x86_64-on-pass-2.md) · [221–330](details/x86_64-on-pass-3.md) · [331–440](details/x86_64-on-pass-4.md) · [441–550](details/x86_64-on-pass-5.md) · [551–660](details/x86_64-on-pass-6.md) · [661–770](details/x86_64-on-pass-7.md) · [771–880](details/x86_64-on-pass-8.md) · [881–990](details/x86_64-on-pass-9.md) · [991–1100](details/x86_64-on-pass-10.md) · [1101–1210](details/x86_64-on-pass-11.md) · [1211–1260](details/x86_64-on-pass-12.md) |
