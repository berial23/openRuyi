# strace · riscv64 · PASS · 331–440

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

<a id="on-417"></a>

## 417. ioctl_fs_x-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_fs_x-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_fs_x.c:53: Usage: ../ioctl_fs_x-success-Xraw NUM_SKIP
/usr/bin/strace: umoven: short read (23 < 24) @0x3f9ee1dfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f9ee17fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f9ee17fe5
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
/usr/bin/strace: umoven: short read (23 < 24) @0x3f83e1dfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f83e17fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f83e17fe5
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
/usr/bin/strace: umoven: short read (23 < 24) @0x3f90f7dfe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3f90f77fe5
/usr/bin/strace: umoven: short read (27 < 28) @0x3f90f77fe5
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
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb323efe9
/usr/bin/strace: umoven: short read (27 < 28) @0x3fb3238fe5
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa1a2afb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fa1a1ee95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa1a18fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa1a0cfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa1a06fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fa1a00f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fa19fadb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa19f4ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa19eeff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fa19e8ef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa624dfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fa6241e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa623bfd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa622ffc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa6229fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fa6223f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fa621ddb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa6217ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa6211ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fa620bef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3faa791fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3faa785e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3faa77ffd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faa773fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3faa76dfad
/usr/bin/strace: umoven: short read (255 < 256) @0x3faa767f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3faa761db1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faa75bff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faa755ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3faa74fef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3fa3ff2fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa3fecfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fa3fe0e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa3fdafd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa3fd4fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa3fcefc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa3fc8fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fa3fc2f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fa3fbcdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa3fb6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa3fb0ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fa3faaef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3faab40fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3faab3afb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3faab2ee95
/usr/bin/strace: umoven: short read (47 < 48) @0x3faab28fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faab22fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faab1cfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3faab16fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3faab10f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3faab0adb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faab04ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faaafeff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3faaaf8ef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3f95788fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3f95782fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3f95776e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3f95770fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9576afc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f95764fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9575efad
/usr/bin/strace: umoven: short read (255 < 256) @0x3f95758f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3f95752db1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f9574cff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f95746ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3f95740ef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3f83610fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3f8360afb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3f835fee95
/usr/bin/strace: umoven: short read (47 < 48) @0x3f835f8fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f835f2fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f835ecfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3f835e6fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3f835e0f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3f835dadb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f835d4ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f835ceff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3f835c8ef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3fafa11fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fafa0bfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3faf9ffe95
/usr/bin/strace: umoven: short read (47 < 48) @0x3faf9f9fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faf9f3fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faf9edfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3faf9e7fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3faf9e1f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3faf9dbdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faf9d5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faf9cfff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3faf9c9ef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3faf6b1fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3faf6abfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3faf69fe95
/usr/bin/strace: umoven: short read (47 < 48) @0x3faf699fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faf693fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faf68dfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3faf687fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3faf681f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3faf67bdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faf675ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faf66fff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3faf669ef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3f91052fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9104cfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3f91040e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9103afd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f91034fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9102efc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3f91028fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3f91022f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3f9101cdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f91016ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f91010ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3f9100aef1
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
/usr/bin/strace: umoven: short read (67 < 68) @0x3fae1f2fbd
/usr/bin/strace: umoven: short read (71 < 72) @0x3fae1ecfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fae1e0e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fae1dafd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fae1d4fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fae1cefc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fae1c8fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fae1c2f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fae1bcdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fae1b6ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fae1b0ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fae1aaef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9017ffb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3f90173e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9016dfd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f90161fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9015bfad
/usr/bin/strace: umoven: short read (255 < 256) @0x3f90155f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3f9014fdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f90149ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f90143ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3f9013def1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb4ec9fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fb4ebde95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb4eb7fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb4eabfc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fb4ea5fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb4e9ff01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fb4e99db1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb4e93ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb4e8dff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fb4e87ef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3fbf36cfb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fbf360e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fbf35afd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fbf34efc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fbf348fad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fbf342f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fbf33cdb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbf336ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbf330ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fbf32aef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3f94dfefb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3f94df2e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3f94decfd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f94de0fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3f94ddafad
/usr/bin/strace: umoven: short read (255 < 256) @0x3f94dd4f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3f94dcedb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f94dc8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f94dc2ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3f94dbcef1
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
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa6ef2fb9
/usr/bin/strace: umoven: short read (363 < 364) @0x3fa6ee6e95
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa6ee0fd1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa6ed4fc1
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa6ecefad
/usr/bin/strace: umoven: short read (255 < 256) @0x3fa6ec8f01
/usr/bin/strace: umoven: short read (591 < 592) @0x3fa6ec2db1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa6ebcff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa6eb6ff1
/usr/bin/strace: umoven: short read (271 < 272) @0x3fa6eb0ef1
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9723fffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3f81f4cffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94de6ffd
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa295eff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2958ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3fa2952ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f822b1ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f822abffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3f822a5ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96da6ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96da0ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3f96d9aff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8509eff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f85098ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3f85092ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa6450ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa644affd
/usr/bin/strace: umoven: short read (16 < 33) @0x3fa6444ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f82035ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8202fffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3f82029ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f90145ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9013fffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3f90139ff0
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa2dc8ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2dc2ffd
/usr/bin/strace: umoven: short read (16 < 33) @0x3fa2dbcff0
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a85bffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb2933ffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa7b0ffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3f81c05ffd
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
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb552bffd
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9f510fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9f510fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f9f4f8fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9f4c7ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9f4c1ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9f4bbffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9f4aefe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9f4aefe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f9f483ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9f447fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f9f447fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3fbc3fbfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fbc3fbfe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3fbc3e3fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3fbc3b2ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fbc3acffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fbc3a6ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3fbc399fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fbc399fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3fbc36effc
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbc332fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3fbc332fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9b706fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9b706fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f9b6eefff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9b6bdffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9b6b7ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9b6b1ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9b6a4fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9b6a4fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f9b679ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9b63dfe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f9b63dfff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f95a8bfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f95a8bfe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f95a85fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f95a85fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f95a73fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f95a66fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f95a35ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f95a2fffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f95a29ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f95a23fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f95a23fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f95a1cfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f95a1cfe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f959f1ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f959d9fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f959cdfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f959b5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f959b5fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f959b5fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f85df1fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f85df1fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f85debfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f85debfe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f85dd9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f85dccfff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f85d9bffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f85d95ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f85d8fffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f85d89fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f85d89fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f85d82fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f85d82fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f85d57ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85d3ffe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85d33fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85d1bfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85d1bfe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f85d1bfff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3fae64efe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fae64efe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3fae648fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fae648fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3fae636fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3fae629fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3fae5f8ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fae5f2ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fae5ecffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3fae5e6fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fae5e6fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3fae5dffe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3fae5dffe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3fae5b4ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3fae59cfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fae590fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fae578fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fae578fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3fae578fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 256) @0x3fb3e2ffe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3fb3e2ffe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3fb3e2ffdf
/usr/bin/strace: umoven: short read (31 < 256) @0x3fb3e29fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3fb3e29fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3fb3e29fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x3fb3e17fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x3fb3e11fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3fb3de7ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fb3de1ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3fb3ddbffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x3fb3dd5fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3fb3dd5fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3fb3dd5fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x3fb3dcefe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3fb3dcefe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3fb3dcefdf
/usr/bin/strace: umoven: short read (4 < 6) @0x3fb3da3ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb3d8bfe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3fb3d8bc01
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb3d7ffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3fb3d7fc01
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb3d79fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb3d73fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb3d67fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3fb3d67c01
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb3d67fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3fb3d67c01
/usr/bin/strace: umovestr: short read (1 < 32) @0x3fb3d67fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 256) @0x3f99d97fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f99d97fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f99d97fdf
/usr/bin/strace: umoven: short read (31 < 256) @0x3f99d91fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f99d91fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f99d91fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f99d7ffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f99d79fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f99d4fffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f99d49ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f99d43ffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f99d3dfe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f99d3dfe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f99d3dfdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f99d36fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f99d36fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f99d36fdf
/usr/bin/strace: umoven: short read (4 < 6) @0x3f99d0bffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f99cf3fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f99cf3c01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f99ce7fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f99ce7c01
/usr/bin/strace: umoven: short read (47 < 48) @0x3f99ce1fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f99cdbfd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f99ccffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f99ccfc01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f99ccffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f99ccfc01
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f99ccffff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 256) @0x3f8c43cfe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f8c43cfe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f8c43cfdf
/usr/bin/strace: umoven: short read (31 < 256) @0x3f8c436fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f8c436fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f8c436fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f8c424fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f8c41efff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f8c3f4ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f8c3eeffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f8c3e8ffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f8c3e2fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f8c3e2fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f8c3e2fdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f8c3dbfe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f8c3dbfe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f8c3dbfdf
/usr/bin/strace: umoven: short read (4 < 6) @0x3f8c3b0ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c398fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f8c398c01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c38cfe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f8c38cc01
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c386fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f8c380fd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c374fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f8c374c01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f8c374fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f8c374c01
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f8c374fff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 256) @0x3f96ee7fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f96ee7fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f96ee7fdf
/usr/bin/strace: umoven: short read (31 < 256) @0x3f96ee1fe1
/usr/bin/strace: umoven: short read (32 < 256) @0x3f96ee1fe0
/usr/bin/strace: umoven: short read (33 < 256) @0x3f96ee1fdf
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f96ecffff: Bad address
/usr/bin/strace: umovestr: short read (1 < 512) @0x3f96ec9fff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f96e9fffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f96e99ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f96e93ffc
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f96e8dfe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f96e8dfe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f96e8dfdf
/usr/bin/strace: umoven: short read (31 < 1025) @0x3f96e86fe1
/usr/bin/strace: umoven: short read (32 < 1025) @0x3f96e86fe0
/usr/bin/strace: umoven: short read (33 < 1025) @0x3f96e86fdf
/usr/bin/strace: umoven: short read (4 < 6) @0x3f96e5bffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f96e43fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f96e43c01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f96e37fe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f96e37c01
/usr/bin/strace: umoven: short read (47 < 48) @0x3f96e31fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f96e2bfd1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f96e1ffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f96e1fc01
/usr/bin/strace: umoven: short read (31 < 32) @0x3f96e1ffe1
/usr/bin/strace: umoven: short read (1023 < 1024) @0x3f96e1fc01
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f96e1ffff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9e2a3fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9e2a3fe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9e29dfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9e29dfe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f9e28bfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f9e27efff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9e24dffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9e247ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9e241ffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9e23bfe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9e23bfe0
/usr/bin/strace: umoven: short read (31 < 33) @0x3f9e234fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f9e234fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f9e209ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9e1f1fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9e1e5fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9e1cdfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9e1cdfe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f9e1cdfff: Bad address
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
/usr/bin/strace: umoven: short read (31 < 33) @0x3f905a2fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f905a2fe0
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f9058afff: Bad address
/usr/bin/strace: umoven: short read (4 < 8) @0x3f90559ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f90553ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x3f9054dffc
/usr/bin/strace: umoven: short read (31 < 33) @0x3f90540fe1
/usr/bin/strace: umoven: short read (32 < 33) @0x3f90540fe0
/usr/bin/strace: umoven: short read (4 < 6) @0x3f90515ffc
/usr/bin/strace: umoven: short read (31 < 32) @0x3f904d9fe1
/usr/bin/strace: umovestr: short read (1 < 32) @0x3f904d9fff: Bad address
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
/usr/bin/strace: umoven: short read (152 < 160) @0x3f9b7a2f68
/usr/bin/strace: umoven: short read (224 < 232) @0x3f9b79cf20
/usr/bin/strace: umoven: short read (296 < 304) @0x3f9b796ed8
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
/usr/bin/strace: umoven: short read (152 < 160) @0x3f8724ef68
/usr/bin/strace: umoven: short read (224 < 232) @0x3f87248f20
/usr/bin/strace: umoven: short read (296 < 304) @0x3f87242ed8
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
/usr/bin/strace: umovestr: short read (25 < 33) @0x3f89bb8fe7: Bad address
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f7fdcfff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f7fdcfff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3f7fdc9fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f7fdc9fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3f7fde1cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3f7fde1cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f7fdc3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f7fdc3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f7fdc3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f7fdc3fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f7fddbb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f7fddbb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f7fddbb41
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbc9bdff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbc9bdff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbc9b7fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fbc9b7fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3fbc9cfcc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3fbc9cfcc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fbc9b1fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fbc9b1fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fbc9b1fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fbc9b1fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fbc9c9b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fbc9c9b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fbc9c9b41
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb97c0ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb97c0ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb97bafc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fb97bafc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3fb97d2cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3fb97d2cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fb97b4fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fb97b4fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fb97b4fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fb97b4fa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fb97ccb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fb97ccb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fb97ccb41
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3faccc7fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x3faccc7fb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faccafff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3faccafff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3facca9fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3facca9fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3faccc1cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3faccc1cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3facca3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3facca3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3facca3fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3facca3fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faccb5fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faccb5fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3faccb5fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3faccbbb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3faccbbb41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3faccbbb41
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f98a24fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x3f98a24fb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f98a0cff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f98a0cff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3f98a06fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f98a06fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3f98a1ecc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3f98a1ecc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f98a00fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f98a00fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f98a00fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f98a00fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f98a12fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f98a12fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f98a12fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f98a18b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f98a18b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f98a18b41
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f85cc4fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x3f85cc4fb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f85cacff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f85cacff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3f85ca6fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f85ca6fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3f85cbecc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3f85cbecc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f85ca0fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f85ca0fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f85ca0fa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f85ca0fa1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f85cb2fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f85cb2fc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3f85cb2fc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f85cb8b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f85cb8b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f85cb8b41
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3fa5df0fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x3fa5df0fb1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa5dd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa5dd8ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3fa5dd2fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3fa5dd2fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3fa5deacc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3fa5deacc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fa5dccfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fa5dccfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fa5dccfa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3fa5dccfa1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa5ddefc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa5ddefc1
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa5ddefc1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fa5de4b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fa5de4b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3fa5de4b41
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
/usr/bin/strace: umoven: short read (15 < 16) @0x3f83e26ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f83e26ff1
/usr/bin/strace: umoven: short read (55 < 56) @0x3f83e20fc9
/usr/bin/strace: umoven: short read (55 < 56) @0x3f83e20fc9
/usr/bin/strace: umoven: short read (831 < 832) @0x3f83e38cc1
/usr/bin/strace: umoven: short read (831 < 832) @0x3f83e38cc1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f83e1afa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f83e1afa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f83e1afa1
/usr/bin/strace: umoven: short read (95 < 96) @0x3f83e1afa1
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f83e32b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f83e32b41
/usr/bin/strace: umoven: short read (1215 < 1216) @0x3f83e32b41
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
/usr/bin/strace: umoven: short read (1 < 36) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 36) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 8) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 8) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 32) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 32) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 36) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 36) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 4) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 40) @0x3f9484ffff
/usr/bin/strace: umoven: short read (1 < 40) @0x3f9484ffff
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
/usr/bin/strace: umoven: short read (1 < 36) @0x3fb3458fff
/usr/bin/strace: umoven: short read (1 < 32) @0x3fb3458fff
/usr/bin/strace: umoven: short read (1 < 36) @0x3fb3458fff
/usr/bin/strace: umoven: short read (1 < 40) @0x3fb3458fff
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
/usr/bin/strace: umoven: short read (1 < 36) @0x3f8df5cfff
/usr/bin/strace: umoven: short read (1 < 32) @0x3f8df5cfff
/usr/bin/strace: umoven: short read (1 < 36) @0x3f8df5cfff
/usr/bin/strace: umoven: short read (1 < 40) @0x3f8df5cfff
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3fbb390fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbb38afe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbb384ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbb384ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbb37efe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f929b8fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3f929b2fe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f929acff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f929acff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f929a6fe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f83410fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8340afe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f83404ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f83404ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f833fefe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3fb08a7fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb08a1fe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb089bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb089bff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb0895fe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f8ae75fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8ae6ffe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8ae69ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8ae69ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8ae63fe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3f8dcb5fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8dcaffe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8dca9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8dca9ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3f8dca3fe9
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
/usr/bin/strace: umoven: short read (79 < 80) @0x3fb5824fb1
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb581efe9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb5818ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb5818ff9
/usr/bin/strace: umoven: short read (23 < 24) @0x3fb5812fe9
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
/usr/bin/strace: umovestr: short read (15 < 16) @0x3f8c688ff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 16) @0x3f8c688ff1: Bad address
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f8c682fd9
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
/usr/bin/strace: umoven: short read (40 < 44) @0x3f901c1fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x3f901c1fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x3f901c1fd8
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f901c7fe0
/usr/bin/strace: umoven: short read (14 < 18) @0x3f901cdff2
/usr/bin/strace: umoven: short read (14 < 18) @0x3f901cdff2
/usr/bin/strace: umoven: short read (14 < 18) @0x3f901cdff2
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
/usr/bin/strace: umoven: short read (40 < 44) @0x3f8ead0fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x3f8ead0fd8
/usr/bin/strace: umoven: short read (40 < 44) @0x3f8ead0fd8
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (32 < 36) @0x3f8ead6fe0
/usr/bin/strace: umoven: short read (14 < 18) @0x3f8eadcff2
/usr/bin/strace: umoven: short read (14 < 18) @0x3f8eadcff2
/usr/bin/strace: umoven: short read (14 < 18) @0x3f8eadcff2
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
/usr/bin/strace: umoven: short read (1 < 24) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 16) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 8) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 152) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 4368) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 12) @0x3f87689fff
/usr/bin/strace: umoven: short read (1 < 16) @0x3f87689fff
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
/usr/bin/strace: umoven: short read (1 < 24) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 16) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 8) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 152) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 4368) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 12) @0x3faac25fff
/usr/bin/strace: umoven: short read (1 < 16) @0x3faac25fff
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
/usr/bin/strace: umoven: short read (103 < 104) @0x3fa002af99
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa0024fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa001efed
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa0018fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa0012f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa0012f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa0012f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa0006fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa0006fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa0006fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa0000fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa0000fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9fffaf35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9fffaf35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9fff4ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9fff4ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9ffeefb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f9ffe8fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9ffe2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9ffe2ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9ffdcfad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9ffdcfad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f9ffd6fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9ffd0ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9ffd0ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9ffcafd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9ffc4fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9ffc4fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9ffbefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9ffbefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9ffbefe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9ffb8fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f9ffb2fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f9ffacf01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f9ffa6f19
```

</details>

<a id="on-524"></a>

## 524. ioctl_v4l2-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3f9b867f99
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9b861fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9b85bfed
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9b855fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9b84ff31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9b84ff31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9b84ff31
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9b843fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9b843fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9b843fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9b83dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9b83dfd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9b837f35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9b837f35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9b831ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9b831ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9b82bfb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f9b825fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9b81fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9b81fff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9b819fad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9b819fad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f9b813fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9b80dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9b80dffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9b807fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9b801fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9b801fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9b7fbfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9b7fbfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9b7fbfe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9b7f5fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f9b7effcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f9b7e9f01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f9b7e3f19
```

</details>

<a id="on-525"></a>

## 525. ioctl_v4l2-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3fb9260f99
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb925afc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb9254fed
/usr/bin/strace: umoven: short read (63 < 64) @0x3fb924efc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3fb9248f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fb9248f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fb9248f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3fb923cfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fb923cfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fb923cfa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb9236fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb9236fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3fb9230f35
/usr/bin/strace: umoven: short read (203 < 204) @0x3fb9230f35
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb922aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb922aff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb9224fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3fb921efb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb9218ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb9218ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3fb9212fad
/usr/bin/strace: umoven: short read (83 < 84) @0x3fb9212fad
/usr/bin/strace: umoven: short read (67 < 68) @0x3fb920cfbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9206ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9206ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3fb9200fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb91fafed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fb91fafed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb91f4fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb91f4fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb91f4fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3fb91eefd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3fb91e8fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fb91e2f01
/usr/bin/strace: umoven: short read (231 < 232) @0x3fb91dcf19
```

</details>

<a id="on-526"></a>

## 526. ioctl_v4l2-success-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3f8536ff99
/usr/bin/strace: umoven: short read (63 < 64) @0x3f85369fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f85363fed
/usr/bin/strace: umoven: short read (63 < 64) @0x3f8535dfc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3f85357f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f85357f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f85357f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3f8534bfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f8534bfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f8534bfa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f85345fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f85345fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f8533ff35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f8533ff35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f85339ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f85339ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f85333fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f8532dfb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f85327ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f85327ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f85321fad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f85321fad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f8531bfbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f85315ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f85315ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f8530ffd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f85309fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f85309fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85303fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85303fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f85303fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f852fdfd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f852f7fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f852f1f01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f852ebf19
```

</details>

<a id="on-527"></a>

## 527. ioctl_v4l2-success-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3fa57b8f99
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa57b2fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa57acfed
/usr/bin/strace: umoven: short read (63 < 64) @0x3fa57a6fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa57a0f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa57a0f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3fa57a0f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa5794fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa5794fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3fa5794fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa578efd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa578efd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3fa5788f35
/usr/bin/strace: umoven: short read (203 < 204) @0x3fa5788f35
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa5782ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa5782ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa577cfb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3fa5776fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa5770ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa5770ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa576afad
/usr/bin/strace: umoven: short read (83 < 84) @0x3fa576afad
/usr/bin/strace: umoven: short read (67 < 68) @0x3fa5764fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa575effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa575effd
/usr/bin/strace: umoven: short read (43 < 44) @0x3fa5758fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa5752fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa5752fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3fa574cfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fa574cfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fa574cfe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3fa5746fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3fa5740fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3fa573af01
/usr/bin/strace: umoven: short read (231 < 232) @0x3fa5734f19
```

</details>

<a id="on-528"></a>

## 528. ioctl_v4l2-success-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3f9068cf99
/usr/bin/strace: umoven: short read (63 < 64) @0x3f90686fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f90680fed
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9067afc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3f90674f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f90674f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f90674f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3f90668fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f90668fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f90668fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f90662fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f90662fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9065cf35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9065cf35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f90656ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f90656ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f90650fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f9064afb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f90644ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f90644ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9063efad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9063efad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f90638fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f90632ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f90632ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9062cfd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f90626fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f90626fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f90620fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f90620fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f90620fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9061afd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f90614fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f9060ef01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f90608f19
```

</details>

<a id="on-529"></a>

## 529. ioctl_v4l2-success-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3f9dd5cf99
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9dd56fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9dd50fed
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9dd4afc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9dd44f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9dd44f31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9dd44f31
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9dd38fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9dd38fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9dd38fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9dd32fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f9dd32fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9dd2cf35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f9dd2cf35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9dd26ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9dd26ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9dd20fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f9dd1afb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9dd14ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9dd14ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9dd0efad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f9dd0efad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f9dd08fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9dd02ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9dd02ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9dcfcfd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9dcf6fed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f9dcf6fed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9dcf0fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9dcf0fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f9dcf0fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f9dceafd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f9dce4fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f9dcdef01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f9dcd8f19
```

</details>

<a id="on-530"></a>

## 530. ioctl_v4l2-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x3f97263f99
/usr/bin/strace: umoven: short read (63 < 64) @0x3f9725dfc1
/usr/bin/strace: umoven: short read (19 < 20) @0x3f97257fed
/usr/bin/strace: umoven: short read (63 < 64) @0x3f97251fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9724bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9724bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x3f9724bf31
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9723ffa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9723ffa9
/usr/bin/strace: umoven: short read (87 < 88) @0x3f9723ffa9
/usr/bin/strace: umoven: short read (47 < 48) @0x3f97239fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f97239fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x3f97233f35
/usr/bin/strace: umoven: short read (203 < 204) @0x3f97233f35
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9722dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9722dff9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f97227fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x3f97221fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9721bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9721bff9
/usr/bin/strace: umoven: short read (83 < 84) @0x3f97215fad
/usr/bin/strace: umoven: short read (83 < 84) @0x3f97215fad
/usr/bin/strace: umoven: short read (67 < 68) @0x3f9720ffbd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f97209ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f97209ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x3f97203fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x3f971fdfed
/usr/bin/strace: umoven: short read (19 < 20) @0x3f971fdfed
/usr/bin/strace: umoven: short read (31 < 32) @0x3f971f7fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f971f7fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f971f7fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x3f971f1fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x3f971ebfcd
/usr/bin/strace: umoven: short read (255 < 256) @0x3f971e5f01
/usr/bin/strace: umoven: short read (231 < 232) @0x3f971dff19
```

</details>

<a id="on-531"></a>

## 531. ioctl_v4l2-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-532"></a>

## 532. ioctl_v4l2-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-533"></a>

## 533. ioctl_v4l2-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-534"></a>

## 534. ioctl_v4l2-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-535"></a>

## 535. ioctl_v4l2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-536"></a>

## 536. ioctl_watchdog-success-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_watchdog-success-v.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_watchdog.c:58: Usage: ../ioctl_watchdog-success-v NUM_SKIP
```

</details>
