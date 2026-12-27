# strace · riscv64 · SKIP · 111–220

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

<a id="on-624"></a>

## 624. llseek.test · SKIP

```sh
sh /usr/libexec/strace/tests/llseek.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR__llseek
llseek.test: skipped test: ../llseek exited with code 77
```

</details>

llseek.test: skipped test: ../llseek exited with code 77

<a id="on-625"></a>

## 625. localtime.test · SKIP

```sh
sh /usr/libexec/strace/tests/localtime.test
```

<details>
<summary>Command output · exit 77</summary>

```text
localtime.test: framework skip: faketime is not available
```

</details>

localtime.test: framework skip: faketime is not available

<a id="on-634"></a>

## 634. lstat.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/lstat.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_lstat
lstat.gen.test: skipped test: ../lstat exited with code 77
```

</details>

lstat.gen.test: skipped test: ../lstat exited with code 77

<a id="on-635"></a>

## 635. lstat64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/lstat64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_lstat64
lstat64.gen.test: skipped test: ../lstat64 exited with code 77
```

</details>

lstat64.gen.test: skipped test: ../lstat64 exited with code 77

<a id="on-658"></a>

## 658. migrate_pages--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/migrate_pages--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
migrate_pages--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

migrate_pages--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-661"></a>

## 661. mkdir.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/mkdir.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_mkdir
mkdir.gen.test: skipped test: ../mkdir exited with code 77
```

</details>

mkdir.gen.test: skipped test: ../mkdir exited with code 77

<a id="on-663"></a>

## 663. mknod.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/mknod.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_mknod
mknod.gen.test: skipped test: ../mknod exited with code 77
```

</details>

mknod.gen.test: skipped test: ../mknod exited with code 77

<a id="on-680"></a>

## 680. modify_ldt.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/modify_ldt.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_modify_ldt && HAVE_STRUCT_USER_DESC
modify_ldt.gen.test: skipped test: ../modify_ldt exited with code 77
```

</details>

modify_ldt.gen.test: skipped test: ../modify_ldt exited with code 77

<a id="on-689"></a>

## 689. move_pages--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/move_pages--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
move_pages--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

move_pages--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-714"></a>

## 714. net-sockaddr--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/net-sockaddr--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
net-sockaddr--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

net-sockaddr--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-725"></a>

## 725. netlink_audit--pidns-translation.test · SKIP

```sh
sh /usr/libexec/strace/tests/netlink_audit--pidns-translation.test
```

<details>
<summary>Command output · exit 77</summary>

```text
netlink_audit--pidns-translation.test: framework skip: unshare is not available
```

</details>

netlink_audit--pidns-translation.test: framework skip: unshare is not available

<a id="on-812"></a>

## 812. old_mmap-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap-P.gen.test: skipped test: ../old_mmap-P exited with code 77
```

</details>

old_mmap-P.gen.test: skipped test: ../old_mmap-P exited with code 77

<a id="on-813"></a>

## 813. old_mmap-Xabbrev.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap-Xabbrev.gen.test: skipped test: ../old_mmap-Xabbrev exited with code 77
```

</details>

old_mmap-Xabbrev.gen.test: skipped test: ../old_mmap-Xabbrev exited with code 77

<a id="on-814"></a>

## 814. old_mmap-Xraw.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap-Xraw.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap-Xraw.gen.test: skipped test: ../old_mmap-Xraw exited with code 77
```

</details>

old_mmap-Xraw.gen.test: skipped test: ../old_mmap-Xraw exited with code 77

<a id="on-815"></a>

## 815. old_mmap-Xverbose.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap-Xverbose.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap-Xverbose.gen.test: skipped test: ../old_mmap-Xverbose exited with code 77
```

</details>

old_mmap-Xverbose.gen.test: skipped test: ../old_mmap-Xverbose exited with code 77

<a id="on-816"></a>

## 816. old_mmap-v-none.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap-v-none.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap-v-none.gen.test: skipped test: ../old_mmap-v-none exited with code 77
```

</details>

old_mmap-v-none.gen.test: skipped test: ../old_mmap-v-none exited with code 77

<a id="on-817"></a>

## 817. old_mmap.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/old_mmap.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
old_mmap.gen.test: skipped test: ../old_mmap exited with code 77
```

</details>

old_mmap.gen.test: skipped test: ../old_mmap exited with code 77

<a id="on-818"></a>

## 818. oldfstat.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldfstat.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_oldfstat && HAVE_STRUCT___OLD_KERNEL_STAT
oldfstat.gen.test: skipped test: ../oldfstat exited with code 77
```

</details>

oldfstat.gen.test: skipped test: ../oldfstat exited with code 77

<a id="on-819"></a>

## 819. oldlstat.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldlstat.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_oldlstat && HAVE_STRUCT___OLD_KERNEL_STAT
oldlstat.gen.test: skipped test: ../oldlstat exited with code 77
```

</details>

oldlstat.gen.test: skipped test: ../oldlstat exited with code 77

<a id="on-820"></a>

## 820. oldselect-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldselect-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && __NR__newselect && __NR_select != __NR__newselect && !defined __sparc__
oldselect-P.gen.test: skipped test: ../oldselect-P exited with code 77
```

</details>

oldselect-P.gen.test: skipped test: ../oldselect-P exited with code 77

<a id="on-821"></a>

## 821. oldselect-efault-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldselect-efault-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && __NR__newselect && __NR_select != __NR__newselect && !defined __sparc__
oldselect-efault-P.gen.test: skipped test: ../oldselect-efault-P exited with code 77
```

</details>

oldselect-efault-P.gen.test: skipped test: ../oldselect-efault-P exited with code 77

<a id="on-822"></a>

## 822. oldselect-efault.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldselect-efault.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && __NR__newselect && __NR_select != __NR__newselect && !defined __sparc__
oldselect-efault.gen.test: skipped test: ../oldselect-efault exited with code 77
```

</details>

oldselect-efault.gen.test: skipped test: ../oldselect-efault exited with code 77

<a id="on-823"></a>

## 823. oldselect.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldselect.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && __NR__newselect && __NR_select != __NR__newselect && !defined __sparc__
oldselect.gen.test: skipped test: ../oldselect exited with code 77
```

</details>

oldselect.gen.test: skipped test: ../oldselect exited with code 77

<a id="on-824"></a>

## 824. oldstat.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/oldstat.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_oldstat && HAVE_STRUCT___OLD_KERNEL_STAT
oldstat.gen.test: skipped test: ../oldstat exited with code 77
```

</details>

oldstat.gen.test: skipped test: ../oldstat exited with code 77

<a id="on-825"></a>

## 825. open--secontext.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/open--secontext.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_open
open--secontext.gen.test: skipped test: ../open--secontext exited with code 77
```

</details>

open--secontext.gen.test: skipped test: ../open--secontext exited with code 77

<a id="on-826"></a>

## 826. open--secontext_full.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/open--secontext_full.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_open
open--secontext_full.gen.test: skipped test: ../open--secontext_full exited with code 77
```

</details>

open--secontext_full.gen.test: skipped test: ../open--secontext_full exited with code 77

<a id="on-827"></a>

## 827. open--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/open--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_open
open--secontext_full_mismatch.gen.test: skipped test: ../open--secontext_full_mismatch exited with code 77
```

</details>

open--secontext_full_mismatch.gen.test: skipped test: ../open--secontext_full_mismatch exited with code 77

<a id="on-828"></a>

## 828. open--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/open--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_open
open--secontext_mismatch.gen.test: skipped test: ../open--secontext_mismatch exited with code 77
```

</details>

open--secontext_mismatch.gen.test: skipped test: ../open--secontext_mismatch exited with code 77

<a id="on-829"></a>

## 829. open.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/open.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_open
open.gen.test: skipped test: ../open exited with code 77
```

</details>

open.gen.test: skipped test: ../open exited with code 77

<a id="on-852"></a>

## 852. osf_utimes.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/osf_utimes.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_osf_utimes
osf_utimes.gen.test: skipped test: ../osf_utimes exited with code 77
```

</details>

osf_utimes.gen.test: skipped test: ../osf_utimes exited with code 77

<a id="on-853"></a>

## 853. pause.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/pause.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_pause
pause.gen.test: skipped test: ../pause exited with code 77
```

</details>

pause.gen.test: skipped test: ../pause exited with code 77

<a id="on-870"></a>

## 870. pidfd_open--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/pidfd_open--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
pidfd_open--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

pidfd_open--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-875"></a>

## 875. pidfd_send_signal--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/pidfd_send_signal--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
pidfd_send_signal--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

pidfd_send_signal--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-878"></a>

## 878. pipe.test · SKIP

```sh
sh /usr/libexec/strace/tests/pipe.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_pipe
pipe.test: skipped test: ../pipe exited with code 77
```

</details>

pipe.test: skipped test: ../pipe exited with code 77

<a id="on-888"></a>

## 888. poll-P.test · SKIP

```sh
sh /usr/libexec/strace/tests/poll-P.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_poll
poll-P.test: skipped test: ../poll-P exited with code 77
```

</details>

poll-P.test: skipped test: ../poll-P exited with code 77

<a id="on-889"></a>

## 889. poll.test · SKIP

```sh
sh /usr/libexec/strace/tests/poll.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_poll
poll.test: skipped test: ../poll exited with code 77
```

</details>

poll.test: skipped test: ../poll exited with code 77

<a id="on-942"></a>

## 942. prctl-sched-core--pidns-translation-Xabbrev.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core--pidns-translation-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available

<a id="on-943"></a>

## 943. prctl-sched-core--pidns-translation-Xraw.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core--pidns-translation-Xraw.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core--pidns-translation-Xraw.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core--pidns-translation-Xraw.gen.test: framework skip: unshare is not available

<a id="on-944"></a>

## 944. prctl-sched-core--pidns-translation-Xverbose.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core--pidns-translation-Xverbose.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available

<a id="on-945"></a>

## 945. prctl-sched-core--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-949"></a>

## 949. prctl-sched-core-success--pidns-translation-Xabbrev.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success--pidns-translation-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core-success--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core-success--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available

<a id="on-950"></a>

## 950. prctl-sched-core-success--pidns-translation-Xraw.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success--pidns-translation-Xraw.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core-success--pidns-translation-Xraw.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core-success--pidns-translation-Xraw.gen.test: framework skip: unshare is not available

<a id="on-951"></a>

## 951. prctl-sched-core-success--pidns-translation-Xverbose.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success--pidns-translation-Xverbose.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core-success--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core-success--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available

<a id="on-952"></a>

## 952. prctl-sched-core-success--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-sched-core-success--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-sched-core-success--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-965"></a>

## 965. prctl-set-ptracer-success--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-set-ptracer-success--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-set-ptracer-success--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-966"></a>

## 966. prctl-set-ptracer-success-Xabbrev--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xabbrev--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-set-ptracer-success-Xabbrev--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-set-ptracer-success-Xabbrev--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-968"></a>

## 968. prctl-set-ptracer-success-Xraw--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xraw--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-set-ptracer-success-Xraw--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-set-ptracer-success-Xraw--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-970"></a>

## 970. prctl-set-ptracer-success-Xverbose--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xverbose--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prctl-set-ptracer-success-Xverbose--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prctl-set-ptracer-success-Xverbose--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1008"></a>

## 1008. printpath-umovestr-peekdata.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/printpath-umovestr-peekdata.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
process_vm_readv is available
printpath-umovestr-peekdata.gen.test: skipped test: ../printpath-umovestr-peekdata exited with code 77
```

</details>

printpath-umovestr-peekdata.gen.test: skipped test: ../printpath-umovestr-peekdata exited with code 77

<a id="on-1009"></a>

## 1009. printpath-umovestr-undumpable.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/printpath-umovestr-undumpable.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
PTRACE_PEEKDATA: Input/output error
printpath-umovestr-undumpable.gen.test: skipped test: ../printpath-umovestr-undumpable exited with code 77
```

</details>

printpath-umovestr-undumpable.gen.test: skipped test: ../printpath-umovestr-undumpable exited with code 77

<a id="on-1016"></a>

## 1016. printstrn-umoven-peekdata.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/printstrn-umoven-peekdata.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
process_vm_readv is available
printstrn-umoven-peekdata.gen.test: skipped test: ../printstrn-umoven-peekdata exited with code 77
```

</details>

printstrn-umoven-peekdata.gen.test: skipped test: ../printstrn-umoven-peekdata exited with code 77

<a id="on-1017"></a>

## 1017. printstrn-umoven-undumpable.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/printstrn-umoven-undumpable.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
PTRACE_PEEKDATA: Input/output error
printstrn-umoven-undumpable.gen.test: skipped test: ../printstrn-umoven-undumpable exited with code 77
```

</details>

printstrn-umoven-undumpable.gen.test: skipped test: ../printstrn-umoven-undumpable exited with code 77

<a id="on-1019"></a>

## 1019. prlimit64--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prlimit64--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prlimit64--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prlimit64--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1020"></a>

## 1020. prlimit64-success--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/prlimit64-success--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
prlimit64-success--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

prlimit64-success--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1028"></a>

## 1028. process_vm_readv--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/process_vm_readv--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
process_vm_readv--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

process_vm_readv--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1030"></a>

## 1030. process_vm_writev--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/process_vm_writev--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
process_vm_writev--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

process_vm_writev--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1033"></a>

## 1033. pselect6_time64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/pselect6_time64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_pselect6_time64
pselect6_time64.gen.test: skipped test: ../pselect6_time64 exited with code 77
```

</details>

pselect6_time64.gen.test: skipped test: ../pselect6_time64 exited with code 77

<a id="on-1080"></a>

## 1080. readdir.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/readdir.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_readdir
readdir.gen.test: skipped test: ../readdir exited with code 77
```

</details>

readdir.gen.test: skipped test: ../readdir exited with code 77

<a id="on-1081"></a>

## 1081. readlink.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/readlink.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_readlink
readlink.gen.test: skipped test: ../readlink exited with code 77
```

</details>

readlink.gen.test: skipped test: ../readlink exited with code 77

<a id="on-1085"></a>

## 1085. recv-MSG_TRUNC.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/recv-MSG_TRUNC.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
recv: Function not implemented
recv-MSG_TRUNC.gen.test: skipped test: ../recv-MSG_TRUNC exited with code 77
```

</details>

recv-MSG_TRUNC.gen.test: skipped test: ../recv-MSG_TRUNC exited with code 77

<a id="on-1101"></a>

## 1101. rename.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/rename.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_rename
rename.gen.test: skipped test: ../rename exited with code 77
```

</details>

rename.gen.test: skipped test: ../rename exited with code 77

<a id="on-1108"></a>

## 1108. rmdir.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/rmdir.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_rmdir
rmdir.gen.test: skipped test: ../rmdir exited with code 77
```

</details>

rmdir.gen.test: skipped test: ../rmdir exited with code 77

<a id="on-1112"></a>

## 1112. rt_sigqueueinfo--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/rt_sigqueueinfo--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
rt_sigqueueinfo--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

rt_sigqueueinfo--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1117"></a>

## 1117. rt_tgsigqueueinfo--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/rt_tgsigqueueinfo--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
rt_tgsigqueueinfo--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

rt_tgsigqueueinfo--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1119"></a>

## 1119. s390_guarded_storage-v.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_guarded_storage-v.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_s390_guarded_storage && HAVE_ASM_GUARDED_STORAGE_H
s390_guarded_storage-v.gen.test: skipped test: ../s390_guarded_storage-v exited with code 77
```

</details>

s390_guarded_storage-v.gen.test: skipped test: ../s390_guarded_storage-v exited with code 77

<a id="on-1120"></a>

## 1120. s390_guarded_storage.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_guarded_storage.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_s390_guarded_storage && HAVE_ASM_GUARDED_STORAGE_H
s390_guarded_storage.gen.test: skipped test: ../s390_guarded_storage exited with code 77
```

</details>

s390_guarded_storage.gen.test: skipped test: ../s390_guarded_storage exited with code 77

<a id="on-1121"></a>

## 1121. s390_pci_mmio_read_write.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_pci_mmio_read_write.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_s390_pci_mmio_read && __NR_s390_pci_mmio_write
s390_pci_mmio_read_write.gen.test: skipped test: ../s390_pci_mmio_read_write exited with code 77
```

</details>

s390_pci_mmio_read_write.gen.test: skipped test: ../s390_pci_mmio_read_write exited with code 77

<a id="on-1122"></a>

## 1122. s390_runtime_instr.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_runtime_instr.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_s390_runtime_instr
s390_runtime_instr.gen.test: skipped test: ../s390_runtime_instr exited with code 77
```

</details>

s390_runtime_instr.gen.test: skipped test: ../s390_runtime_instr exited with code 77

<a id="on-1123"></a>

## 1123. s390_sthyi-v.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_sthyi-v.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
s390_sthyi-v.gen.test: skipped test: ../s390_sthyi-v exited with code 77
```

</details>

s390_sthyi-v.gen.test: skipped test: ../s390_sthyi-v exited with code 77

<a id="on-1124"></a>

## 1124. s390_sthyi.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/s390_sthyi.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
s390_sthyi.gen.test: skipped test: ../s390_sthyi exited with code 77
```

</details>

s390_sthyi.gen.test: skipped test: ../s390_sthyi exited with code 77

<a id="on-1128"></a>

## 1128. sched_xetaffinity--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sched_xetaffinity--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
sched_xetaffinity--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

sched_xetaffinity--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1130"></a>

## 1130. sched_xetattr--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sched_xetattr--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
sched_xetattr--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

sched_xetattr--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1132"></a>

## 1132. sched_xetparam--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sched_xetparam--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
sched_xetparam--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

sched_xetparam--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1134"></a>

## 1134. sched_xetscheduler--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sched_xetscheduler--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
sched_xetscheduler--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

sched_xetscheduler--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1148"></a>

## 1148. segv_pkuerr.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/segv_pkuerr.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
SIGSEGV: si_code = 2
segv_pkuerr.gen.test: skipped test: ../segv_pkuerr exited with code 77
```

</details>

segv_pkuerr.gen.test: skipped test: ../segv_pkuerr exited with code 77

<a id="on-1149"></a>

## 1149. select-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/select-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && !__NR__newselect
select-P.gen.test: skipped test: ../select-P exited with code 77
```

</details>

select-P.gen.test: skipped test: ../select-P exited with code 77

<a id="on-1150"></a>

## 1150. select-trace-fd-7-9.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/select-trace-fd-7-9.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && !__NR__newselect
select-trace-fd-7-9.gen.test: skipped test: ../select-trace-fd-7-9 exited with code 77
```

</details>

select-trace-fd-7-9.gen.test: skipped test: ../select-trace-fd-7-9 exited with code 77

<a id="on-1151"></a>

## 1151. select-trace-fd-7-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/select-trace-fd-7-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && !__NR__newselect
select-trace-fd-7-P.gen.test: skipped test: ../select-trace-fd-7-P exited with code 77
```

</details>

select-trace-fd-7-P.gen.test: skipped test: ../select-trace-fd-7-P exited with code 77

<a id="on-1152"></a>

## 1152. select-trace-fd-7.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/select-trace-fd-7.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && !__NR__newselect
select-trace-fd-7.gen.test: skipped test: ../select-trace-fd-7 exited with code 77
```

</details>

select-trace-fd-7.gen.test: skipped test: ../select-trace-fd-7 exited with code 77

<a id="on-1153"></a>

## 1153. select.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/select.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_select && !__NR__newselect
select.gen.test: skipped test: ../select exited with code 77
```

</details>

select.gen.test: skipped test: ../select exited with code 77

<a id="on-1154"></a>

## 1154. semop-indirect.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/semop-indirect.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_ipc && !__ARM_EABI__
semop-indirect.gen.test: skipped test: ../semop-indirect exited with code 77
```

</details>

semop-indirect.gen.test: skipped test: ../semop-indirect exited with code 77

<a id="on-1156"></a>

## 1156. semtimedop-ipc.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/semtimedop-ipc.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_ipc && !__ARM_EABI__
semtimedop-ipc.gen.test: skipped test: ../semtimedop-ipc exited with code 77
```

</details>

semtimedop-ipc.gen.test: skipped test: ../semtimedop-ipc exited with code 77

<a id="on-1158"></a>

## 1158. semtimedop_time64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/semtimedop_time64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_semtimedop_time64
semtimedop_time64.gen.test: skipped test: ../semtimedop_time64 exited with code 77
```

</details>

semtimedop_time64.gen.test: skipped test: ../semtimedop_time64 exited with code 77

<a id="on-1160"></a>

## 1160. sendfile64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sendfile64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sendfile64
sendfile64.gen.test: skipped test: ../sendfile64 exited with code 77
```

</details>

sendfile64.gen.test: skipped test: ../sendfile64 exited with code 77

<a id="on-1168"></a>

## 1168. setfsgid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setfsgid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setfsgid32
setfsgid32.gen.test: skipped test: ../setfsgid32 exited with code 77
```

</details>

setfsgid32.gen.test: skipped test: ../setfsgid32 exited with code 77

<a id="on-1170"></a>

## 1170. setfsuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setfsuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setfsuid32
setfsuid32.gen.test: skipped test: ../setfsuid32 exited with code 77
```

</details>

setfsuid32.gen.test: skipped test: ../setfsuid32 exited with code 77

<a id="on-1172"></a>

## 1172. setgid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setgid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setgid32
setgid32.gen.test: skipped test: ../setgid32 exited with code 77
```

</details>

setgid32.gen.test: skipped test: ../setgid32 exited with code 77

<a id="on-1174"></a>

## 1174. setgroups32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setgroups32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setgroups32
setgroups32.gen.test: skipped test: ../setgroups32 exited with code 77
```

</details>

setgroups32.gen.test: skipped test: ../setgroups32 exited with code 77

<a id="on-1176"></a>

## 1176. setns-report-ns-id.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setns-report-ns-id.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
unshare (CLONE_NEWNET): Operation not permitted
setns-report-ns-id.gen.test: skipped test: ../setns-report-ns-id exited with code 77
```

</details>

setns-report-ns-id.gen.test: skipped test: ../setns-report-ns-id exited with code 77

<a id="on-1179"></a>

## 1179. setregid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setregid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setregid32
setregid32.gen.test: skipped test: ../setregid32 exited with code 77
```

</details>

setregid32.gen.test: skipped test: ../setregid32 exited with code 77

<a id="on-1181"></a>

## 1181. setresgid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setresgid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setresgid32
setresgid32.gen.test: skipped test: ../setresgid32 exited with code 77
```

</details>

setresgid32.gen.test: skipped test: ../setresgid32 exited with code 77

<a id="on-1183"></a>

## 1183. setresuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setresuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setresuid32
setresuid32.gen.test: skipped test: ../setresuid32 exited with code 77
```

</details>

setresuid32.gen.test: skipped test: ../setresuid32 exited with code 77

<a id="on-1185"></a>

## 1185. setreuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setreuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setreuid32
setreuid32.gen.test: skipped test: ../setreuid32 exited with code 77
```

</details>

setreuid32.gen.test: skipped test: ../setreuid32 exited with code 77

<a id="on-1191"></a>

## 1191. setuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/setuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_setuid32
setuid32.gen.test: skipped test: ../setuid32 exited with code 77
```

</details>

setuid32.gen.test: skipped test: ../setuid32 exited with code 77

<a id="on-1198"></a>

## 1198. sigaction.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sigaction.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sigaction
sigaction.gen.test: skipped test: ../sigaction exited with code 77
```

</details>

sigaction.gen.test: skipped test: ../sigaction exited with code 77

<a id="on-1203"></a>

## 1203. signal.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/signal.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_signal
signal.gen.test: skipped test: ../signal exited with code 77
```

</details>

signal.gen.test: skipped test: ../signal exited with code 77

<a id="on-1204"></a>

## 1204. signal_receive--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/signal_receive--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
signal_receive--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

signal_receive--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1208"></a>

## 1208. sigpending.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sigpending.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sigpending
sigpending.gen.test: skipped test: ../sigpending exited with code 77
```

</details>

sigpending.gen.test: skipped test: ../sigpending exited with code 77

<a id="on-1209"></a>

## 1209. sigprocmask.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sigprocmask.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sigprocmask
sigprocmask.gen.test: skipped test: ../sigprocmask exited with code 77
```

</details>

sigprocmask.gen.test: skipped test: ../sigprocmask exited with code 77

<a id="on-1210"></a>

## 1210. sigreturn.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sigreturn.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sigreturn
sigreturn.gen.test: skipped test: ../sigreturn exited with code 77
```

</details>

sigreturn.gen.test: skipped test: ../sigreturn exited with code 77

<a id="on-1211"></a>

## 1211. sigsuspend.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sigsuspend.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sigsuspend
sigsuspend.gen.test: skipped test: ../sigsuspend exited with code 77
```

</details>

sigsuspend.gen.test: skipped test: ../sigsuspend exited with code 77

<a id="on-1214"></a>

## 1214. so_peercred--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/so_peercred--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
so_peercred--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

so_peercred--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-1230"></a>

## 1230. socketcall.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/socketcall.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_socketcall && !__ARM_EABI__
socketcall.gen.test: skipped test: ../socketcall exited with code 77
```

</details>

socketcall.gen.test: skipped test: ../socketcall exited with code 77

<a id="on-1258"></a>

## 1258. stat.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/stat.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_stat
stat.gen.test: skipped test: ../stat exited with code 77
```

</details>

stat.gen.test: skipped test: ../stat exited with code 77

<a id="on-1259"></a>

## 1259. stat64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/stat64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_stat64
stat64.gen.test: skipped test: ../stat64 exited with code 77
```

</details>

stat64.gen.test: skipped test: ../stat64 exited with code 77

<a id="on-1261"></a>

## 1261. statfs64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/statfs64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_statfs64
statfs64.gen.test: skipped test: ../statfs64 exited with code 77
```

</details>

statfs64.gen.test: skipped test: ../statfs64 exited with code 77

<a id="on-1360"></a>

## 1360. sxetmask.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sxetmask.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_sgetmask && __NR_ssetmask
sxetmask.gen.test: skipped test: ../sxetmask exited with code 77
```

</details>

sxetmask.gen.test: skipped test: ../sxetmask exited with code 77

<a id="on-1361"></a>

## 1361. symlink-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/symlink-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_symlink
symlink-P.gen.test: skipped test: ../symlink-P exited with code 77
```

</details>

symlink-P.gen.test: skipped test: ../symlink-P exited with code 77

<a id="on-1362"></a>

## 1362. symlink.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/symlink.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_symlink
symlink.gen.test: skipped test: ../symlink exited with code 77
```

</details>

symlink.gen.test: skipped test: ../symlink exited with code 77

<a id="on-1366"></a>

## 1366. sync_file_range2.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/sync_file_range2.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: HAVE_SYNC_FILE_RANGE && __NR_sync_file_range2
sync_file_range2.gen.test: skipped test: ../sync_file_range2 exited with code 77
```

</details>

sync_file_range2.gen.test: skipped test: ../sync_file_range2 exited with code 77
