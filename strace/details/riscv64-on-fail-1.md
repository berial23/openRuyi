# strace · riscv64 · FAIL · 1–6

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

<a id="on-1340"></a>

## 1340. strace-k-demangle.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-k-demangle.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-k-demangle.test: failed test: /usr/bin/strace -e chdir -k ../stack-fcall-mangled failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.

<a id="on-1341"></a>

## 1341. strace-k-p.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-k-p.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-k-p.test: failed test: /usr/bin/strace --trace=chdir --stack-trace --attach=170930 failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.

<a id="on-1342"></a>

## 1342. strace-k-with-depth-limit.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-k-with-depth-limit.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-k-with-depth-limit.test: failed test: /usr/bin/strace -e chdir -k --stack-trace-frame-limit 3 ../stack-fcall failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.

<a id="on-1343"></a>

## 1343. strace-k.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-k.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-k.test: failed test: /usr/bin/strace -e chdir -k ../stack-fcall failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.

<a id="on-1344"></a>

## 1344. strace-kk-p.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-kk-p.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-kk-p.test: failed test: /usr/bin/strace --trace=chdir --stack-trace=source --attach=170961 failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.

<a id="on-1345"></a>

## 1345. strace-kk.test · FAIL

```sh
sh /usr/libexec/strace/tests/strace-kk.test
```

<details>
<summary>Command output · exit 1</summary>

```text
/usr/bin/strace: Stack traces (-k/--stack-trace option) are not supported by this build of strace
strace-kk.test: failed test: /usr/bin/strace -e chdir -kk ../stack-fcall failed with code 1
```

</details>

This script requests a stack trace. The installed `strace` binary lacks stack-trace support.
