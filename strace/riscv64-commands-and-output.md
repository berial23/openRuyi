# strace · riscv64 · Record some test commands, actual outputs and results

**Installed tests · 1,467 entries (1,211 passed, 6 failed, 250 skipped)**

Six scripts require stack tracing, which is unavailable in this build.

**Build-time tests** · `--enable-install-tests=yes` moves compilation of the test programs from `%check` to `%build`. Both settings ran the same 1,461 checks. 1,213 passed and 248 were skipped.

<a id="riscv64-off"></a>

<a id="riscv64-on"></a>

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
    "STRACE_ARCH": "riscv64",
    "STRACE_NATIVE_ARCH": "riscv64"
  }
}
```

</details>

| Result | Entries | Commands and output by entry |
|---|---:|---|
| FAIL | 6 | [1–6](details/riscv64-on-fail-1.md) |
| SKIP | 250 | [1–110](details/riscv64-on-skip-1.md) · [111–220](details/riscv64-on-skip-2.md) · [221–250](details/riscv64-on-skip-3.md) |
| PASS | 1211 | [1–110](details/riscv64-on-pass-1.md) · [111–220](details/riscv64-on-pass-2.md) · [221–330](details/riscv64-on-pass-3.md) · [331–440](details/riscv64-on-pass-4.md) · [441–550](details/riscv64-on-pass-5.md) · [551–660](details/riscv64-on-pass-6.md) · [661–770](details/riscv64-on-pass-7.md) · [771–880](details/riscv64-on-pass-8.md) · [881–990](details/riscv64-on-pass-9.md) · [991–1100](details/riscv64-on-pass-10.md) · [1101–1210](details/riscv64-on-pass-11.md) · [1211–1211](details/riscv64-on-pass-12.md) |
