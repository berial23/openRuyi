# strace · x86_64 · PASS · 771–880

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
/usr/bin/strace: umovestr: short read (1 < 15) @0x7f361f6fbfff: Bad address
/usr/bin/strace: umovestr: short read (2 < 15) @0x7f361f6fbffe: Bad address
/usr/bin/strace: umovestr: short read (3 < 15) @0x7f361f6fbffd: Bad address
/usr/bin/strace: umovestr: short read (4 < 15) @0x7f361f6fbffc: Bad address
/usr/bin/strace: umovestr: short read (5 < 15) @0x7f361f6fbffb: Bad address
/usr/bin/strace: umovestr: short read (6 < 15) @0x7f361f6fbffa: Bad address
/usr/bin/strace: umovestr: short read (7 < 15) @0x7f361f6fbff9: Bad address
/usr/bin/strace: umovestr: short read (8 < 15) @0x7f361f6fbff8: Bad address
/usr/bin/strace: umovestr: short read (9 < 15) @0x7f361f6fbff7: Bad address
/usr/bin/strace: umovestr: short read (10 < 15) @0x7f361f6fbff6: Bad address
/usr/bin/strace: umovestr: short read (11 < 15) @0x7f361f6fbff5: Bad address
/usr/bin/strace: umovestr: short read (12 < 15) @0x7f361f6fbff4: Bad address
/usr/bin/strace: umovestr: short read (13 < 15) @0x7f361f6fbff3: Bad address
/usr/bin/strace: umovestr: short read (14 < 15) @0x7f361f6fbff2: Bad address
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

<a id="on-917"></a>

## 917. prctl-pac-enabled-keys-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-pac-enabled-keys.c:40: Usage: ../prctl-pac-enabled-keys-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-918"></a>

## 918. prctl-pac-enabled-keys-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-pac-enabled-keys.c:40: Usage: ../prctl-pac-enabled-keys-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-919"></a>

## 919. prctl-pac-enabled-keys.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-enabled-keys.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-920"></a>

## 920. prctl-pac-reset-keys.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pac-reset-keys.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-921"></a>

## 921. prctl-pdeathsig.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-pdeathsig.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-922"></a>

## 922. prctl-ppc-dexcr-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-923"></a>

## 923. prctl-ppc-dexcr-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-924"></a>

## 924. prctl-ppc-dexcr-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-925"></a>

## 925. prctl-ppc-dexcr-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-ppc-dexcr.c:43: Usage: ../prctl-ppc-dexcr-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-926"></a>

## 926. prctl-ppc-dexcr-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-ppc-dexcr.c:43: Usage: ../prctl-ppc-dexcr-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-927"></a>

## 927. prctl-ppc-dexcr-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-ppc-dexcr.c:43: Usage: ../prctl-ppc-dexcr-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-928"></a>

## 928. prctl-ppc-dexcr-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-ppc-dexcr.c:43: Usage: ../prctl-ppc-dexcr-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-929"></a>

## 929. prctl-ppc-dexcr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-ppc-dexcr.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-930"></a>

## 930. prctl-riscv-icache-flush-ctx-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-icache-flush-ctx-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-931"></a>

## 931. prctl-riscv-icache-flush-ctx-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-icache-flush-ctx-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-932"></a>

## 932. prctl-riscv-icache-flush-ctx-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-icache-flush-ctx-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-933"></a>

## 933. prctl-riscv-icache-flush-ctx.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-icache-flush-ctx.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-934"></a>

## 934. prctl-riscv-v-ctrl-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-935"></a>

## 935. prctl-riscv-v-ctrl-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-936"></a>

## 936. prctl-riscv-v-ctrl-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-937"></a>

## 937. prctl-riscv-v-ctrl-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-riscv-v-ctrl.c:79: Usage: ../prctl-riscv-v-ctrl-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-938"></a>

## 938. prctl-riscv-v-ctrl-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-riscv-v-ctrl.c:79: Usage: ../prctl-riscv-v-ctrl-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-939"></a>

## 939. prctl-riscv-v-ctrl-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-riscv-v-ctrl.c:79: Usage: ../prctl-riscv-v-ctrl-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-940"></a>

## 940. prctl-riscv-v-ctrl-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-riscv-v-ctrl.c:79: Usage: ../prctl-riscv-v-ctrl-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-941"></a>

## 941. prctl-riscv-v-ctrl.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-riscv-v-ctrl.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-946"></a>

## 946. prctl-sched-core-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-947"></a>

## 947. prctl-sched-core-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-948"></a>

## 948. prctl-sched-core-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-953"></a>

## 953. prctl-sched-core-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-954"></a>

## 954. prctl-sched-core-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-955"></a>

## 955. prctl-sched-core-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-956"></a>

## 956. prctl-sched-core-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-957"></a>

## 957. prctl-sched-core.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sched-core.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-958"></a>

## 958. prctl-seccomp-filter-v.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-seccomp-filter-v.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-959"></a>

## 959. prctl-seccomp-strict.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-seccomp-strict.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-960"></a>

## 960. prctl-securebits-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-securebits-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-securebits.c:51: Usage: ../prctl-securebits-success-Xabbrev NUM_SKIP
```

</details>

<a id="on-961"></a>

## 961. prctl-securebits-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-securebits-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-securebits.c:51: Usage: ../prctl-securebits-success-Xraw NUM_SKIP
```

</details>

<a id="on-962"></a>

## 962. prctl-securebits-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-securebits-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-securebits.c:51: Usage: ../prctl-securebits-success-Xverbose NUM_SKIP
```

</details>

<a id="on-963"></a>

## 963. prctl-securebits-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-securebits-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-securebits.c:51: Usage: ../prctl-securebits-success NUM_SKIP
```

</details>

<a id="on-964"></a>

## 964. prctl-securebits.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-securebits.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-967"></a>

## 967. prctl-set-ptracer-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-969"></a>

## 969. prctl-set-ptracer-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-971"></a>

## 971. prctl-set-ptracer-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-972"></a>

## 972. prctl-set-ptracer-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-set-ptracer-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-973"></a>

## 973. prctl-set_vma.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-set_vma.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-974"></a>

## 974. prctl-sme-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-975"></a>

## 975. prctl-sme-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-976"></a>

## 976. prctl-sme-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-977"></a>

## 977. prctl-sme-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sme-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-978"></a>

## 978. prctl-sme-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sme-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-979"></a>

## 979. prctl-sme-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sme-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-980"></a>

## 980. prctl-sme-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sme-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-981"></a>

## 981. prctl-sme.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sme.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-982"></a>

## 982. prctl-spec-inject.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-spec-inject.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-spec-inject.c:89: Usage: ../prctl-spec-inject NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-983"></a>

## 983. prctl-sve-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-984"></a>

## 984. prctl-sve-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-985"></a>

## 985. prctl-sve-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-986"></a>

## 986. prctl-sve-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sve-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-987"></a>

## 987. prctl-sve-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sve-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-988"></a>

## 988. prctl-sve-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sve-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-989"></a>

## 989. prctl-sve-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-sme.c:81: Usage: ../prctl-sve-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-990"></a>

## 990. prctl-sve.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-sve.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-991"></a>

## 991. prctl-syscall-user-dispatch.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-syscall-user-dispatch.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-992"></a>

## 992. prctl-tagged-addr-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-993"></a>

## 993. prctl-tagged-addr-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-994"></a>

## 994. prctl-tagged-addr-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-995"></a>

## 995. prctl-tagged-addr-success-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-success-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-tagged-addr.c:68: Usage: ../prctl-tagged-addr-success-Xabbrev NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-996"></a>

## 996. prctl-tagged-addr-success-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-success-Xraw.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-tagged-addr.c:68: Usage: ../prctl-tagged-addr-success-Xraw NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-997"></a>

## 997. prctl-tagged-addr-success-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-success-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-tagged-addr.c:68: Usage: ../prctl-tagged-addr-success-Xverbose NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-998"></a>

## 998. prctl-tagged-addr-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr-success.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
prctl-tagged-addr.c:68: Usage: ../prctl-tagged-addr-success NUM_SKIP INJECT_RETVAL
```

</details>

<a id="on-999"></a>

## 999. prctl-tagged-addr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tagged-addr.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1000"></a>

## 1000. prctl-tid_address.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tid_address.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1001"></a>

## 1001. prctl-tsc.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-tsc.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1002"></a>

## 1002. prctl-unalign.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prctl-unalign.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1003"></a>

## 1003. pread64-pwrite64.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/pread64-pwrite64.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: Requested path "pread64-pwrite64-tmpfile" resolved into "/tmp/tester/pread64-pwrite64.dir/pread64-pwrite64-tmpfile"
```

</details>

<a id="on-1004"></a>

## 1004. preadv-pwritev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/preadv-pwritev.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 32) @0x7f2f2282cff0
```

</details>

<a id="on-1005"></a>

## 1005. preadv.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/preadv.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1006"></a>

## 1006. preadv2-pwritev2.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/preadv2-pwritev2.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (16 < 32) @0x7fc61d357ff0
```

</details>

<a id="on-1007"></a>

## 1007. printpath-umovestr-legacy.test · PASS

```sh
sh /usr/libexec/strace/tests/printpath-umovestr-legacy.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umovestr_peekdata: short read (32 < 4096) @0x7f3424118fe0: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (31 < 4096) @0x7f3424118fe1: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (30 < 4096) @0x7f3424118fe2: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (29 < 4096) @0x7f3424118fe3: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (28 < 4096) @0x7f3424118fe4: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (27 < 4096) @0x7f3424118fe5: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (26 < 4096) @0x7f3424118fe6: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (25 < 4096) @0x7f3424118fe7: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (24 < 4096) @0x7f3424118fe8: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (23 < 4096) @0x7f3424118fe9: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (22 < 4096) @0x7f3424118fea: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (21 < 4096) @0x7f3424118feb: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (20 < 4096) @0x7f3424118fec: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (19 < 4096) @0x7f3424118fed: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (18 < 4096) @0x7f3424118fee: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (17 < 4096) @0x7f3424118fef: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (16 < 4096) @0x7f3424118ff0: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (15 < 4096) @0x7f3424118ff1: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (14 < 4096) @0x7f3424118ff2: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (13 < 4096) @0x7f3424118ff3: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (12 < 4096) @0x7f3424118ff4: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (11 < 4096) @0x7f3424118ff5: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (10 < 4096) @0x7f3424118ff6: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (9 < 4096) @0x7f3424118ff7: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (8 < 4096) @0x7f3424118ff8: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (7 < 4096) @0x7f3424118ff9: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (6 < 4096) @0x7f3424118ffa: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (5 < 4096) @0x7f3424118ffb: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (4 < 4096) @0x7f3424118ffc: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (3 < 4096) @0x7f3424118ffd: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (2 < 4096) @0x7f3424118ffe: Input/output error
/usr/bin/strace: umovestr_peekdata: short read (1 < 4096) @0x7f3424118fff: Input/output error
```

</details>

<a id="on-1010"></a>

## 1010. printpath-umovestr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printpath-umovestr.gen.test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-1010.log.gz)

```text
/usr/bin/strace: umovestr: short read (4095 < 4096) @0x7f0cde14c001: Bad address
/usr/bin/strace: umovestr: short read (4094 < 4096) @0x7f0cde14c002: Bad address
/usr/bin/strace: umovestr: short read (4093 < 4096) @0x7f0cde14c003: Bad address
/usr/bin/strace: umovestr: short read (4092 < 4096) @0x7f0cde14c004: Bad address
/usr/bin/strace: umovestr: short read (4091 < 4096) @0x7f0cde14c005: Bad address
/usr/bin/strace: umovestr: short read (4090 < 4096) @0x7f0cde14c006: Bad address
/usr/bin/strace: umovestr: short read (4089 < 4096) @0x7f0cde14c007: Bad address
/usr/bin/strace: umovestr: short read (4088 < 4096) @0x7f0cde14c008: Bad address
/usr/bin/strace: umovestr: short read (4087 < 4096) @0x7f0cde14c009: Bad address
/usr/bin/strace: umovestr: short read (4086 < 4096) @0x7f0cde14c00a: Bad address
/usr/bin/strace: umovestr: short read (4085 < 4096) @0x7f0cde14c00b: Bad address
/usr/bin/strace: umovestr: short read (4084 < 4096) @0x7f0cde14c00c: Bad address
/usr/bin/strace: umovestr: short read (4083 < 4096) @0x7f0cde14c00d: Bad address
/usr/bin/strace: umovestr: short read (4082 < 4096) @0x7f0cde14c00e: Bad address
/usr/bin/strace: umovestr: short read (4081 < 4096) @0x7f0cde14c00f: Bad address
/usr/bin/strace: umovestr: short read (4080 < 4096) @0x7f0cde14c010: Bad address
/usr/bin/strace: umovestr: short read (4079 < 4096) @0x7f0cde14c011: Bad address
/usr/bin/strace: umovestr: short read (4078 < 4096) @0x7f0cde14c012: Bad address
/usr/bin/strace: umovestr: short read (4077 < 4096) @0x7f0cde14c013: Bad address
/usr/bin/strace: umovestr: short read (4076 < 4096) @0x7f0cde14c014: Bad address
/usr/bin/strace: umovestr: short read (4075 < 4096) @0x7f0cde14c015: Bad address
/usr/bin/strace: umovestr: short read (4074 < 4096) @0x7f0cde14c016: Bad address
/usr/bin/strace: umovestr: short read (4073 < 4096) @0x7f0cde14c017: Bad address
/usr/bin/strace: umovestr: short read (4072 < 4096) @0x7f0cde14c018: Bad address
/usr/bin/strace: umovestr: short read (4071 < 4096) @0x7f0cde14c019: Bad address
/usr/bin/strace: umovestr: short read (4070 < 4096) @0x7f0cde14c01a: Bad address
/usr/bin/strace: umovestr: short read (4069 < 4096) @0x7f0cde14c01b: Bad address
/usr/bin/strace: umovestr: short read (4068 < 4096) @0x7f0cde14c01c: Bad address
/usr/bin/strace: umovestr: short read (4067 < 4096) @0x7f0cde14c01d: Bad address
/usr/bin/strace: umovestr: short read (4066 < 4096) @0x7f0cde14c01e: Bad address
/usr/bin/strace: umovestr: short read (4065 < 4096) @0x7f0cde14c01f: Bad address
/usr/bin/strace: umovestr: short read (4064 < 4096) @0x7f0cde14c020: Bad address
/usr/bin/strace: umovestr: short read (4063 < 4096) @0x7f0cde14c021: Bad address
/usr/bin/strace: umovestr: short read (4062 < 4096) @0x7f0cde14c022: Bad address
/usr/bin/strace: umovestr: short read (4061 < 4096) @0x7f0cde14c023: Bad address
/usr/bin/strace: umovestr: short read (4060 < 4096) @0x7f0cde14c024: Bad address
/usr/bin/strace: umovestr: short read (4059 < 4096) @0x7f0cde14c025: Bad address
/usr/bin/strace: umovestr: short read (4058 < 4096) @0x7f0cde14c026: Bad address
/usr/bin/strace: umovestr: short read (4057 < 4096) @0x7f0cde14c027: Bad address
/usr/bin/strace: umovestr: short read (4056 < 4096) @0x7f0cde14c028: Bad address
/usr/bin/strace: umovestr: short read (4055 < 4096) @0x7f0cde14c029: Bad address

[... output omitted ...]

/usr/bin/strace: umovestr: short read (43 < 4096) @0x7f0cde14cfd5: Bad address
/usr/bin/strace: umovestr: short read (42 < 4096) @0x7f0cde14cfd6: Bad address
/usr/bin/strace: umovestr: short read (41 < 4096) @0x7f0cde14cfd7: Bad address
/usr/bin/strace: umovestr: short read (40 < 4096) @0x7f0cde14cfd8: Bad address
/usr/bin/strace: umovestr: short read (39 < 4096) @0x7f0cde14cfd9: Bad address
/usr/bin/strace: umovestr: short read (38 < 4096) @0x7f0cde14cfda: Bad address
/usr/bin/strace: umovestr: short read (37 < 4096) @0x7f0cde14cfdb: Bad address
/usr/bin/strace: umovestr: short read (36 < 4096) @0x7f0cde14cfdc: Bad address
/usr/bin/strace: umovestr: short read (35 < 4096) @0x7f0cde14cfdd: Bad address
/usr/bin/strace: umovestr: short read (34 < 4096) @0x7f0cde14cfde: Bad address
/usr/bin/strace: umovestr: short read (33 < 4096) @0x7f0cde14cfdf: Bad address
/usr/bin/strace: umovestr: short read (32 < 4096) @0x7f0cde14cfe0: Bad address
/usr/bin/strace: umovestr: short read (31 < 4096) @0x7f0cde14cfe1: Bad address
/usr/bin/strace: umovestr: short read (30 < 4096) @0x7f0cde14cfe2: Bad address
/usr/bin/strace: umovestr: short read (29 < 4096) @0x7f0cde14cfe3: Bad address
/usr/bin/strace: umovestr: short read (28 < 4096) @0x7f0cde14cfe4: Bad address
/usr/bin/strace: umovestr: short read (27 < 4096) @0x7f0cde14cfe5: Bad address
/usr/bin/strace: umovestr: short read (26 < 4096) @0x7f0cde14cfe6: Bad address
/usr/bin/strace: umovestr: short read (25 < 4096) @0x7f0cde14cfe7: Bad address
/usr/bin/strace: umovestr: short read (24 < 4096) @0x7f0cde14cfe8: Bad address
/usr/bin/strace: umovestr: short read (23 < 4096) @0x7f0cde14cfe9: Bad address
/usr/bin/strace: umovestr: short read (22 < 4096) @0x7f0cde14cfea: Bad address
/usr/bin/strace: umovestr: short read (21 < 4096) @0x7f0cde14cfeb: Bad address
/usr/bin/strace: umovestr: short read (20 < 4096) @0x7f0cde14cfec: Bad address
/usr/bin/strace: umovestr: short read (19 < 4096) @0x7f0cde14cfed: Bad address
/usr/bin/strace: umovestr: short read (18 < 4096) @0x7f0cde14cfee: Bad address
/usr/bin/strace: umovestr: short read (17 < 4096) @0x7f0cde14cfef: Bad address
/usr/bin/strace: umovestr: short read (16 < 4096) @0x7f0cde14cff0: Bad address
/usr/bin/strace: umovestr: short read (15 < 4096) @0x7f0cde14cff1: Bad address
/usr/bin/strace: umovestr: short read (14 < 4096) @0x7f0cde14cff2: Bad address
/usr/bin/strace: umovestr: short read (13 < 4096) @0x7f0cde14cff3: Bad address
/usr/bin/strace: umovestr: short read (12 < 4096) @0x7f0cde14cff4: Bad address
/usr/bin/strace: umovestr: short read (11 < 4096) @0x7f0cde14cff5: Bad address
/usr/bin/strace: umovestr: short read (10 < 4096) @0x7f0cde14cff6: Bad address
/usr/bin/strace: umovestr: short read (9 < 4096) @0x7f0cde14cff7: Bad address
/usr/bin/strace: umovestr: short read (8 < 4096) @0x7f0cde14cff8: Bad address
/usr/bin/strace: umovestr: short read (7 < 4096) @0x7f0cde14cff9: Bad address
/usr/bin/strace: umovestr: short read (6 < 4096) @0x7f0cde14cffa: Bad address
/usr/bin/strace: umovestr: short read (5 < 4096) @0x7f0cde14cffb: Bad address
/usr/bin/strace: umovestr: short read (4 < 4096) @0x7f0cde14cffc: Bad address
/usr/bin/strace: umovestr: short read (3 < 4096) @0x7f0cde14cffd: Bad address
/usr/bin/strace: umovestr: short read (2 < 4096) @0x7f0cde14cffe: Bad address
/usr/bin/strace: umovestr: short read (1 < 4096) @0x7f0cde14cfff: Bad address
```

</details>

<a id="on-1011"></a>

## 1011. printsignal-Xabbrev.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printsignal-Xabbrev.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1012"></a>

## 1012. printsignal-Xraw.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printsignal-Xraw.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1013"></a>

## 1013. printsignal-Xverbose.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printsignal-Xverbose.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1014"></a>

## 1014. printstr.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printstr.gen.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven: short read (32 < 33) @0x7f4c7c667fe0
```

</details>

<a id="on-1015"></a>

## 1015. printstrn-umoven-legacy.test · PASS

```sh
sh /usr/libexec/strace/tests/printstrn-umoven-legacy.test
```

<details>
<summary>Command output · exit 0</summary>

```text
/usr/bin/strace: umoven_peekdata: short read (1 < 2) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 3) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 4) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 5) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 6) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 7) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 8) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (1 < 9) @0x7f8d7e559fff: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 3) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 4) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 5) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 6) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 7) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 8) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 9) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (2 < 10) @0x7f8d7e559ffe: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 4) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 5) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 6) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 7) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 8) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 9) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 10) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (3 < 11) @0x7f8d7e559ffd: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 5) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 6) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 7) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 8) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 9) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 10) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 11) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (4 < 12) @0x7f8d7e559ffc: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 6) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 7) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 8) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 9) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 10) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 11) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 12) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (5 < 13) @0x7f8d7e559ffb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 7) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 8) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 9) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 10) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 11) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 12) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 13) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (6 < 14) @0x7f8d7e559ffa: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 8) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 9) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 10) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 11) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 12) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 13) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 14) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (7 < 15) @0x7f8d7e559ff9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 9) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 10) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 11) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 12) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 13) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 14) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 15) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (8 < 16) @0x7f8d7e559ff8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 10) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 11) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 12) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 13) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 14) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 15) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 16) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (9 < 17) @0x7f8d7e559ff7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 11) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 12) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 13) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 14) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 15) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 16) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 17) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (10 < 18) @0x7f8d7e559ff6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 12) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 13) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 14) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 15) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 16) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 17) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 18) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (11 < 19) @0x7f8d7e559ff5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 13) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 14) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 15) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 16) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 17) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 18) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 19) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (12 < 20) @0x7f8d7e559ff4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 14) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 15) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 16) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 17) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 18) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 19) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 20) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (13 < 21) @0x7f8d7e559ff3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 15) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 16) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 17) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 18) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 19) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 20) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 21) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (14 < 22) @0x7f8d7e559ff2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 16) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 17) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 18) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 19) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 20) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 21) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 22) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (15 < 23) @0x7f8d7e559ff1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 17) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 18) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 19) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 20) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 21) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 22) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 23) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (16 < 24) @0x7f8d7e559ff0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 18) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 19) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 20) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 21) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 22) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 23) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 24) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (17 < 25) @0x7f8d7e559fef: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 19) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 20) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 21) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 22) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 23) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 24) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 25) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (18 < 26) @0x7f8d7e559fee: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 20) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 21) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 22) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 23) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 24) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 25) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 26) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (19 < 27) @0x7f8d7e559fed: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 21) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 22) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 23) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 24) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 25) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 26) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 27) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (20 < 28) @0x7f8d7e559fec: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 22) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 23) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 24) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 25) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 26) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 27) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 28) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (21 < 29) @0x7f8d7e559feb: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 23) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 24) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 25) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 26) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 27) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 28) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 29) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (22 < 30) @0x7f8d7e559fea: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 24) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 25) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 26) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 27) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 28) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 29) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 30) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (23 < 31) @0x7f8d7e559fe9: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 25) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 26) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 27) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 28) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 29) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 30) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 31) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (24 < 32) @0x7f8d7e559fe8: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 26) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 27) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 28) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 29) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 30) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 31) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 32) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (25 < 33) @0x7f8d7e559fe7: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 27) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 28) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 29) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 30) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 31) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 32) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 33) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (26 < 33) @0x7f8d7e559fe6: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 28) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 29) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 30) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 31) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 32) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 33) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 33) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (27 < 33) @0x7f8d7e559fe5: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 29) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 30) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 31) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 32) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 33) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 33) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 33) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (28 < 33) @0x7f8d7e559fe4: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 30) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 31) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 32) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 33) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 33) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 33) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 33) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (29 < 33) @0x7f8d7e559fe3: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 31) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 32) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (30 < 33) @0x7f8d7e559fe2: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 32) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (31 < 33) @0x7f8d7e559fe1: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
/usr/bin/strace: umoven_peekdata: short read (32 < 33) @0x7f8d7e559fe0: Input/output error
```

</details>

<a id="on-1018"></a>

## 1018. printstrn-umoven.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/printstrn-umoven.gen.test
```

<details>
<summary>Command output · exit 0 · excerpt</summary>

[Full output (.gz)](../output/x86_64-on-1018.log.gz)

```text
/usr/bin/strace: umoven: short read (1 < 2) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 3) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 4) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 5) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 6) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 7) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 8) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (1 < 9) @0x7fc6f1c07fff
/usr/bin/strace: umoven: short read (2 < 3) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 4) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 5) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 6) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 7) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 8) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 9) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (2 < 10) @0x7fc6f1c07ffe
/usr/bin/strace: umoven: short read (3 < 4) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 5) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 6) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 7) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 8) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 9) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 10) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (3 < 11) @0x7fc6f1c07ffd
/usr/bin/strace: umoven: short read (4 < 5) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 6) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 7) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 8) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 9) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 10) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 11) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (4 < 12) @0x7fc6f1c07ffc
/usr/bin/strace: umoven: short read (5 < 6) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 7) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 8) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 9) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 10) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 11) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 12) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (5 < 13) @0x7fc6f1c07ffb
/usr/bin/strace: umoven: short read (6 < 7) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 8) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 9) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 10) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 11) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 12) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 13) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (6 < 14) @0x7fc6f1c07ffa
/usr/bin/strace: umoven: short read (7 < 8) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 9) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 10) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 11) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 12) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 13) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 14) @0x7fc6f1c07ff9
/usr/bin/strace: umoven: short read (7 < 15) @0x7fc6f1c07ff9

[... output omitted ...]

/usr/bin/strace: umoven: short read (4090 < 4096) @0x7fc6f1c07006
/usr/bin/strace: umoven: short read (4090 < 4097) @0x7fc6f1c07006
/usr/bin/strace: umoven: short read (4090 < 4097) @0x7fc6f1c07006
/usr/bin/strace: umoven: short read (4091 < 4092) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4093) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4094) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4095) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4096) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4097) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4097) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4091 < 4097) @0x7fc6f1c07005
/usr/bin/strace: umoven: short read (4092 < 4093) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4094) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4095) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4096) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4097) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4097) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4097) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4092 < 4097) @0x7fc6f1c07004
/usr/bin/strace: umoven: short read (4093 < 4094) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4095) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4096) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4097) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4097) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4097) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4097) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4093 < 4097) @0x7fc6f1c07003
/usr/bin/strace: umoven: short read (4094 < 4095) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4096) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4094 < 4097) @0x7fc6f1c07002
/usr/bin/strace: umoven: short read (4095 < 4096) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4095 < 4097) @0x7fc6f1c07001
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
/usr/bin/strace: umoven: short read (4096 < 4097) @0x7fc6f1c07000
```

</details>

<a id="on-1021"></a>

## 1021. prlimit64-success.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prlimit64-success.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>

<a id="on-1022"></a>

## 1022. prlimit64.gen.test · PASS

```sh
sh /usr/libexec/strace/tests/prlimit64.gen.test
```

<details>
<summary>Command output · exit 0 · no output</summary>

```text
(No output.)
```

</details>
