# strace · riscv64 · PASS · 1–110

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

<a id="on-3"></a>

## 3. accept.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/accept.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-4"></a>

## 4. accept4.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/accept4.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-10"></a>

## 10. acct.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/acct.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-11"></a>

## 11. add_key.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/add_key.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6f3ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x3f9a6edffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x3f9a6e7ffb
```

</details>

<a id="on-12"></a>

## 12. adjtimex.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/adjtimex.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-13"></a>

## 13. aio.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/aio.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-14"></a>

## 14. aio_pgetevents.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/aio_pgetevents.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-24"></a>

## 24. at_fdcwd-pathmax.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/at_fdcwd-pathmax.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-25"></a>

## 25. attach-f-p.test · PASS

```sh
sh /usr/libexec/strace/tests/attach-f-p.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-26"></a>

## 26. attach-p-cmd.test · PASS

```sh
sh /usr/libexec/strace/tests/attach-p-cmd.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-27"></a>

## 27. bexecve.test · PASS

```sh
sh /usr/libexec/strace/tests/bexecve.test
```

<details>
<summary>Command output · exit 0</summary>

```text




```

</details>

<a id="on-32"></a>

## 32. bpf-success-long-y.test · PASS

```sh
sh /usr/libexec/strace/tests/bpf-success-long-y.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fbdfeefdd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbdfeefe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (43 < 44) @0x3fbdfeefd5
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fbdfeefc5
/usr/bin/strace: umoven: short read (63 < 64) @0x3fbdfeefc1
/usr/bin/strace: umoven: short read (71 < 72) @0x3fbdfeefb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fbdfeefb5
/usr/bin/strace: umoven: short read (79 < 80) @0x3fbdfeefb1
/usr/bin/strace: umoven: short read (91 < 92) @0x3fbdfeefa5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbdfeefe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fbdfeefc1
/usr/bin/strace: umoven: short read (67 < 68) @0x3fbdfeefbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fbdfeefb9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fbdfeefc1
/usr/bin/strace: umoven: short read (127 < 128) @0x3fbdfeef81
/usr/bin/strace: umoven: short read (139 < 140) @0x3fbdfeef75
/usr/bin/strace: umoven: short read (143 < 144) @0x3fbdfeef71
/usr/bin/strace: umoven: short read (147 < 148) @0x3fbdfeef6d
/usr/bin/strace: umoven: short read (151 < 152) @0x3fbdfeef69
/usr/bin/strace: umoven: short read (167 < 168) @0x3fbdfeef59
/usr/bin/strace: umoven: short read (167 < 168) @0x3fbdfeef59
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbdfeefc9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fbdfeefb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fbdfeefb5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fbdfeefc1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbdfeefe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbdfeefc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbdfeefc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fbdfeefd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbdfeefc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbdfeefe5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbdfeefe9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbdfeefe9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbdfeefd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fbdfeefc5
/usr/bin/strace: umoven: short read (59 < 60) @0x3fbdfeefc5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbdfeefe1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbdfeeff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbdfeeffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbdfeeff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbdfeeff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fbdfeefed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbdfeef01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fbdfee001
```

</details>

<a id="on-33"></a>

## 33. bpf-success-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/bpf-success-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3f8c39dfdd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8c39dfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (43 < 44) @0x3f8c39dfd5
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (59 < 60) @0x3f8c39dfc5
/usr/bin/strace: umoven: short read (63 < 64) @0x3f8c39dfc1
/usr/bin/strace: umoven: short read (71 < 72) @0x3f8c39dfb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3f8c39dfb5
/usr/bin/strace: umoven: short read (79 < 80) @0x3f8c39dfb1
/usr/bin/strace: umoven: short read (91 < 92) @0x3f8c39dfa5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8c39dfe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f8c39dfc1
/usr/bin/strace: umoven: short read (67 < 68) @0x3f8c39dfbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3f8c39dfb9
/usr/bin/strace: umoven: short read (63 < 64) @0x3f8c39dfc1
/usr/bin/strace: umoven: short read (127 < 128) @0x3f8c39df81
/usr/bin/strace: umoven: short read (139 < 140) @0x3f8c39df75
/usr/bin/strace: umoven: short read (143 < 144) @0x3f8c39df71
/usr/bin/strace: umoven: short read (147 < 148) @0x3f8c39df6d
/usr/bin/strace: umoven: short read (151 < 152) @0x3f8c39df69
/usr/bin/strace: umoven: short read (167 < 168) @0x3f8c39df59
/usr/bin/strace: umoven: short read (167 < 168) @0x3f8c39df59
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f8c39dfc9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f8c39dfb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3f8c39dfb5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (63 < 64) @0x3f8c39dfc1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8c39dfe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f8c39dfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f8c39dfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c39dfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f8c39dfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f8c39dfe5
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8c39dfe9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8c39dfe9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c39dfd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (59 < 60) @0x3f8c39dfc5
/usr/bin/strace: umoven: short read (59 < 60) @0x3f8c39dfc5
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c39dfe1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8c39dff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8c39dffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (11 < 12) @0x3f8c39dff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8c39dff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f8c39dfed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f8c39df01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f8c39d001
```

</details>

<a id="on-34"></a>

## 34. bpf-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/bpf-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fb0d53fdd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0d53fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (43 < 44) @0x3fb0d53fd5
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb0d53fc5
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb0d53fc1
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb0d53fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fb0d53fb5
/usr/bin/strace: umoven: short read (79 < 80) @0x3fb0d53fb1
/usr/bin/strace: umoven: short read (91 < 92) @0x3fb0d53fa5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0d53fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb0d53fc1
/usr/bin/strace: umoven: short read (67 < 68) @0x3fb0d53fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb0d53fb9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb0d53fc1
/usr/bin/strace: umoven: short read (127 < 128) @0x3fb0d53f81
/usr/bin/strace: umoven: short read (139 < 140) @0x3fb0d53f75
/usr/bin/strace: umoven: short read (143 < 144) @0x3fb0d53f71
/usr/bin/strace: umoven: short read (147 < 148) @0x3fb0d53f6d
/usr/bin/strace: umoven: short read (151 < 152) @0x3fb0d53f69
/usr/bin/strace: umoven: short read (167 < 168) @0x3fb0d53f59
/usr/bin/strace: umoven: short read (167 < 168) @0x3fb0d53f59
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb0d53fc9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb0d53fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fb0d53fb5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb0d53fc1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0d53fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb0d53fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb0d53fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb0d53fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb0d53fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb0d53fe5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0d53fe9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0d53fe9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb0d53fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb0d53fc5
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb0d53fc5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb0d53fe1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb0d53ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb0d53ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb0d53ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb0d53ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb0d53fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb0d53f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb0d53001
```

</details>

<a id="on-35"></a>

## 35. bpf-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/bpf-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3f80574fdd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (23 < 24) @0x3f80574fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (43 < 44) @0x3f80574fd5
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (59 < 60) @0x3f80574fc5
/usr/bin/strace: umoven: short read (63 < 64) @0x3f80574fc1
/usr/bin/strace: umoven: short read (71 < 72) @0x3f80574fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3f80574fb5
/usr/bin/strace: umoven: short read (79 < 80) @0x3f80574fb1
/usr/bin/strace: umoven: short read (91 < 92) @0x3f80574fa5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (23 < 24) @0x3f80574fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f80574fc1
/usr/bin/strace: umoven: short read (67 < 68) @0x3f80574fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3f80574fb9
/usr/bin/strace: umoven: short read (63 < 64) @0x3f80574fc1
/usr/bin/strace: umoven: short read (127 < 128) @0x3f80574f81
/usr/bin/strace: umoven: short read (139 < 140) @0x3f80574f75
/usr/bin/strace: umoven: short read (143 < 144) @0x3f80574f71
/usr/bin/strace: umoven: short read (147 < 148) @0x3f80574f6d
/usr/bin/strace: umoven: short read (151 < 152) @0x3f80574f69
/usr/bin/strace: umoven: short read (167 < 168) @0x3f80574f59
/usr/bin/strace: umoven: short read (167 < 168) @0x3f80574f59
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f80574fc9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f80574fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3f80574fb5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (63 < 64) @0x3f80574fc1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (23 < 24) @0x3f80574fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f80574fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f80574fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (39 < 40) @0x3f80574fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f80574fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f80574fe5
/usr/bin/strace: umoven: short read (23 < 24) @0x3f80574fe9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f80574fe9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f80574fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (59 < 60) @0x3f80574fc5
/usr/bin/strace: umoven: short read (59 < 60) @0x3f80574fc5
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f80574fe1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f80574ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (3 < 4) @0x3f80574ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (11 < 12) @0x3f80574ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f80574ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f80574fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3f80574f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3f80574001
```

</details>

<a id="on-36"></a>

## 36. bpf.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/bpf.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fb99d5fdd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb99d5fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (43 < 44) @0x3fb99d5fd5
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb99d5fc5
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb99d5fc1
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb99d5fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fb99d5fb5
/usr/bin/strace: umoven: short read (79 < 80) @0x3fb99d5fb1
/usr/bin/strace: umoven: short read (91 < 92) @0x3fb99d5fa5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb99d5fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb99d5fc1
/usr/bin/strace: umoven: short read (67 < 68) @0x3fb99d5fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb99d5fb9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb99d5fc1
/usr/bin/strace: umoven: short read (127 < 128) @0x3fb99d5f81
/usr/bin/strace: umoven: short read (139 < 140) @0x3fb99d5f75
/usr/bin/strace: umoven: short read (143 < 144) @0x3fb99d5f71
/usr/bin/strace: umoven: short read (147 < 148) @0x3fb99d5f6d
/usr/bin/strace: umoven: short read (151 < 152) @0x3fb99d5f69
/usr/bin/strace: umoven: short read (167 < 168) @0x3fb99d5f59
/usr/bin/strace: umoven: short read (167 < 168) @0x3fb99d5f59
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb99d5fc9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb99d5fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x3fb99d5fb5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb99d5fc1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb99d5fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb99d5fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb99d5fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb99d5fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb99d5fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb99d5fe5
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb99d5fe9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb99d5fe9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb99d5fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb99d5fc5
/usr/bin/strace: umoven: short read (59 < 60) @0x3fb99d5fc5
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb99d5fe1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb99d5ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb99d5ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (11 < 12) @0x3fb99d5ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb99d5ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb99d5fed
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb99d5f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x3fb99d5001
```

</details>

<a id="on-37"></a>

## 37. brk.test · PASS

```sh
sh /usr/libexec/strace/tests/brk.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-38"></a>

## 38. btrfs-X.test · PASS

```sh
sh /usr/libexec/strace/tests/btrfs-X.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-39"></a>

## 39. btrfs-v.test · PASS

```sh
sh /usr/libexec/strace/tests/btrfs-v.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-40"></a>

## 40. btrfs-vX.test · PASS

```sh
sh /usr/libexec/strace/tests/btrfs-vX.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-45"></a>

## 45. btrfs.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/btrfs.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-46"></a>

## 46. cachestat-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/cachestat-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3f862a7ff1
```

</details>

<a id="on-47"></a>

## 47. cachestat-fd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/cachestat-fd.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb834aff1
```

</details>

<a id="on-48"></a>

## 48. cachestat-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/cachestat-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3f82977ff1
/usr/bin/strace: umoven: short read (39 < 40) @0x3f82971fd9
```

</details>

<a id="on-49"></a>

## 49. cachestat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/cachestat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3f94149ff1
```

</details>

<a id="on-50"></a>

## 50. caps-abbrev.test · PASS

```sh
sh /usr/libexec/strace/tests/caps-abbrev.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-51"></a>

## 51. caps.test · PASS

```sh
sh /usr/libexec/strace/tests/caps.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 12) @0x3fba2b2ff8
/usr/bin/strace: umoven: short read (20 < 24) @0x3fba2b2fec
```

</details>

<a id="on-52"></a>

## 52. chdir.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chdir.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-60"></a>

## 60. chroot.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chroot.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-61"></a>

## 61. clock.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clock.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_clock_adjtime64
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa0c44ff1
undefined: __NR_clock_gettime64 && __NR_clock_settime64 && __NR_clock_getres_time64
undefined: __NR_sendfile64
undefined: __NR_rename
undefined: __NR__sysctl
PTRACE_PEEKDATA: Input/output error
undefined: __NR_lchown32
undefined: __NR_getdents
undefined: __NR_getpgrp
undefined: __NR_dup2
```

</details>

<a id="on-62"></a>

## 62. clock_adjtime.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clock_adjtime.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-64"></a>

## 64. clock_nanosleep.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clock_nanosleep.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-65"></a>

## 65. clock_xettime.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clock_xettime.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa907eff1
```

</details>

<a id="on-67"></a>

## 67. clone-flags.test · PASS

```sh
sh /usr/libexec/strace/tests/clone-flags.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-68"></a>

## 68. clone3-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3f9fa4dff8
```

</details>

<a id="on-69"></a>

## 69. clone3-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3f89736ff8
```

</details>

<a id="on-70"></a>

## 70. clone3-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3fa0000ff8
```

</details>

<a id="on-71"></a>

## 71. clone3-report-ns-id.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-report-ns-id.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-72"></a>

## 72. clone3-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3fa9febff8
/usr/bin/strace: umoven: short read (8 < 16) @0x3fa9febff8
```

</details>

<a id="on-73"></a>

## 73. clone3-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3fb6eaeff8
/usr/bin/strace: umoven: short read (8 < 16) @0x3fb6eaeff8
```

</details>

<a id="on-74"></a>

## 74. clone3-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3fba177ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x3fba177ff8
```

</details>

<a id="on-75"></a>

## 75. clone3-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3fb20a2ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x3fb20a2ff8
```

</details>

<a id="on-76"></a>

## 76. clone3.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone3.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 16) @0x3f9bb33ff8
```

</details>

<a id="on-77"></a>

## 77. clone_parent--quiet-exit.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_parent--quiet-exit.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-78"></a>

## 78. clone_parent-q.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_parent-q.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Exit of unknown pid 1216 ignored
```

</details>

<a id="on-79"></a>

## 79. clone_parent-qq.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_parent-qq.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-80"></a>

## 80. clone_parent.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_parent.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Exit of unknown pid 1240 ignored
```

</details>

<a id="on-81"></a>

## 81. clone_ptrace--quiet-attach.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_ptrace--quiet-attach.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-82"></a>

## 82. clone_ptrace--quiet-exit.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_ptrace--quiet-exit.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Detached unknown pid 1264
```

</details>

<a id="on-83"></a>

## 83. clone_ptrace-q.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_ptrace-q.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-84"></a>

## 84. clone_ptrace-qq.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_ptrace-qq.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-85"></a>

## 85. clone_ptrace.test · PASS

```sh
sh /usr/libexec/strace/tests/clone_ptrace.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Detached unknown pid 1300
```

</details>

<a id="on-86"></a>

## 86. close_range.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/close_range.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-87"></a>

## 87. copy_file_range.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/copy_file_range.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-88"></a>

## 88. count-f.test · PASS

```sh
sh /usr/libexec/strace/tests/count-f.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-89"></a>

## 89. count.test · PASS

```sh
sh /usr/libexec/strace/tests/count.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-91"></a>

## 91. delay.test · PASS

```sh
sh /usr/libexec/strace/tests/delay.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-92"></a>

## 92. delete_module.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/delete_module.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (8 < 33) @0x3fa5fd5ff8: Bad address
```

</details>

<a id="on-93"></a>

## 93. detach-running.test · PASS

```sh
sh /usr/libexec/strace/tests/detach-running.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-94"></a>

## 94. detach-sleeping.test · PASS

```sh
sh /usr/libexec/strace/tests/detach-sleeping.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-95"></a>

## 95. detach-stopped.test · PASS

```sh
sh /usr/libexec/strace/tests/detach-stopped.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-96"></a>

## 96. detach-vfork.test · PASS

```sh
sh /usr/libexec/strace/tests/detach-vfork.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-97"></a>

## 97. dev--decode-fds-all.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev--decode-fds-all.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-98"></a>

## 98. dev--decode-fds-dev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev--decode-fds-dev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-99"></a>

## 99. dev--decode-fds-none.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev--decode-fds-none.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-100"></a>

## 100. dev--decode-fds-path.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev--decode-fds-path.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-101"></a>

## 101. dev--decode-fds-socket.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev--decode-fds-socket.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-102"></a>

## 102. dev-pty-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev-pty-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "/dev/ptmx" resolved into "/dev/pts/ptmx"
```

</details>

<a id="on-103"></a>

## 103. dev-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dev-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-104"></a>

## 104. dup-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-105"></a>

## 105. dup-trace-fds-0-9.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-trace-fds-0-9.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-106"></a>

## 106. dup-trace-fds-0-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-trace-fds-0-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-107"></a>

## 107. dup-trace-fds-0.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-trace-fds-0.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-108"></a>

## 108. dup-trace-fds-not-9.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-trace-fds-not-9.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-109"></a>

## 109. dup-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-110"></a>

## 110. dup-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-111"></a>

## 111. dup.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-120"></a>

## 120. dup3-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup3-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-121"></a>

## 121. dup3-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup3-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-122"></a>

## 122. dup3-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup3-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-123"></a>

## 123. dup3.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup3.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-125"></a>

## 125. epoll_create1.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_create1.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-126"></a>

## 126. epoll_ctl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_ctl.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-127"></a>

## 127. epoll_pwait.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_pwait.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-128"></a>

## 128. epoll_pwait2-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_pwait2-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-129"></a>

## 129. epoll_pwait2-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_pwait2-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-130"></a>

## 130. epoll_pwait2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_pwait2.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-132"></a>

## 132. erestartsys.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/erestartsys.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-133"></a>

## 133. eventfd--decode-fd-eventfd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/eventfd--decode-fd-eventfd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-134"></a>

## 134. eventfd-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/eventfd-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-135"></a>

## 135. eventfd.test · PASS

```sh
sh /usr/libexec/strace/tests/eventfd.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-136"></a>

## 136. exec-PATH.test · PASS

```sh
sh /usr/libexec/strace/tests/exec-PATH.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-137"></a>

## 137. execve--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execve--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-138"></a>

## 138. execve--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execve--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-139"></a>

## 139. execve--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execve--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-140"></a>

## 140. execve--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execve--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-141"></a>

## 141. execve-v.test · PASS

```sh
sh /usr/libexec/strace/tests/execve-v.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-142"></a>

## 142. execve.test · PASS

```sh
sh /usr/libexec/strace/tests/execve.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-143"></a>

## 143. execveat--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-144"></a>

## 144. execveat--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-145"></a>

## 145. execveat--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-146"></a>

## 146. execveat--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-147"></a>

## 147. execveat-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-148"></a>

## 148. execveat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/execveat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-149"></a>

## 149. faccessat--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-150"></a>

## 150. faccessat--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-151"></a>

## 151. faccessat--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-152"></a>

## 152. faccessat--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-153"></a>

## 153. faccessat-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faadd2fff: Bad address
```

</details>

<a id="on-154"></a>

## 154. faccessat-y--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
