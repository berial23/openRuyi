# strace · x86_64 · PASS · 1–110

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

<a id="on-5"></a>

## 5. access--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/access--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-6"></a>

## 6. access--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/access--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-9"></a>

## 9. access.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/access.gen.test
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
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbe5ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 13) @0x7f63bdbdfffb: Bad address
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7f63bdbd9ffb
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

<a id="on-15"></a>

## 15. alarm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/alarm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-16"></a>

## 16. arch_prctl-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-17"></a>

## 17. arch_prctl-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-18"></a>

## 18. arch_prctl-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-19"></a>

## 19. arch_prctl-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
arch_prctl.c:65: Usage: ../arch_prctl-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-20"></a>

## 20. arch_prctl-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
arch_prctl.c:65: Usage: ../arch_prctl-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-21"></a>

## 21. arch_prctl-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
arch_prctl.c:65: Usage: ../arch_prctl-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-22"></a>

## 22. arch_prctl-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
arch_prctl.c:65: Usage: ../arch_prctl-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-23"></a>

## 23. arch_prctl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/arch_prctl.gen.test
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
/usr/bin/strace: Injected return value 841540765612359407 will be clipped to 508935919 in compat personality
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (35 < 36) @0x7fa652d1ffdd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa652d1ffe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (43 < 44) @0x7fa652d1ffd5
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (59 < 60) @0x7fa652d1ffc5
/usr/bin/strace: umoven: short read (63 < 64) @0x7fa652d1ffc1
/usr/bin/strace: umoven: short read (71 < 72) @0x7fa652d1ffb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7fa652d1ffb5
/usr/bin/strace: umoven: short read (79 < 80) @0x7fa652d1ffb1
/usr/bin/strace: umoven: short read (91 < 92) @0x7fa652d1ffa5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa652d1ffe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fa652d1ffc1
/usr/bin/strace: umoven: short read (67 < 68) @0x7fa652d1ffbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7fa652d1ffb9
/usr/bin/strace: umoven: short read (63 < 64) @0x7fa652d1ffc1
/usr/bin/strace: umoven: short read (127 < 128) @0x7fa652d1ff81
/usr/bin/strace: umoven: short read (139 < 140) @0x7fa652d1ff75
/usr/bin/strace: umoven: short read (143 < 144) @0x7fa652d1ff71
/usr/bin/strace: umoven: short read (147 < 148) @0x7fa652d1ff6d
/usr/bin/strace: umoven: short read (151 < 152) @0x7fa652d1ff69
/usr/bin/strace: umoven: short read (167 < 168) @0x7fa652d1ff59
/usr/bin/strace: umoven: short read (167 < 168) @0x7fa652d1ff59
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fa652d1ffc9
/usr/bin/strace: umoven: short read (71 < 72) @0x7fa652d1ffb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7fa652d1ffb5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (63 < 64) @0x7fa652d1ffc1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa652d1ffe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fa652d1ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fa652d1ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fa652d1ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fa652d1ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fa652d1ffe5
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa652d1ffe9
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa652d1ffe9
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa652d1ffd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (59 < 60) @0x7fa652d1ffc5
/usr/bin/strace: umoven: short read (59 < 60) @0x7fa652d1ffc5
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa652d1ffe1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa652d1fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa652d1fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (11 < 12) @0x7fa652d1fff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa652d1fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fa652d1ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa652d1ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fa652d1f001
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x7f56ca346fdd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (23 < 24) @0x7f56ca346fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (43 < 44) @0x7f56ca346fd5
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f56ca346fc5
/usr/bin/strace: umoven: short read (63 < 64) @0x7f56ca346fc1
/usr/bin/strace: umoven: short read (71 < 72) @0x7f56ca346fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f56ca346fb5
/usr/bin/strace: umoven: short read (79 < 80) @0x7f56ca346fb1
/usr/bin/strace: umoven: short read (91 < 92) @0x7f56ca346fa5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (23 < 24) @0x7f56ca346fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f56ca346fc1
/usr/bin/strace: umoven: short read (67 < 68) @0x7f56ca346fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f56ca346fb9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f56ca346fc1
/usr/bin/strace: umoven: short read (127 < 128) @0x7f56ca346f81
/usr/bin/strace: umoven: short read (139 < 140) @0x7f56ca346f75
/usr/bin/strace: umoven: short read (143 < 144) @0x7f56ca346f71
/usr/bin/strace: umoven: short read (147 < 148) @0x7f56ca346f6d
/usr/bin/strace: umoven: short read (151 < 152) @0x7f56ca346f69
/usr/bin/strace: umoven: short read (167 < 168) @0x7f56ca346f59
/usr/bin/strace: umoven: short read (167 < 168) @0x7f56ca346f59
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f56ca346fc9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f56ca346fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f56ca346fb5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f56ca346fc1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f56ca346fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f56ca346fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f56ca346fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f56ca346fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f56ca346fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f56ca346fe5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f56ca346fe9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f56ca346fe9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f56ca346fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f56ca346fc5
/usr/bin/strace: umoven: short read (59 < 60) @0x7f56ca346fc5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f56ca346fe1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f56ca346ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f56ca346ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (11 < 12) @0x7f56ca346ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f56ca346ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f56ca346fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f56ca346f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f56ca346001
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x7f19304c6fdd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (23 < 24) @0x7f19304c6fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (43 < 44) @0x7f19304c6fd5
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f19304c6fc5
/usr/bin/strace: umoven: short read (63 < 64) @0x7f19304c6fc1
/usr/bin/strace: umoven: short read (71 < 72) @0x7f19304c6fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f19304c6fb5
/usr/bin/strace: umoven: short read (79 < 80) @0x7f19304c6fb1
/usr/bin/strace: umoven: short read (91 < 92) @0x7f19304c6fa5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (23 < 24) @0x7f19304c6fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f19304c6fc1
/usr/bin/strace: umoven: short read (67 < 68) @0x7f19304c6fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f19304c6fb9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f19304c6fc1
/usr/bin/strace: umoven: short read (127 < 128) @0x7f19304c6f81
/usr/bin/strace: umoven: short read (139 < 140) @0x7f19304c6f75
/usr/bin/strace: umoven: short read (143 < 144) @0x7f19304c6f71
/usr/bin/strace: umoven: short read (147 < 148) @0x7f19304c6f6d
/usr/bin/strace: umoven: short read (151 < 152) @0x7f19304c6f69
/usr/bin/strace: umoven: short read (167 < 168) @0x7f19304c6f59
/usr/bin/strace: umoven: short read (167 < 168) @0x7f19304c6f59
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f19304c6fc9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f19304c6fb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f19304c6fb5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f19304c6fc1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f19304c6fe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f19304c6fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f19304c6fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f19304c6fd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f19304c6fc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f19304c6fe5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f19304c6fe9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f19304c6fe9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f19304c6fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f19304c6fc5
/usr/bin/strace: umoven: short read (59 < 60) @0x7f19304c6fc5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f19304c6fe1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f19304c6ff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f19304c6ffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (11 < 12) @0x7f19304c6ff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f19304c6ff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f19304c6fed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f19304c6f01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f19304c6001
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (35 < 36) @0x7fc603e9ffdd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc603e9ffe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (43 < 44) @0x7fc603e9ffd5
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (59 < 60) @0x7fc603e9ffc5
/usr/bin/strace: umoven: short read (63 < 64) @0x7fc603e9ffc1
/usr/bin/strace: umoven: short read (71 < 72) @0x7fc603e9ffb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7fc603e9ffb5
/usr/bin/strace: umoven: short read (79 < 80) @0x7fc603e9ffb1
/usr/bin/strace: umoven: short read (91 < 92) @0x7fc603e9ffa5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc603e9ffe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fc603e9ffc1
/usr/bin/strace: umoven: short read (67 < 68) @0x7fc603e9ffbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7fc603e9ffb9
/usr/bin/strace: umoven: short read (63 < 64) @0x7fc603e9ffc1
/usr/bin/strace: umoven: short read (127 < 128) @0x7fc603e9ff81
/usr/bin/strace: umoven: short read (139 < 140) @0x7fc603e9ff75
/usr/bin/strace: umoven: short read (143 < 144) @0x7fc603e9ff71
/usr/bin/strace: umoven: short read (147 < 148) @0x7fc603e9ff6d
/usr/bin/strace: umoven: short read (151 < 152) @0x7fc603e9ff69
/usr/bin/strace: umoven: short read (167 < 168) @0x7fc603e9ff59
/usr/bin/strace: umoven: short read (167 < 168) @0x7fc603e9ff59
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fc603e9ffc9
/usr/bin/strace: umoven: short read (71 < 72) @0x7fc603e9ffb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7fc603e9ffb5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (63 < 64) @0x7fc603e9ffc1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc603e9ffe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fc603e9ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fc603e9ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (39 < 40) @0x7fc603e9ffd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fc603e9ffc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc603e9ffe5
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc603e9ffe9
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc603e9ffe9
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fc603e9ffd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (59 < 60) @0x7fc603e9ffc5
/usr/bin/strace: umoven: short read (59 < 60) @0x7fc603e9ffc5
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc603e9ffe1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc603e9fff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc603e9fffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (11 < 12) @0x7fc603e9fff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc603e9fff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fc603e9ffed
/usr/bin/strace: umoven: short read (255 < 256) @0x7fc603e9ff01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc603e9f001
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (35 < 36) @0x7f8b8365bfdd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8b8365bfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (43 < 44) @0x7f8b8365bfd5
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f8b8365bfc5
/usr/bin/strace: umoven: short read (63 < 64) @0x7f8b8365bfc1
/usr/bin/strace: umoven: short read (71 < 72) @0x7f8b8365bfb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f8b8365bfb5
/usr/bin/strace: umoven: short read (79 < 80) @0x7f8b8365bfb1
/usr/bin/strace: umoven: short read (91 < 92) @0x7f8b8365bfa5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8b8365bfe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f8b8365bfc1
/usr/bin/strace: umoven: short read (67 < 68) @0x7f8b8365bfbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f8b8365bfb9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f8b8365bfc1
/usr/bin/strace: umoven: short read (127 < 128) @0x7f8b8365bf81
/usr/bin/strace: umoven: short read (139 < 140) @0x7f8b8365bf75
/usr/bin/strace: umoven: short read (143 < 144) @0x7f8b8365bf71
/usr/bin/strace: umoven: short read (147 < 148) @0x7f8b8365bf6d
/usr/bin/strace: umoven: short read (151 < 152) @0x7f8b8365bf69
/usr/bin/strace: umoven: short read (167 < 168) @0x7f8b8365bf59
/usr/bin/strace: umoven: short read (167 < 168) @0x7f8b8365bf59
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f8b8365bfc9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f8b8365bfb9
/usr/bin/strace: umoven: short read (75 < 76) @0x7f8b8365bfb5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (63 < 64) @0x7f8b8365bfc1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8b8365bfe9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f8b8365bfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f8b8365bfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (39 < 40) @0x7f8b8365bfd9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f8b8365bfc9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8b8365bfe5
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8b8365bfe9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8b8365bfe9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f8b8365bfd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (59 < 60) @0x7f8b8365bfc5
/usr/bin/strace: umoven: short read (59 < 60) @0x7f8b8365bfc5
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8b8365bfe1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f8b8365bff1
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8b8365bffd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (11 < 12) @0x7f8b8365bff5
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8b8365bff9
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f8b8365bfed
/usr/bin/strace: umoven: short read (255 < 256) @0x7f8b8365bf01
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7f8b8365b001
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7f70479f8ff1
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc629436ff1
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7f7d47688ff1
/usr/bin/strace: umoven: short read (39 < 40) @0x7f7d47682fd9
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7f2740da5ff1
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
/usr/bin/strace: umoven: short read (8 < 12) @0x7feca599eff8
/usr/bin/strace: umoven: short read (20 < 24) @0x7feca599efec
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

<a id="on-53"></a>

## 53. chmod--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chmod--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-54"></a>

## 54. chmod--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chmod--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-57"></a>

## 57. chmod.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chmod.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-58"></a>

## 58. chown.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/chown.gen.test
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7f057ec74ff1
undefined: __NR_clock_gettime64 && __NR_clock_settime64 && __NR_clock_getres_time64
undefined: __NR_sigreturn
undefined: __NR_s390_pci_mmio_read && __NR_s390_pci_mmio_write
undefined: __NR_fstatat64
undefined: __NR_setgid32
undefined: __NR_ftruncate64
undefined: __NR_oldfstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_oldumount
undefined: __NR_riscv_flush_icache
PTRACE_PEEKDATA: Input/output error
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
/usr/bin/strace: umoven: short read (15 < 16) @0x7f67ba045ff1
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7f6e1caaaff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7f8e9a772ff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7fe801b0aff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7f60477caff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7f60477caff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7fc9db276ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fc9db276ff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7f036e5adff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7f036e5adff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7f772b8d7ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7f772b8d7ff8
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
/usr/bin/strace: umoven: short read (8 < 16) @0x7fca3d7e4ff8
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
/usr/bin/strace: Exit of unknown pid 1538 ignored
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
/usr/bin/strace: Exit of unknown pid 1562 ignored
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
/usr/bin/strace: Detached unknown pid 1586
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
/usr/bin/strace: Detached unknown pid 1622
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

<a id="on-90"></a>

## 90. creat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/creat.gen.test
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
/usr/bin/strace: umovestr: short read (8 < 33) @0x7f77787efff8: Bad address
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

<a id="on-112"></a>

## 112. dup2-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-113"></a>

## 113. dup2-e-fd-0-9.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-e-fd-0-9.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-114"></a>

## 114. dup2-e-fd-0-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-e-fd-0-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-115"></a>

## 115. dup2-e-fd-0.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-e-fd-0.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-116"></a>

## 116. dup2-e-fd-not-9.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-e-fd-not-9.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-117"></a>

## 117. dup2-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-118"></a>

## 118. dup2-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-119"></a>

## 119. dup2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/dup2.gen.test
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

<a id="on-124"></a>

## 124. epoll_create.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/epoll_create.gen.test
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
