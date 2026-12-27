# strace · x86_64 · PASS · 991–1100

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

<a id="on-1152"></a>

## 1152. select-trace-fd-7.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/select-trace-fd-7.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (8 < 136) @0x7fd417e2dff8
/usr/bin/strace: umoven: short read (8 < 136) @0x7fd417e27ff8
/usr/bin/strace: umoven: short read (8 < 136) @0x7fd417e21ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fd417e2dff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fd417e27ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fd417e21ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fd417e21ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fd417e21ff8
```

</details>

<a id="on-1153"></a>

## 1153. select.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/select.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7fdb638d8ff1
/usr/bin/strace: umoven: short read (8 < 136) @0x7fdb638d2ff8
/usr/bin/strace: umoven: short read (8 < 136) @0x7fdb638ccff8
/usr/bin/strace: umoven: short read (8 < 136) @0x7fdb638c6ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fdb638d2ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fdb638ccff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fdb638c6ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fdb638c6ff8
/usr/bin/strace: umoven: short read (8 < 16) @0x7fdb638c6ff8
```

</details>

<a id="on-1155"></a>

## 1155. semop.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/semop.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1157"></a>

## 1157. semtimedop.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/semtimedop.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1159"></a>

## 1159. sendfile.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sendfile.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1161"></a>

## 1161. set_mempolicy-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/set_mempolicy-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 8) @0x7f106a663fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f106a65dfff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f106a657fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f106a651fff
```

</details>

<a id="on-1162"></a>

## 1162. set_mempolicy-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/set_mempolicy-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 8) @0x7fce48139fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fce48133fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fce4812dfff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fce48127fff
```

</details>

<a id="on-1163"></a>

## 1163. set_mempolicy-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/set_mempolicy-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 8) @0x7fad2fd52fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fad2fd4cfff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fad2fd46fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fad2fd40fff
```

</details>

<a id="on-1164"></a>

## 1164. set_mempolicy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/set_mempolicy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 8) @0x7f1fce48afff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f1fce484fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f1fce47efff
/usr/bin/strace: umoven: short read (1 < 8) @0x7f1fce478fff
```

</details>

<a id="on-1165"></a>

## 1165. set_mempolicy_home_node.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/set_mempolicy_home_node.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1166"></a>

## 1166. setdomainname.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setdomainname.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1167"></a>

## 1167. setfsgid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setfsgid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1169"></a>

## 1169. setfsuid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setfsuid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1171"></a>

## 1171. setgid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setgid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1173"></a>

## 1173. setgroups.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setgroups.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1175"></a>

## 1175. sethostname.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/sethostname.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1177"></a>

## 1177. setns.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setns.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1178"></a>

## 1178. setregid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setregid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1180"></a>

## 1180. setresgid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setresgid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1182"></a>

## 1182. setresuid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setresuid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1184"></a>

## 1184. setreuid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setreuid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1186"></a>

## 1186. setrlimit-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setrlimit-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1187"></a>

## 1187. setrlimit-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setrlimit-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1188"></a>

## 1188. setrlimit-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setrlimit-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1189"></a>

## 1189. setrlimit.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setrlimit.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1190"></a>

## 1190. setuid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setuid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1192"></a>

## 1192. setxattrat-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setxattrat-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4097) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fbb17fe0fff: Bad address
```

</details>

<a id="on-1193"></a>

## 1193. setxattrat-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setxattrat-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7f4a7c5e0ff1
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f4a7c5b8fff: Bad address
```

</details>

<a id="on-1194"></a>

## 1194. setxattrat-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setxattrat-yy.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7f3590901ff1
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f35908d9fff: Bad address
```

</details>

<a id="on-1195"></a>

## 1195. setxattrat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/setxattrat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x7f7103f88ff1
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f7103f60fff: Bad address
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
/usr/bin/strace: umoven: short read (4 < 8) @0x7f0ebc4deffc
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7fcf6220fff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7fcf62209fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7fcf62203fec
/usr/bin/strace: umoven: short read (88 < 89) @0x7fcf621fdfa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7fcf621f7ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7fcf621f1fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7fcf621ebff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fcf621e5ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7fcf621dfff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fcf621d9ff4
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7f46f40faff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7f46f40f4fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7f46f40eefec
/usr/bin/strace: umoven: short read (88 < 89) @0x7f46f40e8fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7f46f40e2ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7f46f40dcfa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7f46f40d6ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f46f40d0ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7f46f40caff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f46f40c4ff4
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7f78b6b2bff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7f78b6b25fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7f78b6b1ffec
/usr/bin/strace: umoven: short read (88 < 89) @0x7f78b6b19fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7f78b6b13ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7f78b6b0dfa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7f78b6b07ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f78b6b01ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7f78b6afbff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f78b6af5ff4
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7f0e12b3aff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7f0e12b34fdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7f0e12b2efec
/usr/bin/strace: umoven: short read (88 < 89) @0x7f0e12b28fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7f0e12b22ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7f0e12b1cfa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7f0e12b16ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f0e12b10ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7f0e12b0aff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7f0e12b04ff4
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7fbaa4c81ff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7fbaa4c7bfdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7fbaa4c75fec
/usr/bin/strace: umoven: short read (88 < 89) @0x7fbaa4c6ffa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7fbaa4c69ff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7fbaa4c63fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7fbaa4c5dff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fbaa4c57ff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7fbaa4c51ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fbaa4c4bff4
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
/usr/bin/strace: umoven: short read (16 < 17) @0x7fc8a9f95ff0
/usr/bin/strace: umoven: short read (36 < 37) @0x7fc8a9f8ffdc
/usr/bin/strace: umoven: short read (20 < 21) @0x7fc8a9f89fec
/usr/bin/strace: umoven: short read (88 < 89) @0x7fc8a9f83fa8
/usr/bin/strace: umoven: short read (16 < 17) @0x7fc8a9f7dff0
/usr/bin/strace: umoven: short read (96 < 97) @0x7fc8a9f77fa0
/usr/bin/strace: umoven: short read (16 < 17) @0x7fc8a9f71ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fc8a9f6bff4
/usr/bin/strace: umoven: short read (16 < 17) @0x7fc8a9f65ff0
/usr/bin/strace: umoven: short read (12 < 13) @0x7fc8a9f5fff4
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa26813affc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa26813affc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f29f1cd5ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f29f1cd5ffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fae0030bffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fae0030bffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f1f40f10ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f1f40f10ffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7f4b9a396ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7f4b9a396ffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fb342a14ffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fb342a14ffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fddb51ceffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fddb51ceffc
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
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 5) @0x7fa23a2eaffc
/usr/bin/strace: umoven: short read (4 < 33) @0x7fa23a2eaffc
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

<a id="on-1258"></a>

## 1258. stat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/stat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/stat.dir/stat.sample"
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7f861edfdffd
/usr/bin/strace: umoven: short read (4 < 24) @0x7f861edfdffc
/usr/bin/strace: umoven: short read (511 < 512) @0x7f861edf7e01
/usr/bin/strace: umoven: short read (511 < 512) @0x7f861edf7e01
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
/usr/bin/strace: umoven: short read (3 < 4) @0x7f274ac15ffd
/usr/bin/strace: umoven: short read (4 < 24) @0x7f274ac15ffc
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
