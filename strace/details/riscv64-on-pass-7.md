# strace · riscv64 · PASS · 661–770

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

<a id="on-782"></a>

## 782. nlattr_ifstats.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifstats.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (183 < 200) @0x3fb45aef49
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb45a2fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb45a2fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb45a2fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb45a2fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb459cf11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb459cf11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb4596fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb4596fd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4590ff9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb4584fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb4584fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb4584fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb4584fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb457ef11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb457ef11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb4578fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb4578fd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb4572ff9
/usr/bin/strace: umoven: short read (183 < 200) @0x3fb4566f49
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb4554fb9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb4554fb9
```

</details>

<a id="on-783"></a>

## 783. nlattr_inet_diag_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_inet_diag_msg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa076aff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa076aff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa076aff1
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa076afed
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa076affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa076affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa076affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa076affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa074cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa074cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa074cff9
/usr/bin/strace: umoven: short read (99 < 100) @0x3fa076af9d
/usr/bin/strace: umoven: short read (99 < 100) @0x3fa076af9d
/usr/bin/strace: umoven: short read (99 < 100) @0x3fa076af9d
/usr/bin/strace: umoven: short read (99 < 100) @0x3fa076af9d
/usr/bin/strace: umoven: short read (99 < 100) @0x3fa076af9d
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0740fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0740fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0740fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa073affd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa0734ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa0734ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa0734ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0752ffd
/usr/bin/strace: umoven: short read (127 < 128) @0x3fa072ef81
/usr/bin/strace: umoven: short read (127 < 128) @0x3fa072ef81
```

</details>

<a id="on-784"></a>

## 784. nlattr_inet_diag_req_compat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_inet_diag_req_compat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-785"></a>

## 785. nlattr_inet_diag_req_v2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_inet_diag_req_v2.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88117ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f88117ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88117ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f88117ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88117ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88117ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f88117ff9
```

</details>

<a id="on-786"></a>

## 786. nlattr_mdba_mdb_entry.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_mdba_mdb_entry.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (27 < 28) @0x3fbe8dffe5
```

</details>

<a id="on-787"></a>

## 787. nlattr_mdba_router_port.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_mdba_router_port.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e978ffd
```

</details>

<a id="on-788"></a>

## 788. nlattr_ndmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ndmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa5513ff1
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa5513fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa550dffd
```

</details>

<a id="on-789"></a>

## 789. nlattr_ndtmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ndtmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbd91efe1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbd91effd
/usr/bin/strace: umoven: short read (87 < 88) @0x3fbd91efa9
```

</details>

<a id="on-790"></a>

## 790. nlattr_netconfmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_netconfmsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-791"></a>

## 791. nlattr_netlink_diag_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_netlink_diag_msg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8760eff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8760eff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8760effd
```

</details>

<a id="on-792"></a>

## 792. nlattr_nhmsg-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_nhmsg-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f98768ff9
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f98768fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f98768ffd
```

</details>

<a id="on-793"></a>

## 793. nlattr_nhmsg-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_nhmsg-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb9752ff9
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fb9752fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb9752ffd
```

</details>

<a id="on-794"></a>

## 794. nlattr_nhmsg-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_nhmsg-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa3ae6ff9
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa3ae6fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa3ae6ffd
```

</details>

<a id="on-795"></a>

## 795. nlattr_nhmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_nhmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f89449ff9
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f89449fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f89449ffd
```

</details>

<a id="on-796"></a>

## 796. nlattr_nlmsgerr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_nlmsgerr.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-797"></a>

## 797. nlattr_packet_diag_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_packet_diag_msg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3faed7bfe9
/usr/bin/strace: umoven: short read (43 < 44) @0x3faed7bfd5
/usr/bin/strace: umoven: short read (27 < 28) @0x3faed7bfe5
/usr/bin/strace: umoven: short read (7 < 8) @0x3faed7bff9
```

</details>

<a id="on-798"></a>

## 798. nlattr_rtgenmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_rtgenmsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-799"></a>

## 799. nlattr_rtmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_rtmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f84831ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f84831ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f84831ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f84831ff9
/usr/bin/strace: umoven: short read (31 < 32) @0x3f84831fe1
/usr/bin/strace: umoven: short read (23 < 24) @0x3f84831fe9
/usr/bin/strace: umoven: short read (1 < 2) @0x3f84831fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f84831fff
```

</details>

<a id="on-800"></a>

## 800. nlattr_smc_diag_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_smc_diag_msg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (75 < 76) @0x3f89a08fb5
/usr/bin/strace: umoven: short read (146 < 147) @0x3f89a08f6e
/usr/bin/strace: umoven: short read (55 < 56) @0x3f89a08fc9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f89a08ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f89a08ff9
```

</details>

<a id="on-801"></a>

## 801. nlattr_tc_stats.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tc_stats.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (11 < 12) @0x3f89e5aff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3f89e5aff9
/usr/bin/strace: umoven: short read (19 < 20) @0x3f89e5afed
/usr/bin/strace: umoven: short read (15 < 16) @0x3f89e5aff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f89e5aff9
```

</details>

<a id="on-802"></a>

## 802. nlattr_tca_stab.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tca_stab.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (23 < 24) @0x3fbb76cfe9
/usr/bin/strace: umoven: short read (1 < 2) @0x3fbb76cfff
```

</details>

<a id="on-803"></a>

## 803. nlattr_tcamsg-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tcamsg-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-804"></a>

## 804. nlattr_tcamsg-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tcamsg-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-805"></a>

## 805. nlattr_tcamsg-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tcamsg-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-806"></a>

## 806. nlattr_tcamsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tcamsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-807"></a>

## 807. nlattr_tcmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_tcmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (35 < 36) @0x3f8d9acfdd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f8d9acfff
```

</details>

<a id="on-808"></a>

## 808. nlattr_unix_diag_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_unix_diag_msg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (7 < 8) @0x3fac788ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fac788ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac788ffd
```

</details>

<a id="on-809"></a>

## 809. nsyscalls-d.test · PASS

```sh
sh /usr/libexec/strace/tests/nsyscalls-d.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-810"></a>

## 810. nsyscalls-nd.test · PASS

```sh
sh /usr/libexec/strace/tests/nsyscalls-nd.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-811"></a>

## 811. nsyscalls.test · PASS

```sh
sh /usr/libexec/strace/tests/nsyscalls.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-830"></a>

## 830. open_tree-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/open_tree-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3f8794c000: Bad address
```

</details>

<a id="on-831"></a>

## 831. open_tree.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/open_tree.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-832"></a>

## 832. open_tree_attr-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/open_tree_attr-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3fb1ffa000: Bad address
/usr/bin/strace: umoven: short read (31 < 32) @0x3fb1ff4fe1
```

</details>

<a id="on-833"></a>

## 833. open_tree_attr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/open_tree_attr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbf44afe1
```

</details>

<a id="on-834"></a>

## 834. openat--secontext.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat--secontext.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-835"></a>

## 835. openat--secontext_full.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat--secontext_full.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-836"></a>

## 836. openat--secontext_full_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-837"></a>

## 837. openat--secontext_mismatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-838"></a>

## 838. openat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-839"></a>

## 839. openat2-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-840"></a>

## 840. openat2-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-841"></a>

## 841. openat2-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-842"></a>

## 842. openat2-v-y-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-v-y-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-843"></a>

## 843. openat2-v-y-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-v-y-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-844"></a>

## 844. openat2-v-y-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-v-y-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-845"></a>

## 845. openat2-v-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-v-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-846"></a>

## 846. openat2-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-847"></a>

## 847. openat2-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-848"></a>

## 848. openat2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/openat2.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-849"></a>

## 849. opipe.test · PASS

```sh
sh /usr/libexec/strace/tests/opipe.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-850"></a>

## 850. options-syntax.test · PASS

```sh
sh /usr/libexec/strace/tests/options-syntax.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-851"></a>

## 851. orphaned_process_group.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/orphaned_process_group.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-854"></a>

## 854. pc.test · PASS

```sh
sh /usr/libexec/strace/tests/pc.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-855"></a>

## 855. perf_event_open.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/perf_event_open.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-856"></a>

## 856. perf_event_open_nonverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/perf_event_open_nonverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-857"></a>

## 857. perf_event_open_unabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/perf_event_open_unabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-858"></a>

## 858. personality-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/personality-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-859"></a>

## 859. personality-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/personality-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-860"></a>

## 860. personality-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/personality-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-861"></a>

## 861. personality.test · PASS

```sh
sh /usr/libexec/strace/tests/personality.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-862"></a>

## 862. pidfd_getfd-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_getfd-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-863"></a>

## 863. pidfd_getfd-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_getfd-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-864"></a>

## 864. pidfd_getfd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_getfd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-865"></a>

## 865. pidfd_open--decode-fd-all.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open--decode-fd-all.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-866"></a>

## 866. pidfd_open--decode-fd-none.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open--decode-fd-none.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-867"></a>

## 867. pidfd_open--decode-fd-path.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open--decode-fd-path.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-868"></a>

## 868. pidfd_open--decode-fd-pidfd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open--decode-fd-pidfd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-869"></a>

## 869. pidfd_open--decode-fd-socket.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open--decode-fd-socket.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-871"></a>

## 871. pidfd_open-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-872"></a>

## 872. pidfd_open-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open-y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-873"></a>

## 873. pidfd_open-yy.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open-yy.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-874"></a>

## 874. pidfd_open.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_open.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-876"></a>

## 876. pidfd_send_signal.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pidfd_send_signal.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (127 < 128) @0x3fac96cf81
```

</details>

<a id="on-877"></a>

## 877. pidns-cache.test · PASS

```sh
sh /usr/libexec/strace/tests/pidns-cache.test
```

<details>
<summary>Command output · exit 0</summary>

```text
Before PID NS test init: 3431
After PID NS test init:  3440 (1.00 times slower)
Before PID NS test init: 3431
After PID NS test init:  3636 (1.06 times slower)
Before PID NS test init: 3431
After PID NS test init:  3637 (1.06 times slower)
Before PID NS test init: 3431
After PID NS test init:  3656 (1.07 times slower)
Before PID NS test init: 3431
After PID NS test init:  3583 (1.04 times slower)
Before PID NS test init: 449028
After PID NS test init:  450878 (1.00 times slower)
Before PID NS test init: 449028
After PID NS test init:  1363155 (3.04 times slower)
Before PID NS test init: 449028
After PID NS test init:  1338964 (2.98 times slower)
Before PID NS test init: 449028
After PID NS test init:  1348377 (3.00 times slower)
Before PID NS test init: 449028
After PID NS test init:  1436216 (3.20 times slower)
```

</details>

<a id="on-879"></a>

## 879. pipe2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pipe2.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-880"></a>

## 880. pkey_alloc.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pkey_alloc.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-881"></a>

## 881. pkey_free.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pkey_free.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-882"></a>

## 882. pkey_mprotect.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pkey_mprotect.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-883"></a>

## 883. poke-ptrace.test · PASS

```sh
sh /usr/libexec/strace/tests/poke-ptrace.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-884"></a>

## 884. poke-range.test · PASS

```sh
sh /usr/libexec/strace/tests/poke-range.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-885"></a>

## 885. poke-sendfile.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/poke-sendfile.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-886"></a>

## 886. poke-unaligned.test · PASS

```sh
sh /usr/libexec/strace/tests/poke-unaligned.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-887"></a>

## 887. poke.test · PASS

```sh
sh /usr/libexec/strace/tests/poke.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-890"></a>

## 890. ppoll-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-891"></a>

## 891. ppoll-e-trace-fds-23-42.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll-e-trace-fds-23-42.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-892"></a>

## 892. ppoll-e-trace-fds-23.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll-e-trace-fds-23.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-893"></a>

## 893. ppoll-e-trace-fds-not-9-42-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll-e-trace-fds-not-9-42-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-894"></a>

## 894. ppoll-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-895"></a>

## 895. ppoll.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ppoll.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-896"></a>

## 896. prctl-arg2-intptr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-arg2-intptr.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-897"></a>

## 897. prctl-cap-ambient.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-cap-ambient.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-898"></a>

## 898. prctl-capbset.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-capbset.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-899"></a>

## 899. prctl-dumpable.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-dumpable.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-900"></a>

## 900. prctl-fp-mode.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-fp-mode.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-fp-mode.c:71: Usage: ../prctl-fp-mode NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-901"></a>

## 901. prctl-mce-kill.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-mce-kill.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-902"></a>

## 902. prctl-mdwe.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-mdwe.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-mdwe.c:79: Usage: ../prctl-mdwe NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-903"></a>

## 903. prctl-name.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-name.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 15) @0x3f88315fff: Bad address
/usr/bin/strace: umovestr: short read (2 < 15) @0x3f88315ffe: Bad address
/usr/bin/strace: umovestr: short read (3 < 15) @0x3f88315ffd: Bad address
/usr/bin/strace: umovestr: short read (4 < 15) @0x3f88315ffc: Bad address
/usr/bin/strace: umovestr: short read (5 < 15) @0x3f88315ffb: Bad address
/usr/bin/strace: umovestr: short read (6 < 15) @0x3f88315ffa: Bad address
/usr/bin/strace: umovestr: short read (7 < 15) @0x3f88315ff9: Bad address
/usr/bin/strace: umovestr: short read (8 < 15) @0x3f88315ff8: Bad address
/usr/bin/strace: umovestr: short read (9 < 15) @0x3f88315ff7: Bad address
/usr/bin/strace: umovestr: short read (10 < 15) @0x3f88315ff6: Bad address
/usr/bin/strace: umovestr: short read (11 < 15) @0x3f88315ff5: Bad address
/usr/bin/strace: umovestr: short read (12 < 15) @0x3f88315ff4: Bad address
/usr/bin/strace: umovestr: short read (13 < 15) @0x3f88315ff3: Bad address
/usr/bin/strace: umovestr: short read (14 < 15) @0x3f88315ff2: Bad address
```

</details>

<a id="on-904"></a>

## 904. prctl-no-args-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-905"></a>

## 905. prctl-no-args-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-906"></a>

## 906. prctl-no-args-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-907"></a>

## 907. prctl-no-args-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-no-args.c:80: Usage: ../prctl-no-args-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-908"></a>

## 908. prctl-no-args-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-no-args.c:80: Usage: ../prctl-no-args-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-909"></a>

## 909. prctl-no-args-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-no-args.c:80: Usage: ../prctl-no-args-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-910"></a>

## 910. prctl-no-args-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-no-args.c:80: Usage: ../prctl-no-args-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-911"></a>

## 911. prctl-no-args.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-no-args.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-912"></a>

## 912. prctl-pac-enabled-keys-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-913"></a>

## 913. prctl-pac-enabled-keys-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-914"></a>

## 914. prctl-pac-enabled-keys-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-915"></a>

## 915. prctl-pac-enabled-keys-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-pac-enabled-keys.c:40: Usage: ../prctl-pac-enabled-keys-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-916"></a>

## 916. prctl-pac-enabled-keys-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-pac-enabled-keys.c:40: Usage: ../prctl-pac-enabled-keys-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>
