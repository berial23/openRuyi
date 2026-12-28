# strace · riscv64 · Record some test commands, actual outputs and results

**Installed tests** · With `--enable-install-tests=yes`, strace installs the syscall tests and their support files.

| Arch | `%bcond tests` | Entries | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|
| x86_64 | 0 (off) | 0 | – | – | – |
| x86_64 | 1 (on) | 1,467 | 1,260 | 199 | 8 |
| riscv64 | 0 (off) | 0 | – | – | – |
| riscv64 | 1 (on) | 1,467 | 1,211 | 250 | 6 |

Six scripts failed on each architecture because the installed binary lacks stack tracing support. Two additional `linkat` tests failed on x86_64 while parsing SELinux contexts.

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
