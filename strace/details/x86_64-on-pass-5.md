# strace · x86_64 · PASS · 441–550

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

<a id="on-524"></a>

## 524. ioctl_v4l2-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_v4l2-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (103 < 104) @0x7f2364a43f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f2364a3dfc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f2364a37fed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f2364a31fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f2364a2bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f2364a2bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f2364a2bf31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f2364a1ffb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f2364a1ffb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f2364a1ffb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f2364a19fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f2364a19fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f2364a19fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f2364a13fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f2364a13fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f2364a0df35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f2364a0df35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f2364a07ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f2364a07ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f2364a01fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f23649fbfb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f23649f5ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f23649f5ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f23649effad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f23649effad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f23649e9fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f23649e3ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f23649e3ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f23649ddfd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f23649d7fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f23649d7fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f23649d1fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f23649d1fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f23649d1fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f23649cbfd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f23649c5fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f23649bff01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f23649b9f19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7fb4bd738f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb4bd732fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fb4bd72cfed
/usr/bin/strace: umoven: short read (63 < 64) @0x7fb4bd726fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7fb4bd720f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7fb4bd720f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7fb4bd720f31
/usr/bin/strace: umoven: short read (79 < 80) @0x7fb4bd714fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7fb4bd714fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7fb4bd714fb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7fb4bd70efa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7fb4bd70efa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7fb4bd70efa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7fb4bd708fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fb4bd708fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7fb4bd702f35
/usr/bin/strace: umoven: short read (203 < 204) @0x7fb4bd702f35
/usr/bin/strace: umoven: short read (7 < 8) @0x7fb4bd6fcff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fb4bd6fcff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7fb4bd6f6fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7fb4bd6f0fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7fb4bd6eaff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fb4bd6eaff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7fb4bd6e4fad
/usr/bin/strace: umoven: short read (83 < 84) @0x7fb4bd6e4fad
/usr/bin/strace: umoven: short read (67 < 68) @0x7fb4bd6defbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fb4bd6d8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fb4bd6d8ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7fb4bd6d2fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7fb4bd6ccfed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fb4bd6ccfed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fb4bd6c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fb4bd6c6fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fb4bd6c6fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7fb4bd6c0fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7fb4bd6bafcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fb4bd6b4f01
/usr/bin/strace: umoven: short read (231 < 232) @0x7fb4bd6aef19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7f6d6047bf99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f6d60475fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f6d6046ffed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f6d60469fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f6d60463f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f6d60463f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f6d60463f31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f6d60457fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f6d60457fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f6d60457fb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f6d60451fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f6d60451fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f6d60451fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f6d6044bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f6d6044bfd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f6d60445f35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f6d60445f35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6d6043fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6d6043fff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f6d60439fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f6d60433fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6d6042dff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f6d6042dff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f6d60427fad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f6d60427fad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f6d60421fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f6d6041bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f6d6041bffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f6d60415fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f6d6040ffed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f6d6040ffed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d60409fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d60409fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f6d60409fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f6d60403fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f6d603fdfcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f6d603f7f01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f6d603f1f19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7fbd81586f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7fbd81580fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7fbd8157afed
/usr/bin/strace: umoven: short read (63 < 64) @0x7fbd81574fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7fbd8156ef31
/usr/bin/strace: umoven: short read (207 < 208) @0x7fbd8156ef31
/usr/bin/strace: umoven: short read (207 < 208) @0x7fbd8156ef31
/usr/bin/strace: umoven: short read (79 < 80) @0x7fbd81562fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7fbd81562fb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7fbd81562fb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7fbd8155cfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7fbd8155cfa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7fbd8155cfa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7fbd81556fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7fbd81556fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7fbd81550f35
/usr/bin/strace: umoven: short read (203 < 204) @0x7fbd81550f35
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbd8154aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbd8154aff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7fbd81544fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7fbd8153efb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbd81538ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbd81538ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7fbd81532fad
/usr/bin/strace: umoven: short read (83 < 84) @0x7fbd81532fad
/usr/bin/strace: umoven: short read (67 < 68) @0x7fbd8152cfbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fbd81526ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fbd81526ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7fbd81520fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7fbd8151afed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fbd8151afed
/usr/bin/strace: umoven: short read (31 < 32) @0x7fbd81514fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fbd81514fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fbd81514fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7fbd8150efd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7fbd81508fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7fbd81502f01
/usr/bin/strace: umoven: short read (231 < 232) @0x7fbd814fcf19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7f9c2e720f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9c2e71afc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c2e714fed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9c2e70efc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c2e708f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c2e708f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c2e708f31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c2e6fcfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c2e6fcfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c2e6fcfb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c2e6f6fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c2e6f6fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c2e6f6fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9c2e6f0fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9c2e6f0fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f9c2e6eaf35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f9c2e6eaf35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c2e6e4ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c2e6e4ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f9c2e6defb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c2e6d8fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c2e6d2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c2e6d2ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f9c2e6ccfad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f9c2e6ccfad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f9c2e6c6fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f9c2e6c0ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f9c2e6c0ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f9c2e6bafd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c2e6b4fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c2e6b4fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c2e6aefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c2e6aefe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c2e6aefe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f9c2e6a8fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f9c2e6a2fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f9c2e69cf01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f9c2e696f19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7f9c0d0a3f99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9c0d09dfc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c0d097fed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f9c0d091fc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c0d08bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c0d08bf31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f9c0d08bf31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c0d07ffb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c0d07ffb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c0d07ffb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c0d079fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c0d079fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f9c0d079fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9c0d073fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f9c0d073fd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f9c0d06df35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f9c0d06df35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c0d067ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c0d067ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f9c0d061fb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f9c0d05bfb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c0d055ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f9c0d055ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f9c0d04ffad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f9c0d04ffad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f9c0d049fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f9c0d043ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f9c0d043ffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f9c0d03dfd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c0d037fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f9c0d037fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c0d031fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c0d031fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f9c0d031fe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f9c0d02bfd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f9c0d025fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f9c0d01ff01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f9c0d019f19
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
/usr/bin/strace: umoven: short read (103 < 104) @0x7f198c49ff99
/usr/bin/strace: umoven: short read (63 < 64) @0x7f198c499fc1
/usr/bin/strace: umoven: short read (19 < 20) @0x7f198c493fed
/usr/bin/strace: umoven: short read (63 < 64) @0x7f198c48dfc1
/usr/bin/strace: umoven: short read (207 < 208) @0x7f198c487f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f198c487f31
/usr/bin/strace: umoven: short read (207 < 208) @0x7f198c487f31
/usr/bin/strace: umoven: short read (79 < 80) @0x7f198c47bfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f198c47bfb1
/usr/bin/strace: umoven: short read (79 < 80) @0x7f198c47bfb1
/usr/bin/strace: umoven: short read (87 < 88) @0x7f198c475fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f198c475fa9
/usr/bin/strace: umoven: short read (87 < 88) @0x7f198c475fa9
/usr/bin/strace: umoven: short read (47 < 48) @0x7f198c46ffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x7f198c46ffd1
/usr/bin/strace: umoven: short read (203 < 204) @0x7f198c469f35
/usr/bin/strace: umoven: short read (203 < 204) @0x7f198c469f35
/usr/bin/strace: umoven: short read (7 < 8) @0x7f198c463ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f198c463ff9
/usr/bin/strace: umoven: short read (71 < 72) @0x7f198c45dfb9
/usr/bin/strace: umoven: short read (79 < 80) @0x7f198c457fb1
/usr/bin/strace: umoven: short read (7 < 8) @0x7f198c451ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f198c451ff9
/usr/bin/strace: umoven: short read (83 < 84) @0x7f198c44bfad
/usr/bin/strace: umoven: short read (83 < 84) @0x7f198c44bfad
/usr/bin/strace: umoven: short read (67 < 68) @0x7f198c445fbd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f198c43fffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f198c43fffd
/usr/bin/strace: umoven: short read (43 < 44) @0x7f198c439fd5
/usr/bin/strace: umoven: short read (19 < 20) @0x7f198c433fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7f198c433fed
/usr/bin/strace: umoven: short read (31 < 32) @0x7f198c42dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f198c42dfe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7f198c42dfe1
/usr/bin/strace: umoven: short read (43 < 44) @0x7f198c427fd5
/usr/bin/strace: umoven: short read (51 < 52) @0x7f198c421fcd
/usr/bin/strace: umoven: short read (255 < 256) @0x7f198c41bf01
/usr/bin/strace: umoven: short read (231 < 232) @0x7f198c415f19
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

<a id="on-537"></a>

## 537. ioctl_watchdog-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_watchdog-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
ioctl_watchdog.c:58: Usage: ../ioctl_watchdog-success NUM_SKIP
```

</details>

<a id="on-538"></a>

## 538. ioctl_watchdog.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_watchdog.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-539"></a>

## 539. ioctl_winsize.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioctl_winsize.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-540"></a>

## 540. ioperm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioperm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-541"></a>

## 541. iopl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/iopl.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-543"></a>

## 543. ioprio-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioprio-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-544"></a>

## 544. ioprio-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioprio-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-545"></a>

## 545. ioprio-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioprio-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-546"></a>

## 546. ioprio.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ioprio.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-547"></a>

## 547. ip_local_port_range-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff6bf9b1ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff6bf9b1ffc
```

</details>

<a id="on-548"></a>

## 548. ip_local_port_range-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f2ceeaa0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2ceeaa0ffc
```

</details>

<a id="on-549"></a>

## 549. ip_local_port_range-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f9379483ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f9379483ffc
```

</details>

<a id="on-550"></a>

## 550. ip_local_port_range-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f76a95e7ffc
```

</details>

<a id="on-551"></a>

## 551. ip_local_port_range-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7ff26a4c6ffc
```

</details>

<a id="on-552"></a>

## 552. ip_local_port_range-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f7b7987affc
```

</details>

<a id="on-553"></a>

## 553. ip_local_port_range-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fd2b46c0ffc
```

</details>

<a id="on-554"></a>

## 554. ip_local_port_range.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_local_port_range.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f675c06effc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f675c06effc
```

</details>

<a id="on-555"></a>

## 555. ip_mreq.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_mreq.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (7 < 8) @0x7fac6284bff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7fac6284bff9
/usr/bin/strace: umoven: short read (19 < 20) @0x7fac62845fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fac62845fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fac62845fed
/usr/bin/strace: umoven: short read (19 < 20) @0x7fac62845fed
```

</details>

<a id="on-556"></a>

## 556. ip_protocol-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_protocol-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa089987ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa089987ffc
```

</details>

<a id="on-557"></a>

## 557. ip_protocol-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_protocol-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4e53864ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4e53864ffc
```

</details>

<a id="on-558"></a>

## 558. ip_protocol-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_protocol-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x7f90ac25bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f90ac25bffc
```

</details>

<a id="on-559"></a>

## 559. ip_protocol.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ip_protocol.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2cc99b4ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f2cc99b4ffc
```

</details>

<a id="on-561"></a>

## 561. ipc_msg-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msg-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-562"></a>

## 562. ipc_msg-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msg-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-563"></a>

## 563. ipc_msg-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msg-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-564"></a>

## 564. ipc_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-565"></a>

## 565. ipc_msgbuf-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msgbuf-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
msgget\(IPC_PRIVATE, IPC_CREAT\|0700\) = 8
msgsnd\(8, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, 0\) = 0
msgrcv\(8, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, -9199991941521739245, 0\) = 14
msgctl\(8, (IPC_64\|)?IPC_RMID, NULL\) = 0
\+\+\+ exited with 0 \+\+\+
```

</details>

<a id="on-566"></a>

## 566. ipc_msgbuf-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msgbuf-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
msgget\(0, 0x200\|0700\) = 10
msgsnd\(10, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, 0\) = 0
msgrcv\(10, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, -9199991941521739245, 0\) = 14
msgctl\(10, (0x100\|)?0, NULL\) = 0
\+\+\+ exited with 0 \+\+\+
```

</details>

<a id="on-567"></a>

## 567. ipc_msgbuf-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msgbuf-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
msgget\(0 /\* IPC_PRIVATE \*/, 0x200 /\* IPC_CREAT \*/\|0700\) = 12
msgsnd\(12, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, 0\) = 0
msgrcv\(12, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, -9199991941521739245, 0\) = 14
msgctl\(12, (0x100 /\* IPC_64 \*/\|)?0 /\* IPC_RMID \*/, NULL\) = 0
\+\+\+ exited with 0 \+\+\+
```

</details>

<a id="on-568"></a>

## 568. ipc_msgbuf.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_msgbuf.test
```

<details>
<summary>Command output · exit 0</summary>

```text
msgget\(IPC_PRIVATE, IPC_CREAT\|0700\) = 14
msgsnd\(14, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, 0\) = 0
msgrcv\(14, \{mtype=9199991941521739245, mtext="STRACE_STRING\\0"\}, 14, -9199991941521739245, 0\) = 14
msgctl\(14, (IPC_64\|)?IPC_RMID, NULL\) = 0
\+\+\+ exited with 0 \+\+\+
```

</details>

<a id="on-569"></a>

## 569. ipc_sem-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_sem-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-570"></a>

## 570. ipc_sem-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_sem-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-571"></a>

## 571. ipc_sem-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_sem-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-572"></a>

## 572. ipc_sem.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_sem.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-573"></a>

## 573. ipc_shm-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_shm-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-574"></a>

## 574. ipc_shm-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_shm-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-575"></a>

## 575. ipc_shm-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_shm-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-576"></a>

## 576. ipc_shm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ipc_shm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-578"></a>

## 578. kcmp-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kcmp-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (11 < 12) @0x7f9b5b947ff5
```

</details>

<a id="on-579"></a>

## 579. kcmp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kcmp.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (11 < 12) @0x7fdf827b9ff5
```

</details>

<a id="on-582"></a>

## 582. kernel_version-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kernel_version-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-583"></a>

## 583. kernel_version-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kernel_version-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-584"></a>

## 584. kernel_version-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kernel_version-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-585"></a>

## 585. kernel_version.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kernel_version.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-586"></a>

## 586. kexec_file_load.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kexec_file_load.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (7 < 8) @0x7f579095aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f579095aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x7f579095aff9
```

</details>

<a id="on-587"></a>

## 587. kexec_load.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kexec_load.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-588"></a>

## 588. keyctl-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/keyctl-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d9fffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fadf1d9fffb
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d9fffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d99ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d9fffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d99ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fadf1d9fffb
/usr/bin/strace: umoven: short read (5 < 11) @0x7fadf1d9fffb
/usr/bin/strace: umoven: short read (11 < 12) @0x7fadf1d7bff5
/usr/bin/strace: umoven: short read (55 < 56) @0x7fadf1d5dfc9
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d9fffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fadf1d9fffb: Bad address
/usr/bin/strace: umoven: short read (36 < 40) @0x7fadf1d33fdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fadf1d33fdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fadf1d33fdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fadf1d33fdc
/usr/bin/strace: umoven: short read (8 < 10) @0x7fadf1d39ff8
```

</details>

<a id="on-589"></a>

## 589. keyctl-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/keyctl-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c13affb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fdd1c13affb
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c13affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c134ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c13affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c134ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fdd1c13affb
/usr/bin/strace: umoven: short read (5 < 11) @0x7fdd1c13affb
/usr/bin/strace: umoven: short read (11 < 12) @0x7fdd1c116ff5
/usr/bin/strace: umoven: short read (55 < 56) @0x7fdd1c0f8fc9
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c13affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fdd1c13affb: Bad address
/usr/bin/strace: umoven: short read (36 < 40) @0x7fdd1c0cefdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fdd1c0cefdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fdd1c0cefdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fdd1c0cefdc
/usr/bin/strace: umoven: short read (8 < 10) @0x7fdd1c0d4ff8
```

</details>

<a id="on-590"></a>

## 590. keyctl-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/keyctl-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b942affb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7f38b942affb
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b942affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b9424ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b942affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b9424ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7f38b942affb
/usr/bin/strace: umoven: short read (5 < 11) @0x7f38b942affb
/usr/bin/strace: umoven: short read (11 < 12) @0x7f38b9406ff5
/usr/bin/strace: umoven: short read (55 < 56) @0x7f38b93e8fc9
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b942affb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7f38b942affb: Bad address
/usr/bin/strace: umoven: short read (36 < 40) @0x7f38b93befdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7f38b93befdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7f38b93befdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7f38b93befdc
/usr/bin/strace: umoven: short read (8 < 10) @0x7f38b93c4ff8
```

</details>

<a id="on-591"></a>

## 591. keyctl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/keyctl.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d326ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fd65d326ffb
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d326ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d320ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d326ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d320ffb: Bad address
/usr/bin/strace: umoven: short read (5 < 11) @0x7fd65d326ffb
/usr/bin/strace: umoven: short read (5 < 11) @0x7fd65d326ffb
/usr/bin/strace: umoven: short read (11 < 12) @0x7fd65d302ff5
/usr/bin/strace: umoven: short read (55 < 56) @0x7fd65d2e4fc9
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d326ffb: Bad address
/usr/bin/strace: umovestr: short read (5 < 11) @0x7fd65d326ffb: Bad address
/usr/bin/strace: umoven: short read (36 < 40) @0x7fd65d2bafdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fd65d2bafdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fd65d2bafdc
/usr/bin/strace: umoven: short read (36 < 40) @0x7fd65d2bafdc
/usr/bin/strace: umoven: short read (8 < 10) @0x7fd65d2c0ff8
```

</details>

<a id="on-593"></a>

## 593. kill-on-exit.test · PASS

```sh
sh /usr/libexec/strace/tests/kill-on-exit.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/tmp/tester/strace-source-support/kill-on-exit.sh: line 78: 55082 Killed                     $STRACE -d -D -I2 -f -e/exit "$@" ./script > "$OUT" 2> "$LOG"
```

</details>

<a id="on-594"></a>

## 594. kill.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/kill.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-595"></a>

## 595. kill_child.test · PASS

```sh
sh /usr/libexec/strace/tests/kill_child.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-596"></a>

## 596. ksysent.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ksysent.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
warning: "uprobe" syscall #336 is missing in syscallent.h
warning: "rseq_slice_yield" syscall #471 is missing in syscallent.h
warning: "fchroot" syscall #472 is missing in syscallent.h
```

</details>

<a id="on-597"></a>

## 597. landlock_add_rule-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_add_rule-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (12 < 16) @0x7f28e87b4ff4
```

</details>

<a id="on-598"></a>

## 598. landlock_add_rule.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_add_rule.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (12 < 16) @0x7fad140b7ff4
```

</details>

<a id="on-599"></a>

## 599. landlock_create_ruleset-success-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_create_ruleset-success-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-600"></a>

## 600. landlock_create_ruleset-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_create_ruleset-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-601"></a>

## 601. landlock_create_ruleset-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_create_ruleset-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-602"></a>

## 602. landlock_create_ruleset.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_create_ruleset.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-603"></a>

## 603. landlock_restrict_self-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_restrict_self-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-604"></a>

## 604. landlock_restrict_self.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/landlock_restrict_self.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-605"></a>

## 605. lchown.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lchown.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-609"></a>

## 609. link-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/link-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (15 < 4097) @0x7f7706dbaff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7f7706db4ff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 4097) @0x7f7706dbaff1: Bad address
```

</details>

<a id="on-610"></a>

## 610. link.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/link.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7f99a0b14ff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7f99a0b0eff1: Bad address
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7f99a0b14ff1: Bad address
```

</details>

<a id="on-615"></a>

## 615. linkat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/linkat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-616"></a>

## 616. listmount-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listmount-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7feb5c6eeffd
/usr/bin/strace: umoven: short read (4 < 24) @0x7feb5c6eeffc
```

</details>

<a id="on-617"></a>

## 617. listmount.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listmount.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f9ac91bcffd
/usr/bin/strace: umoven: short read (4 < 24) @0x7f9ac91bcffc
```

</details>

<a id="on-618"></a>

## 618. listns-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listns-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f79b8f1bffd
/usr/bin/strace: umoven: short read (4 < 32) @0x7f79b8f1bffc
```

</details>

<a id="on-619"></a>

## 619. listns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listns.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fa6479a1ffd
/usr/bin/strace: umoven: short read (4 < 32) @0x7fa6479a1ffc
```

</details>

<a id="on-620"></a>

## 620. listxattrat-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listxattrat-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fc3b68abfff: Bad address
```

</details>

<a id="on-621"></a>

## 621. listxattrat-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listxattrat-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f53dd6e9fff: Bad address
```

</details>

<a id="on-622"></a>

## 622. listxattrat-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listxattrat-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f5a35c2cfff: Bad address
```

</details>

<a id="on-623"></a>

## 623. listxattrat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/listxattrat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f24894c5fff: Bad address
```

</details>

<a id="on-626"></a>

## 626. lookup_dcookie.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lookup_dcookie.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-627"></a>

## 627. looping_threads.test · PASS

```sh
sh /usr/libexec/strace/tests/looping_threads.test
```

<details>
<summary>Command output · exit 0</summary>

```text
looping_threads.test: nproc=73 elapsed=8
```

</details>

<a id="on-628"></a>

## 628. lseek.test · PASS

```sh
sh /usr/libexec/strace/tests/lseek.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-629"></a>

## 629. lsm_get_self_attr-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lsm_get_self_attr-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fcb81030ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fcb81030ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fcb81030ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fcb81030ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fcb81036fe1
/usr/bin/strace: umoven: short read (31 < 32) @0x7fcb81036fe1
```

</details>

<a id="on-630"></a>

## 630. lsm_get_self_attr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lsm_get_self_attr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea86642ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea86642ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea86642ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea86642ffd
/usr/bin/strace: umoven: short read (31 < 32) @0x7fea86648fe1
```

</details>

<a id="on-631"></a>

## 631. lsm_list_modules-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lsm_list_modules-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8eb3761ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7f8eb3761ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x7f8eb3767ff9
```

</details>

<a id="on-632"></a>

## 632. lsm_list_modules.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lsm_list_modules.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea33dd1ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x7fea33dd1ffd
```

</details>

<a id="on-633"></a>

## 633. lsm_set_self_attr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lsm_set_self_attr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 32) @0x7fd5f5a58fe1
```

</details>

<a id="on-634"></a>

## 634. lstat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/lstat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/lstat.dir/stat.sample"
```

</details>

<a id="on-636"></a>

## 636. madvise-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/madvise-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-637"></a>

## 637. madvise-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/madvise-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-638"></a>

## 638. madvise-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/madvise-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-639"></a>

## 639. madvise.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/madvise.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-640"></a>

## 640. map_shadow_stack-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/map_shadow_stack-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-641"></a>

## 641. map_shadow_stack-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/map_shadow_stack-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-642"></a>

## 642. map_shadow_stack-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/map_shadow_stack-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-643"></a>

## 643. map_shadow_stack.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/map_shadow_stack.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-644"></a>

## 644. maybe_switch_current_tcp--quiet-thread-execve.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/maybe_switch_current_tcp--quiet-thread-execve.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 77096 attached
```

</details>

<a id="on-645"></a>

## 645. maybe_switch_current_tcp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/maybe_switch_current_tcp.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-646"></a>

## 646. mbind-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mbind-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-647"></a>

## 647. mbind-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mbind-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-648"></a>

## 648. mbind-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mbind-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-649"></a>

## 649. mbind.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mbind.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
