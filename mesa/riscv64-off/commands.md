# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.1-1.nor.it20261211off.riscv64.rpm /bundle/rpms/mesa-dril-26.3.1-1.nor.i … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [smoke-0](#step-7) | <code>python3 -c &#x27;import ctypes; ctypes.CDLL(&quot;libgbm.so.1&quot;); ctypes.CDLL(&quot;libEGL_mesa.so.0&quot;); ctypes.CDLL(&quot;/usr/lib64/libvulkan_lvp.so&quot;); print(&quot;GBM/Mesa EGL/lavapipe load OK&quot;)&#x27;</code> | 0 | <code>runtime/smoke-0.log</code> |
| [mesa-vulkan-license-header](#step-8) | <code>rpm -q --qf &#x27;%{LICENSE}
&#x27; mesa-vulkan-drivers</code> | 0 | <code>runtime/mesa-vulkan-license-header.log</code> |
| [mesa-vulkan-license-files](#step-9) | <code>rpm -qL mesa-vulkan-drivers</code> | 0 | <code>runtime/mesa-vulkan-license-files.log</code> |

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
  /bundle/rpms/libgbm-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-dril-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-drirc-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-gallium-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-gl-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch.rpm \
  /bundle/rpms/mesa-va-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.riscv64.rpm \
  /bundle/rpms/mesa-vulkan-layers-26.3.1-1.nor.it20261211off.riscv64.rpm
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  21.6 MiB/s |  43.3 MiB |  00m02s
Repositories loaded.
Package              Arch    Version                      Repository        Size
Installing:
 libgbm              riscv64 0:26.3.1-1.nor.it20261211off @commandline  17.8 KiB
 mesa-dril           riscv64 0:26.3.1-1.nor.it20261211off @commandline 118.5 KiB
 mesa-drirc          noarch  0:26.3.1-1.nor.it20261211off @commandline  82.1 KiB
[23/34] Installing libXxf86vm-0:1.1.6-7 100% | 396.6 KiB/s |  20.2 KiB |  00m00s
[24/34] Installing xcb-util-keysyms-0:0 100% | 204.4 KiB/s |  13.1 KiB |  00m00s
[25/34] Installing libpng-0:1.6.58-10.8 100% |   2.4 MiB/s | 201.4 KiB |  00m00s
[26/34] Installing libdisplay-info-0:0. 100% |   3.0 MiB/s | 269.8 KiB |  00m00s
[27/34] Installing lm_sensors-libs-0:3. 100% | 924.1 KiB/s |  81.3 KiB |  00m00s
[28/34] Installing mesa-gallium-0:26.3. 100% | 156.4 MiB/s |  39.1 MiB |  00m00s
[29/34] Installing mesa-gl-0:26.3.1-1.n 100% |   9.5 MiB/s | 729.0 KiB |  00m00s
[30/34] Installing mesa-dril-0:26.3.1-1 100% |   1.7 MiB/s | 126.0 KiB |  00m00s
[31/34] Installing mesa-va-0:26.3.1-1.n 100% |  13.9 KiB/s | 812.0   B |  00m00s
[32/34] Installing mesa-vulkan-drivers- 100% | 232.5 MiB/s |  98.8 MiB |  00m00s
[33/34] Installing mesa-vulkan-layers-0 100% |  24.9 MiB/s |   2.1 MiB |  00m00s
[34/34] Installing mesa-gl-ext-headers- 100% |   1.9 KiB/s |  21.9 KiB |  00m12s
Warning: skipped OpenPGP checks for 9 packages from repository: @commandline
Complete!
```

---

<a id="step-4"></a>

## installed-nevra

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

Key output:

```text
libgbm-26.3.1-1.nor.it20261211off.riscv64
mesa-dril-26.3.1-1.nor.it20261211off.riscv64
mesa-drirc-26.3.1-1.nor.it20261211off.noarch
mesa-gallium-26.3.1-1.nor.it20261211off.riscv64
mesa-gl-26.3.1-1.nor.it20261211off.riscv64
mesa-gl-ext-headers-26.3.1-1.nor.it20261211off.noarch
mesa-va-26.3.1-1.nor.it20261211off.riscv64
mesa-vulkan-drivers-26.3.1-1.nor.it20261211off.riscv64
mesa-vulkan-layers-26.3.1-1.nor.it20261211off.riscv64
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
mesa-gl-ext-headers 0:26.3.1-1.nor.it20261211off.noarch
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
libunwind 0:1.8.3-11.2.or.riscv64
spirv-tools 0:1.4.357.0-8.4.or.riscv64
libpng 0:1.6.58-10.8.or.riscv64
libdisplay-info 0:0.2.0-4.32.or.riscv64
lm_sensors-libs 0:3.6.0-5.41.or.riscv64
mesa-gallium 0:26.3.1-1.nor.it20261211off.riscv64
mesa-gl 0:26.3.1-1.nor.it20261211off.riscv64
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

## smoke-0

Exit: **0**. Execution UID: 2000.

```sh
python3 -c 'import ctypes; ctypes.CDLL("libgbm.so.1"); ctypes.CDLL("libEGL_mesa.so.0"); ctypes.CDLL("/usr/lib64/libvulkan_lvp.so"); print("GBM/Mesa EGL/lavapipe load OK")'
```

Key output:

```text
GBM/Mesa EGL/lavapipe load OK
```

---

<a id="step-8"></a>

## mesa-vulkan-license-header

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

Key output:

```text
MIT
```

---

<a id="step-9"></a>

## mesa-vulkan-license-files

Exit: **0**. Execution UID: 0.

```sh
rpm -qL mesa-vulkan-drivers
```

Key output:

```text

```
