# systemd · x86_64 · ON · PASS

[Return to the architecture report](x86_64-commands-and-output.md) · [Scripts and logs](appendix.md)

| Test item | Cases | Outcomes |
|---|---:|---|
| [<code>test-journal-flush</code>](#on-601) | — | — |
| [<code>test-journal-header-util</code>](#on-602) | — | — |
| [<code>test-journal-importer</code>](#on-603) | — | — |
| [<code>test-journal-init</code>](#on-604) | — | — |
| [<code>test-journal-interleaving</code>](#on-605) | — | — |
| [<code>test-journal-match</code>](#on-606) | — | — |
| [<code>test-journal-send</code>](#on-607) | — | — |
| [<code>test-journal-stream</code>](#on-608) | — | — |
| [<code>test-journal-verify</code>](#on-609) | — | — |
| [<code>test-journald-config</code>](#on-610) | — | — |
| [<code>test-journald-rate-limit</code>](#on-611) | — | — |
| [<code>test-journald-syslog</code>](#on-612) | — | — |
| [<code>test-journald-tables</code>](#on-613) | — | — |
| [<code>test-json</code>](#on-614) | — | — |
| [<code>test-kbd-util</code>](#on-615) | — | — |
| [<code>test-kexec</code>](#on-616) | — | — |
| [<code>test-label</code>](#on-617) | — | — |
| [<code>test-libcrypt-util</code>](#on-618) | — | — |
| [<code>test-libmount</code>](#on-619) | — | — |
| [<code>test-libsystemd-sym</code>](#on-620) | — | — |
| [<code>test-libudev</code>](#on-621) | — | — |
| [<code>test-libudev-sym</code>](#on-622) | — | — |
| [<code>test-limits-util</code>](#on-623) | — | — |
| [<code>test-link</code>](#on-624) | — | — |
| [<code>test-list</code>](#on-625) | — | — |
| [<code>test-lldp-rx</code>](#on-626) | — | — |
| [<code>test-load-fragment</code>](#on-627) | — | — |
| [<code>test-local-addresses</code>](#on-628) | — | — |
| [<code>test-locale-util</code>](#on-629) | — | — |
| [<code>test-localed-util</code>](#on-630) | — | — |
| [<code>test-lock-util</code>](#on-631) | — | — |
| [<code>test-log</code>](#on-632) | — | — |
| [<code>test-logarithm</code>](#on-633) | — | — |
| [<code>test-login</code>](#on-634) | — | — |
| [<code>test-login-shared</code>](#on-635) | — | — |
| [<code>test-login-tables</code>](#on-636) | — | — |
| [<code>test-login-util</code>](#on-637) | — | — |
| [<code>test-loop-util</code>](#on-638) | — | — |
| [<code>test-loopback</code>](#on-639) | — | — |
| [<code>test-machine-tables</code>](#on-640) | — | — |
| [<code>test-machine-util</code>](#on-641) | — | — |
| [<code>test-macro</code>](#on-642) | — | — |
| [<code>test-main-func</code>](#on-643) | — | — |
| [<code>test-main-func-fiber</code>](#on-644) | — | — |
| [<code>test-math-util</code>](#on-645) | — | — |
| [<code>test-memfd-util</code>](#on-646) | — | — |
| [<code>test-memory-util</code>](#on-647) | — | — |
| [<code>test-mempool</code>](#on-648) | — | — |
| [<code>test-memstream-util</code>](#on-649) | — | — |
| [<code>test-mkdir</code>](#on-650) | — | — |
| [<code>test-mmap-cache</code>](#on-651) | — | — |
| [<code>test-modhex</code>](#on-652) | — | — |
| [<code>test-mount-util</code>](#on-653) | — | — |
| [<code>test-mountpoint-util</code>](#on-654) | — | — |
| [<code>test-mstack</code>](#on-655) | — | — |
| [<code>test-namespace-util</code>](#on-657) | — | — |
| [<code>test-ndisc-option</code>](#on-658) | — | — |
| [<code>test-ndisc-ra</code>](#on-659) | — | — |
| [<code>test-ndisc-rs</code>](#on-660) | — | — |
| [<code>test-net-naming-scheme</code>](#on-661) | — | — |
| [<code>test-netlink</code>](#on-662) | — | — |
| [<code>test-network</code>](#on-663) | — | — |
| [<code>test-network-generator</code>](#on-664) | — | — |
| [<code>test-network-generator-conversion.sh</code>](#on-665) | — | — |
| [<code>test-network-tables</code>](#on-666) | — | — |
| [<code>test-networkd-address</code>](#on-667) | — | — |
| [<code>test-networkd-conf</code>](#on-668) | — | — |
| [<code>test-networkd-util</code>](#on-669) | — | — |
| [<code>test-notify-recv</code>](#on-670) | — | — |
| [<code>test-nspawn-tables</code>](#on-671) | — | — |
| [<code>test-nsresource</code>](#on-672) | — | — |
| [<code>test-nss-hosts</code>](#on-673) | — | — |
| [<code>test-nss-users</code>](#on-674) | — | — |
| [<code>test-nulstr-util</code>](#on-675) | — | — |
| [<code>test-oci-util</code>](#on-676) | — | — |
| [<code>test-offline-passwd</code>](#on-677) | — | — |
| [<code>test-oomd-util</code>](#on-678) | — | — |
| [<code>test-open-file</code>](#on-679) | — | — |
| [<code>test-options</code>](#on-680) | — | — |
| [<code>test-ordered-set</code>](#on-681) | — | — |
| [<code>test-os-util</code>](#on-682) | — | — |
| [<code>test-osc-context</code>](#on-683) | — | — |
| [<code>test-parse-argument</code>](#on-684) | — | — |
| [<code>test-parse-helpers</code>](#on-685) | — | — |
| [<code>test-parse-util</code>](#on-686) | — | — |

<a id="on-601"></a>

### 601. test-journal-flush

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00600.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-flush
```

<a id="on-602"></a>

### 602. test-journal-header-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00601.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-header-util
```

<a id="on-603"></a>

### 603. test-journal-importer

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00602.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-importer
```

<a id="on-604"></a>

### 604. test-journal-init

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00603.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-init
```

<a id="on-605"></a>

### 605. test-journal-interleaving

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00604.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-interleaving
```

<a id="on-606"></a>

### 606. test-journal-match

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00605.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-match
```

<a id="on-607"></a>

### 607. test-journal-send

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00606.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-send
```

<a id="on-608"></a>

### 608. test-journal-stream

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00607.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-stream
```

<a id="on-609"></a>

### 609. test-journal-verify

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00608.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journal-verify
```

<a id="on-610"></a>

### 610. test-journald-config

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00609.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-config
```

<a id="on-611"></a>

### 611. test-journald-rate-limit

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00610.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-rate-limit
```

<a id="on-612"></a>

### 612. test-journald-syslog

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00611.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-syslog
```

<a id="on-613"></a>

### 613. test-journald-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00612.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-journald-tables
```

<a id="on-614"></a>

### 614. test-json

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00613.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-json
```

<a id="on-615"></a>

### 615. test-kbd-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00614.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-kbd-util
```

<a id="on-616"></a>

### 616. test-kexec

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00615.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-kexec
```

<a id="on-617"></a>

### 617. test-label

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00616.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-label
```

<a id="on-618"></a>

### 618. test-libcrypt-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00617.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-libcrypt-util
```

<a id="on-619"></a>

### 619. test-libmount

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00618.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-libmount
```

<a id="on-620"></a>

### 620. test-libsystemd-sym

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00619.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-libsystemd-sym
```

<a id="on-621"></a>

### 621. test-libudev

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00620.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev
```

<a id="on-622"></a>

### 622. test-libudev-sym

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00621.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-libudev-sym
```

<a id="on-623"></a>

### 623. test-limits-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00622.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-limits-util
```

<a id="on-624"></a>

### 624. test-link

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00623.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-link
```

<a id="on-625"></a>

### 625. test-list

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00624.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-list
```

<a id="on-626"></a>

### 626. test-lldp-rx

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00625.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-lldp-rx
```

<a id="on-627"></a>

### 627. test-load-fragment

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00626.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-load-fragment
```

<a id="on-628"></a>

### 628. test-local-addresses

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00627.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-local-addresses
```

<a id="on-629"></a>

### 629. test-locale-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00628.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-locale-util
```

<a id="on-630"></a>

### 630. test-localed-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00629.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-localed-util
```

<a id="on-631"></a>

### 631. test-lock-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00630.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-lock-util
```

<a id="on-632"></a>

### 632. test-log

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00631.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-log
```

<a id="on-633"></a>

### 633. test-logarithm

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00632.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-logarithm
```

<a id="on-634"></a>

### 634. test-login

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00633.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-login
```

<a id="on-635"></a>

### 635. test-login-shared

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00634.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-login-shared
```

<a id="on-636"></a>

### 636. test-login-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00635.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-login-tables
```

<a id="on-637"></a>

### 637. test-login-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00636.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-login-util
```

<a id="on-638"></a>

### 638. test-loop-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00637.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-loop-util
```

<a id="on-639"></a>

### 639. test-loopback

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00638.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-loopback
```

<a id="on-640"></a>

### 640. test-machine-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00639.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-machine-tables
```

<a id="on-641"></a>

### 641. test-machine-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00640.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-machine-util
```

<a id="on-642"></a>

### 642. test-macro

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00641.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-macro
```

<a id="on-643"></a>

### 643. test-main-func

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00642.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-main-func
```

<a id="on-644"></a>

### 644. test-main-func-fiber

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00643.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-main-func-fiber
```

<a id="on-645"></a>

### 645. test-math-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00644.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-math-util
```

<a id="on-646"></a>

### 646. test-memfd-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00645.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-memfd-util
```

<a id="on-647"></a>

### 647. test-memory-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00646.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-memory-util
```

<a id="on-648"></a>

### 648. test-mempool

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00647.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mempool
```

<a id="on-649"></a>

### 649. test-memstream-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00648.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-memstream-util
```

<a id="on-650"></a>

### 650. test-mkdir

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00649.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mkdir
```

<a id="on-651"></a>

### 651. test-mmap-cache

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00650.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mmap-cache
```

<a id="on-652"></a>

### 652. test-modhex

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00651.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-modhex
```

<a id="on-653"></a>

### 653. test-mount-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00652.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mount-util
```

<a id="on-654"></a>

### 654. test-mountpoint-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00653.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mountpoint-util
```

<a id="on-655"></a>

### 655. test-mstack

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00654.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-mstack
```

<a id="on-657"></a>

### 657. test-namespace-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00656.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-namespace-util
```

<a id="on-658"></a>

### 658. test-ndisc-option

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00657.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-option
```

<a id="on-659"></a>

### 659. test-ndisc-ra

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00658.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-ra
```

<a id="on-660"></a>

### 660. test-ndisc-rs

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00659.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-ndisc-rs
```

<a id="on-661"></a>

### 661. test-net-naming-scheme

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00660.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-net-naming-scheme
```

<a id="on-662"></a>

### 662. test-netlink

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00661.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-netlink
```

<a id="on-663"></a>

### 663. test-network

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00662.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-network
```

<a id="on-664"></a>

### 664. test-network-generator

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00663.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-network-generator
```

<a id="on-665"></a>

### 665. test-network-generator-conversion.sh

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00664.log</code>

```sh
bash /tmp/tester/test-network-generator-conversion.sh
```

<a id="on-666"></a>

### 666. test-network-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00665.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-network-tables
```

<a id="on-667"></a>

### 667. test-networkd-address

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00666.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-address
```

<a id="on-668"></a>

### 668. test-networkd-conf

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00667.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-conf
```

<a id="on-669"></a>

### 669. test-networkd-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00668.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-networkd-util
```

<a id="on-670"></a>

### 670. test-notify-recv

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00669.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-notify-recv
```

<a id="on-671"></a>

### 671. test-nspawn-tables

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00670.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-nspawn-tables
```

<a id="on-672"></a>

### 672. test-nsresource

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00671.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-nsresource
```

<a id="on-673"></a>

### 673. test-nss-hosts

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00672.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-nss-hosts
```

<a id="on-674"></a>

### 674. test-nss-users

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00673.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-nss-users
```

<a id="on-675"></a>

### 675. test-nulstr-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00674.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-nulstr-util
```

<a id="on-676"></a>

### 676. test-oci-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00675.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-oci-util
```

<a id="on-677"></a>

### 677. test-offline-passwd

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00676.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-offline-passwd
```

<a id="on-678"></a>

### 678. test-oomd-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00677.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-oomd-util
```

<a id="on-679"></a>

### 679. test-open-file

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00678.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-open-file
```

<a id="on-680"></a>

### 680. test-options

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00679.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-options
```

<a id="on-681"></a>

### 681. test-ordered-set

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00680.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-ordered-set
```

<a id="on-682"></a>

### 682. test-os-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00681.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-os-util
```

<a id="on-683"></a>

### 683. test-osc-context

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00682.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-osc-context
```

<a id="on-684"></a>

### 684. test-parse-argument

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00683.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-argument
```

<a id="on-685"></a>

### 685. test-parse-helpers

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00684.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-helpers
```

<a id="on-686"></a>

### 686. test-parse-util

**PASS** · exit 0 · E1 · UID 0 · <code>entry-00685.log</code>

```sh
/usr/lib/systemd/tests/unit-tests/test-parse-util
```
