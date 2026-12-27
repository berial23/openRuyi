# strace · x86_64 · PASS · 1211–1260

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

<a id="on-1408"></a>

## 1408. trace_personality_regex_x32.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_personality_regex_x32.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_s390_pci_mmio_read && __NR_s390_pci_mmio_write
undefined: __NR_truncate64
undefined: __NR_sigaction
undefined: __NR_waitpid
undefined: __NR_setfsgid32
undefined: __NR_setresgid32
undefined: HAVE_SYNC_FILE_RANGE && __NR_sync_file_range2
open: /dev/kvm: No such file or directory
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
undefined: __NR_oldumount
```

</details>

<a id="on-1409"></a>

## 1409. trace_personality_statfs_32.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_personality_statfs_32.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
recv: Function not implemented
undefined: __NR_fstat64
undefined: __NR_sigaction
undefined: __NR_waitpid
undefined: __NR_sigprocmask
undefined: __NR_lchown32
undefined: __NR__newselect
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
```

</details>

<a id="on-1410"></a>

## 1410. trace_personality_statfs_64.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_personality_statfs_64.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_statfs64
undefined: __NR_clock_adjtime64
undefined: __NR_truncate64
undefined: __NR_setgid32
undefined: __NR_fstatat64
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
Insufficient arguments
undefined: __NR_fcntl64
undefined: __NR_pselect6_time64
```

</details>

<a id="on-1411"></a>

## 1411. trace_personality_statfs_x32.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_personality_statfs_x32.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_getegid32
PTRACE_PEEKDATA: Input/output error
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
undefined: __NR_getxpid
undefined: __NR_sigprocmask
undefined: __NR_fstatat64
undefined: __NR_stat64
undefined: __NR_select && __NR__newselect && __NR_select != __NR__newselect && !defined __sparc__
undefined: __NR_setregid32
undefined: __NR_clock_adjtime64
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
undefined: __NR_setresgid32
undefined: __NR_oldfstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_signal
```

</details>

<a id="on-1412"></a>

## 1412. trace_personality_x32.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_personality_x32.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
name_to_handle_at: Operation not supported
undefined: __NR_s390_pci_mmio_read && __NR_s390_pci_mmio_write
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
undefined: __NR_getxgid
undefined: __NR_clock_gettime64 && __NR_clock_settime64 && __NR_clock_getres_time64
undefined: __NR_getgroups32
undefined: __NR_oldstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_sigpending
undefined: __NR_riscv_flush_icache
```

</details>

<a id="on-1413"></a>

## 1413. trace_question.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_question.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_osf_utimes
undefined: __NR_s390_guarded_storage && HAVE_ASM_GUARDED_STORAGE_H
undefined: __NR_sgetmask && __NR_ssetmask
undefined: __NR_oldlstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_setresgid32
undefined: __NR_setfsgid32
undefined: __NR_getgroups32
undefined: __NR_setreuid32
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
undefined: __NR_s390_guarded_storage && HAVE_ASM_GUARDED_STORAGE_H
```

</details>

<a id="on-1414"></a>

## 1414. trace_stat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_stat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_oldstat && HAVE_STRUCT___OLD_KERNEL_STAT
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_stat64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_getxuid
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_setresuid32
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_fcntl64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_setfsuid32
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_osf_utimes
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
unshare (CLONE_NEWNET): Operation not permitted
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: __NR_chown32
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
undefined: defined __NR_mmap && (defined __arm__ || defined __i386__ || defined __m68k__ || defined __s390__ || defined __s390x__) && (defined PATH_TRACING || !(defined __s390x__ || defined __m68k__))
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat.dir/stat.sample"
```

</details>

<a id="on-1415"></a>

## 1415. trace_stat_like.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_stat_like.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_fstat64
undefined: __NR_fstat64
undefined: __NR_fstat64
undefined: __NR_fstat64
undefined: __NR_fstatat64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_lstat64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_oldfstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_oldlstat && HAVE_STRUCT___OLD_KERNEL_STAT
undefined: __NR_oldstat && HAVE_STRUCT___OLD_KERNEL_STAT
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_stat64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: HAVE_SYNC_FILE_RANGE && __NR_sync_file_range2
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_getgroups32
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
process_vm_readv is available
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: HAVE_ICONV_H && HAVE_ICONV_OPEN && __NR_s390_sthyi
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
open: /dev/kvm: No such file or directory
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
recv: Function not implemented
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_oldumount
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
undefined: __NR_fcntl64
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
/usr/bin/strace: Requested path "stat.sample" resolved into "/tmp/tester/trace_stat_like.dir/stat.sample"
```

</details>

<a id="on-1416"></a>

## 1416. trace_statfs.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_statfs.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_statfs64
undefined: __NR_ipc && HAVE_LINUX_IPC_H
PTRACE_PEEKDATA: Input/output error
undefined: __NR_getgroups32
undefined: __NR_ugetrlimit
undefined: __NR_socketcall && !__ARM_EABI__
undefined: __NR_setuid32
undefined: __NR_fstat64
undefined: __NR_getegid32
undefined: __NR_osf_utimes
```

</details>

<a id="on-1417"></a>

## 1417. trace_statfs_like.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trace_statfs_like.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
undefined: __NR_statfs64
undefined: __NR_fstatfs64
undefined: __NR_setfsgid32
undefined: __NR_s390_guarded_storage && HAVE_ASM_GUARDED_STORAGE_H
undefined: __NR_truncate64
undefined: __NR_fstat64
undefined: __NR_getresgid32
undefined: __NR_getegid32
undefined: __NR_ipc && !__ARM_EABI__
undefined: __NR_getgid32
name_to_handle_at: Operation not supported
undefined: __NR_setuid32
undefined: __NR_oldumount
undefined: __NR_ugetrlimit
```

</details>

<a id="on-1418"></a>

## 1418. trie_test.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/trie_test.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1419"></a>

## 1419. truncate.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/truncate.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1422"></a>

## 1422. uio.test · PASS

```sh
sh /usr/libexec/strace/tests/uio.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1423"></a>

## 1423. umask.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/umask.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1425"></a>

## 1425. umount2.test · PASS

```sh
sh /usr/libexec/strace/tests/umount2.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1428"></a>

## 1428. umovestr.test · PASS

```sh
sh /usr/libexec/strace/tests/umovestr.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1429"></a>

## 1429. umovestr2.test · PASS

```sh
sh /usr/libexec/strace/tests/umovestr2.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1430"></a>

## 1430. umovestr3.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/umovestr3.gen.test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-1430.log.gz)

```text
/usr/bin/strace: umovestr: short read (4095 < 4096) @0x7fb2afad9001: Bad address
/usr/bin/strace: umovestr: short read (4094 < 4096) @0x7fb2afad9002: Bad address
/usr/bin/strace: umovestr: short read (4093 < 4096) @0x7fb2afad9003: Bad address
/usr/bin/strace: umovestr: short read (4092 < 4096) @0x7fb2afad9004: Bad address
/usr/bin/strace: umovestr: short read (4091 < 4096) @0x7fb2afad9005: Bad address
/usr/bin/strace: umovestr: short read (4090 < 4096) @0x7fb2afad9006: Bad address
/usr/bin/strace: umovestr: short read (4089 < 4096) @0x7fb2afad9007: Bad address
/usr/bin/strace: umovestr: short read (4088 < 4096) @0x7fb2afad9008: Bad address
/usr/bin/strace: umovestr: short read (4087 < 4096) @0x7fb2afad9009: Bad address
/usr/bin/strace: umovestr: short read (4086 < 4096) @0x7fb2afad900a: Bad address
/usr/bin/strace: umovestr: short read (4085 < 4096) @0x7fb2afad900b: Bad address
/usr/bin/strace: umovestr: short read (4084 < 4096) @0x7fb2afad900c: Bad address
/usr/bin/strace: umovestr: short read (4083 < 4096) @0x7fb2afad900d: Bad address
/usr/bin/strace: umovestr: short read (4082 < 4096) @0x7fb2afad900e: Bad address
/usr/bin/strace: umovestr: short read (4081 < 4096) @0x7fb2afad900f: Bad address
/usr/bin/strace: umovestr: short read (4080 < 4096) @0x7fb2afad9010: Bad address
/usr/bin/strace: umovestr: short read (4079 < 4096) @0x7fb2afad9011: Bad address
/usr/bin/strace: umovestr: short read (4078 < 4096) @0x7fb2afad9012: Bad address
/usr/bin/strace: umovestr: short read (4077 < 4096) @0x7fb2afad9013: Bad address
/usr/bin/strace: umovestr: short read (4076 < 4096) @0x7fb2afad9014: Bad address
/usr/bin/strace: umovestr: short read (4075 < 4096) @0x7fb2afad9015: Bad address
/usr/bin/strace: umovestr: short read (4074 < 4096) @0x7fb2afad9016: Bad address
/usr/bin/strace: umovestr: short read (4073 < 4096) @0x7fb2afad9017: Bad address
/usr/bin/strace: umovestr: short read (4072 < 4096) @0x7fb2afad9018: Bad address
/usr/bin/strace: umovestr: short read (4071 < 4096) @0x7fb2afad9019: Bad address
/usr/bin/strace: umovestr: short read (4070 < 4096) @0x7fb2afad901a: Bad address
/usr/bin/strace: umovestr: short read (4069 < 4096) @0x7fb2afad901b: Bad address
/usr/bin/strace: umovestr: short read (4068 < 4096) @0x7fb2afad901c: Bad address
/usr/bin/strace: umovestr: short read (4067 < 4096) @0x7fb2afad901d: Bad address
/usr/bin/strace: umovestr: short read (4066 < 4096) @0x7fb2afad901e: Bad address
/usr/bin/strace: umovestr: short read (4065 < 4096) @0x7fb2afad901f: Bad address
/usr/bin/strace: umovestr: short read (4064 < 4096) @0x7fb2afad9020: Bad address
/usr/bin/strace: umovestr: short read (4063 < 4096) @0x7fb2afad9021: Bad address
/usr/bin/strace: umovestr: short read (4062 < 4096) @0x7fb2afad9022: Bad address
/usr/bin/strace: umovestr: short read (4061 < 4096) @0x7fb2afad9023: Bad address
/usr/bin/strace: umovestr: short read (4060 < 4096) @0x7fb2afad9024: Bad address
/usr/bin/strace: umovestr: short read (4059 < 4096) @0x7fb2afad9025: Bad address
/usr/bin/strace: umovestr: short read (4058 < 4096) @0x7fb2afad9026: Bad address
/usr/bin/strace: umovestr: short read (4057 < 4096) @0x7fb2afad9027: Bad address
/usr/bin/strace: umovestr: short read (4056 < 4096) @0x7fb2afad9028: Bad address
/usr/bin/strace: umovestr: short read (4055 < 4096) @0x7fb2afad9029: Bad address

[... output omitted ...]

/usr/bin/strace: umovestr: short read (43 < 4096) @0x7fb2afad9fd5: Bad address
/usr/bin/strace: umovestr: short read (42 < 4096) @0x7fb2afad9fd6: Bad address
/usr/bin/strace: umovestr: short read (41 < 4096) @0x7fb2afad9fd7: Bad address
/usr/bin/strace: umovestr: short read (40 < 4096) @0x7fb2afad9fd8: Bad address
/usr/bin/strace: umovestr: short read (39 < 4096) @0x7fb2afad9fd9: Bad address
/usr/bin/strace: umovestr: short read (38 < 4096) @0x7fb2afad9fda: Bad address
/usr/bin/strace: umovestr: short read (37 < 4096) @0x7fb2afad9fdb: Bad address
/usr/bin/strace: umovestr: short read (36 < 4096) @0x7fb2afad9fdc: Bad address
/usr/bin/strace: umovestr: short read (35 < 4096) @0x7fb2afad9fdd: Bad address
/usr/bin/strace: umovestr: short read (34 < 4096) @0x7fb2afad9fde: Bad address
/usr/bin/strace: umovestr: short read (33 < 4096) @0x7fb2afad9fdf: Bad address
/usr/bin/strace: umovestr: short read (32 < 4096) @0x7fb2afad9fe0: Bad address
/usr/bin/strace: umovestr: short read (31 < 4096) @0x7fb2afad9fe1: Bad address
/usr/bin/strace: umovestr: short read (30 < 4096) @0x7fb2afad9fe2: Bad address
/usr/bin/strace: umovestr: short read (29 < 4096) @0x7fb2afad9fe3: Bad address
/usr/bin/strace: umovestr: short read (28 < 4096) @0x7fb2afad9fe4: Bad address
/usr/bin/strace: umovestr: short read (27 < 4096) @0x7fb2afad9fe5: Bad address
/usr/bin/strace: umovestr: short read (26 < 4096) @0x7fb2afad9fe6: Bad address
/usr/bin/strace: umovestr: short read (25 < 4096) @0x7fb2afad9fe7: Bad address
/usr/bin/strace: umovestr: short read (24 < 4096) @0x7fb2afad9fe8: Bad address
/usr/bin/strace: umovestr: short read (23 < 4096) @0x7fb2afad9fe9: Bad address
/usr/bin/strace: umovestr: short read (22 < 4096) @0x7fb2afad9fea: Bad address
/usr/bin/strace: umovestr: short read (21 < 4096) @0x7fb2afad9feb: Bad address
/usr/bin/strace: umovestr: short read (20 < 4096) @0x7fb2afad9fec: Bad address
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7fb2afad9fed: Bad address
/usr/bin/strace: umovestr: short read (18 < 4096) @0x7fb2afad9fee: Bad address
/usr/bin/strace: umovestr: short read (17 < 4096) @0x7fb2afad9fef: Bad address
/usr/bin/strace: umovestr: short read (16 < 4096) @0x7fb2afad9ff0: Bad address
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7fb2afad9ff1: Bad address
/usr/bin/strace: umovestr: short read (14 < 4096) @0x7fb2afad9ff2: Bad address
/usr/bin/strace: umovestr: short read (13 < 4096) @0x7fb2afad9ff3: Bad address
/usr/bin/strace: umovestr: short read (12 < 4096) @0x7fb2afad9ff4: Bad address
/usr/bin/strace: umovestr: short read (11 < 4096) @0x7fb2afad9ff5: Bad address
/usr/bin/strace: umovestr: short read (10 < 4096) @0x7fb2afad9ff6: Bad address
/usr/bin/strace: umovestr: short read (9 < 4096) @0x7fb2afad9ff7: Bad address
/usr/bin/strace: umovestr: short read (8 < 4096) @0x7fb2afad9ff8: Bad address
/usr/bin/strace: umovestr: short read (7 < 4096) @0x7fb2afad9ff9: Bad address
/usr/bin/strace: umovestr: short read (6 < 4096) @0x7fb2afad9ffa: Bad address
/usr/bin/strace: umovestr: short read (5 < 4096) @0x7fb2afad9ffb: Bad address
/usr/bin/strace: umovestr: short read (4 < 4096) @0x7fb2afad9ffc: Bad address
/usr/bin/strace: umovestr: short read (3 < 4096) @0x7fb2afad9ffd: Bad address
/usr/bin/strace: umovestr: short read (2 < 4096) @0x7fb2afad9ffe: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7fb2afad9fff: Bad address
```

</details>

<a id="on-1431"></a>

## 1431. umovestr_cached.test · PASS

```sh
sh /usr/libexec/strace/tests/umovestr_cached.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1432"></a>

## 1432. umovestr_cached_adjacent.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/umovestr_cached_adjacent.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1433"></a>

## 1433. uname.test · PASS

```sh
sh /usr/libexec/strace/tests/uname.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1435"></a>

## 1435. unix-pair-sendto-recvfrom.test · PASS

```sh
sh /usr/libexec/strace/tests/unix-pair-sendto-recvfrom.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1436"></a>

## 1436. unlink.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/unlink.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1437"></a>

## 1437. unlinkat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/unlinkat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1438"></a>

## 1438. unshare-report-ns-id.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/unshare-report-ns-id.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1439"></a>

## 1439. unshare.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/unshare.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1440"></a>

## 1440. userfaultfd.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/userfaultfd.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1441"></a>

## 1441. ustat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/ustat.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1442"></a>

## 1442. utime.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utime.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (7 < 4096) @0x7efcd7df8ff9: Bad address
```

</details>

<a id="on-1443"></a>

## 1443. utimensat-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utimensat-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7f2d25932fed: Bad address
/usr/bin/strace: umoven: short read (16 < 32) @0x7f2d2592cff0
```

</details>

<a id="on-1444"></a>

## 1444. utimensat-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utimensat-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7f7ce00c2fed: Bad address
/usr/bin/strace: umoven: short read (16 < 32) @0x7f7ce00bcff0
```

</details>

<a id="on-1445"></a>

## 1445. utimensat-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utimensat-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7f3a98cf6fed: Bad address
/usr/bin/strace: umoven: short read (16 < 32) @0x7f3a98cf0ff0
```

</details>

<a id="on-1446"></a>

## 1446. utimensat.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utimensat.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7fbbb8392fed: Bad address
/usr/bin/strace: umoven: short read (16 < 32) @0x7fbbb838cff0
```

</details>

<a id="on-1447"></a>

## 1447. utimes.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/utimes.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr: short read (14 < 4096) @0x7fe82282fff2: Bad address
/usr/bin/strace: umoven: short read (16 < 32) @0x7fe822829ff0
```

</details>

<a id="on-1448"></a>

## 1448. vfork-f.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/vfork-f.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1449"></a>

## 1449. vhangup.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/vhangup.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1450"></a>

## 1450. vmsplice.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/vmsplice.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1451"></a>

## 1451. wait4-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/wait4-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1452"></a>

## 1452. wait4.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/wait4.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1453"></a>

## 1453. waitid-Y.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/waitid-Y.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1454"></a>

## 1454. waitid-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/waitid-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1455"></a>

## 1455. waitid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/waitid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1457"></a>

## 1457. xattr-strings.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xattr-strings.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1458"></a>

## 1458. xattr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xattr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (7 < 8) @0x7fbe84445ff9
```

</details>

<a id="on-1460"></a>

## 1460. xet_robust_list.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xet_robust_list.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1461"></a>

## 1461. xet_thread_area_x86.test · PASS

```sh
sh /usr/libexec/strace/tests/xet_thread_area_x86.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (4 < 16) @0x7f48cc573ffc
```

</details>

<a id="on-1462"></a>

## 1462. xetitimer.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xetitimer.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (24 < 32) @0x7f44c1d9ffe8
```

</details>

<a id="on-1464"></a>

## 1464. xetpgid.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xetpgid.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1466"></a>

## 1466. xetpriority.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xetpriority.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1467"></a>

## 1467. xettimeofday.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/xettimeofday.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
