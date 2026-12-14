# Installation, file checks, smoke and fixture commands

[Profile overview](README.md) · [Installed test commands/results](tests.md) · [File inventory](files.md)

These commands were executed inside the isolated profile container. `/bundle` holds the staged matching RPMs or helpers; `/evidence` holds the captured output. Test program commands are listed separately under [test results](tests.md).

| Step | Command / parameters | Exit | Output |
|---|---|---:|---|
| [architecture](#step-1) | <code>rpm --eval &#x27;%{_arch}&#x27;</code> | 0 | <code>runtime/architecture.log</code> |
| [baseline-rpms](#step-2) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/baseline-rpms.log</code> |
| [install](#step-3) | <code>dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libgbm-26.3.1-1.nor.it20261211on.x86_64.rpm /bundle/rpms/mesa-dril-26.3.1-1.nor.it2 … (full arguments below)</code> | 0 | <code>runtime/install.log</code> |
| [installed-nevra](#step-4) | <code>rpm -q --qf &#x27;%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
&#x27; libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers</code> | 0 | <code>runtime/installed-nevra.log</code> |
| [dependency-check](#step-5) | <code>dnf check</code> | 0 | <code>runtime/dependency-check.log</code> |
| [installed-rpms](#step-6) | <code>rpm -qa --qf &#x27;%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
&#x27;</code> | 0 | <code>runtime/installed-rpms.log</code> |
| [owners-000](#step-7) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/bin/intel_gfx11_mi_builder_test /usr/bin/intel_gfx125_mi_builder_test /usr/bin/intel_gfx12_mi_builder_test /usr/bin/intel_gfx20_mi_builder_test /usr/bin/intel_gfx30_mi_builder_test /usr/bin/intel_gfx7_ … (full arguments below)</code> | 0 | <code>runtime/owners-000.log</code> |
| [rpm-verify](#step-8) | <code>rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers</code> | 0 | <code>runtime/rpm-verify.log</code> |
| [smoke-0](#step-9) | <code>python3 -c &#x27;import ctypes; ctypes.CDLL(&quot;libgbm.so.1&quot;); ctypes.CDLL(&quot;libEGL_mesa.so.0&quot;); ctypes.CDLL(&quot;/usr/lib64/libvulkan_lvp.so&quot;); print(&quot;GBM/Mesa EGL/lavapipe load OK&quot;)&#x27;</code> | 0 | <code>runtime/smoke-0.log</code> |
| [mesa-vulkan-license-header](#step-10) | <code>rpm -q --qf &#x27;%{LICENSE}
&#x27; mesa-vulkan-drivers</code> | 0 | <code>runtime/mesa-vulkan-license-header.log</code> |
| [mesa-vulkan-license-files](#step-11) | <code>rpm -qL mesa-vulkan-drivers</code> | 0 | <code>runtime/mesa-vulkan-license-files.log</code> |
| [inventory-owners-000](#step-12) | <code>rpm -qf --qf &#x27;%{NAME}
&#x27; /usr/bin/intel_gfx11_mi_builder_test /usr/bin/intel_gfx125_mi_builder_test /usr/bin/intel_gfx12_mi_builder_test /usr/bin/intel_gfx20_mi_builder_test /usr/bin/intel_gfx30_mi_builder_test /usr/bin/intel_gfx7_ … (full arguments below)</code> | 0 | <code>runtime/inventory-owners-000.log</code> |
| [inventory-rpm-integrity](#step-13) | <code>rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers</code> | 0 | <code>runtime/inventory-rpm-integrity.log</code> |

---

<a id="step-1"></a>

## architecture

Exit: **0**. Execution UID: 0.

```sh
rpm --eval '%{_arch}'
```

Key output:

```text
x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
libarchive 0:3.8.9-9.4.or.x86_64
rpm 0:6.0.1-22.1.or.x86_64
rpm-config-openruyi 0:20251216-41.1.or.noarch
libsolv 0:0.7.37-10.29.or.x86_64
python3-libs 0:3.14.9-16.1.or.x86_64
nghttp2 0:1.69.0-8.75.or.x86_64
curl 0:8.23.0-14.1.or.x86_64
zchunk 0:1.5.3-5.62.or.x86_64
librepo 0:1.21.1-7.4.or.x86_64
libdnf5 0:5.4.2.0-13.1.or.x86_64
libdnf5-cli 0:5.4.2.0-13.1.or.x86_64
dnf5 0:5.4.2.0-13.1.or.x86_64
python3 0:3.14.9-16.1.or.x86_64
openruyi-repos 0:4-6.2.or.x86_64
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
  /bundle/rpms/libgbm-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-dril-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-drirc-26.3.1-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/mesa-gallium-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-gl-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-gl-ext-headers-26.3.1-1.nor.it20261211on.noarch.rpm \
  /bundle/rpms/mesa-va-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-drivers-26.3.1-1.nor.it20261211on.x86_64.rpm \
  /bundle/rpms/mesa-vulkan-layers-26.3.1-1.nor.it20261211on.x86_64.rpm
```

Key output:

```text
Updating and loading repositories:
 openruyi Base                          100% |  13.9 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package              Arch   Version                     Repository        Size
Installing:
 libgbm              x86_64 0:26.3.1-1.nor.it20261211on @commandline  22.1 KiB
 mesa-dril           x86_64 0:26.3.1-1.nor.it20261211on @commandline 118.9 KiB
 mesa-drirc          noarch 0:26.3.1-1.nor.it20261211on @commandline  82.1 KiB
[22/33] Installing libXxf86vm-0:1.1.6-7 100% | 533.3 KiB/s |  24.5 KiB |  00m00s
[23/33] Installing xcb-util-keysyms-0:0 100% |  69.5 KiB/s |  17.4 KiB |  00m00s
[24/33] Installing libpng-0:1.6.58-10.1 100% |  19.7 MiB/s | 241.6 KiB |  00m00s
[25/33] Installing libdisplay-info-0:0. 100% |  13.6 MiB/s | 278.3 KiB |  00m00s
[26/33] Installing lm_sensors-libs-0:3. 100% |   4.4 MiB/s |  89.6 KiB |  00m00s
[27/33] Installing mesa-gallium-0:26.3. 100% | 317.2 MiB/s |  43.8 MiB |  00m00s
[28/33] Installing mesa-gl-0:26.3.1-1.n 100% |  39.5 MiB/s | 970.1 KiB |  00m00s
[29/33] Installing mesa-dril-0:26.3.1-1 100% |   3.1 MiB/s | 126.3 KiB |  00m00s
[30/33] Installing mesa-va-0:26.3.1-1.n 100% |  37.8 KiB/s | 812.0   B |  00m00s
[31/33] Installing mesa-vulkan-drivers- 100% | 308.9 MiB/s | 116.8 MiB |  00m00s
[32/33] Installing mesa-vulkan-layers-0 100% |  65.3 MiB/s |   2.3 MiB |  00m00s
[33/33] Installing mesa-gl-ext-headers- 100% |  28.8 KiB/s |  21.9 KiB |  00m01s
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
libgbm-26.3.1-1.nor.it20261211on.x86_64
mesa-dril-26.3.1-1.nor.it20261211on.x86_64
mesa-drirc-26.3.1-1.nor.it20261211on.noarch
mesa-gallium-26.3.1-1.nor.it20261211on.x86_64
mesa-gl-26.3.1-1.nor.it20261211on.x86_64
mesa-gl-ext-headers-26.3.1-1.nor.it20261211on.noarch
mesa-va-26.3.1-1.nor.it20261211on.x86_64
mesa-vulkan-drivers-26.3.1-1.nor.it20261211on.x86_64
mesa-vulkan-layers-26.3.1-1.nor.it20261211on.x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
libX11 0:1.8.13-9.6.or.x86_64
libXext 0:1.3.7-7.17.or.x86_64
libXxf86vm 0:1.1.6-7.17.or.x86_64
xcb-util-keysyms 0:0.4.1-8.24.or.x86_64
libpng 0:1.6.58-10.16.or.x86_64
libdisplay-info 0:0.2.0-4.48.or.x86_64
lm_sensors-libs 0:3.6.0-5.60.or.x86_64
mesa-gallium 0:26.3.1-1.nor.it20261211on.x86_64
mesa-gl 0:26.3.1-1.nor.it20261211on.x86_64
mesa-dril 0:26.3.1-1.nor.it20261211on.x86_64
mesa-va 0:26.3.1-1.nor.it20261211on.x86_64
mesa-vulkan-drivers 0:26.3.1-1.nor.it20261211on.x86_64
mesa-vulkan-layers 0:26.3.1-1.nor.it20261211on.x86_64
mesa-gl-ext-headers 0:26.3.1-1.nor.it20261211on.noarch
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
  /usr/bin/intel_gfx11_mi_builder_test \
  /usr/bin/intel_gfx125_mi_builder_test \
  /usr/bin/intel_gfx12_mi_builder_test \
  /usr/bin/intel_gfx20_mi_builder_test \
  /usr/bin/intel_gfx30_mi_builder_test \
  /usr/bin/intel_gfx7_mi_builder_test \
  /usr/bin/intel_gfx8_mi_builder_test \
  /usr/bin/intel_gfx9_mi_builder_test \
  /usr/bin/intel_hsw_mi_builder_test \
  /usr/share/licenses/mesa-vulkan-drivers/gtest-all.cc
```

Key output:

```text
mesa-vulkan-drivers
```

---

<a id="step-8"></a>

## rpm-verify

Exit: **0**. Execution UID: 0.

```sh
rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

Key output:

```text

```

---

<a id="step-9"></a>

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

<a id="step-10"></a>

## mesa-vulkan-license-header

Exit: **0**. Execution UID: 0.

```sh
rpm -q --qf '%{LICENSE}
' mesa-vulkan-drivers
```

Key output:

```text
MIT AND BSD-3-Clause
```

---

<a id="step-11"></a>

## mesa-vulkan-license-files

Exit: **0**. Execution UID: 0.

```sh
rpm -qL mesa-vulkan-drivers
```

Key output:

```text
/usr/share/licenses/mesa-vulkan-drivers/gtest-all.cc
```

---

<a id="step-12"></a>

## inventory-owners-000

Exit: **0**. Execution UID: 0.

```sh
rpm \
  -qf \
  --qf \
  '%{NAME}
' \
  /usr/bin/intel_gfx11_mi_builder_test \
  /usr/bin/intel_gfx125_mi_builder_test \
  /usr/bin/intel_gfx12_mi_builder_test \
  /usr/bin/intel_gfx20_mi_builder_test \
  /usr/bin/intel_gfx30_mi_builder_test \
  /usr/bin/intel_gfx7_mi_builder_test \
  /usr/bin/intel_gfx8_mi_builder_test \
  /usr/bin/intel_gfx9_mi_builder_test \
  /usr/bin/intel_hsw_mi_builder_test \
  /usr/share/licenses/mesa-vulkan-drivers/gtest-all.cc
```

Key output:

```text
mesa-vulkan-drivers
```

---

<a id="step-13"></a>

## inventory-rpm-integrity

Exit: **0**. Execution UID: 0.

```sh
rpm -V libgbm mesa-dril mesa-drirc mesa-gallium mesa-gl mesa-gl-ext-headers mesa-va mesa-vulkan-drivers mesa-vulkan-layers
```

Key output:

```text

```
