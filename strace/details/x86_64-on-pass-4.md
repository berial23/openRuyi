# strace · x86_64 · PASS · 331–440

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

<a id="on-404"></a>

## 404. ioctl_fs_0x15-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_0x15-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_0x15.c:55: Usage: ../ioctl_fs_0x15-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (16 < 17) @0x7f57d73f4ff0
/usr/bin/strace: umoven: short read (128 < 129) @0x7f57d73eef80
/usr/bin/strace: umoven: short read (15 < 16) @0x7f57d73e8ff1
```

</details>

<a id="on-405"></a>

## 405. ioctl_fs_0x15-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_0x15-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_0x15.c:55: Usage: ../ioctl_fs_0x15-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (16 < 17) @0x7f607f7ccff0
/usr/bin/strace: umoven: short read (128 < 129) @0x7f607f7c6f80
/usr/bin/strace: umoven: short read (15 < 16) @0x7f607f7c0ff1
```

</details>

<a id="on-406"></a>

## 406. ioctl_fs_0x15-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_0x15-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_0x15.c:55: Usage: ../ioctl_fs_0x15-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (16 < 17) @0x7f29b029dff0
/usr/bin/strace: umoven: short read (128 < 129) @0x7f29b0297f80
/usr/bin/strace: umoven: short read (15 < 16) @0x7f29b0291ff1
```

</details>

<a id="on-407"></a>

## 407. ioctl_fs_0x15-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_0x15-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_0x15.c:55: Usage: ../ioctl_fs_0x15-success NUM_SKIP
/usr/bin/strace: umoven: short read (16 < 17) @0x7f7bf758fff0
/usr/bin/strace: umoven: short read (128 < 129) @0x7f7bf7589f80
/usr/bin/strace: umoven: short read (15 < 16) @0x7f7bf7583ff1
```

</details>

<a id="on-408"></a>

## 408. ioctl_fs_0x15.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_0x15.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-409"></a>

## 409. ioctl_fs_f-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_f-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-410"></a>

## 410. ioctl_fs_f-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_f-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-411"></a>

## 411. ioctl_fs_f-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_f-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-412"></a>

## 412. ioctl_fs_f.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_f.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-413"></a>

## 413. ioctl_fs_x-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x7f8d5a811fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f8d5a80bfe5
```

</details>

<a id="on-414"></a>

## 414. ioctl_fs_x-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x7ffa51d3afe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7ffa51d34fe5
```

</details>

<a id="on-415"></a>

## 415. ioctl_fs_x-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x7f75b5f05fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f75b5efffe5
```

</details>

<a id="on-416"></a>

## 416. ioctl_fs_x-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_x.c:53: Usage: ../ioctl_fs_x-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc2abb83fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc2abb7dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7fc2abb7dfe5
```

</details>

<a id="on-417"></a>

## 417. ioctl_fs_x-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_x.c:53: Usage: ../ioctl_fs_x-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (23 < 24) @0x7f2767e53fe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f2767e4dfe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f2767e4dfe5
```

</details>

<a id="on-418"></a>

## 418. ioctl_fs_x-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_x.c:53: Usage: ../ioctl_fs_x-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (23 < 24) @0x7f030ea0afe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f030ea04fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f030ea04fe5
```

</details>

<a id="on-419"></a>

## 419. ioctl_fs_x-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_x.c:53: Usage: ../ioctl_fs_x-success NUM_SKIP
/usr/bin/strace: umoven: short read (23 < 24) @0x7f4586e1bfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f4586e15fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x7f4586e15fe5
```

</details>

<a id="on-420"></a>

## 420. ioctl_fs_x.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x7f80b069dfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x7f80b0697fe5
```

</details>

<a id="on-421"></a>

## 421. ioctl_gpio-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7f4992a4cfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f4992a40e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f4992a3afd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f4992a2efc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f4992a28fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f4992a22f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f4992a1cdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f4992a16ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f4992a10ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f4992a0aef1
```

</details>

<a id="on-422"></a>

## 422. ioctl_gpio-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7f847f3c0fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f847f3b4e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f847f3aefd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f847f3a2fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f847f39cfad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f847f396f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f847f390db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f847f38aff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f847f384ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f847f37eef1
```

</details>

<a id="on-423"></a>

## 423. ioctl_gpio-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7fd3f8443fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fd3f8437e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fd3f8431fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fd3f8425fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fd3f841ffad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fd3f8419f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fd3f8413db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fd3f840dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fd3f8407ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fd3f8401ef1
```

</details>

<a id="on-424"></a>

## 424. ioctl_gpio-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7f05866b7fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f05866b1fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f05866a5e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f058669ffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f0586699fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f0586693fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f058668dfad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f0586687f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f0586681db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f058667bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f0586675ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f058666fef1
```

</details>

<a id="on-425"></a>

## 425. ioctl_gpio-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7fb7a5d7bfbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7fb7a5d75fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fb7a5d69e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fb7a5d63fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb7a5d5dfc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb7a5d57fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fb7a5d51fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fb7a5d4bf01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fb7a5d45db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fb7a5d3fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fb7a5d39ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fb7a5d33ef1
```

</details>

<a id="on-426"></a>

## 426. ioctl_gpio-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7f9409038fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f9409032fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f9409026e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9409020fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f940901afc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9409014fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f940900efad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f9409008f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f9409002db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f9408ffcff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f9408ff6ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f9408ff0ef1
```

</details>

<a id="on-427"></a>

## 427. ioctl_gpio-success-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-v-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7f050ab87fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f050ab81fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f050ab75e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f050ab6ffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f050ab69fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f050ab63fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f050ab5dfad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f050ab57f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f050ab51db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f050ab4bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f050ab45ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f050ab3fef1
```

</details>

<a id="on-428"></a>

## 428. ioctl_gpio-success-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-v-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7fb66b4e7fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7fb66b4e1fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fb66b4d5e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fb66b4cffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb66b4c9fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb66b4c3fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fb66b4bdfad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fb66b4b7f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fb66b4b1db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fb66b4abff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fb66b4a5ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fb66b49fef1
```

</details>

<a id="on-429"></a>

## 429. ioctl_gpio-success-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-v-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7f9f9a57dfbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f9f9a577fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f9f9a56be95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9f9a565fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9f9a55ffc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9f9a559fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f9f9a553fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f9f9a54df01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f9f9a547db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f9f9a541ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f9f9a53bff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f9f9a535ef1
```

</details>

<a id="on-430"></a>

## 430. ioctl_gpio-success-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success-v NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7eff5a2e2fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7eff5a2dcfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7eff5a2d0e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7eff5a2cafd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7eff5a2c4fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7eff5a2befc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7eff5a2b8fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7eff5a2b2f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7eff5a2acdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7eff5a2a6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7eff5a2a0ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7eff5a29aef1
```

</details>

<a id="on-431"></a>

## 431. ioctl_gpio-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_gpio.c:683: Usage: ../ioctl_gpio-success NUM_SKIP
/usr/bin/strace: umoven: short read (67 < 68) @0x7f5d28d2afbd
/usr/bin/strace: umoven: short read (71 < 72) @0x7f5d28d24fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f5d28d18e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f5d28d12fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f5d28d0cfc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f5d28d06fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f5d28d00fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f5d28cfaf01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f5d28cf4db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f5d28ceeff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f5d28ce8ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f5d28ce2ef1
```

</details>

<a id="on-432"></a>

## 432. ioctl_gpio-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7fe532b15fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fe532b09e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fe532b03fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fe532af7fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fe532af1fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fe532aebf01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fe532ae5db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fe532adfff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fe532ad9ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fe532ad3ef1
```

</details>

<a id="on-433"></a>

## 433. ioctl_gpio-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7f0bfb352fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f0bfb346e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f0bfb340fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f0bfb334fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f0bfb32efad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f0bfb328f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f0bfb322db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f0bfb31cff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f0bfb316ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f0bfb310ef1
```

</details>

<a id="on-434"></a>

## 434. ioctl_gpio-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7f817e8cafb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7f817e8bee95
/usr/bin/strace: umoven: short read (47 < 48) @0x7f817e8b8fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f817e8acfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7f817e8a6fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7f817e8a0f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7f817e89adb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f817e894ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f817e88eff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7f817e888ef1
```

</details>

<a id="on-435"></a>

## 435. ioctl_gpio-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7fa318ac3fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fa318ab7e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fa318ab1fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fa318aa5fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fa318a9ffad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fa318a99f01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fa318a93db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa318a8dff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fa318a87ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fa318a81ef1
```

</details>

<a id="on-436"></a>

## 436. ioctl_gpio.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_gpio.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x7fbc4e975fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x7fbc4e969e95
/usr/bin/strace: umoven: short read (47 < 48) @0x7fbc4e963fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x7fbc4e957fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x7fbc4e951fad
/usr/bin/strace: umoven: short read (255 < 256) @0x7fbc4e94bf01
/usr/bin/strace: umoven: short read (591 < 592) @0x7fbc4e945db1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fbc4e93fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fbc4e939ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x7fbc4e933ef1
```

</details>

<a id="on-437"></a>

## 437. ioctl_hdio-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fe7ca909ffd
```

</details>

<a id="on-438"></a>

## 438. ioctl_hdio-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f4306fc0ffd
```

</details>

<a id="on-439"></a>

## 439. ioctl_hdio-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f2a0e702ffd
```

</details>

<a id="on-440"></a>

## 440. ioctl_hdio-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc6307c4ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc6307beffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7fc6307b8ff0
```

</details>

<a id="on-441"></a>

## 441. ioctl_hdio-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f77c54c1ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f77c54bbffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f77c54b5ff0
```

</details>

<a id="on-442"></a>

## 442. ioctl_hdio-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7fc991316ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc991310ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7fc99130aff0
```

</details>

<a id="on-443"></a>

## 443. ioctl_hdio-success-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-v-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f98813a2ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f988139cffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f9881396ff0
```

</details>

<a id="on-444"></a>

## 444. ioctl_hdio-success-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-v-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f96eb8eeff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f96eb8e8ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f96eb8e2ff0
```

</details>

<a id="on-445"></a>

## 445. ioctl_hdio-success-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-v-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f2fb984bff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f2fb9845ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f2fb983fff0
```

</details>

<a id="on-446"></a>

## 446. ioctl_hdio-success-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success-v NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f4be8effff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f4be8ef9ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f4be8ef3ff0
```

</details>

<a id="on-447"></a>

## 447. ioctl_hdio-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_hdio.c:59: Usage: ../ioctl_hdio-success NUM_SKIP
/usr/bin/strace: umoven: short read (15 < 16) @0x7f1c54cc1ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x7f1c54cbbffd
/usr/bin/strace: umoven: short read (16 < 33) @0x7f1c54cb5ff0
```

</details>

<a id="on-448"></a>

## 448. ioctl_hdio-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f3861771ffd
```

</details>

<a id="on-449"></a>

## 449. ioctl_hdio-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fb74530effd
```

</details>

<a id="on-450"></a>

## 450. ioctl_hdio-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f692344effd
```

</details>

<a id="on-451"></a>

## 451. ioctl_hdio-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f4861051ffd
```

</details>

<a id="on-452"></a>

## 452. ioctl_hdio.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_hdio.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f3130ef3ffd
```

</details>

<a id="on-453"></a>

## 453. ioctl_inotify.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_inotify.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-454"></a>

## 454. ioctl_kd-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 33) @0x7fd852abbfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fd852abbfe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7fd852aa3fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7fd852a72ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fd852a6cffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fd852a66ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7fd852a59fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fd852a59fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7fd852a2effc
/usr/bin/strace: umoven: short read (31 < 32) @0x7fd8529f2fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7fd8529f2fff: Bad address
```

</details>

<a id="on-455"></a>

## 455. ioctl_kd-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 33) @0x7f838101afe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f838101afe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f8381002fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8380fd1ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8380fcbffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8380fc5ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7f8380fb8fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f8380fb8fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7f8380f8dffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8380f51fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f8380f51fff: Bad address
```

</details>

<a id="on-456"></a>

## 456. ioctl_kd-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 33) @0x7fa63d6fbfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fa63d6fbfe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7fa63d6e3fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7fa63d6b2ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fa63d6acffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fa63d6a6ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7fa63d699fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fa63d699fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7fa63d66effc
/usr/bin/strace: umoven: short read (31 < 32) @0x7fa63d632fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7fa63d632fff: Bad address
```

</details>

<a id="on-457"></a>

## 457. ioctl_kd-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 33) @0x7fc7c7c70fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fc7c7c70fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7fc7c7c6afe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fc7c7c6afe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7fc7c7c58fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x7fc7c7c4bfff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7fc7c7c1affc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fc7c7c14ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fc7c7c0effc
/usr/bin/strace: umoven: short read (31 < 33) @0x7fc7c7c08fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fc7c7c08fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7fc7c7c01fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7fc7c7c01fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7fc7c7bd6ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc7c7bbefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc7c7bb2fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc7c7b9afe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fc7c7b9afe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7fc7c7b9afff: Bad address
```

</details>

<a id="on-458"></a>

## 458. ioctl_kd-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 33) @0x7f1d0e64ffe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f1d0e64ffe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f1d0e649fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f1d0e649fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f1d0e637fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f1d0e62afff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f1d0e5f9ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f1d0e5f3ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f1d0e5edffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7f1d0e5e7fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f1d0e5e7fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f1d0e5e0fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f1d0e5e0fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7f1d0e5b5ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f1d0e59dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f1d0e591fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f1d0e579fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f1d0e579fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f1d0e579fff: Bad address
```

</details>

<a id="on-459"></a>

## 459. ioctl_kd-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 33) @0x7f3d39099fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f3d39099fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f3d39093fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f3d39093fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f3d39081fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f3d39074fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f3d39043ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f3d3903dffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f3d39037ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7f3d39031fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f3d39031fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f3d3902afe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f3d3902afe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7f3d38fffffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f3d38fe7fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f3d38fdbfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f3d38fc3fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f3d38fc3fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f3d38fc3fff: Bad address
```

</details>

<a id="on-460"></a>

## 460. ioctl_kd-success-s1024-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-s1024-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-s1024-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 256) @0x7ffaf528afe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7ffaf528afe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7ffaf528afdf
/usr/bin/strace: umoven: short read (31 < 256) @0x7ffaf5284fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7ffaf5284fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7ffaf5284fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x7ffaf5272fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x7ffaf526cfff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7ffaf5242ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7ffaf523cffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7ffaf5236ffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x7ffaf5230fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7ffaf5230fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7ffaf5230fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x7ffaf5229fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7ffaf5229fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7ffaf5229fdf
/usr/bin/strace: umoven: short read (4 < 6) @0x7ffaf51feffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7ffaf51e6fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7ffaf51e6c01
/usr/bin/strace: umoven: short read (31 < 32) @0x7ffaf51dafe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7ffaf51dac01
/usr/bin/strace: umoven: short read (47 < 48) @0x7ffaf51d4fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7ffaf51cefd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7ffaf51c2fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7ffaf51c2c01
/usr/bin/strace: umoven: short read (31 < 32) @0x7ffaf51c2fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7ffaf51c2c01
/usr/bin/strace: umovestr: short read (1 < 32) @0x7ffaf51c2fff: Bad address
```

</details>

<a id="on-461"></a>

## 461. ioctl_kd-success-s1024-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-s1024-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-s1024-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 256) @0x7f08e2b8cfe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f08e2b8cfe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f08e2b8cfdf
/usr/bin/strace: umoven: short read (31 < 256) @0x7f08e2b86fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f08e2b86fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f08e2b86fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f08e2b74fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f08e2b6efff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f08e2b44ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f08e2b3effc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f08e2b38ffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f08e2b32fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f08e2b32fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f08e2b32fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f08e2b2bfe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f08e2b2bfe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f08e2b2bfdf
/usr/bin/strace: umoven: short read (4 < 6) @0x7f08e2b00ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f08e2ae8fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f08e2ae8c01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f08e2adcfe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f08e2adcc01
/usr/bin/strace: umoven: short read (47 < 48) @0x7f08e2ad6fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f08e2ad0fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f08e2ac4fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f08e2ac4c01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f08e2ac4fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f08e2ac4c01
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f08e2ac4fff: Bad address
```

</details>

<a id="on-462"></a>

## 462. ioctl_kd-success-s1024-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-s1024-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-s1024-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 256) @0x7f7fad0f2fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f7fad0f2fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f7fad0f2fdf
/usr/bin/strace: umoven: short read (31 < 256) @0x7f7fad0ecfe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f7fad0ecfe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f7fad0ecfdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f7fad0dafff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f7fad0d4fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f7fad0aaffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f7fad0a4ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f7fad09effc
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f7fad098fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f7fad098fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f7fad098fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f7fad091fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f7fad091fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f7fad091fdf
/usr/bin/strace: umoven: short read (4 < 6) @0x7f7fad066ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f7fad04efe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f7fad04ec01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f7fad042fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f7fad042c01
/usr/bin/strace: umoven: short read (47 < 48) @0x7f7fad03cfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f7fad036fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f7fad02afe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f7fad02ac01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f7fad02afe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f7fad02ac01
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f7fad02afff: Bad address
```

</details>

<a id="on-463"></a>

## 463. ioctl_kd-success-s1024.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success-s1024.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success-s1024 NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 256) @0x7f6d99323fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f6d99323fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f6d99323fdf
/usr/bin/strace: umoven: short read (31 < 256) @0x7f6d9931dfe1
/usr/bin/strace: umoven: short read (32 < 256) @0x7f6d9931dfe0
/usr/bin/strace: umoven: short read (33 < 256) @0x7f6d9931dfdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f6d9930bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x7f6d99305fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f6d992dbffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f6d992d5ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f6d992cfffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f6d992c9fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f6d992c9fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f6d992c9fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x7f6d992c2fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x7f6d992c2fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x7f6d992c2fdf
/usr/bin/strace: umoven: short read (4 < 6) @0x7f6d99297ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d9927ffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f6d9927fc01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d99273fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f6d99273c01
/usr/bin/strace: umoven: short read (47 < 48) @0x7f6d9926dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f6d99267fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d9925bfe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f6d9925bc01
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d9925bfe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x7f6d9925bc01
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f6d9925bfff: Bad address
```

</details>

<a id="on-464"></a>

## 464. ioctl_kd-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_kd.c:986: Usage: ../ioctl_kd-success NUM_SKIP
/usr/bin/strace: umoven: short read (31 < 33) @0x7f8af132cfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f8af132cfe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f8af1326fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f8af1326fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f8af1314fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f8af1307fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8af12d6ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8af12d0ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f8af12caffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7f8af12c4fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f8af12c4fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x7f8af12bdfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f8af12bdfe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7f8af1292ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8af127afe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8af126efe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8af1256fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f8af1256fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f8af1256fff: Bad address
```

</details>

<a id="on-465"></a>

## 465. ioctl_kd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_kd.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 33) @0x7f43f7527fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f43f7527fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x7f43f750ffff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x7f43f74deffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f43f74d8ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7f43f74d2ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x7f43f74c5fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x7f43f74c5fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x7f43f749affc
/usr/bin/strace: umoven: short read (31 < 32) @0x7f43f745efe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x7f43f745efff: Bad address
```

</details>

<a id="on-470"></a>

## 470. ioctl_lirc-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_lirc-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_lirc.c:44: Usage: ../ioctl_lirc-success NUM_SKIP
```

</details>

<a id="on-471"></a>

## 471. ioctl_lirc.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_lirc.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-472"></a>

## 472. ioctl_loop-nv.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_loop-nv.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-473"></a>

## 473. ioctl_loop-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_loop-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (160 < 168) @0x7f7ae0df9f60
/usr/bin/strace: umoven: short read (224 < 232) @0x7f7ae0df3f20
/usr/bin/strace: umoven: short read (296 < 304) @0x7f7ae0deded8
```

</details>

<a id="on-474"></a>

## 474. ioctl_loop.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_loop.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (160 < 168) @0x7f2c830cbf60
/usr/bin/strace: umoven: short read (224 < 232) @0x7f2c830c5f20
/usr/bin/strace: umoven: short read (296 < 304) @0x7f2c830bfed8
```

</details>

<a id="on-475"></a>

## 475. ioctl_mtd-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_mtd-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_mtd.c:56: Usage: ../ioctl_mtd-success NUM_SKIP
```

</details>

<a id="on-476"></a>

## 476. ioctl_mtd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_mtd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-477"></a>

## 477. ioctl_nbd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_nbd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-479"></a>

## 479. ioctl_nsfs-ns_get_pid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_nsfs-ns_get_pid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-480"></a>

## 480. ioctl_nsfs-ns_mnt_get.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_nsfs-ns_mnt_get.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-481"></a>

## 481. ioctl_nsfs.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_nsfs.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-482"></a>

## 482. ioctl_perf-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_perf-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-483"></a>

## 483. ioctl_perf.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_perf.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (25 < 33) @0x7fafe4c58fe7: Bad address
```

</details>

<a id="on-484"></a>

## 484. ioctl_ptp-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7f7fc68b1ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f7fc68b1ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7f7fc68abfc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f7fc68abfc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7f7fc68c3cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7f7fc68c3cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f7fc68a5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f7fc68a5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f7fc68a5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f7fc68a5fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f7fc68bdb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f7fc68bdb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f7fc68bdb41
```

</details>

<a id="on-485"></a>

## 485. ioctl_ptp-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7ff65e85fff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7ff65e85fff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7ff65e859fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7ff65e859fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7ff65e871cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7ff65e871cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7ff65e853fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7ff65e853fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7ff65e853fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7ff65e853fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7ff65e86bb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7ff65e86bb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7ff65e86bb41
```

</details>

<a id="on-486"></a>

## 486. ioctl_ptp-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7efc33570ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7efc33570ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7efc3356afc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7efc3356afc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7efc33582cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7efc33582cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7efc33564fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7efc33564fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7efc33564fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7efc33564fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7efc3357cb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7efc3357cb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7efc3357cb41
```

</details>

<a id="on-487"></a>

## 487. ioctl_ptp-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_ptp.c:645: Usage: ../ioctl_ptp-success-Xabbrev NUM_SKIP
/usr/bin/strace: umoven: short read (79 < 80) @0x7f2d69c8bfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f2d69c8bfb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f2d69c73ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f2d69c73ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7f2d69c6dfc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f2d69c6dfc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7f2d69c85cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7f2d69c85cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f2d69c67fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f2d69c67fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f2d69c67fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f2d69c67fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f2d69c79fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f2d69c79fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f2d69c79fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f2d69c7fb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f2d69c7fb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f2d69c7fb41
```

</details>

<a id="on-488"></a>

## 488. ioctl_ptp-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_ptp.c:645: Usage: ../ioctl_ptp-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (79 < 80) @0x7f20746d9fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f20746d9fb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f20746c1ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f20746c1ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7f20746bbfc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f20746bbfc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7f20746d3cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7f20746d3cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f20746b5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f20746b5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f20746b5fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f20746b5fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f20746c7fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f20746c7fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f20746c7fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f20746cdb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f20746cdb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f20746cdb41
```

</details>

<a id="on-489"></a>

## 489. ioctl_ptp-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_ptp.c:645: Usage: ../ioctl_ptp-success-Xverbose NUM_SKIP
/usr/bin/strace: umoven: short read (79 < 80) @0x7f687ebabfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f687ebabfb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f687eb93ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f687eb93ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7f687eb8dfc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f687eb8dfc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7f687eba5cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7f687eba5cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f687eb87fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f687eb87fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f687eb87fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f687eb87fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f687eb99fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f687eb99fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f687eb99fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f687eb9fb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f687eb9fb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f687eb9fb41
```

</details>

<a id="on-490"></a>

## 490. ioctl_ptp-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_ptp.c:645: Usage: ../ioctl_ptp-success NUM_SKIP
/usr/bin/strace: umoven: short read (79 < 80) @0x7f406e0bffb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f406e0bffb1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f406e0a7ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7f406e0a7ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7f406e0a1fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7f406e0a1fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7f406e0b9cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7f406e0b9cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f406e09bfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f406e09bfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f406e09bfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7f406e09bfa1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f406e0adfc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f406e0adfc1
/usr/bin/strace: umoven: short read (63 < 64) @0x7f406e0adfc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f406e0b3b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f406e0b3b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7f406e0b3b41
```

</details>

<a id="on-491"></a>

## 491. ioctl_ptp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ptp.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7fee7e064ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x7fee7e064ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x7fee7e05efc9
/usr/bin/strace: umoven: short read (55 < 56) @0x7fee7e05efc9
/usr/bin/strace: umoven: short read (831 < 832) @0x7fee7e076cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x7fee7e076cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x7fee7e058fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7fee7e058fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7fee7e058fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x7fee7e058fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7fee7e070b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7fee7e070b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x7fee7e070b41
```

</details>

<a id="on-492"></a>

## 492. ioctl_random.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_random.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-493"></a>

## 493. ioctl_rtc-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_rtc-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_rtc.c:78: Usage: ../ioctl_rtc-success NUM_SKIP
/usr/bin/strace: umoven: short read (1 < 36) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 36) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 32) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 32) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 36) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 36) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 4) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 40) @0x7f7812dcafff
/usr/bin/strace: umoven: short read (1 < 40) @0x7f7812dcafff
```

</details>

<a id="on-494"></a>

## 494. ioctl_rtc-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_rtc-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 36) @0x7fce3d434fff
/usr/bin/strace: umoven: short read (1 < 32) @0x7fce3d434fff
/usr/bin/strace: umoven: short read (1 < 36) @0x7fce3d434fff
/usr/bin/strace: umoven: short read (1 < 40) @0x7fce3d434fff
```

</details>

<a id="on-495"></a>

## 495. ioctl_rtc.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_rtc.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 36) @0x7f1864fc0fff
/usr/bin/strace: umoven: short read (1 < 32) @0x7f1864fc0fff
/usr/bin/strace: umoven: short read (1 < 36) @0x7f1864fc0fff
/usr/bin/strace: umoven: short read (1 < 40) @0x7f1864fc0fff
```

</details>

<a id="on-496"></a>

## 496. ioctl_scsi.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_scsi.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-498"></a>

## 498. ioctl_seccomp-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7f457d692fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7f457d68cfe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f457d686ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f457d686ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f457d680fe9
```

</details>

<a id="on-503"></a>

## 503. ioctl_seccomp-y-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7fa785378fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa785372fe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa78536cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fa78536cff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7fa785366fe9
```

</details>

<a id="on-504"></a>

## 504. ioctl_seccomp-y-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7fc15cc75fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc15cc6ffe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc15cc69ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc15cc69ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7fc15cc63fe9
```

</details>

<a id="on-505"></a>

## 505. ioctl_seccomp-y-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7f6da258ffb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7f6da2589fe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6da2583ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6da2583ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f6da257dfe9
```

</details>

<a id="on-506"></a>

## 506. ioctl_seccomp-y-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7f3626273fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7f362626dfe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f3626267ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f3626267ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f3626261fe9
```

</details>

<a id="on-507"></a>

## 507. ioctl_seccomp-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7f7dc7213fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7f7dc720dfe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f7dc7207ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f7dc7207ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7f7dc7201fe9
```

</details>

<a id="on-508"></a>

## 508. ioctl_seccomp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (79 < 80) @0x7fbca5f00fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x7fbca5efafe9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbca5ef4ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbca5ef4ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x7fbca5eeefe9
```

</details>

<a id="on-509"></a>

## 509. ioctl_sg_io_v3.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_sg_io_v3.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-510"></a>

## 510. ioctl_sg_io_v4.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_sg_io_v4.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-511"></a>

## 511. ioctl_sock.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_sock.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (15 < 16) @0x7f36b8914ff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 16) @0x7f36b8914ff1: Bad address
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
/usr/bin/strace: umoven: short read (39 < 40) @0x7f36b890efd9
```

</details>

<a id="on-512"></a>

## 512. ioctl_sock_gifconf.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_sock_gifconf.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-513"></a>

## 513. ioctl_tee.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_tee.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-514"></a>

## 514. ioctl_termios-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_termios-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (40 < 44) @0x7f53436e6fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x7f53436e6fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x7f53436e6fd8
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7f53436ecfe0
/usr/bin/strace: umoven: short read (14 < 18) @0x7f53436f2ff2
/usr/bin/strace: umoven: short read (14 < 18) @0x7f53436f2ff2
/usr/bin/strace: umoven: short read (14 < 18) @0x7f53436f2ff2
```

</details>

<a id="on-515"></a>

## 515. ioctl_termios.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_termios.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (40 < 44) @0x7effda2b8fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x7effda2b8fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x7effda2b8fd8
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (32 < 36) @0x7effda2befe0
/usr/bin/strace: umoven: short read (14 < 18) @0x7effda2c4ff2
/usr/bin/strace: umoven: short read (14 < 18) @0x7effda2c4ff2
/usr/bin/strace: umoven: short read (14 < 18) @0x7effda2c4ff2
```

</details>

<a id="on-516"></a>

## 516. ioctl_tiocm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_tiocm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-517"></a>

## 517. ioctl_ubi-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ubi-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_ubi.c:55: Usage: ../ioctl_ubi-success NUM_SKIP
/usr/bin/strace: umoven: short read (1 < 24) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 16) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 152) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 4368) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 12) @0x7f2e0f211fff
/usr/bin/strace: umoven: short read (1 < 16) @0x7f2e0f211fff
```

</details>

<a id="on-518"></a>

## 518. ioctl_ubi.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_ubi.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 24) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 16) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 152) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 4368) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 12) @0x7fcc0e0c4fff
/usr/bin/strace: umoven: short read (1 < 16) @0x7fcc0e0c4fff
```

</details>

<a id="on-519"></a>

## 519. ioctl_uffdio.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_uffdio.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-520"></a>

## 520. ioctl_v4l2-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-521"></a>

## 521. ioctl_v4l2-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-522"></a>

## 522. ioctl_v4l2-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-523"></a>

## 523. ioctl_v4l2-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x7f5bdb818f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f5bdb812fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f5bdb80cfed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f5bdb806fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f5bdb800f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f5bdb800f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f5bdb800f31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f5bdb7f4fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f5bdb7f4fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f5bdb7f4fb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f5bdb7eefa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f5bdb7eefa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f5bdb7eefa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f5bdb7e8fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f5bdb7e8fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f5bdb7e2f35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f5bdb7e2f35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f5bdb7dcff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f5bdb7dcff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f5bdb7d6fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f5bdb7d0fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f5bdb7caff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f5bdb7caff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f5bdb7c4fad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f5bdb7c4fad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f5bdb7befbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f5bdb7b8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f5bdb7b8ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f5bdb7b2fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f5bdb7acfed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f5bdb7acfed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f5bdb7a6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f5bdb7a6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f5bdb7a6fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f5bdb7a0fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f5bdb79afcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f5bdb794f01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f5bdb78ef19
```

</details>
