# strace · riscv64 · PASS · 111–220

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

Only program outcomes were recorded.

<a id="on-155"></a>

## 155. faccessat-y--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-156"></a>

## 156. faccessat-y--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-157"></a>

## 157. faccessat-y--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-158"></a>

## 158. faccessat-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fae087fff: Bad address
```

</details>

<a id="on-159"></a>

## 159. faccessat-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f7fd93fff: Bad address
```

</details>

<a id="on-160"></a>

## 160. faccessat.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f901f5fff: Bad address
```

</details>

<a id="on-161"></a>

## 161. faccessat2-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat2-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9b9b2fff: Bad address
```

</details>

<a id="on-162"></a>

## 162. faccessat2-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat2-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8722ffff: Bad address
```

</details>

<a id="on-163"></a>

## 163. faccessat2-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat2-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f94017fff: Bad address
```

</details>

<a id="on-164"></a>

## 164. faccessat2.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat2.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fac52bfff: Bad address
```

</details>

<a id="on-165"></a>

## 165. fadvise64.test · PASS

```sh
sh /usr/libexec/strace/tests/fadvise64.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-167"></a>

## 167. fallocate.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fallocate.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-168"></a>

## 168. fanotify_init.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_init.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-169"></a>

## 169. fanotify_mark--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-170"></a>

## 170. fanotify_mark--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-171"></a>

## 171. fanotify_mark--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-172"></a>

## 172. fanotify_mark--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-173"></a>

## 173. fanotify_mark-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3fb0c4cfc0: Bad address
```

</details>

<a id="on-174"></a>

## 174. fanotify_mark-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9e56efc0: Bad address
```

</details>

<a id="on-175"></a>

## 175. fanotify_mark-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3faacaefc0: Bad address
```

</details>

<a id="on-176"></a>

## 176. fanotify_mark.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fanotify_mark.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9c57bfc0: Bad address
```

</details>

<a id="on-177"></a>

## 177. fchdir.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchdir.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-178"></a>

## 178. fchmod--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-179"></a>

## 179. fchmod--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-180"></a>

## 180. fchmod--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-181"></a>

## 181. fchmod--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-182"></a>

## 182. fchmod-y--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-183"></a>

## 183. fchmod-y--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-184"></a>

## 184. fchmod-y--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-185"></a>

## 185. fchmod-y--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-186"></a>

## 186. fchmod-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-187"></a>

## 187. fchmod.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmod.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-188"></a>

## 188. fchmodat--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-189"></a>

## 189. fchmodat--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-190"></a>

## 190. fchmodat--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-191"></a>

## 191. fchmodat--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-192"></a>

## 192. fchmodat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-193"></a>

## 193. fchmodat2--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-194"></a>

## 194. fchmodat2--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-195"></a>

## 195. fchmodat2--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-196"></a>

## 196. fchmodat2--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-197"></a>

## 197. fchmodat2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchmodat2.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-198"></a>

## 198. fchown.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchown.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-200"></a>

## 200. fchownat--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchownat--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-201"></a>

## 201. fchownat--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchownat--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-202"></a>

## 202. fchownat--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchownat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-203"></a>

## 203. fchownat--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchownat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-204"></a>

## 204. fchownat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fchownat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-206"></a>

## 206. fcntl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fcntl.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 32) @0x3f82512fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8250cfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f82500fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f824fafe1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824eeff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824e8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824e2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824dcff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824d0ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824c4ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824b8ff9
/usr/bin/strace: umoven: short read (6 < 8) @0x3f824b8ffa
/usr/bin/strace: umoven: short read (5 < 8) @0x3f824b8ffb
/usr/bin/strace: umoven: short read (4 < 8) @0x3f824b8ffc
/usr/bin/strace: umoven: short read (3 < 8) @0x3f824b8ffd
/usr/bin/strace: umoven: short read (2 < 8) @0x3f824b8ffe
/usr/bin/strace: umoven: short read (1 < 8) @0x3f824b8fff
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824b2ff9
/usr/bin/strace: umoven: short read (6 < 8) @0x3f824b2ffa
/usr/bin/strace: umoven: short read (5 < 8) @0x3f824b2ffb
/usr/bin/strace: umoven: short read (4 < 8) @0x3f824b2ffc
/usr/bin/strace: umoven: short read (3 < 8) @0x3f824b2ffd
/usr/bin/strace: umoven: short read (2 < 8) @0x3f824b2ffe
/usr/bin/strace: umoven: short read (1 < 8) @0x3f824b2fff
/usr/bin/strace: umoven: short read (7 < 8) @0x3f824acff9
/usr/bin/strace: umoven: short read (6 < 8) @0x3f824acffa
/usr/bin/strace: umoven: short read (5 < 8) @0x3f824acffb
/usr/bin/strace: umoven: short read (4 < 8) @0x3f824acffc
/usr/bin/strace: umoven: short read (3 < 8) @0x3f824acffd
/usr/bin/strace: umoven: short read (2 < 8) @0x3f824acffe
/usr/bin/strace: umoven: short read (1 < 8) @0x3f824acfff
```

</details>

<a id="on-209"></a>

## 209. fdatasync.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fdatasync.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-210"></a>

## 210. fflush.test · PASS

```sh
sh /usr/libexec/strace/tests/fflush.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-211"></a>

## 211. file_getattr-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9618cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9618cfff: Bad address
```

</details>

<a id="on-212"></a>

## 212. file_getattr-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8da39fe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8da2dfff: Bad address
```

</details>

<a id="on-213"></a>

## 213. file_getattr-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbe68bfe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fbe67ffff: Bad address
```

</details>

<a id="on-214"></a>

## 214. file_getattr-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb9f4afe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb9f3efff: Bad address
```

</details>

<a id="on-215"></a>

## 215. file_getattr-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fa820bfe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa81fffff: Bad address
```

</details>

<a id="on-216"></a>

## 216. file_getattr-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f96f60fff: Bad address
```

</details>

<a id="on-217"></a>

## 217. file_getattr-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f919f1fff: Bad address
```

</details>

<a id="on-218"></a>

## 218. file_getattr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_getattr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb575bfff: Bad address
```

</details>

<a id="on-224"></a>

## 224. file_setattr-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9610afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f9610afff: Bad address
```

</details>

<a id="on-225"></a>

## 225. file_setattr-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fa2076fe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa206afff: Bad address
```

</details>

<a id="on-226"></a>

## 226. file_setattr-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb7fd9fe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fb7fcdfff: Bad address
```

</details>

<a id="on-227"></a>

## 227. file_setattr-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3f88868fe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8885cfff: Bad address
```

</details>

<a id="on-228"></a>

## 228. file_setattr-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3f81038fe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8102cfff: Bad address
```

</details>

<a id="on-229"></a>

## 229. file_setattr-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fa998afe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa997efff: Bad address
```

</details>

<a id="on-230"></a>

## 230. file_setattr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/file_setattr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8e9fefe9
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8e9f2fff: Bad address
```

</details>

<a id="on-231"></a>

## 231. filter-unavailable.test · PASS

```sh
sh /usr/libexec/strace/tests/filter-unavailable.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-232"></a>

## 232. filter_seccomp-exitkill.test · PASS

```sh
sh /usr/libexec/strace/tests/filter_seccomp-exitkill.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/tmp/tester/strace-source-support/kill-on-exit.sh: line 78:  3034 Killed                     $STRACE -d -D -I2 -f -e/exit "$@" ./script > "$OUT" 2> "$LOG"
```

</details>

<a id="on-233"></a>

## 233. filter_seccomp-flag.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/filter_seccomp-flag.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-234"></a>

## 234. filter_seccomp-perf.test · PASS

```sh
sh /usr/libexec/strace/tests/filter_seccomp-perf.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-235"></a>

## 235. filter_seccomp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/filter_seccomp.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-236"></a>

## 236. filtering_fd-syntax.test · PASS

```sh
sh /usr/libexec/strace/tests/filtering_fd-syntax.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-237"></a>

## 237. filtering_syscall-syntax.test · PASS

```sh
sh /usr/libexec/strace/tests/filtering_syscall-syntax.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-238"></a>

## 238. finit_module.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/finit_module.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (8 < 33) @0x3f93bd4ff8: Bad address
```

</details>

<a id="on-239"></a>

## 239. first_exec_failure.test · PASS

```sh
sh /usr/libexec/strace/tests/first_exec_failure.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-240"></a>

## 240. flock.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/flock.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-242"></a>

## 242. fork-f.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fork-f.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-243"></a>

## 243. fsconfig-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsconfig-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3f9d349000: Bad address
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3f9d349000: Bad address
```

</details>

<a id="on-244"></a>

## 244. fsconfig.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsconfig.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-245"></a>

## 245. fsmount.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsmount.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-246"></a>

## 246. fsopen.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsopen.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-247"></a>

## 247. fspick-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fspick-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3fbab87000: Bad address
```

</details>

<a id="on-248"></a>

## 248. fspick.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fspick.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-249"></a>

## 249. fstat-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fstat-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/fstat-Xabbrev.dir/stat.sample"
```

</details>

<a id="on-250"></a>

## 250. fstat-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fstat-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/fstat-Xraw.dir/stat.sample"
```

</details>

<a id="on-251"></a>

## 251. fstat-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fstat-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/fstat-Xverbose.dir/stat.sample"
```

</details>

<a id="on-252"></a>

## 252. fstat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fstat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/fstat.dir/stat.sample"
```

</details>

<a id="on-258"></a>

## 258. fstatfs.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fstatfs.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-260"></a>

## 260. fsync-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsync-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-261"></a>

## 261. fsync.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/fsync.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-262"></a>

## 262. ftruncate.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ftruncate.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-264"></a>

## 264. futex.test · PASS

```sh
sh /usr/libexec/strace/tests/futex.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-265"></a>

## 265. futex_requeue-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_requeue-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-266"></a>

## 266. futex_requeue-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_requeue-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-267"></a>

## 267. futex_requeue-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_requeue-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-268"></a>

## 268. futex_requeue.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_requeue.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-269"></a>

## 269. futex_wait-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wait-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-270"></a>

## 270. futex_wait-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wait-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-271"></a>

## 271. futex_wait-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wait-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-272"></a>

## 272. futex_wait.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wait.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-273"></a>

## 273. futex_waitv.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_waitv.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3f89e7bfe9
```

</details>

<a id="on-274"></a>

## 274. futex_wake-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wake-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-275"></a>

## 275. futex_wake-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wake-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-276"></a>

## 276. futex_wake-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wake-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-277"></a>

## 277. futex_wake.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/futex_wake.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-279"></a>

## 279. get_mempolicy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/get_mempolicy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-280"></a>

## 280. get_regs.test · PASS

```sh
sh /usr/libexec/strace/tests/get_regs.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-281"></a>

## 281. getcpu.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/getcpu.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-282"></a>

## 282. getcwd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/getcwd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-285"></a>

## 285. getdents64-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/getdents64-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
