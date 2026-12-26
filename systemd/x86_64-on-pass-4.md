# systemd · x86_64 · ON · PASS

[Return to the architecture report](x86_64-commands-and-output.md) · [Scripts and logs](appendix.md)

| Test item | Cases | Outcomes |
|---|---:|---|
| [<code>test-path-lookup</code>](#on-688) | — | — |
| [<code>test-path-util</code>](#on-689) | — | — |
| [<code>test-percent-util</code>](#on-691) | — | — |
| [<code>test-pidfd-util</code>](#on-692) | — | — |
| [<code>test-pidref</code>](#on-693) | — | — |
| [<code>test-pkcs7-util</code>](#on-694) | — | — |
| [<code>test-plymouth-util</code>](#on-695) | — | — |
| [<code>test-pressure</code>](#on-696) | — | — |
| [<code>test-pretty-print</code>](#on-697) | — | — |
| [<code>test-printf</code>](#on-698) | — | — |
| [<code>test-prioq</code>](#on-699) | — | — |
| [<code>test-proc-cmdline</code>](#on-700) | — | — |
| [<code>test-process-util</code>](#on-701) | — | — |
| [<code>test-progress-bar</code>](#on-703) | — | — |
| [<code>test-psi-util</code>](#on-704) | — | — |
| [<code>test-qmp-client</code>](#on-705) | — | — |
| [<code>test-qmp-client-qemu</code>](#on-706) | — | — |
| [<code>test-qrcode-util</code>](#on-707) | — | — |
| [<code>test-random-util</code>](#on-708) | — | — |
| [<code>test-ratelimit</code>](#on-709) | — | — |
| [<code>test-raw-clone</code>](#on-710) | — | — |
| [<code>test-recovery-key</code>](#on-711) | — | — |
| [<code>test-replace-var</code>](#on-713) | — | — |
| [<code>test-reread-partition-table</code>](#on-714) | — | — |
| [<code>test-resolve</code>](#on-715) | — | — |
| [<code>test-resolve-tables</code>](#on-716) | — | — |
| [<code>test-resolved-etc-hosts</code>](#on-717) | — | — |
| [<code>test-resolved-link</code>](#on-718) | — | — |
| [<code>test-resolved-manager</code>](#on-719) | — | — |
| [<code>test-resolved-packet</code>](#on-720) | — | — |
| [<code>test-resolved-stream</code>](#on-721) | — | — |
| [<code>test-rlimit-util</code>](#on-722) | — | — |
| [<code>test-rm-rf</code>](#on-723) | — | — |
| [<code>test-sbat</code>](#on-724) | — | — |
| [<code>test-sched-prio</code>](#on-725) | — | — |
| [<code>test-sd-device</code>](#on-726) | — | — |
| [<code>test-sd-device-thread</code>](#on-728) | — | — |
| [<code>test-sd-hwdb</code>](#on-729) | — | — |
| [<code>test-sd-login</code>](#on-730) | — | — |
| [<code>test-sd-path</code>](#on-731) | — | — |
| [<code>test-seccomp</code>](#on-732) | — | — |
| [<code>test-secure-bits</code>](#on-733) | — | — |
| [<code>test-selinux</code>](#on-734) | — | — |
| [<code>test-serialize</code>](#on-735) | — | — |
| [<code>test-set</code>](#on-736) | — | — |
| [<code>test-set-disable-mempool</code>](#on-737) | — | — |
| [<code>test-sha1</code>](#on-738) | — | — |
| [<code>test-sha256</code>](#on-739) | — | — |
| [<code>test-sigbus</code>](#on-740) | — | — |
| [<code>test-signal-util</code>](#on-741) | — | — |
| [<code>test-siphash24</code>](#on-742) | — | — |
| [<code>test-sizeof</code>](#on-743) | — | — |
| [<code>test-sleep-config</code>](#on-744) | — | — |
| [<code>test-socket-netlink</code>](#on-745) | — | — |
| [<code>test-socket-util</code>](#on-746) | — | — |
| [<code>test-specifier</code>](#on-747) | — | — |
| [<code>test-stat-util</code>](#on-748) | — | — |
| [<code>test-static-destruct</code>](#on-749) | — | — |
| [<code>test-stdio</code>](#on-750) | — | — |
| [<code>test-strbuf</code>](#on-751) | — | — |
| [<code>test-string-util</code>](#on-752) | — | — |
| [<code>test-strip-tab-ansi</code>](#on-753) | — | — |
| [<code>test-strv</code>](#on-754) | — | — |
| [<code>test-strxcpyx</code>](#on-755) | — | — |
| [<code>test-sysctl-util</code>](#on-756) | — | — |
| [<code>test-sysupdate-util</code>](#on-757) | — | — |
| [<code>test-sysusers.sh</code>](#on-758) | — | — |
| [<code>test-tables</code>](#on-759) | — | — |
| [<code>test-taint</code>](#on-760) | — | — |
| [<code>test-terminal-util</code>](#on-761) | — | — |
| [<code>test-tests</code>](#on-762) | — | — |
| [<code>test-time-util</code>](#on-763) | — | — |
| [<code>test-timesync</code>](#on-764) | — | — |
| [<code>test-tlv-util</code>](#on-765) | — | — |
| [<code>test-tmpfile-util</code>](#on-766) | — | — |
| [<code>test-tpm2</code>](#on-767) | — | — |
| [<code>test-udev-builtin</code>](#on-768) | — | — |
| [<code>test-udev-device-thread</code>](#on-769) | — | — |
| [<code>test-udev-format</code>](#on-770) | — | — |
| [<code>test-udev-manager</code>](#on-771) | — | — |
| [<code>test-udev-node</code>](#on-772) | — | — |
| [<code>test-udev-rules</code>](#on-773) | — | — |
| [<code>test-udev-spawn</code>](#on-774) | — | — |
| [<code>test-udev-util</code>](#on-775) | — | — |
| [<code>test-uid-classification</code>](#on-777) | — | — |

<a id="on-688"></a>

### 688. test-path-lookup

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00687.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-path-lookup
```

<a id="on-689"></a>

### 689. test-path-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00688.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-path-util
```

<a id="on-691"></a>

### 691. test-percent-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00690.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-percent-util
```

<a id="on-692"></a>

### 692. test-pidfd-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00691.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-pidfd-util
```

<a id="on-693"></a>

### 693. test-pidref

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00692.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-pidref
```

<a id="on-694"></a>

### 694. test-pkcs7-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00693.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-pkcs7-util
```

<a id="on-695"></a>

### 695. test-plymouth-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00694.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-plymouth-util
```

<a id="on-696"></a>

### 696. test-pressure

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00695.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-pressure
```

<a id="on-697"></a>

### 697. test-pretty-print

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00696.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-pretty-print
```

<a id="on-698"></a>

### 698. test-printf

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00697.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-printf
```

<a id="on-699"></a>

### 699. test-prioq

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00698.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-prioq
```

<a id="on-700"></a>

### 700. test-proc-cmdline

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00699.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-proc-cmdline
```

<a id="on-701"></a>

### 701. test-process-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00700.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-process-util
```

<a id="on-703"></a>

### 703. test-progress-bar

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00702.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-progress-bar
```

<a id="on-704"></a>

### 704. test-psi-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00703.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-psi-util
```

<a id="on-705"></a>

### 705. test-qmp-client

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00704.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-qmp-client
```

<a id="on-706"></a>

### 706. test-qmp-client-qemu

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00705.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-qmp-client-qemu
```

<a id="on-707"></a>

### 707. test-qrcode-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00706.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-qrcode-util
```

<a id="on-708"></a>

### 708. test-random-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00707.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-random-util
```

<a id="on-709"></a>

### 709. test-ratelimit

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00708.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-ratelimit
```

<a id="on-710"></a>

### 710. test-raw-clone

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00709.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-raw-clone
```

<a id="on-711"></a>

### 711. test-recovery-key

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00710.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-recovery-key
```

<a id="on-713"></a>

### 713. test-replace-var

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00712.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-replace-var
```

<a id="on-714"></a>

### 714. test-reread-partition-table

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00713.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-reread-partition-table
```

<a id="on-715"></a>

### 715. test-resolve

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00714.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolve
```

<a id="on-716"></a>

### 716. test-resolve-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00715.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolve-tables
```

<a id="on-717"></a>

### 717. test-resolved-etc-hosts

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00716.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-etc-hosts
```

<a id="on-718"></a>

### 718. test-resolved-link

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00717.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-link
```

<a id="on-719"></a>

### 719. test-resolved-manager

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00718.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-manager
```

<a id="on-720"></a>

### 720. test-resolved-packet

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00719.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-packet
```

<a id="on-721"></a>

### 721. test-resolved-stream

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00720.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-resolved-stream
```

<a id="on-722"></a>

### 722. test-rlimit-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00721.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-rlimit-util
```

<a id="on-723"></a>

### 723. test-rm-rf

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00722.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-rm-rf
```

<a id="on-724"></a>

### 724. test-sbat

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00723.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sbat
```

<a id="on-725"></a>

### 725. test-sched-prio

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00724.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sched-prio
```

<a id="on-726"></a>

### 726. test-sd-device

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00725.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device
```

<a id="on-728"></a>

### 728. test-sd-device-thread

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00727.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-device-thread
```

<a id="on-729"></a>

### 729. test-sd-hwdb

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00728.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-hwdb
```

<a id="on-730"></a>

### 730. test-sd-login

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00729.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-login
```

<a id="on-731"></a>

### 731. test-sd-path

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00730.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sd-path
```

<a id="on-732"></a>

### 732. test-seccomp

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00731.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-seccomp
```

<a id="on-733"></a>

### 733. test-secure-bits

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00732.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-secure-bits
```

<a id="on-734"></a>

### 734. test-selinux

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00733.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-selinux
```

<a id="on-735"></a>

### 735. test-serialize

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00734.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-serialize
```

<a id="on-736"></a>

### 736. test-set

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00735.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-set
```

<a id="on-737"></a>

### 737. test-set-disable-mempool

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00736.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-set-disable-mempool
```

<a id="on-738"></a>

### 738. test-sha1

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00737.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sha1
```

<a id="on-739"></a>

### 739. test-sha256

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00738.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sha256
```

<a id="on-740"></a>

### 740. test-sigbus

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00739.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sigbus
```

<a id="on-741"></a>

### 741. test-signal-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00740.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-signal-util
```

<a id="on-742"></a>

### 742. test-siphash24

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00741.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-siphash24
```

<a id="on-743"></a>

### 743. test-sizeof

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00742.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sizeof
```

<a id="on-744"></a>

### 744. test-sleep-config

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00743.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sleep-config
```

<a id="on-745"></a>

### 745. test-socket-netlink

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00744.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-socket-netlink
```

<a id="on-746"></a>

### 746. test-socket-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00745.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-socket-util
```

<a id="on-747"></a>

### 747. test-specifier

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00746.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-specifier
```

<a id="on-748"></a>

### 748. test-stat-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00747.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-stat-util
```

<a id="on-749"></a>

### 749. test-static-destruct

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00748.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-static-destruct
```

<a id="on-750"></a>

### 750. test-stdio

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00749.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-stdio
```

<a id="on-751"></a>

### 751. test-strbuf

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00750.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-strbuf
```

<a id="on-752"></a>

### 752. test-string-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00751.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-string-util
```

<a id="on-753"></a>

### 753. test-strip-tab-ansi

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00752.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-strip-tab-ansi
```

<a id="on-754"></a>

### 754. test-strv

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00753.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-strv
```

<a id="on-755"></a>

### 755. test-strxcpyx

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00754.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-strxcpyx
```

<a id="on-756"></a>

### 756. test-sysctl-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00755.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sysctl-util
```

<a id="on-757"></a>

### 757. test-sysupdate-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00756.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-sysupdate-util
```

<a id="on-758"></a>

### 758. test-sysusers.sh

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00757.log</code>

```sh
sh /usr/lib/systemd/tests/unit-tests/test-sysusers.sh
```

<a id="on-759"></a>

### 759. test-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00758.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-tables
```

<a id="on-760"></a>

### 760. test-taint

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00759.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-taint
```

<a id="on-761"></a>

### 761. test-terminal-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00760.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-terminal-util
```

<a id="on-762"></a>

### 762. test-tests

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00761.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-tests
```

<a id="on-763"></a>

### 763. test-time-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00762.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-time-util
```

<a id="on-764"></a>

### 764. test-timesync

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00763.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-timesync
```

<a id="on-765"></a>

### 765. test-tlv-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00764.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-tlv-util
```

<a id="on-766"></a>

### 766. test-tmpfile-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00765.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-tmpfile-util
```

<a id="on-767"></a>

### 767. test-tpm2

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00766.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-tpm2
```

<a id="on-768"></a>

### 768. test-udev-builtin

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00767.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-builtin
```

<a id="on-769"></a>

### 769. test-udev-device-thread

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00768.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-device-thread
```

<a id="on-770"></a>

### 770. test-udev-format

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00769.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-format
```

<a id="on-771"></a>

### 771. test-udev-manager

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00770.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-manager
```

<a id="on-772"></a>

### 772. test-udev-node

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00771.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-node
```

<a id="on-773"></a>

### 773. test-udev-rules

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00772.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-rules
```

<a id="on-774"></a>

### 774. test-udev-spawn

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00773.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-spawn
```

<a id="on-775"></a>

### 775. test-udev-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00774.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-udev-util
```

<a id="on-777"></a>

### 777. test-uid-classification

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00776.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-uid-classification
```
