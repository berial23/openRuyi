# strace · x86_64 · SKIP · 1–110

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

<a id="on-1"></a>

## 1. _newselect-P.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/_newselect-P.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR__newselect
_newselect-P.gen.test: skipped test: ../_newselect-P exited with code 77
```

</details>

_newselect-P.gen.test: skipped test: ../_newselect-P exited with code 77

<a id="on-2"></a>

## 2. _newselect.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/_newselect.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR__newselect
_newselect.gen.test: skipped test: ../_newselect exited with code 77
```

</details>

_newselect.gen.test: skipped test: ../_newselect exited with code 77

<a id="on-7"></a>

## 7. access--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/access--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
access--secontext_full_mismatch.gen.test: skipped test: ../access--secontext_full_mismatch exited with code 77
```

</details>

access--secontext_full_mismatch.gen.test: skipped test: ../access--secontext_full_mismatch exited with code 77

<a id="on-8"></a>

## 8. access--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/access--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
access--secontext_mismatch.gen.test: skipped test: ../access--secontext_mismatch exited with code 77
```

</details>

access--secontext_mismatch.gen.test: skipped test: ../access--secontext_mismatch exited with code 77

<a id="on-28"></a>

## 28. bpf-obj_get_info_by_fd-prog-v.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/bpf-obj_get_info_by_fd-prog-v.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
First BPF_MAP_CREATE failed: Operation not permitted
bpf-obj_get_info_by_fd-prog-v.gen.test: skipped test: ../bpf-obj_get_info_by_fd-prog-v exited with code 77
```

</details>

bpf-obj_get_info_by_fd-prog-v.gen.test: skipped test: ../bpf-obj_get_info_by_fd-prog-v exited with code 77

<a id="on-29"></a>

## 29. bpf-obj_get_info_by_fd-prog.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/bpf-obj_get_info_by_fd-prog.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
First BPF_MAP_CREATE failed: Operation not permitted
bpf-obj_get_info_by_fd-prog.gen.test: skipped test: ../bpf-obj_get_info_by_fd-prog exited with code 77
```

</details>

bpf-obj_get_info_by_fd-prog.gen.test: skipped test: ../bpf-obj_get_info_by_fd-prog exited with code 77

<a id="on-30"></a>

## 30. bpf-obj_get_info_by_fd-v.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/bpf-obj_get_info_by_fd-v.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
First BPF_MAP_CREATE failed: Operation not permitted
bpf-obj_get_info_by_fd-v.gen.test: skipped test: ../bpf-obj_get_info_by_fd-v exited with code 77
```

</details>

bpf-obj_get_info_by_fd-v.gen.test: skipped test: ../bpf-obj_get_info_by_fd-v exited with code 77

<a id="on-31"></a>

## 31. bpf-obj_get_info_by_fd.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/bpf-obj_get_info_by_fd.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
First BPF_MAP_CREATE failed: Operation not permitted
bpf-obj_get_info_by_fd.gen.test: skipped test: ../bpf-obj_get_info_by_fd exited with code 77
```

</details>

bpf-obj_get_info_by_fd.gen.test: skipped test: ../bpf-obj_get_info_by_fd exited with code 77

<a id="on-41"></a>

## 41. btrfs-vw.test · SKIP

```sh
sh /usr/libexec/strace/tests/btrfs-vw.test
```

<details>
<summary>Command output · exit 77</summary>

```text
btrfs-vw.test: skipped test: $BTRFS_MOUNTPOINT not set
```

</details>

btrfs-vw.test: skipped test: $BTRFS_MOUNTPOINT not set

<a id="on-42"></a>

## 42. btrfs-vwX.test · SKIP

```sh
sh /usr/libexec/strace/tests/btrfs-vwX.test
```

<details>
<summary>Command output · exit 77</summary>

```text
btrfs-vwX.test: skipped test: $BTRFS_MOUNTPOINT not set
```

</details>

btrfs-vwX.test: skipped test: $BTRFS_MOUNTPOINT not set

<a id="on-43"></a>

## 43. btrfs-w.test · SKIP

```sh
sh /usr/libexec/strace/tests/btrfs-w.test
```

<details>
<summary>Command output · exit 77</summary>

```text
btrfs-w.test: skipped test: $BTRFS_MOUNTPOINT not set
```

</details>

btrfs-w.test: skipped test: $BTRFS_MOUNTPOINT not set

<a id="on-44"></a>

## 44. btrfs-wX.test · SKIP

```sh
sh /usr/libexec/strace/tests/btrfs-wX.test
```

<details>
<summary>Command output · exit 77</summary>

```text
btrfs-wX.test: skipped test: $BTRFS_MOUNTPOINT not set
```

</details>

btrfs-wX.test: skipped test: $BTRFS_MOUNTPOINT not set

<a id="on-55"></a>

## 55. chmod--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/chmod--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
chmod--secontext_full_mismatch.gen.test: skipped test: ../chmod--secontext_full_mismatch exited with code 77
```

</details>

chmod--secontext_full_mismatch.gen.test: skipped test: ../chmod--secontext_full_mismatch exited with code 77

<a id="on-56"></a>

## 56. chmod--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/chmod--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
chmod--secontext_mismatch.gen.test: skipped test: ../chmod--secontext_mismatch exited with code 77
```

</details>

chmod--secontext_mismatch.gen.test: skipped test: ../chmod--secontext_mismatch exited with code 77

<a id="on-59"></a>

## 59. chown32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/chown32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_chown32
chown32.gen.test: skipped test: ../chown32 exited with code 77
```

</details>

chown32.gen.test: skipped test: ../chown32 exited with code 77

<a id="on-63"></a>

## 63. clock_adjtime64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/clock_adjtime64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_clock_adjtime64
clock_adjtime64.gen.test: skipped test: ../clock_adjtime64 exited with code 77
```

</details>

clock_adjtime64.gen.test: skipped test: ../clock_adjtime64 exited with code 77

<a id="on-66"></a>

## 66. clock_xettime64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/clock_xettime64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_clock_gettime64 && __NR_clock_settime64 && __NR_clock_getres_time64
clock_xettime64.gen.test: skipped test: ../clock_xettime64 exited with code 77
```

</details>

clock_xettime64.gen.test: skipped test: ../clock_xettime64 exited with code 77

<a id="on-139"></a>

## 139. execve--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/execve--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
execve--secontext_full_mismatch.gen.test: skipped test: ../execve--secontext_full_mismatch exited with code 77
```

</details>

execve--secontext_full_mismatch.gen.test: skipped test: ../execve--secontext_full_mismatch exited with code 77

<a id="on-140"></a>

## 140. execve--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/execve--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
execve--secontext_mismatch.gen.test: skipped test: ../execve--secontext_mismatch exited with code 77
```

</details>

execve--secontext_mismatch.gen.test: skipped test: ../execve--secontext_mismatch exited with code 77

<a id="on-145"></a>

## 145. execveat--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/execveat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
execveat--secontext_full_mismatch.gen.test: skipped test: ../execveat--secontext_full_mismatch exited with code 77
```

</details>

execveat--secontext_full_mismatch.gen.test: skipped test: ../execveat--secontext_full_mismatch exited with code 77

<a id="on-146"></a>

## 146. execveat--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/execveat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
execveat--secontext_mismatch.gen.test: skipped test: ../execveat--secontext_mismatch exited with code 77
```

</details>

execveat--secontext_mismatch.gen.test: skipped test: ../execveat--secontext_mismatch exited with code 77

<a id="on-151"></a>

## 151. faccessat--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/faccessat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
faccessat--secontext_full_mismatch.gen.test: skipped test: ../faccessat--secontext_full_mismatch exited with code 77
```

</details>

faccessat--secontext_full_mismatch.gen.test: skipped test: ../faccessat--secontext_full_mismatch exited with code 77

<a id="on-152"></a>

## 152. faccessat--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/faccessat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
faccessat--secontext_mismatch.gen.test: skipped test: ../faccessat--secontext_mismatch exited with code 77
```

</details>

faccessat--secontext_mismatch.gen.test: skipped test: ../faccessat--secontext_mismatch exited with code 77

<a id="on-156"></a>

## 156. faccessat-y--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
faccessat-y--secontext_full_mismatch.gen.test: skipped test: ../faccessat-y--secontext_full_mismatch exited with code 77
```

</details>

faccessat-y--secontext_full_mismatch.gen.test: skipped test: ../faccessat-y--secontext_full_mismatch exited with code 77

<a id="on-157"></a>

## 157. faccessat-y--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/faccessat-y--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
faccessat-y--secontext_mismatch.gen.test: skipped test: ../faccessat-y--secontext_mismatch exited with code 77
```

</details>

faccessat-y--secontext_mismatch.gen.test: skipped test: ../faccessat-y--secontext_mismatch exited with code 77

<a id="on-166"></a>

## 166. fadvise64_64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fadvise64_64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fadvise64_64
fadvise64_64.gen.test: skipped test: ../fadvise64_64 exited with code 77
```

</details>

fadvise64_64.gen.test: skipped test: ../fadvise64_64 exited with code 77

<a id="on-171"></a>

## 171. fanotify_mark--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fanotify_mark--secontext_full_mismatch.gen.test: skipped test: ../fanotify_mark--secontext_full_mismatch exited with code 77
```

</details>

fanotify_mark--secontext_full_mismatch.gen.test: skipped test: ../fanotify_mark--secontext_full_mismatch exited with code 77

<a id="on-172"></a>

## 172. fanotify_mark--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fanotify_mark--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fanotify_mark--secontext_mismatch.gen.test: skipped test: ../fanotify_mark--secontext_mismatch exited with code 77
```

</details>

fanotify_mark--secontext_mismatch.gen.test: skipped test: ../fanotify_mark--secontext_mismatch exited with code 77

<a id="on-180"></a>

## 180. fchmod--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmod--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmod--secontext_full_mismatch.gen.test: skipped test: ../fchmod--secontext_full_mismatch exited with code 77
```

</details>

fchmod--secontext_full_mismatch.gen.test: skipped test: ../fchmod--secontext_full_mismatch exited with code 77

<a id="on-181"></a>

## 181. fchmod--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmod--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmod--secontext_mismatch.gen.test: skipped test: ../fchmod--secontext_mismatch exited with code 77
```

</details>

fchmod--secontext_mismatch.gen.test: skipped test: ../fchmod--secontext_mismatch exited with code 77

<a id="on-184"></a>

## 184. fchmod-y--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmod-y--secontext_full_mismatch.gen.test: skipped test: ../fchmod-y--secontext_full_mismatch exited with code 77
```

</details>

fchmod-y--secontext_full_mismatch.gen.test: skipped test: ../fchmod-y--secontext_full_mismatch exited with code 77

<a id="on-185"></a>

## 185. fchmod-y--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmod-y--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmod-y--secontext_mismatch.gen.test: skipped test: ../fchmod-y--secontext_mismatch exited with code 77
```

</details>

fchmod-y--secontext_mismatch.gen.test: skipped test: ../fchmod-y--secontext_mismatch exited with code 77

<a id="on-190"></a>

## 190. fchmodat--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmodat--secontext_full_mismatch.gen.test: skipped test: ../fchmodat--secontext_full_mismatch exited with code 77
```

</details>

fchmodat--secontext_full_mismatch.gen.test: skipped test: ../fchmodat--secontext_full_mismatch exited with code 77

<a id="on-191"></a>

## 191. fchmodat--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmodat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmodat--secontext_mismatch.gen.test: skipped test: ../fchmodat--secontext_mismatch exited with code 77
```

</details>

fchmodat--secontext_mismatch.gen.test: skipped test: ../fchmodat--secontext_mismatch exited with code 77

<a id="on-195"></a>

## 195. fchmodat2--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmodat2--secontext_full_mismatch.gen.test: skipped test: ../fchmodat2--secontext_full_mismatch exited with code 77
```

</details>

fchmodat2--secontext_full_mismatch.gen.test: skipped test: ../fchmodat2--secontext_full_mismatch exited with code 77

<a id="on-196"></a>

## 196. fchmodat2--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchmodat2--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchmodat2--secontext_mismatch.gen.test: skipped test: ../fchmodat2--secontext_mismatch exited with code 77
```

</details>

fchmodat2--secontext_mismatch.gen.test: skipped test: ../fchmodat2--secontext_mismatch exited with code 77

<a id="on-199"></a>

## 199. fchown32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchown32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fchown32
fchown32.gen.test: skipped test: ../fchown32 exited with code 77
```

</details>

fchown32.gen.test: skipped test: ../fchown32 exited with code 77

<a id="on-202"></a>

## 202. fchownat--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchownat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchownat--secontext_full_mismatch.gen.test: skipped test: ../fchownat--secontext_full_mismatch exited with code 77
```

</details>

fchownat--secontext_full_mismatch.gen.test: skipped test: ../fchownat--secontext_full_mismatch exited with code 77

<a id="on-203"></a>

## 203. fchownat--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fchownat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
fchownat--secontext_mismatch.gen.test: skipped test: ../fchownat--secontext_mismatch exited with code 77
```

</details>

fchownat--secontext_mismatch.gen.test: skipped test: ../fchownat--secontext_mismatch exited with code 77

<a id="on-205"></a>

## 205. fcntl--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fcntl--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
fcntl--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

fcntl--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-207"></a>

## 207. fcntl64--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fcntl64--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
fcntl64--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

fcntl64--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-208"></a>

## 208. fcntl64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fcntl64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fcntl64
fcntl64.gen.test: skipped test: ../fcntl64 exited with code 77
```

</details>

fcntl64.gen.test: skipped test: ../fcntl64 exited with code 77

<a id="on-219"></a>

## 219. file_handle--secontext.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/file_handle--secontext.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
name_to_handle_at: Operation not supported
file_handle--secontext.gen.test: skipped test: ../file_handle--secontext exited with code 77
```

</details>

file_handle--secontext.gen.test: skipped test: ../file_handle--secontext exited with code 77

<a id="on-220"></a>

## 220. file_handle--secontext_full.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/file_handle--secontext_full.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
name_to_handle_at: Operation not supported
file_handle--secontext_full.gen.test: skipped test: ../file_handle--secontext_full exited with code 77
```

</details>

file_handle--secontext_full.gen.test: skipped test: ../file_handle--secontext_full exited with code 77

<a id="on-221"></a>

## 221. file_handle--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/file_handle--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
file_handle--secontext_full_mismatch.gen.test: skipped test: ../file_handle--secontext_full_mismatch exited with code 77
```

</details>

file_handle--secontext_full_mismatch.gen.test: skipped test: ../file_handle--secontext_full_mismatch exited with code 77

<a id="on-222"></a>

## 222. file_handle--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/file_handle--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
file_handle--secontext_mismatch.gen.test: skipped test: ../file_handle--secontext_mismatch exited with code 77
```

</details>

file_handle--secontext_mismatch.gen.test: skipped test: ../file_handle--secontext_mismatch exited with code 77

<a id="on-223"></a>

## 223. file_handle.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/file_handle.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
name_to_handle_at: Operation not supported
file_handle.gen.test: skipped test: ../file_handle exited with code 77
```

</details>

file_handle.gen.test: skipped test: ../file_handle exited with code 77

<a id="on-253"></a>

## 253. fstat64-Xabbrev.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstat64-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstat64
fstat64-Xabbrev.gen.test: skipped test: ../fstat64-Xabbrev exited with code 77
```

</details>

fstat64-Xabbrev.gen.test: skipped test: ../fstat64-Xabbrev exited with code 77

<a id="on-254"></a>

## 254. fstat64-Xraw.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstat64-Xraw.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstat64
fstat64-Xraw.gen.test: skipped test: ../fstat64-Xraw exited with code 77
```

</details>

fstat64-Xraw.gen.test: skipped test: ../fstat64-Xraw exited with code 77

<a id="on-255"></a>

## 255. fstat64-Xverbose.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstat64-Xverbose.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstat64
fstat64-Xverbose.gen.test: skipped test: ../fstat64-Xverbose exited with code 77
```

</details>

fstat64-Xverbose.gen.test: skipped test: ../fstat64-Xverbose exited with code 77

<a id="on-256"></a>

## 256. fstat64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstat64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstat64
fstat64.gen.test: skipped test: ../fstat64 exited with code 77
```

</details>

fstat64.gen.test: skipped test: ../fstat64 exited with code 77

<a id="on-257"></a>

## 257. fstatat64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstatat64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstatat64
fstatat64.gen.test: skipped test: ../fstatat64 exited with code 77
```

</details>

fstatat64.gen.test: skipped test: ../fstatat64 exited with code 77

<a id="on-259"></a>

## 259. fstatfs64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/fstatfs64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_fstatfs64
fstatfs64.gen.test: skipped test: ../fstatfs64 exited with code 77
```

</details>

fstatfs64.gen.test: skipped test: ../fstatfs64 exited with code 77

<a id="on-263"></a>

## 263. ftruncate64.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ftruncate64.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_ftruncate64
ftruncate64.gen.test: skipped test: ../ftruncate64 exited with code 77
```

</details>

ftruncate64.gen.test: skipped test: ../ftruncate64 exited with code 77

<a id="on-289"></a>

## 289. getegid32-creds.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getegid32-creds.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getegid32
getegid32-creds.gen.test: skipped test: ../getegid32 exited with code 77
```

</details>

getegid32-creds.gen.test: skipped test: ../getegid32 exited with code 77

<a id="on-290"></a>

## 290. getegid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getegid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getegid32
getegid32.gen.test: skipped test: ../getegid32 exited with code 77
```

</details>

getegid32.gen.test: skipped test: ../getegid32 exited with code 77

<a id="on-293"></a>

## 293. geteuid32-creds.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/geteuid32-creds.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_geteuid32
geteuid32-creds.gen.test: skipped test: ../geteuid32 exited with code 77
```

</details>

geteuid32-creds.gen.test: skipped test: ../geteuid32 exited with code 77

<a id="on-294"></a>

## 294. geteuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/geteuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_geteuid32
geteuid32.gen.test: skipped test: ../geteuid32 exited with code 77
```

</details>

geteuid32.gen.test: skipped test: ../geteuid32 exited with code 77

<a id="on-297"></a>

## 297. getgid32-creds.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getgid32-creds.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getgid32
getgid32-creds.gen.test: skipped test: ../getgid32 exited with code 77
```

</details>

getgid32-creds.gen.test: skipped test: ../getgid32 exited with code 77

<a id="on-298"></a>

## 298. getgid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getgid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getgid32
getgid32.gen.test: skipped test: ../getgid32 exited with code 77
```

</details>

getgid32.gen.test: skipped test: ../getgid32 exited with code 77

<a id="on-300"></a>

## 300. getgroups32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getgroups32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getgroups32
getgroups32.gen.test: skipped test: ../getgroups32 exited with code 77
```

</details>

getgroups32.gen.test: skipped test: ../getgroups32 exited with code 77

<a id="on-302"></a>

## 302. getpgrp--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getpgrp--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
getpgrp--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

getpgrp--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-304"></a>

## 304. getpid--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getpid--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
getpid--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

getpid--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-309"></a>

## 309. getresgid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getresgid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getresgid32
getresgid32.gen.test: skipped test: ../getresgid32 exited with code 77
```

</details>

getresgid32.gen.test: skipped test: ../getresgid32 exited with code 77

<a id="on-311"></a>

## 311. getresuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getresuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getresuid32
getresuid32.gen.test: skipped test: ../getresuid32 exited with code 77
```

</details>

getresuid32.gen.test: skipped test: ../getresuid32 exited with code 77

<a id="on-314"></a>

## 314. getsid--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getsid--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
getsid--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

getsid--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-318"></a>

## 318. getsockname--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getsockname--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
getsockname--secontext_full_mismatch.gen.test: skipped test: ../getsockname--secontext_full_mismatch exited with code 77
```

</details>

getsockname--secontext_full_mismatch.gen.test: skipped test: ../getsockname--secontext_full_mismatch exited with code 77

<a id="on-319"></a>

## 319. getsockname--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getsockname--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
getsockname--secontext_mismatch.gen.test: skipped test: ../getsockname--secontext_mismatch exited with code 77
```

</details>

getsockname--secontext_mismatch.gen.test: skipped test: ../getsockname--secontext_mismatch exited with code 77

<a id="on-325"></a>

## 325. getuid32-creds.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getuid32-creds.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getuid32
getuid32-creds.gen.test: skipped test: ../getuid32 exited with code 77
```

</details>

getuid32-creds.gen.test: skipped test: ../getuid32 exited with code 77

<a id="on-326"></a>

## 326. getuid32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getuid32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getuid32
getuid32.gen.test: skipped test: ../getuid32 exited with code 77
```

</details>

getuid32.gen.test: skipped test: ../getuid32 exited with code 77

<a id="on-331"></a>

## 331. getxgid.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getxgid.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getxgid
getxgid.gen.test: skipped test: ../getxgid exited with code 77
```

</details>

getxgid.gen.test: skipped test: ../getxgid exited with code 77

<a id="on-332"></a>

## 332. getxpid.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getxpid.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getxpid
getxpid.gen.test: skipped test: ../getxpid exited with code 77
```

</details>

getxpid.gen.test: skipped test: ../getxpid exited with code 77

<a id="on-333"></a>

## 333. getxuid.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/getxuid.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_getxuid
getxuid.gen.test: skipped test: ../getxuid exited with code 77
```

</details>

getxuid.gen.test: skipped test: ../getxuid exited with code 77

<a id="on-466"></a>

## 466. ioctl_kvm_run-v.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_kvm_run-v.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
open: /dev/kvm: No such file or directory
ioctl_kvm_run-v.gen.test: skipped test: ../ioctl_kvm_run-v exited with code 77
```

</details>

ioctl_kvm_run-v.gen.test: skipped test: ../ioctl_kvm_run-v exited with code 77

<a id="on-467"></a>

## 467. ioctl_kvm_run.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_kvm_run.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
open: /dev/kvm: No such file or directory
ioctl_kvm_run.gen.test: skipped test: ../ioctl_kvm_run exited with code 77
```

</details>

ioctl_kvm_run.gen.test: skipped test: ../ioctl_kvm_run exited with code 77

<a id="on-468"></a>

## 468. ioctl_kvm_run_auxstr_vcpu.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_kvm_run_auxstr_vcpu.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
open: /dev/kvm: No such file or directory
ioctl_kvm_run_auxstr_vcpu.gen.test: skipped test: ../ioctl_kvm_run_auxstr_vcpu exited with code 77
```

</details>

ioctl_kvm_run_auxstr_vcpu.gen.test: skipped test: ../ioctl_kvm_run_auxstr_vcpu exited with code 77

<a id="on-469"></a>

## 469. ioctl_kvm_run_auxstr_vcpu_more.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_kvm_run_auxstr_vcpu_more.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
open: /dev/kvm: No such file or directory
ioctl_kvm_run_auxstr_vcpu_more.gen.test: skipped test: ../ioctl_kvm_run_auxstr_vcpu_more exited with code 77
```

</details>

ioctl_kvm_run_auxstr_vcpu_more.gen.test: skipped test: ../ioctl_kvm_run_auxstr_vcpu_more exited with code 77

<a id="on-478"></a>

## 478. ioctl_nsfs-ns_get_pid--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_nsfs-ns_get_pid--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_nsfs-ns_get_pid--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

ioctl_nsfs-ns_get_pid--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-497"></a>

## 497. ioctl_seccomp--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_seccomp--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

ioctl_seccomp--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-499"></a>

## 499. ioctl_seccomp-y-success--pidns-translation-Xabbrev.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success--pidns-translation-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_seccomp-y-success--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available
```

</details>

ioctl_seccomp-y-success--pidns-translation-Xabbrev.gen.test: framework skip: unshare is not available

<a id="on-500"></a>

## 500. ioctl_seccomp-y-success--pidns-translation-Xraw.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success--pidns-translation-Xraw.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_seccomp-y-success--pidns-translation-Xraw.gen.test: framework skip: unshare is not available
```

</details>

ioctl_seccomp-y-success--pidns-translation-Xraw.gen.test: framework skip: unshare is not available

<a id="on-501"></a>

## 501. ioctl_seccomp-y-success--pidns-translation-Xverbose.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success--pidns-translation-Xverbose.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_seccomp-y-success--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available
```

</details>

ioctl_seccomp-y-success--pidns-translation-Xverbose.gen.test: framework skip: unshare is not available

<a id="on-502"></a>

## 502. ioctl_seccomp-y-success--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioctl_seccomp-y-success--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioctl_seccomp-y-success--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

ioctl_seccomp-y-success--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-542"></a>

## 542. ioprio--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ioprio--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
ioprio--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

ioprio--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-560"></a>

## 560. ipc.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/ipc.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_ipc && HAVE_LINUX_IPC_H
ipc.gen.test: skipped test: ../ipc exited with code 77
```

</details>

ipc.gen.test: skipped test: ../ipc exited with code 77

<a id="on-577"></a>

## 577. kcmp-y--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/kcmp-y--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
kcmp-y--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

kcmp-y--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-580"></a>

## 580. kern_features-fault.test · SKIP

```sh
sh /usr/libexec/strace/tests/kern_features-fault.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_kern_features && raw_syscall_0
kern_features-fault.test: skipped test: ../kern_features exited with code 77
```

</details>

kern_features-fault.test: skipped test: ../kern_features exited with code 77

<a id="on-581"></a>

## 581. kern_features.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/kern_features.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_kern_features && raw_syscall_0
kern_features.gen.test: skipped test: ../kern_features exited with code 77
```

</details>

kern_features.gen.test: skipped test: ../kern_features exited with code 77

<a id="on-592"></a>

## 592. kill--pidns-translation.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/kill--pidns-translation.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
kill--pidns-translation.gen.test: framework skip: unshare is not available
```

</details>

kill--pidns-translation.gen.test: framework skip: unshare is not available

<a id="on-606"></a>

## 606. lchown32.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/lchown32.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
undefined: __NR_lchown32
lchown32.gen.test: skipped test: ../lchown32 exited with code 77
```

</details>

lchown32.gen.test: skipped test: ../lchown32 exited with code 77

<a id="on-607"></a>

## 607. legacy_syscall_info.test · SKIP

```sh
sh /usr/libexec/strace/tests/legacy_syscall_info.test
```

<details>
<summary>Command output · exit 77</summary>

```text
/usr/libexec/strace/tests/legacy_syscall_info.test: line 28: ../../src/disable_ptrace_get_syscall_info: No such file or directory
legacy_syscall_info.test: skipped test: ../../src/disable_ptrace_get_syscall_info does not work
```

</details>

legacy_syscall_info.test: skipped test: ../../src/disable_ptrace_get_syscall_info does not work

<a id="on-608"></a>

## 608. legacy_syscall_tampering.test · SKIP

```sh
sh /usr/libexec/strace/tests/legacy_syscall_tampering.test
```

<details>
<summary>Command output · exit 77</summary>

```text
/usr/libexec/strace/tests/legacy_syscall_tampering.test: line 20: ../../src/disable_ptrace_set_syscall_info: No such file or directory
legacy_syscall_tampering.test: skipped test: ../../src/disable_ptrace_set_syscall_info does not work
```

</details>

legacy_syscall_tampering.test: skipped test: ../../src/disable_ptrace_set_syscall_info does not work

<a id="on-613"></a>

## 613. linkat--secontext_full_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/linkat--secontext_full_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
linkat--secontext_full_mismatch.gen.test: skipped test: ../linkat--secontext_full_mismatch exited with code 77
```

</details>

linkat--secontext_full_mismatch.gen.test: skipped test: ../linkat--secontext_full_mismatch exited with code 77

<a id="on-614"></a>

## 614. linkat--secontext_mismatch.gen.test · SKIP

```sh
sh /usr/libexec/strace/tests/linkat--secontext_mismatch.gen.test
```

<details>
<summary>Command output · exit 77</summary>

```text
selabel_open: No such file or directory
linkat--secontext_mismatch.gen.test: skipped test: ../linkat--secontext_mismatch exited with code 77
```

</details>

linkat--secontext_mismatch.gen.test: skipped test: ../linkat--secontext_mismatch exited with code 77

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
