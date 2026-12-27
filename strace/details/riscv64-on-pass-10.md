# strace · riscv64 · PASS · 991–1100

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

<a id="on-1195"></a>

## 1195. setxattrat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setxattrat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3f81f8bff1
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f81f63fff: Bad address
```

</details>

<a id="on-1196"></a>

## 1196. shmxt.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/shmxt.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1197"></a>

## 1197. shutdown.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/shutdown.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1199"></a>

## 1199. sigaltstack.test · PASS

```sh
sh /usr/libexec/strace/tests/sigaltstack.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1200"></a>

## 1200. sigblock.test · PASS

```sh
sh /usr/libexec/strace/tests/sigblock.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1201"></a>

## 1201. sigign.test · PASS

```sh
sh /usr/libexec/strace/tests/sigign.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1202"></a>

## 1202. siginfo.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/siginfo.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1205"></a>

## 1205. signal_receive.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/signal_receive.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1206"></a>

## 1206. signalfd4-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/signalfd4-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1207"></a>

## 1207. signalfd4.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/signalfd4.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1212"></a>

## 1212. so_error.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_error.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1213"></a>

## 1213. so_linger.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_linger.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 8) @0x3f96f28ffc
```

</details>

<a id="on-1215"></a>

## 1215. so_peercred-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_peercred-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1216"></a>

## 1216. so_peercred-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_peercred-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1217"></a>

## 1217. so_peercred-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_peercred-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1218"></a>

## 1218. so_peercred.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_peercred.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1219"></a>

## 1219. so_peerpidfd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/so_peerpidfd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1220"></a>

## 1220. sock_filter-v-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sock_filter-v-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1221"></a>

## 1221. sock_filter-v-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sock_filter-v-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1222"></a>

## 1222. sock_filter-v-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sock_filter-v-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1223"></a>

## 1223. sock_filter-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sock_filter-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1224"></a>

## 1224. sockaddr_xlat-Xabbrev-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xabbrev-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3fbee77ff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3fbee71fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3fbee6bfec
/usr/bin/strace: umoven: short read (88 < 89) @0x3fbee65fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3fbee5fff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3fbee59fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3fbee53ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fbee4dff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3fbee47ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fbee41ff4
```

</details>

<a id="on-1225"></a>

## 1225. sockaddr_xlat-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa4f87ff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3fa4f81fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3fa4f7bfec
/usr/bin/strace: umoven: short read (88 < 89) @0x3fa4f75fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa4f6fff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3fa4f69fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa4f63ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fa4f5dff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa4f57ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fa4f51ff4
```

</details>

<a id="on-1226"></a>

## 1226. sockaddr_xlat-Xraw-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xraw-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa82c2ff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3fa82bcfdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3fa82b6fec
/usr/bin/strace: umoven: short read (88 < 89) @0x3fa82b0fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa82aaff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3fa82a4fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa829eff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fa8298ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3fa8292ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fa828cff4
```

</details>

<a id="on-1227"></a>

## 1227. sockaddr_xlat-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3f9fa2bff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3f9fa25fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3f9fa1ffec
/usr/bin/strace: umoven: short read (88 < 89) @0x3f9fa19fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3f9fa13ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3f9fa0dfa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3f9fa07ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3f9fa01ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3f9f9fbff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3f9f9f5ff4
```

</details>

<a id="on-1228"></a>

## 1228. sockaddr_xlat-Xverbose-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xverbose-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3fb670aff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3fb6704fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3fb66fefec
/usr/bin/strace: umoven: short read (88 < 89) @0x3fb66f8fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3fb66f2ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3fb66ecfa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3fb66e6ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fb66e0ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3fb66daff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3fb66d4ff4
```

</details>

<a id="on-1229"></a>

## 1229. sockaddr_xlat-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockaddr_xlat-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 17) @0x3f8ce4eff0
/usr/bin/strace: umoven: short read (36 < 37) @0x3f8ce48fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x3f8ce42fec
/usr/bin/strace: umoven: short read (88 < 89) @0x3f8ce3cfa8
/usr/bin/strace: umoven: short read (16 < 17) @0x3f8ce36ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x3f8ce30fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x3f8ce2aff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3f8ce24ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x3f8ce1eff0
/usr/bin/strace: umoven: short read (12 < 13) @0x3f8ce18ff4
```

</details>

<a id="on-1231"></a>

## 1231. sockopt-sol_netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1232"></a>

## 1232. sockopt-sol_socket-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa93bbffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa93bbffc
```

</details>

<a id="on-1233"></a>

## 1233. sockopt-sol_socket-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb4cceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb4cceffc
```

</details>

<a id="on-1234"></a>

## 1234. sockopt-sol_socket-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa01bcffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa01bcffc
```

</details>

<a id="on-1235"></a>

## 1235. sockopt-sol_socket-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa1af6ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa1af6ffc
```

</details>

<a id="on-1236"></a>

## 1236. sockopt-sol_socket-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f91e67ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f91e67ffc
```

</details>

<a id="on-1237"></a>

## 1237. sockopt-sol_socket-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fa3f68ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fa3f68ffc
```

</details>

<a id="on-1238"></a>

## 1238. sockopt-sol_socket-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3f9360dffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3f9360dffc
```

</details>

<a id="on-1239"></a>

## 1239. sockopt-sol_socket.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-sol_socket.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x3fb9870ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x3fb9870ffc
```

</details>

<a id="on-1240"></a>

## 1240. sockopt-timestamp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sockopt-timestamp.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1241"></a>

## 1241. sol_tipc-group_join-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1242"></a>

## 1242. sol_tipc-group_join-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1243"></a>

## 1243. sol_tipc-group_join-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1244"></a>

## 1244. sol_tipc-group_join-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1245"></a>

## 1245. sol_tipc-group_join-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1246"></a>

## 1246. sol_tipc-group_join-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1247"></a>

## 1247. sol_tipc-group_join-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1248"></a>

## 1248. sol_tipc-group_join.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-group_join.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1249"></a>

## 1249. sol_tipc-importance-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1250"></a>

## 1250. sol_tipc-importance-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1251"></a>

## 1251. sol_tipc-importance-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1252"></a>

## 1252. sol_tipc-importance-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1253"></a>

## 1253. sol_tipc-importance-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1254"></a>

## 1254. sol_tipc-importance-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1255"></a>

## 1255. sol_tipc-importance-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1256"></a>

## 1256. sol_tipc-importance.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sol_tipc-importance.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1257"></a>

## 1257. splice.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/splice.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1260"></a>

## 1260. statfs.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/statfs.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1262"></a>

## 1262. statmount-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/statmount-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5b0fffd
/usr/bin/strace: umoven: short read (4 < 24) @0x3fb5b0fffc
/usr/bin/strace: umoven: short read (511 < 512) @0x3fb5b09e01
/usr/bin/strace: umoven: short read (511 < 512) @0x3fb5b09e01
```

</details>

<a id="on-1263"></a>

## 1263. statmount.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/statmount.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa5ae2ffd
/usr/bin/strace: umoven: short read (4 < 24) @0x3fa5ae2ffc
```

</details>

<a id="on-1264"></a>

## 1264. status-all.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-all.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1265"></a>

## 1265. status-detached-threads.test · PASS

```sh
sh /usr/libexec/strace/tests/status-detached-threads.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1266"></a>

## 1266. status-detached.test · PASS

```sh
sh /usr/libexec/strace/tests/status-detached.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1267"></a>

## 1267. status-failed-long.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-failed-long.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1268"></a>

## 1268. status-failed-status.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-failed-status.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1269"></a>

## 1269. status-failed.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-failed.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1270"></a>

## 1270. status-none-threads.test · PASS

```sh
sh /usr/libexec/strace/tests/status-none-threads.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1271"></a>

## 1271. status-none.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-none.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1272"></a>

## 1272. status-successful-long.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-successful-long.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1273"></a>

## 1273. status-successful-status.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-successful-status.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1274"></a>

## 1274. status-successful-threads.test · PASS

```sh
sh /usr/libexec/strace/tests/status-successful-threads.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1275"></a>

## 1275. status-successful.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-successful.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1276"></a>

## 1276. status-unfinished-threads.test · PASS

```sh
sh /usr/libexec/strace/tests/status-unfinished-threads.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1277"></a>

## 1277. status-unfinished.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/status-unfinished.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1278"></a>

## 1278. statx.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/statx.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/statx.dir/stat.sample"
```

</details>

<a id="on-1279"></a>

## 1279. strace--absolute-timestamps-format-time-precision-ms.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-time-precision-ms.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1280"></a>

## 1280. strace--absolute-timestamps-format-time-precision-ns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-time-precision-ns.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1281"></a>

## 1281. strace--absolute-timestamps-format-time-precision-s.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-time-precision-s.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1282"></a>

## 1282. strace--absolute-timestamps-format-time-precision-us.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-time-precision-us.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1283"></a>

## 1283. strace--absolute-timestamps-format-time.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-time.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1284"></a>

## 1284. strace--absolute-timestamps-format-unix-precision-ms.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-unix-precision-ms.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1285"></a>

## 1285. strace--absolute-timestamps-format-unix-precision-ns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-unix-precision-ns.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1286"></a>

## 1286. strace--absolute-timestamps-format-unix-precision-s.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-unix-precision-s.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1287"></a>

## 1287. strace--absolute-timestamps-format-unix-precision-us.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps-format-unix-precision-us.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1288"></a>

## 1288. strace--absolute-timestamps.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--absolute-timestamps.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1289"></a>

## 1289. strace--always-show-pid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--always-show-pid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1290"></a>

## 1290. strace--argv0.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--argv0.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1291"></a>

## 1291. strace--decode-pids-comm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--decode-pids-comm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1292"></a>

## 1292. strace--follow-forks-output-separately.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--follow-forks-output-separately.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140307 attached
```

</details>

<a id="on-1293"></a>

## 1293. strace--relative-timestamps-ms.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--relative-timestamps-ms.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1294"></a>

## 1294. strace--relative-timestamps-ns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--relative-timestamps-ns.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1295"></a>

## 1295. strace--relative-timestamps-s.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--relative-timestamps-s.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1296"></a>

## 1296. strace--relative-timestamps-us.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--relative-timestamps-us.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1297"></a>

## 1297. strace--relative-timestamps.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--relative-timestamps.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1298"></a>

## 1298. strace--strings-in-hex-all.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--strings-in-hex-all.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1299"></a>

## 1299. strace--strings-in-hex-non-ascii-chars.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--strings-in-hex-non-ascii-chars.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1300"></a>

## 1300. strace--strings-in-hex-non-ascii.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--strings-in-hex-non-ascii.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1301"></a>

## 1301. strace--strings-in-hex-none.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--strings-in-hex-none.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1302"></a>

## 1302. strace--strings-in-hex.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--strings-in-hex.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1303"></a>

## 1303. strace--syscall-limit--seccomp-bpf.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit--seccomp-bpf.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1304"></a>

## 1304. strace--syscall-limit-c.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-c.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140442 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140442 detached
/usr/bin/strace: Process 140441 detached
```

</details>

<a id="on-1305"></a>

## 1305. strace--syscall-limit-path.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-path.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140456 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140456 detached
/usr/bin/strace: Process 140455 detached
```

</details>

<a id="on-1306"></a>

## 1306. strace--syscall-limit-status-c.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-status-c.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140470 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140469 detached
/usr/bin/strace: Process 140470 detached
```

</details>

<a id="on-1307"></a>

## 1307. strace--syscall-limit-status-summary.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-status-summary.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140484 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140483 detached
/usr/bin/strace: Process 140484 detached
```

</details>

<a id="on-1308"></a>

## 1308. strace--syscall-limit-status.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-status.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140498 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140498 detached
/usr/bin/strace: Process 140497 detached
```

</details>

<a id="on-1309"></a>

## 1309. strace--syscall-limit-summary.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit-summary.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140512 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140512 detached
/usr/bin/strace: Process 140511 detached
```

</details>

<a id="on-1310"></a>

## 1310. strace--syscall-limit.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-limit.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Process 140526 attached
/usr/bin/strace: System call limit has been reached, detaching tracees
/usr/bin/strace: Process 140526 detached
/usr/bin/strace: Process 140525 detached
```

</details>

<a id="on-1311"></a>

## 1311. strace--syscall-times-ms.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-times-ms.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1312"></a>

## 1312. strace--syscall-times-ns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-times-ns.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1313"></a>

## 1313. strace--syscall-times-s.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-times-s.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1314"></a>

## 1314. strace--syscall-times-us.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-times-us.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1315"></a>

## 1315. strace--syscall-times.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--syscall-times.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1316"></a>

## 1316. strace--timestamps-time-ms.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/strace--timestamps-time-ms.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
