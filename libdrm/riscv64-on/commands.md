# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201on.riscv64.rpm</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; libdrm</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/bin/amdgpu_stress /usr/bin/drmdevice /usr/bin/etnaviv_2d_test /usr/bin/etnaviv_bo_cache_test /usr/bin/etnaviv_cmd_stream_test /usr/bin/exynos_fimg2d_event /usr/bin/exynos_fimg2d_perf /usr/bin/exynos_fi … (full arguments below)</code> | 0 | <code>runtime/owners-000.log</code> |
| [rpm-verify](#step-8) | <code>rpm -V libdrm</code> | 0 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-9) | <code>python3 -c &#x27;import ctypes; ctypes.CDLL(&quot;libdrm.so.2&quot;); print(&quot;libdrm load OK&quot;)&#x27;</code> | 0 | <code>runtime/smoke-0.log</code> |
| [inventory-owners-000](#step-10) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/bin/amdgpu_stress /usr/bin/drmdevice /usr/bin/etnaviv_2d_test /usr/bin/etnaviv_bo_cache_test /usr/bin/etnaviv_cmd_stream_test /usr/bin/exynos_fimg2d_event /usr/bin/exynos_fimg2d_perf /usr/bin/exynos_fi … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-rpm-integrity](#step-11) | <code>rpm -V libdrm</code> | 0 | <code>runtime/inventory-rpm-integrity.log</code> |

---

<a id="step-1"></a>

## architecture

Exit: **0**. Execution UID: 0.

```sh
rpm --eval '%{_arch}'
```

Key output:

```text
riscv64
```

---

<a id="step-2"></a>

## baseline-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
npth 0:1.8-5.2.or.riscv64
libarchive 0:3.8.9-9.4.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
ncurses 0:6.5-9.5.or.riscv64
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
```

---

<a id="step-3"></a>

## install

Exit: **0**. Execution UID: 0.

```sh
dnf \
  -y \
  --setopt=install_weak_deps=False \
  --setopt=localpkg_gpgcheck=False \
  --setopt=optional_metadata_types=filelists \
  --refresh \
  install \
  /bundle/rpms/libdrm-2.4.134-3.1.nor.it20261201on.riscv64.rpm
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 MiB/s |  23.4 MiB |  00m01s
Repositories loaded.
Package             Arch    Version                        Repository        Size
Installing:
 libdrm             riscv64 0:2.4.134-3.1.nor.it20261201on @commandline 945.7 KiB
Installing dependencies:
 hwdata             noarch  0:0.407-9.11.or                Base           9.9 MiB
--------------------------------------------------------------------------------
[6/6] Total                             100% |  10.6 MiB/s |   2.4 MiB |  00m00s
Running transaction
[1/9] Verify package files              100% | 466.0   B/s |   7.0   B |  00m00s
[2/9] Prepare transaction               100% | 145.0   B/s |   7.0   B |  00m00s
[3/9] Installing libpkgconf8-0:3.0.11-9 100% |   5.1 MiB/s | 103.5 KiB |  00m00s
[4/9] Installing pkgconf-0:3.0.11-9.1.o 100% |   7.8 MiB/s | 207.5 KiB |  00m00s
[5/9] Installing pkgconf-m4-0:3.0.11-9. 100% |   1.0 MiB/s |  15.1 KiB |  00m00s
[6/9] Installing pkgconf-pkg-config-0:3 100% | 100.0 KiB/s |   2.2 KiB |  00m00s
[7/9] Installing hwdata-0:0.407-9.11.or 100% | 157.3 MiB/s |   9.9 MiB |  00m00s
[8/9] Installing libpciaccess-0:0.18-5. 100% |   1.5 MiB/s |  40.0 KiB |  00m00s
[9/9] Installing libdrm-0:2.4.134-3.1.n 100% |  10.6 KiB/s | 951.5 KiB |  01m29s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libdrm
```

Key output:

```text
libdrm-2.4.134-3.1.nor.it20261201on.riscv64
```

---

<a id="step-5"></a>

## dependency-check

Exit: **0**. Execution UID: 0.

```sh
dnf check
```

Key output:

```text

```

---

<a id="step-6"></a>

## installed-rpms

Exit: **0**. Execution UID: 0.

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Key output:

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
hwdata 0:0.407-9.11.or.noarch
libpciaccess 0:0.18-5.32.or.riscv64
ncurses 0:6.5-9.5.or.riscv64
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libselinux 0:3.10-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
```

---

<a id="step-7"></a>

## owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/bin/amdgpu_stress \
  /usr/bin/drmdevice \
  /usr/bin/etnaviv_2d_test \
  /usr/bin/etnaviv_bo_cache_test \
  /usr/bin/etnaviv_cmd_stream_test \
  /usr/bin/exynos_fimg2d_event \
  /usr/bin/exynos_fimg2d_perf \
  /usr/bin/exynos_fimg2d_test \
  /usr/bin/modeprint \
  /usr/bin/modetest \
  /usr/bin/proptest \
  /usr/bin/tegra-gr2d-fill \
  /usr/bin/tegra-openclose \
  /usr/bin/tegra-syncpt-timeout \
  /usr/bin/tegra-syncpt-wait \
  /usr/bin/tegra-vic-blit \
  /usr/bin/tegra-vic-clear \
  /usr/bin/tegra-vic-flip \
  /usr/bin/vbltest
```

Key output:

```text
libdrm
```

---

<a id="step-8"></a>

## rpm-verify

Exit: **0**. Execution UID: 0.

```sh
rpm -V libdrm
```

Key output:

```text

```

---

<a id="step-9"></a>

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libdrm.so.2"); print("libdrm load OK")'
```

Key output:

```text
libdrm load OK
```

---

<a id="step-10"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/bin/amdgpu_stress \
  /usr/bin/drmdevice \
  /usr/bin/etnaviv_2d_test \
  /usr/bin/etnaviv_bo_cache_test \
  /usr/bin/etnaviv_cmd_stream_test \
  /usr/bin/exynos_fimg2d_event \
  /usr/bin/exynos_fimg2d_perf \
  /usr/bin/exynos_fimg2d_test \
  /usr/bin/modeprint \
  /usr/bin/modetest \
  /usr/bin/proptest \
  /usr/bin/tegra-gr2d-fill \
  /usr/bin/tegra-openclose \
  /usr/bin/tegra-syncpt-timeout \
  /usr/bin/tegra-syncpt-wait \
  /usr/bin/tegra-vic-blit \
  /usr/bin/tegra-vic-clear \
  /usr/bin/tegra-vic-flip \
  /usr/bin/vbltest
```

Key output:

```text
libdrm
```

---

<a id="step-11"></a>

## inventory-rpm-integrity

Exit: **0**. Execution UID: 0.

```sh
rpm -V libdrm
```

Key output:

```text

```
