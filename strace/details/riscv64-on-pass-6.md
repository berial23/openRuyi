# strace · riscv64 · PASS · 551–660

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

<a id="on-668"></a>

## 668. mmap-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-669"></a>

## 669. mmap-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-670"></a>

## 670. mmap-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-671"></a>

## 671. mmap.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-672"></a>

## 672. mmap64-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap64-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-673"></a>

## 673. mmap64-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap64-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-674"></a>

## 674. mmap64-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap64-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-675"></a>

## 675. mmap64.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmap64.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: invalid system call 'mmap2'
```

</details>

<a id="on-676"></a>

## 676. mmsg-silent.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmsg-silent.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-677"></a>

## 677. mmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-678"></a>

## 678. mmsg_name-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmsg_name-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-679"></a>

## 679. mmsg_name.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mmsg_name.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-681"></a>

## 681. mount-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa99e1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3fa99e1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3fa99e1fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3fa99e1fff: Bad address
```

</details>

<a id="on-682"></a>

## 682. mount-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8cc20fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f8cc20fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f8cc20fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f8cc20fff: Bad address
```

</details>

<a id="on-683"></a>

## 683. mount-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faf4fefff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3faf4fefff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3faf4fefff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3faf4fefff: Bad address
```

</details>

<a id="on-684"></a>

## 684. mount.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f989c4fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x3f989c4fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f989c4fff: Bad address
/usr/bin/strace: umovestr: short read (1 < 33) @0x3f989c4fff: Bad address
```

</details>

<a id="on-685"></a>

## 685. mount_setattr-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount_setattr-P.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (4096 < 4097) @0x3fba33e000: Bad address
/usr/bin/strace: umoven: short read (31 < 32) @0x3fba338fe1
```

</details>

<a id="on-686"></a>

## 686. mount_setattr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mount_setattr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (31 < 32) @0x3fa90ccfe1
```

</details>

<a id="on-687"></a>

## 687. move_mount-P.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_mount-P.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-688"></a>

## 688. move_mount.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_mount.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-690"></a>

## 690. move_pages-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_pages-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-691"></a>

## 691. move_pages-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_pages-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-692"></a>

## 692. move_pages-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_pages-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-693"></a>

## 693. move_pages.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/move_pages.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-694"></a>

## 694. mq.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mq.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-695"></a>

## 695. mq_sendrecv-read.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mq_sendrecv-read.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9128dfc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9128dfc0: Bad address
/usr/bin/strace: umoven: short read (56 < 64) @0x3f91293fc8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9128dfc0: Bad address
/usr/bin/strace: umoven: short read (8 < 33) @0x3f9128dff8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f9128dfc0: Bad address
```

</details>

<a id="on-696"></a>

## 696. mq_sendrecv-write.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mq_sendrecv-write.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f840f5fc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f840f5fc0: Bad address
/usr/bin/strace: umoven: short read (56 < 64) @0x3f840fbfc8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f840f5fc0: Bad address
/usr/bin/strace: umoven: short read (8 < 33) @0x3f840f5ff8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f840f5fc0: Bad address
```

</details>

<a id="on-697"></a>

## 697. mq_sendrecv.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mq_sendrecv.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f8c1a5fc0: Bad address
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f8c1a5fc0: Bad address
/usr/bin/strace: umoven: short read (56 < 64) @0x3f8c1abfc8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f8c1a5fc0: Bad address
/usr/bin/strace: umoven: short read (8 < 33) @0x3f8c1a5ff8
/usr/bin/strace: umovestr: short read (64 < 4096) @0x3f8c1a5fc0: Bad address
```

</details>

<a id="on-698"></a>

## 698. mseal.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/mseal.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-699"></a>

## 699. msg_control-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/msg_control-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-700"></a>

## 700. msg_control.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/msg_control.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-701"></a>

## 701. msg_name.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/msg_name.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-702"></a>

## 702. munlockall.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/munlockall.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-703"></a>

## 703. nanosleep.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nanosleep.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-704"></a>

## 704. net--decode-fds-all-netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net--decode-fds-all-netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-705"></a>

## 705. net--decode-fds-dev-netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net--decode-fds-dev-netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-706"></a>

## 706. net--decode-fds-none-netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net--decode-fds-none-netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-707"></a>

## 707. net--decode-fds-path-netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net--decode-fds-path-netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-708"></a>

## 708. net--decode-fds-socket-netlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net--decode-fds-socket-netlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-709"></a>

## 709. net-icmp_filter.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-icmp_filter.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-710"></a>

## 710. net-packet_mreq-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-packet_mreq-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-711"></a>

## 711. net-packet_mreq-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-packet_mreq-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-712"></a>

## 712. net-packet_mreq-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-packet_mreq-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-713"></a>

## 713. net-packet_mreq.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-packet_mreq.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-715"></a>

## 715. net-sockaddr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-sockaddr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (108 < 110) @0x3f82d00f94
/usr/bin/strace: umoven: short read (12 < 16) @0x3f82cf4ff4
/usr/bin/strace: umoven: short read (20 < 24) @0x3f82ceefec
```

</details>

<a id="on-716"></a>

## 716. net-tpacket_req.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-tpacket_req.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-717"></a>

## 717. net-tpacket_stats-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-tpacket_stats-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-718"></a>

## 718. net-tpacket_stats.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-tpacket_stats.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-719"></a>

## 719. net-y-unix.test · PASS

```sh
sh /usr/libexec/strace/tests/net-y-unix.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-720"></a>

## 720. net-yy-inet.test · PASS

```sh
sh /usr/libexec/strace/tests/net-yy-inet.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-721"></a>

## 721. net-yy-inet6.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/net-yy-inet6.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-722"></a>

## 722. net-yy-netlink.test · PASS

```sh
sh /usr/libexec/strace/tests/net-yy-netlink.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-723"></a>

## 723. net-yy-unix.test · PASS

```sh
sh /usr/libexec/strace/tests/net-yy-unix.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-724"></a>

## 724. net.test · PASS

```sh
sh /usr/libexec/strace/tests/net.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-726"></a>

## 726. netlink_audit.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_audit.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-727"></a>

## 727. netlink_crypto.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_crypto.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (32 < 208) @0x3fa04d0fe0
/usr/bin/strace: umoven: short read (32 < 208) @0x3fa04d0fe0
```

</details>

<a id="on-728"></a>

## 728. netlink_generic.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_generic.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9194dffd
```

</details>

<a id="on-729"></a>

## 729. netlink_kobject_uevent.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_kobject_uevent.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (39 < 40) @0x3fab195fd9
```

</details>

<a id="on-730"></a>

## 730. netlink_netfilter.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_netfilter.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96b3affd
```

</details>

<a id="on-731"></a>

## 731. netlink_nlctrl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_nlctrl.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94df4ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f94dfafff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f94dfafff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f94dfafff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f94dfaffd
```

</details>

<a id="on-732"></a>

## 732. netlink_protocol.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_protocol.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa33bbff1
/usr/bin/strace: umoven: short read (16 < 20) @0x3fa33a3ff0
```

</details>

<a id="on-733"></a>

## 733. netlink_route.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_route.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (14 < 15) @0x3f8ac34ff2
/usr/bin/strace: umoven: short read (14 < 15) @0x3f8ac34ff2
/usr/bin/strace: umoven: short read (14 < 15) @0x3f8ac34ff2
/usr/bin/strace: umoven: short read (14 < 15) @0x3f8ac34ff2
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ac2effa
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac16ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac16ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac16ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac0aff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac0aff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ac0aff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8abfeff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8abfeff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8abfeff6
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (18 < 19) @0x3f8abf2fee
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab8cff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab8cff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab8cff6
/usr/bin/strace: umoven: short read (2 < 3) @0x3f8ab80ffe
/usr/bin/strace: umoven: short read (2 < 3) @0x3f8ab80ffe
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab62ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab62ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab62ffa
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (10 < 11) @0x3f8ab38ff6
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
/usr/bin/strace: umoven: short read (6 < 7) @0x3f8ab26ffa
```

</details>

<a id="on-734"></a>

## 734. netlink_selinux.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_selinux.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9aea7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9aea1ffd
```

</details>

<a id="on-735"></a>

## 735. netlink_sock_diag.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_sock_diag.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (22 < 23) @0x3fa24f8fea
/usr/bin/strace: umoven: short read (14 < 15) @0x3fa24f2ff2
/usr/bin/strace: umoven: short read (18 < 19) @0x3fa24ecfee
/usr/bin/strace: umoven: short read (18 < 19) @0x3fa24ecfee
/usr/bin/strace: umoven: short read (26 < 27) @0x3fa24e6fe6
/usr/bin/strace: umoven: short read (18 < 19) @0x3fa24e0fee
/usr/bin/strace: umoven: short read (14 < 15) @0x3fa24daff2
/usr/bin/strace: umoven: short read (58 < 59) @0x3fa24cefc6
/usr/bin/strace: umoven: short read (54 < 55) @0x3fa24c8fca
/usr/bin/strace: umoven: short read (70 < 71) @0x3fa24c2fba
/usr/bin/strace: umoven: short read (50 < 51) @0x3fa24bcfce
/usr/bin/strace: umoven: short read (62 < 63) @0x3fa24b6fc2
```

</details>

<a id="on-736"></a>

## 736. netlink_xfrm.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/netlink_xfrm.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-737"></a>

## 737. newfstatat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/newfstatat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/newfstatat.dir/stat.sample"
```

</details>

<a id="on-738"></a>

## 738. nfnetlink_acct.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_acct.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-739"></a>

## 739. nfnetlink_cthelper.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_cthelper.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-740"></a>

## 740. nfnetlink_ctnetlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_ctnetlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-741"></a>

## 741. nfnetlink_ctnetlink_exp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_ctnetlink_exp.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-742"></a>

## 742. nfnetlink_cttimeout.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_cttimeout.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-743"></a>

## 743. nfnetlink_ipset.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_ipset.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-744"></a>

## 744. nfnetlink_nft_compat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_nft_compat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-745"></a>

## 745. nfnetlink_nftables.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_nftables.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-746"></a>

## 746. nfnetlink_osf.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_osf.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-747"></a>

## 747. nfnetlink_queue.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_queue.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-748"></a>

## 748. nfnetlink_ulog.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nfnetlink_ulog.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-749"></a>

## 749. nlattr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb6c17ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb6bffffd
```

</details>

<a id="on-750"></a>

## 750. nlattr_br_port_msg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_br_port_msg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-751"></a>

## 751. nlattr_cachereport-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_cachereport-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc7a4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc7a4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbc79effd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbc7a4ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbc7a4ff1
```

</details>

<a id="on-752"></a>

## 752. nlattr_cachereport-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_cachereport-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983d1ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983d1ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f983cbffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f983d1ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f983d1ff1
```

</details>

<a id="on-753"></a>

## 753. nlattr_cachereport-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_cachereport-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61f5ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61f5ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa61efffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa61f5ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa61f5ff1
```

</details>

<a id="on-754"></a>

## 754. nlattr_cachereport.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_cachereport.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa279affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa279affd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa2794ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa279aff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa279aff1
```

</details>

<a id="on-755"></a>

## 755. nlattr_crypto_user_alg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_crypto_user_alg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (71 < 72) @0x3f9757bfb9
/usr/bin/strace: umoven: short read (143 < 144) @0x3f9757bf71
/usr/bin/strace: umoven: short read (139 < 140) @0x3f9757bf75
/usr/bin/strace: umoven: short read (67 < 68) @0x3f9757bfbd
/usr/bin/strace: umoven: short read (75 < 76) @0x3f9757bfb5
```

</details>

<a id="on-756"></a>

## 756. nlattr_dcbmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_dcbmsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-757"></a>

## 757. nlattr_fib_rule_hdr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_fib_rule_hdr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fabaccffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fabaccff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fabaccffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fabaccffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fabaccff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fabaccffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fabaccffd
```

</details>

<a id="on-758"></a>

## 758. nlattr_ifaddrlblmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifaddrlblmsg.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-759"></a>

## 759. nlattr_ifaddrmsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifaddrmsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa12d1ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa12d1ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa12d1ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa12d1ffd
```

</details>

<a id="on-760"></a>

## 760. nlattr_ifinfomsg.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifinfomsg.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (91 < 96) @0x3fa7d08fa5
/usr/bin/strace: umoven: short read (27 < 28) @0x3fa7d08fe5
/usr/bin/strace: umoven: short read (199 < 200) @0x3fa7d08f39
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa7d08ffd
/usr/bin/strace: umoven: short read (19 < 20) @0x3fa7d08fed
```

</details>

<a id="on-761"></a>

## 761. nlattr_ifla_af_spec.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_af_spec.gen.test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/riscv64-on-761.log.gz)

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd

[... output omitted ...]

/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3deffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3deffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3deffd
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3d8fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3d8fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3d8fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9a3e4fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9a3e4ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f9a3e4ff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9a3e4ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f9a3e4ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9a3e4ffd
```

</details>

<a id="on-762"></a>

## 762. nlattr_ifla_brport-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_brport-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac608fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac602fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac602fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fac602fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fac5f0ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fac5f0ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fac5fcffd
```

</details>

<a id="on-763"></a>

## 763. nlattr_ifla_brport-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_brport-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5b2fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5acfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5acfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3faa5acfff
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3faa59aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3faa59aff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3faa5a6ffd
```

</details>

<a id="on-764"></a>

## 764. nlattr_ifla_brport-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_brport-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e24dfff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e247fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e247fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3f9e247fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9e235ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f9e235ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f9e241ffd
```

</details>

<a id="on-765"></a>

## 765. nlattr_ifla_brport.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_brport.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c57fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c51fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c51fff
/usr/bin/strace: umoven: short read (1 < 2) @0x3fa0c51fff
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa0c3fff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa0c3fff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa0c4bffd
```

</details>

<a id="on-766"></a>

## 766. nlattr_ifla_linkinfo.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_linkinfo.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1b67ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1b67ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1b67ffd
/usr/bin/strace: umovestr: short read (3 < 4) @0x3fa1b67ffd: Bad address
/usr/bin/strace: umoven: short read (23 < 24) @0x3fa1b67fe9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1b67ffd
/usr/bin/strace: umovestr: short read (3 < 4) @0x3fa1b67ffd: Bad address
```

</details>

<a id="on-767"></a>

## 767. nlattr_ifla_port.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_port.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f971efffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f971efff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f971efff9
```

</details>

<a id="on-768"></a>

## 768. nlattr_ifla_protinfo-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_protinfo-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa1794ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa1794ff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa1794ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa1794ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa1794ffd
```

</details>

<a id="on-769"></a>

## 769. nlattr_ifla_protinfo-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_protinfo-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb5c9eff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb5c9eff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb5c9eff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fb5c9eff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fb5c9effd
```

</details>

<a id="on-770"></a>

## 770. nlattr_ifla_protinfo-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_protinfo-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8e0d7ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8e0d7ff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8e0d7ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8e0d7ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8e0d7ffd
```

</details>

<a id="on-771"></a>

## 771. nlattr_ifla_protinfo.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_protinfo.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8db66ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8db66ff1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f8db66ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f8db66ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f8db66ffd
```

</details>

<a id="on-772"></a>

## 772. nlattr_ifla_proto_down_reason.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_proto_down_reason.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa02e2ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa02e2ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa02e2ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa02e2ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa02e2ffd
```

</details>

<a id="on-773"></a>

## 773. nlattr_ifla_vfinfo-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_vfinfo-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fbcd62fdd
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbcd62ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbcd62ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd5cff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbcd62ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbcd62ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbcd62ff1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbcd62fe1
```

</details>

<a id="on-774"></a>

## 774. nlattr_ifla_vfinfo-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_vfinfo-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fa8a40fdd
/usr/bin/strace: umoven: short read (11 < 12) @0x3fa8a40ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fa8a40ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a3aff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa8a40ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa8a40ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fa8a40ff1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fa8a40fe1
```

</details>

<a id="on-775"></a>

## 775. nlattr_ifla_vfinfo-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_vfinfo-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3f96346fdd
/usr/bin/strace: umoven: short read (11 < 12) @0x3f96346ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3f96346ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96340ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f96346ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f96346ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3f96346ff1
/usr/bin/strace: umoven: short read (31 < 32) @0x3f96346fe1
```

</details>

<a id="on-776"></a>

## 776. nlattr_ifla_vfinfo.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_vfinfo.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (35 < 36) @0x3fbbcd8fdd
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbbcd8ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (11 < 12) @0x3fbbcd8ff5
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd2ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fbbcd8ff9
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fbbcd8ffd
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (15 < 16) @0x3fbbcd8ff1
/usr/bin/strace: umoven: short read (31 < 32) @0x3fbbcd8fe1
```

</details>

<a id="on-777"></a>

## 777. nlattr_ifla_xdp-y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_xdp-y.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3fa07f6ffd
```

</details>

<a id="on-778"></a>

## 778. nlattr_ifla_xdp.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifla_xdp.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
/usr/bin/strace: umoven: short read (3 < 4) @0x3f88131ffd
```

</details>

<a id="on-779"></a>

## 779. nlattr_ifstats-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifstats-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (183 < 200) @0x3f81f35f49
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f29fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f29fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f29fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f29fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3f81f23f11
/usr/bin/strace: umoven: short read (239 < 240) @0x3f81f23f11
/usr/bin/strace: umoven: short read (47 < 48) @0x3f81f1dfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f81f1dfd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81f17ff9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f0bfd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f0bfd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f0bfd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3f81f0bfd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3f81f05f11
/usr/bin/strace: umoven: short read (239 < 240) @0x3f81f05f11
/usr/bin/strace: umoven: short read (47 < 48) @0x3f81efffd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3f81efffd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3f81ef9ff9
/usr/bin/strace: umoven: short read (183 < 200) @0x3f81eedf49
/usr/bin/strace: umoven: short read (71 < 72) @0x3f81edbfb9
/usr/bin/strace: umoven: short read (71 < 72) @0x3f81edbfb9
```

</details>

<a id="on-780"></a>

## 780. nlattr_ifstats-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifstats-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (183 < 200) @0x3fb8a8ef49
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a82fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a82fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a82fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a82fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb8a7cf11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb8a7cf11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb8a76fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb8a76fd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a70ff9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a64fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a64fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a64fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fb8a64fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb8a5ef11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fb8a5ef11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb8a58fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fb8a58fd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fb8a52ff9
/usr/bin/strace: umoven: short read (183 < 200) @0x3fb8a46f49
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb8a34fb9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fb8a34fb9
```

</details>

<a id="on-781"></a>

## 781. nlattr_ifstats-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/nlattr_ifstats-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (183 < 200) @0x3fa77d1f49
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77c5fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77c5fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77c5fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77c5fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fa77bff11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fa77bff11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa77b9fd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa77b9fd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa77b3ff9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77a7fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77a7fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77a7fd9
/usr/bin/strace: umoven: short read (39 < 40) @0x3fa77a7fd9
/usr/bin/strace: umoven: short read (239 < 240) @0x3fa77a1f11
/usr/bin/strace: umoven: short read (239 < 240) @0x3fa77a1f11
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa779bfd1
/usr/bin/strace: umoven: short read (47 < 48) @0x3fa779bfd1
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (7 < 8) @0x3fa7795ff9
/usr/bin/strace: umoven: short read (183 < 200) @0x3fa7789f49
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa7777fb9
/usr/bin/strace: umoven: short read (71 < 72) @0x3fa7777fb9
```

</details>
