# signon — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 8 | 8 | 0 |

## Shared command environment

```json
{
  "HOME": "/tmp/tester",
  "USER": "tester",
  "LOGNAME": "tester",
  "XDG_RUNTIME_DIR": "/tmp/tester/run",
  "LANG": "C.UTF-8",
  "OMP_NUM_THREADS": "2",
  "MKL_NUM_THREADS": "2",
  "OPENBLAS_NUM_THREADS": "2",
  "CTEST_PARALLEL_LEVEL": "2"
}
```


## Build, installation and verification commands

<a id="riscv64-off"></a>

### tests OFF

<details>
<summary>Installation, payload verification, environment preparation and smoke commands</summary>

#### architecture

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```text
riscv64
```

#### baseline-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
npth 0:1.8-5.2.or.riscv64
libarchive 0:3.8.9-9.4.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
openruyi-repos 0:4-6.2.or.riscv64
curl 0:8.23.0-14.1.or.riscv64
libblkid 0:2.42.4-17.2.or.riscv64
libsmartcols 0:2.42.4-17.2.or.riscv64
libuuid 0:2.42.4-17.2.or.riscv64
gnupg 0:2.5.24-17.2.or.riscv64
libmount 0:2.42.4-17.2.or.riscv64
tzdata 0:2026f-10.1.or.riscv64
glib 0:2.87.1-17.1.or.riscv64
openssl-3 0:3.6.5-2.1.or.riscv64
zchunk 0:1.5.3-5.41.or.riscv64
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
nghttp2 0:1.69.0-8.13.or.riscv64
python-pip-wheel 0:26.2.2-11.2.or.noarch
librepo 0:1.21.1-7.4.or.riscv64
openruyi-release 0:2-11.8.or.riscv64
… 12 output lines omitted here; the complete original log is linked below …
python3 0:3.14.9-14.2.or.riscv64
rpm 0:6.0.1-20.3.or.riscv64
popt 0:1.19-5.2.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
gmp 0:6.3.0-3.36.or.riscv64
bash 0:5.3.3-9.3.or.riscv64
bzip2 0:1.0.8-3.28.or.riscv64
zstd 0:1.5.7-5.5.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
pcre2 0:10.49-15.2.or.riscv64
xz 0:5.8.4-7.3.or.riscv64
libunistring 0:1.4.2-6.9.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
systemd-libs 0:261.1-25.2.or.riscv64
sqlite 0:3.54.1-11.2.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
json-c 0:0.19-8.1.or.riscv64
libcap 0:2.76-5.29.or.riscv64
libeconf 0:0.7.8-4.40.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
p11-kit 0:0.26.5-10.7.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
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

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201off.riscv64.rpm dbus-tools
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.1 MiB/s |  23.3 MiB |  00m01s
Repositories loaded.
Package                        Arch    Version                                 Repository        Size
Upgrading:
 glibc                         riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           4.0 MiB
   replacing glibc             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           4.0 MiB
 glibc-locale-base             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           6.2 MiB
   replacing glibc-locale-base riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           6.2 MiB
 systemd-libs                  riscv64 0:262.2-29.2.or                         Base           2.1 MiB
   replacing systemd-libs      riscv64 0:261.1-25.2.or                         Base           2.0 MiB
 xz                            riscv64 0:5.8.4-7.4.or                          Base         630.8 KiB
   replacing xz                riscv64 0:5.8.4-7.3.or                          Base         630.8 KiB
 zlib-ng-compat                riscv64 0:2.3.3-10.11.or                        Base         122.4 KiB
   replacing zlib-ng-compat    riscv64 0:2.3.3-10.10.or                        Base         122.4 KiB
Installing:
 dbus-tools                    riscv64 0:1.16.2-18.1.or                        Base         312.2 KiB
 signon                        riscv64 0:8.61-3.1.nor.it20261201off            @commandline   1.1 MiB
Installing dependencies:
 at-spi2-core                  riscv64 0:2.58.2-5.13.or                        Base         984.0 KiB
 audit                         riscv64 0:4.2.1-9.2.or                          Base         923.9 KiB
 authselect                    riscv64 0:1.6.1-13.6.or                         Base         203.4 KiB
 avahi                         riscv64 0:0.9~rc5-9.2.or                        Base           1.2 MiB
 brotli                        riscv64 0:1.2.1-13.2.or                         Base         786.8 KiB
… 364 output lines omitted here; the complete original log is linked below …
>>> Failed to preset unit: Unit systemd-pcrlock@.service does not exist
>>> Failed to preset unit: Unit systemd-pcrmachine.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-initrd.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-sysinit.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase.service does not exist
>>> 
[ 98/129] Installing libusb-0:1.0.29-5. 100% |   6.4 MiB/s | 157.5 KiB |  00m00s
[ 99/129] Installing libgudev-0:238-6.2 100% |   3.4 MiB/s |  79.5 KiB |  00m00s
[100/129] Installing cmake-filesystem-0 100% | 225.9 KiB/s |   9.9 KiB |  00m00s
[101/129] Installing linux-headers-0:7. 100% |  22.4 MiB/s |   7.1 MiB |  00m00s
[102/129] Installing pkgconf-m4-0:3.0.1 100% | 757.0 KiB/s |  15.1 KiB |  00m00s
[103/129] Installing pkgconf-pkg-config 100% | 100.0 KiB/s |   2.2 KiB |  00m00s
[104/129] Installing hicolor-icon-theme 100% |   1.2 MiB/s | 195.0 KiB |  00m00s
[105/129] Installing gtk3-0:3.24.51-10. 100% |  38.0 MiB/s |  14.1 MiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.2.or.riscv64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[106/129] Installing avahi-0:0.9~rc5-9. 100% |  12.3 MiB/s |   1.2 MiB |  00m00s
[107/129] Installing cups-0:2.4.20-17.2 100% |  46.6 MiB/s |  13.0 MiB |  00m00s
[108/129] Installing xorgproto-0:2025.1 100% |  19.3 MiB/s |   1.5 MiB |  00m00s
[109/129] Installing libXau-devel-0:1.0 100% | 283.9 KiB/s |   9.4 KiB |  00m00s
[110/129] Installing libxcb-devel-0:1.1 100% |  36.0 MiB/s |   2.1 MiB |  00m00s
[111/129] Installing xcb-util-devel-0:0 100% | 501.2 KiB/s |  16.0 KiB |  00m00s
[112/129] Installing xz-devel-0:5.8.4-7 100% |   7.1 MiB/s | 248.2 KiB |  00m00s
[113/129] Installing zlib-ng-compat-dev 100% | 112.9 MiB/s |   6.1 MiB |  00m00s
[114/129] Installing libxcrypt-devel-0: 100% |   1.1 MiB/s |  35.0 KiB |  00m00s
[115/129] Installing glibc-devel-0:2.44 100% |  16.6 MiB/s |   2.8 MiB |  00m00s
[116/129] Installing libxml2-devel-0:2. 100% |  47.7 MiB/s |   2.9 MiB |  00m00s
[117/129] Installing libxkbcommon-devel 100% |  16.8 MiB/s | 395.0 KiB |  00m00s
[118/129] Installing libxkbcommon-x11-d 100% |   1.7 MiB/s |  48.1 KiB |  00m00s
[119/129] Installing libwacom-data-0:2. 100% |   8.2 MiB/s |   1.5 MiB |  00m00s
[120/129] Installing libwacom-0:2.17.0- 100% |   3.7 MiB/s |  91.4 KiB |  00m00s
[121/129] Installing libinput-0:1.32.0- 100% |  12.6 MiB/s | 631.7 KiB |  00m00s
[122/129] Installing qt6-qtbase-gui-0:6 100% | 110.9 MiB/s |  23.5 MiB |  00m00s
[123/129] Installing signon-0:8.61-3.1. 100% |  30.0 MiB/s |   1.1 MiB |  00m00s
[124/129] Upgrading glibc-locale-base-0 100% |  17.3 MiB/s |   6.2 MiB |  00m00s
[125/129] Removing systemd-libs-0:261.1 100% | 842.0   B/s |  16.0   B |  00m00s
[126/129] Removing xz-0:5.8.4-7.3.or.ri 100% |   3.5 KiB/s |  82.0   B |  00m00s
[127/129] Removing zlib-ng-compat-0:2.3 100% | 625.0   B/s |  10.0   B |  00m00s
[128/129] Removing glibc-locale-base-0: 100% |   2.9 KiB/s |  44.0   B |  00m00s
[129/129] Removing glibc-0:2.44+git2026 100% |   4.0   B/s | 125.0   B |  00m28s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus-tools
```

Exit: 0.

```text
dbus-tools-1.16.2-18.1.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon
```

Exit: 0.

```text
signon-8.61-3.1.nor.it20261201off.riscv64
```

#### dependency-check

```sh
dnf check
```

Exit: 0.

```text

```

#### installed-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
python-unversioned-command 0:3.14.9-14.2.or.noarch
gpgme 0:2.3.1-8.1.or.riscv64
openssl 0:4.1.0-22.1.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
libtiff 0:4.7.0-6.11.or.riscv64
libglvnd-egl 0:1.7.0-9.2.or.riscv64
libXtst 0:1.2.5-5.4.or.riscv64
libXrandr 0:1.5.4-3.22.or.riscv64
libXft 0:2.3.8-3.30.or.riscv64
libXinerama 0:1.1.6-8.7.or.riscv64
libXcomposite 0:0.4.7-5.10.or.riscv64
xcb-util-keysyms 0:0.4.1-8.17.or.riscv64
xcb-util-wm 0:0.4.2-3.22.or.riscv64
libSM 0:1.2.6-5.4.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
gawk 0:5.4.0-7.9.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
dbus-broker 0:37-7.2.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
systemd 0:262.2-29.2.or.riscv64
dbus 0:1.16.2-18.1.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
at-spi2-core 0:2.58.2-5.13.or.riscv64
… 129 output lines omitted here; the complete original log is linked below …
libglvnd 0:1.7.0-9.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
json-glib 0:1.10.8-11.12.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
libdatrie 0:0.2.13-3.17.or.riscv64
libthai 0:0.1.29-6.9.or.riscv64
pango 0:1.57.0-6.17.or.riscv64
libpkgconf8 0:3.0.11-9.1.or.riscv64
pkgconf 0:3.0.11-9.1.or.riscv64
gzip 0:1.14-4.25.or.riscv64
cracklib 0:2.10.3-5.2.or.riscv64
pam 0:1.7.1-11.12.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
kbd 0:2.9.0-8.11.or.riscv64
systemd-udev 0:262.2-29.2.or.riscv64
libusb 0:1.0.29-5.2.or.riscv64
libgudev 0:238-6.2.or.riscv64
cmake-filesystem 0:4.4.5-19.3.or.riscv64
linux-headers 0:7.3.5-14.2.or.riscv64
pkgconf-m4 0:3.0.11-9.1.or.noarch
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
hicolor-icon-theme 0:0.18-5.2.or.noarch
gtk3 0:3.24.51-10.13.or.riscv64
avahi 0:0.9~rc5-9.2.or.riscv64
cups 0:2.4.20-17.2.or.riscv64
xorgproto 0:2025.1-7.4.or.noarch
libXau-devel 0:1.0.12-8.4.or.riscv64
libxcb-devel 0:1.17.0-6.13.or.riscv64
xcb-util-devel 0:0.4.1-5.18.or.riscv64
xz-devel 0:5.8.4-7.4.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.11.or.riscv64
libxcrypt-devel 0:4.5.2-7.11.or.riscv64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libxml2-devel 0:2.14.5-8.14.or.riscv64
libxkbcommon-devel 0:1.13.0-5.37.or.riscv64
libxkbcommon-x11-devel 0:1.13.0-5.37.or.riscv64
libwacom-data 0:2.17.0-7.16.or.noarch
libwacom 0:2.17.0-7.16.or.riscv64
qt6-qtbase-gui 0:6.12.1-14.1.or.riscv64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

Exit: 0.

```text
signon Qt6 library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/signon/riscv64/manifest.json).

<a id="riscv64-on"></a>

### tests ON

<details>
<summary>Installation, payload verification, environment preparation and smoke commands</summary>

#### architecture

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```text
riscv64
```

#### baseline-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
libstdc++ 0:16.2.0-16.6.or.riscv64
bzip2 0:1.0.8-3.33.or.riscv64
zstd 0:1.5.7-5.7.or.riscv64
npth 0:1.8-5.2.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
publicsuffix-list 0:20260701-6.9.or.riscv64
openruyi-repos 0:4-6.2.or.riscv64
… 12 output lines omitted here; the complete original log is linked below …
ca-certificates-mozilla 0:2.92-6.5.or.riscv64
libdnf5 0:5.4.2.0-13.1.or.riscv64
dnf5 0:5.4.2.0-13.1.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
libgomp 0:16.2.0-16.6.or.riscv64
systemd-libs 0:262.2-29.2.or.riscv64
expat 0:2.11.0-16.1.or.riscv64
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
zlib-ng-compat 0:2.3.3-10.11.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
libffi 0:3.8.0-8.3.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.14.9-16.5.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
python3 0:3.14.9-16.5.or.riscv64
libcap 0:2.78-9.1.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201on.riscv64.rpm /bundle/rpms/signon-devel-8.61-3.1.nor.it20261201on.riscv64.rpm dbus-tools gcc-c++ make qt6-qtbase-devel pkgconf-pkg-config
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.5 MiB/s |  23.5 MiB |  00m01s
Repositories loaded.
Package                       Arch    Version                                 Repository        Size
Installing:
 dbus-tools                   riscv64 0:1.16.2-18.1.or                        Base         312.2 KiB
 gcc-c++                      riscv64 0:16-11.3.or                            Base          34.0   B
 make                         riscv64 0:4.4.1-3.36.or                         Base         582.2 KiB
 pkgconf-pkg-config           riscv64 0:3.0.11-9.1.or                         Base           1.3 KiB
 qt6-qtbase-devel             riscv64 0:6.12.1-14.1.or                        Base          24.4 MiB
 signon                       riscv64 0:8.61-3.1.nor.it20261201on             @commandline   1.7 MiB
 signon-devel                 riscv64 0:8.61-3.1.nor.it20261201on             @commandline   3.0 MiB
Installing dependencies:
 at-spi2-core                 riscv64 0:2.58.2-5.13.or                        Base         984.0 KiB
 audit                        riscv64 0:4.2.1-9.2.or                          Base         923.9 KiB
 authselect                   riscv64 0:1.6.1-13.6.or                         Base         203.4 KiB
 avahi                        riscv64 0:0.9~rc5-9.2.or                        Base           1.2 MiB
 binutils                     riscv64 0:2.46.0-14.18.or                       Base          13.2 MiB
 brotli                       riscv64 0:1.2.1-13.2.or                         Base         786.8 KiB
 cairo                        riscv64 0:1.18.4-3.42.or                        Base           1.6 MiB
 cairo-gobject                riscv64 0:1.18.4-3.42.or                        Base          37.7 KiB
 cmake                        riscv64 0:4.4.5-19.3.or                         Base          57.8 MiB
 cmake-data                   noarch  0:4.4.5-19.3.or                         Base           9.9 MiB
 cmake-filesystem             riscv64 0:4.4.5-19.3.or                         Base           0.0   B
… 437 output lines omitted here; the complete original log is linked below …
[116/153] Installing liblsan-0:16.2.0-1 100% |  26.3 MiB/s | 457.9 KiB |  00m00s
[117/153] Installing libitm-0:16.2.0-16 100% |   4.9 MiB/s |  91.1 KiB |  00m00s
[118/153] Installing libatomic-0:16.2.0 100% |   1.1 MiB/s |  26.8 KiB |  00m00s
[119/153] Installing libasan-0:16.2.0-1 100% |  48.1 MiB/s |   1.6 MiB |  00m00s
[120/153] Installing libpkgconf8-0:3.0. 100% |   5.6 MiB/s | 103.5 KiB |  00m00s
[121/153] Installing pkgconf-0:3.0.11-9 100% |   6.8 MiB/s | 207.5 KiB |  00m00s
[122/153] Installing vulkan-loader-0:1. 100% |  30.7 MiB/s | 598.1 KiB |  00m00s
[123/153] Installing pkgconf-m4-0:3.0.1 100% |   1.1 MiB/s |  15.1 KiB |  00m00s
[124/153] Installing pkgconf-pkg-config 100% |  84.6 KiB/s |   2.2 KiB |  00m00s
[125/153] Installing xorgproto-0:2025.1 100% |  20.3 MiB/s |   1.5 MiB |  00m00s
[126/153] Installing libXau-devel-0:1.0 100% | 624.5 KiB/s |   9.4 KiB |  00m00s
[127/153] Installing libxcb-devel-0:1.1 100% |  52.6 MiB/s |   2.1 MiB |  00m00s
[128/153] Installing libX11-devel-0:1.8 100% | 236.0 MiB/s |  89.9 MiB |  00m00s
[129/153] Installing xcb-util-devel-0:0 100% | 729.0 KiB/s |  16.0 KiB |  00m00s
[130/153] Installing vulkan-loader-deve 100% | 507.2 KiB/s |   9.1 KiB |  00m00s
[131/153] Installing libglvnd-core-deve 100% |   1.8 MiB/s |  41.1 KiB |  00m00s
[132/153] Installing libglvnd-devel-0:1 100% |  78.5 MiB/s |   2.1 MiB |  00m00s
[133/153] Installing xz-devel-0:5.8.4-7 100% |  11.0 MiB/s | 248.2 KiB |  00m00s
[134/153] Installing zlib-ng-compat-dev 100% | 148.7 MiB/s |   6.1 MiB |  00m00s
[135/153] Installing hicolor-icon-theme 100% |   1.0 MiB/s | 195.0 KiB |  00m00s
[136/153] Installing gtk3-0:3.24.51-10. 100% |  57.6 MiB/s |  14.1 MiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.2.or.riscv64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.2.or.riscv64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[137/153] Installing avahi-0:0.9~rc5-9. 100% |  14.8 MiB/s |   1.2 MiB |  00m00s
[138/153] Installing cups-0:2.4.20-17.2 100% |  50.8 MiB/s |  13.0 MiB |  00m00s
[139/153] Installing libxcrypt-devel-0: 100% |   1.9 MiB/s |  35.0 KiB |  00m00s
[140/153] Installing glibc-devel-0:2.44 100% |  20.9 MiB/s |   2.8 MiB |  00m00s
[141/153] Installing gcc16-0:16.2.0-16. 100% | 202.3 MiB/s | 351.9 MiB |  00m02s
[142/153] Installing gcc-0:16-11.3.or.r 100% |  58.4 KiB/s |   2.6 KiB |  00m00s
[143/153] Installing libstdc++-devel-gc 100% | 160.8 MiB/s | 232.6 MiB |  00m01s
[144/153] Installing gcc16-c++-0:16.2.0 100% |  91.7 MiB/s |  68.0 MiB |  00m01s
[145/153] Installing libxml2-devel-0:2. 100% |   5.5 MiB/s |   2.9 MiB |  00m01s
[146/153] Installing libxkbcommon-devel 100% | 655.1 KiB/s | 395.0 KiB |  00m01s
[147/153] Installing libxkbcommon-x11-d 100% | 136.2 KiB/s |  48.1 KiB |  00m00s
[148/153] Installing qt6-qtbase-gui-0:6 100% |   8.4 MiB/s |  23.5 MiB |  00m03s
[149/153] Installing qt6-qtbase-devel-0 100% |  13.8 MiB/s |  25.1 MiB |  00m02s
[150/153] Installing signon-0:8.61-3.1. 100% |   2.1 MiB/s |   1.7 MiB |  00m01s
[151/153] Installing signon-devel-0:8.6 100% |   3.2 MiB/s |   3.1 MiB |  00m01s
[152/153] Installing gcc-c++-0:16-11.3. 100% |   3.5 KiB/s | 692.0   B |  00m00s
[153/153] Installing make-0:4.4.1-3.36. 100% |  19.0 KiB/s | 584.8 KiB |  00m31s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus-tools gcc-c++ make qt6-qtbase-devel pkgconf-pkg-config
```

Exit: 0.

```text
dbus-tools-1.16.2-18.1.or.riscv64
gcc-c++-16-11.3.or.riscv64
make-4.4.1-3.36.or.riscv64
qt6-qtbase-devel-6.12.1-14.1.or.riscv64
pkgconf-pkg-config-3.0.11-9.1.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon signon-devel
```

Exit: 0.

```text
signon-8.61-3.1.nor.it20261201on.riscv64
signon-devel-8.61-3.1.nor.it20261201on.riscv64
```

#### dependency-check

```sh
dnf check
```

Exit: 0.

```text

```

#### installed-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
libxkbcommon-x11 0:1.13.0-5.37.or.riscv64
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
python-unversioned-command 0:3.14.9-16.5.or.noarch
gmp 0:6.3.0-3.37.or.riscv64
openssl-3 0:3.6.5-2.3.or.riscv64
glibc-locale-base 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
json-c 0:0.19-8.5.or.riscv64
libgpg-error 0:1.61-6.3.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
libunistring 0:1.4.2-6.10.or.riscv64
setup 0:2.15-11.23.or.noarch
authselect 0:1.6.1-13.6.or.riscv64
libtiff 0:4.7.0-6.11.or.riscv64
binutils 0:2.46.0-14.18.or.riscv64
qt6-macros 0:20251130-3.22.or.riscv64
vulkan-headers 0:1.4.357.0-5.3.or.riscv64
… 163 output lines omitted here; the complete original log is linked below …
duktape 0:2.7.0-6.4.or.riscv64
libproxy 0:0.5.12-7.17.or.riscv64
lmdb-libs 0:0.9.36-12.5.or.riscv64
libcom_err 0:1.47.4-9.17.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
qt6-qtbase 0:6.12.1-14.1.or.riscv64
libsoup 0:3.7.1-9.13.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
libubsan 0:16.2.0-16.6.or.riscv64
libtsan 0:16.2.0-16.6.or.riscv64
liblsan 0:16.2.0-16.6.or.riscv64
libitm 0:16.2.0-16.6.or.riscv64
libatomic 0:16.2.0-16.6.or.riscv64
libasan 0:16.2.0-16.6.or.riscv64
libpkgconf8 0:3.0.11-9.1.or.riscv64
pkgconf 0:3.0.11-9.1.or.riscv64
vulkan-loader 0:1.4.357.0-6.3.or.riscv64
pkgconf-m4 0:3.0.11-9.1.or.noarch
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
xorgproto 0:2025.1-7.4.or.noarch
libXau-devel 0:1.0.12-8.4.or.riscv64
libxcb-devel 0:1.17.0-6.13.or.riscv64
libX11-devel 0:1.8.13-9.5.or.riscv64
xcb-util-devel 0:0.4.1-5.18.or.riscv64
vulkan-loader-devel 0:1.4.357.0-6.3.or.riscv64
libglvnd-core-devel 0:1.7.0-9.2.or.riscv64
libglvnd-devel 0:1.7.0-9.2.or.riscv64
xz-devel 0:5.8.4-7.4.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.11.or.riscv64
hicolor-icon-theme 0:0.18-5.2.or.noarch
gtk3 0:3.24.51-10.13.or.riscv64
avahi 0:0.9~rc5-9.2.or.riscv64
cups 0:2.4.20-17.2.or.riscv64
libxcrypt-devel 0:4.5.2-7.11.or.riscv64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
gcc16 0:16.2.0-16.6.or.riscv64
gcc 0:16-11.3.or.riscv64
libstdc++-devel-gcc16 0:16.2.0-16.6.or.riscv64
gcc16-c++ 0:16.2.0-16.6.or.riscv64
libxml2-devel 0:2.14.5-8.14.or.riscv64
libxkbcommon-devel 0:1.13.0-5.37.or.riscv64
libxkbcommon-x11-devel 0:1.13.0-5.37.or.riscv64
qt6-qtbase-gui 0:6.12.1-14.1.or.riscv64
qt6-qtbase-devel 0:6.12.1-14.1.or.riscv64
signon 0:8.61-3.1.nor.it20261201on.riscv64
signon-devel 0:8.61-3.1.nor.it20261201on.riscv64
make 0:4.4.1-3.36.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/signon/libsignon-mock-ac.so /usr/lib64/signon/libsignon-qt-tests /usr/lib64/signon/signon-passwordplugin-tests /usr/lib64/signon/tst_access_control /usr/lib64/signon/tst_access_control_manager /usr/lib64/signon/tst_access_control_manager_helper /usr/lib64/signon/tst_database /usr/lib64/signon/tst_pluginproxy /usr/lib64/signon/tst_timeouts
```

Exit: 0.

```text
signon
signon
signon
signon
signon
signon
signon
signon
signon
```

#### rpm-verify

```sh
rpm -V signon signon-devel
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libsignon-qt6.so.1"); print("signon Qt6 library load OK")'
```

Exit: 0.

```text
signon Qt6 library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/signon/libsignon-mock-ac.so /usr/lib64/signon/libsignon-qt-tests /usr/lib64/signon/libssotest2plugin.so /usr/lib64/signon/libssotestplugin.so /usr/lib64/signon/signon-passwordplugin-tests /usr/lib64/signon/tst_access_control /usr/lib64/signon/tst_access_control_manager /usr/lib64/signon/tst_access_control_manager_helper /usr/lib64/signon/tst_database /usr/lib64/signon/tst_pluginproxy /usr/lib64/signon/tst_timeouts
```

Exit: 0.

```text
signon
signon
signon
signon
signon
signon
signon
signon
signon
signon
signon
```

#### inventory-rpm-integrity

```sh
rpm -V signon signon-devel
```

Exit: 0.

```text

```

#### signon-upstream-helpers

```sh
python3 /tmp/signon-source-fixture/prepare-in-container.py /tmp/signon-source-fixture /evidence/signon-fixture-build
```

Exit: 0.

```text
{"phases": [{"phase": "qmake-tool-version", "command": ["/usr/lib64/qt6/bin/qmake", "-query", "QT_VERSION"], "exit_code": 0, "log": "qmake-tool-version.log"}, {"phase": "identity-tool-qmake", "command": ["/usr/lib64/qt6/bin/qmake", "-o", "/evidence/signon-fixture-build/identity-tool/Makefile", "/evidence/signon-fixture-build/identity-tool/identity-tool.pro"], "exit_code": 0, "log": "identity-tool-qmake.log"}, {"phase": "identity-tool-make", "command": ["make", "-C", "/evidence/signon-fixture-build/identity-tool", "-j2"], "exit_code": 0, "log": "identity-tool-make.log"}, {"phase": "identity-ac-helper-qmake", "command": ["/usr/lib64/qt6/bin/qmake", "-o", "/evidence/signon-fixture-build/identity-ac-helper/Makefile", "/evidence/signon-fixture-build/identity-ac-helper/identity-ac-helper.pro"], "exit_code": 0, "log": "identity-ac-helper-qmake.log"}, {"phase": "identity-ac-helper-make", "command": ["make", "-C", "/evidence/signon-fixture-build/identity-ac-helper", "-j2"], "exit_code": 0, "log": "identity-ac-helper-make.log"}], "fixture_source": "3dd57c25e1bf1583b2cb857f96831e38e73d40264ff66ca43e63bb7233f76828", "installed_test_or_plugin_modified": false, "qmake_executable": "/usr/lib64/qt6/bin/qmake", "qmake_QT_VERSION": "6.12.1", "status": "PASS", "helper_directory": "/tmp/signon-test-fixture", "SSO_CONFIG_FILE_DIR": "/tmp/signon-test-fixture/config", "SSO_EXTENSIONS_DIR": "/tmp/signon-test-fixture/extensions", "SSO_PLUGINS_DIR": "/usr/lib64/signon", "embedded_identity_ac_helper": "/home/abuild/rpmbuild/BUILD/signon-8.61-build/signon-8.61/tests/signond-tests/mock-ac-plugin/identity-ac-helper", "compiled_helpers": [{"path": "/tmp/signon-test-fixture/identity-tool", "sha256": "a97011e74a0f890bf570b68cd5c4bb6e92ad4cd44ce15048930c8f9359959817"}, {"path": "/tmp/signon-test-fixture/identity-ac-helper", "sha256": "9f530a895ba774b5d7afaf4cc80c90782ac330af9a76a05149a356d14e1094ea"}], "plugin_sha256_before": "7e4c285e9ae89c7dc3178ea317370a6d2e0e96d5be5d0796ad7a392f60446634", "plugin_sha256_after": "7e4c285e9ae89c7dc3178ea317370a6d2e0e96d5be5d0796ad7a392f60446634"}
```

#### entry-00000

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/libsignon-qt-tests
```

Exit: 0.

```text
********* Start testing of SsoTestClient *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
PASS   : SsoTestClient::initTestCase()
QDEBUG : SsoTestClient::queryIdentities() 



 ----------------- queryIdentities ----------------


QDEBUG : SsoTestClient::queryIdentities() Reply from SIGNON DAEMON--------------------------------- identities
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 1  username:  "TEST_USERNAME_0"  caption:  "TEST_CAPTION_0"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 2  username:  "TEST_USERNAME_1"  caption:  "TEST_CAPTION_1"  methods:
… 48 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::queryMechanisms()
SKIP   : SsoTestClient::clear() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(1514)]
… 179 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::signOut()
SKIP   : SsoTestClient::remove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(402)]
… 13 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::sessionTest()
SKIP   : SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(628)]
SKIP   : SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(498)]
… 63 output lines omitted here; the complete original log is linked below …
PASS   : TestAuthSession::process_after_timeout()
QWARN  : TestAuthSession::cancel_immediately() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_immediately()
PASS   : TestAuthSession::cancel_with_delay()
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_without_process()
SKIP   : TestAuthSession::handle_destroyed_signal() testing in sb
   Loc: [testauthsession.cpp(712)]
QWARN  : TestAuthSession::multi_thread_test() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::multi_thread_test()
QWARN  : TestAuthSession::processUi_with_existing_identity() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"
PASS   : TestAuthSession::processUi_with_existing_identity()
QWARN  : TestAuthSession::processUi_and_cancel() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_and_cancel() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_and_cancel() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"
PASS   : TestAuthSession::processUi_and_cancel()
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"
PASS   : TestAuthSession::windowId()
PASS   : TestAuthSession::cancel()
QDEBUG : TestAuthSession::cleanupTestCase() BYE!
PASS   : TestAuthSession::cleanupTestCase()
Totals: 21 passed, 0 failed, 1 skipped, 0 blacklisted, 43468ms
********* Finished testing of TestAuthSession *********
```

#### entry-00001

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/signon-passwordplugin-tests
```

Exit: 0.

```text
********* Start testing of PasswordPluginTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : PasswordPluginTest::initTestCase() 



 ----------------- initTestCase ----------------


QDEBUG : PasswordPluginTest::initTestCase() 

 ----------------- initTestCase DONE ----------------


PASS   : PasswordPluginTest::initTestCase()
QDEBUG : PasswordPluginTest::testPlugin() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPlugin() 



 ----------------- testPlugin ----------------


QDEBUG : PasswordPluginTest::testPlugin() Checking plugin integrity.
… 84 output lines omitted here; the complete original log is linked below …


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 311 :  ""
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 313 :  "userActionFinished error: 1"
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() 

 ----------------- testPluginUserActionFinished DONE ----------------


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginUserActionFinished()
QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginRefresh() 



 ----------------- testPluginRefresh ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() got ui request
QDEBUG : PasswordPluginTest::testPluginRefresh() 

 ----------------- testPluginRefresh DONE ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginRefresh()
QDEBUG : PasswordPluginTest::cleanupTestCase() 



 ----------------- cleanupTestCase ----------------


QDEBUG : PasswordPluginTest::cleanupTestCase() 

 ----------------- cleanupTestCase DONE ----------------


PASS   : PasswordPluginTest::cleanupTestCase()
Totals: 9 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
********* Finished testing of PasswordPluginTest *********
```

#### entry-00002

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR=/tmp/signon-test-fixture/extensions SSO_CONFIG_FILE_DIR=/tmp/signon-test-fixture/config SSO_PLUGINS_DIR=/usr/lib64/signon
cd /tmp/signon-test-fixture
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control
```

Exit: 0.

```text
********* Start testing of SignOnTests::AccessControlTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : SignOnTests::AccessControlTest::initTestCase()
QDEBUG : SignOnTests::AccessControlTest::testOwner() Owner: "/usr/lib64/signon/tst_access_control"
PASS   : SignOnTests::AccessControlTest::testOwner()
QDEBUG : SignOnTests::AccessControlTest::testAccessDenied() Identity was created: 2
PASS   : SignOnTests::AccessControlTest::testAccessDenied()
QDEBUG : SignOnTests::AccessControlTest::testAccessDeniedSession() Identity was created: 3
PASS   : SignOnTests::AccessControlTest::testAccessDeniedSession()
QDEBUG : SignOnTests::AccessControlTest::testAccessAllowed() Identity was created: 4
PASS   : SignOnTests::AccessControlTest::testAccessAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowed() Identity was created: 5
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowedSession() Identity was created: 6
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowedSession()
PASS   : SignOnTests::AccessControlTest::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 10365ms
********* Finished testing of SignOnTests::AccessControlTest *********
```

#### entry-00003

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager
```

Exit: 0.

```text
********* Start testing of AccessControlManagerTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerTest::initTestCase()
PASS   : AccessControlManagerTest::test_abstract()
PASS   : AccessControlManagerTest::test_abstractRequest()
PASS   : AccessControlManagerTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 11ms
********* Finished testing of AccessControlManagerTest *********
```

#### entry-00004

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager_helper
```

Exit: 0.

```text
********* Start testing of AccessControlManagerHelperTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerHelperTest::initTestCase()
PASS   : AccessControlManagerHelperTest::testOwnership(DB error)
PASS   : AccessControlManagerHelperTest::testOwnership(empty)
PASS   : AccessControlManagerHelperTest::testOwnership(is only owner)
PASS   : AccessControlManagerHelperTest::testOwnership(is co-owner)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(DB error)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL empty)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, not in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL=*)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*)
PASS   : AccessControlManagerHelperTest::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 1ms
********* Finished testing of AccessControlManagerHelperTest *********
```

#### entry-00005

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_database
```

Exit: 0.

```text
********* Start testing of TestDatabase *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDatabase::initTestCase()
PASS   : TestDatabase::createTableStructureTest()
PASS   : TestDatabase::queryListTest()
QDEBUG : TestDatabase::insertMethodsTest() QList("Test", "Test2")
QDEBUG : TestDatabase::insertMethodsTest() QList("M1", "M2")
PASS   : TestDatabase::insertMethodsTest()
PASS   : TestDatabase::methodsTest()
PASS   : TestDatabase::checkPasswordTest()
QDEBUG : TestDatabase::credentialsTest() 3 "Caption"
QDEBUG : TestDatabase::credentialsTest() 4 "Caption"
PASS   : TestDatabase::credentialsTest()
PASS   : TestDatabase::insertCredentialsTest()
PASS   : TestDatabase::updateCredentialsTest()
PASS   : TestDatabase::removeCredentialsTest()
PASS   : TestDatabase::clearTest()
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(QString, "tokenval")))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QCRITICAL: TestDatabase::dataTest() ../../src/signond/default-secrets-storage.cpp 210 storeData storing data max size exceeded
PASS   : TestDatabase::dataTest()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
PASS   : TestDatabase::referenceTest()
PASS   : TestDatabase::cacheTest()
QDEBUG : TestDatabase::accessControlListTest() QList("AID::12345678", "AID::87654321", "test::property")
PASS   : TestDatabase::accessControlListTest()
PASS   : TestDatabase::credentialsOwnerSecurityTokenTest()
PASS   : TestDatabase::cleanupTestCase()
Totals: 17 passed, 0 failed, 0 skipped, 0 blacklisted, 951ms
********* Finished testing of TestDatabase *********
```

#### entry-00006

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_pluginproxy
```

Exit: 0.

```text
********* Start testing of TestPluginProxy *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPluginProxy::initTestCase()
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  1  :  QProcess::NormalExit
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 156 createNewPluginProxy The process cannot load plugin
PASS   : TestPluginProxy::create_nonexisting()
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 498 queryMechanisms
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 521 queryMechanisms QList("mech1", "mech2", "mech3", "BLOB")
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 174 createNewPluginProxy The process is started
PASS   : TestPluginProxy::create_dummy()
PASS   : TestPluginProxy::type_for_dummy()
PASS   : TestPluginProxy::mechanisms_for_dummy()
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
… 80 output lines omitted here; the complete original log is linked below …
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 329 onReadStandardOutput PROXY EXPECTED DATA SIZE: 40
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 367 handlePluginResponse PLUGIN_RESPONSE_UI
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 396 handlePluginResponse open ui
PASS   : TestPluginProxy::processUi_for_dummy()
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() 301   "The given mechanism is unavailable"
PASS   : TestPluginProxy::process_wrong_mech_for_dummy()
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 236 cancel
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() 311
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() "The operation is canceled"
PASS   : TestPluginProxy::process_and_cancel_for_dummy()
SKIP   : TestPluginProxy::wrong_user_for_dummy() This test need to be run as root
   Loc: [testpluginproxy.cpp(300)]
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 243 stop
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  0  :  QProcess::NormalExit
PASS   : TestPluginProxy::cleanupTestCase()
Totals: 10 passed, 0 failed, 1 skipped, 0 blacklisted, 3219ms
********* Finished testing of TestPluginProxy *********
```

#### entry-00007

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_timeouts
```

Exit: 0.

```text
********* Start testing of TimeoutsTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TimeoutsTest::initTestCase()
QDEBUG : TimeoutsTest::identityTimeout() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_0"
PASS   : TimeoutsTest::identityTimeout()
QWARN  : TimeoutsTest::identityRegisterTwice() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
PASS   : TimeoutsTest::identityRegisterTwice()
PASS   : TimeoutsTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12258ms
********* Finished testing of TimeoutsTest *********
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/signon/riscv64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/lib64/signon/libsignon-qt-tests — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/libsignon-qt-tests
```

Exit: 0.

**Output:**

```text
********* Start testing of SsoTestClient *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- cleared
QWARN  : SsoTestClient::initTestCase() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
QDEBUG : SsoTestClient::initTestCase() Reply from SIGNON DAEMON--------------------------------- credentialsStored
PASS   : SsoTestClient::initTestCase()
QDEBUG : SsoTestClient::queryIdentities() 



 ----------------- queryIdentities ----------------


QDEBUG : SsoTestClient::queryIdentities() Reply from SIGNON DAEMON--------------------------------- identities
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 1  username:  "TEST_USERNAME_0"  caption:  "TEST_CAPTION_0"  methods:
QDEBUG : SsoTestClient::queryIdentities() std::pair("method1", QList("mech1", "mech2"))
QDEBUG : SsoTestClient::queryIdentities() std::pair("method2", QList("mech1", "mech2", "mech3"))
QDEBUG : SsoTestClient::queryIdentities() Identity record:  id: 2  username:  "TEST_USERNAME_1"  caption:  "TEST_CAPTION_1"  methods:
… 48 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::queryMechanisms()
SKIP   : SsoTestClient::clear() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(1514)]
… 179 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::signOut()
SKIP   : SsoTestClient::remove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(402)]
… 13 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::sessionTest()
SKIP   : SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(628)]
SKIP   : SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(498)]
… 63 output lines omitted here; the complete original log is linked below …
PASS   : TestAuthSession::process_after_timeout()
QWARN  : TestAuthSession::cancel_immediately() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_immediately()
PASS   : TestAuthSession::cancel_with_delay()
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::cancel_without_process() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::cancel_without_process()
SKIP   : TestAuthSession::handle_destroyed_signal() testing in sb
   Loc: [testauthsession.cpp(712)]
QWARN  : TestAuthSession::multi_thread_test() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthService" to "destroyed(QObject*)" : Pointers are not supported: QObject*
PASS   : TestAuthSession::multi_thread_test()
QWARN  : TestAuthSession::processUi_with_existing_identity() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 161))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"
PASS   : TestAuthSession::processUi_with_existing_identity()
QWARN  : TestAuthSession::processUi_and_cancel() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_and_cancel() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_and_cancel() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"
PASS   : TestAuthSession::processUi_and_cancel()
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 161))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"
PASS   : TestAuthSession::windowId()
PASS   : TestAuthSession::cancel()
QDEBUG : TestAuthSession::cleanupTestCase() BYE!
PASS   : TestAuthSession::cleanupTestCase()
Totals: 21 passed, 0 failed, 1 skipped, 0 blacklisted, 43468ms
********* Finished testing of TestAuthSession *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/signon-passwordplugin-tests — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/signon-passwordplugin-tests
```

Exit: 0.

**Output:**

```text
********* Start testing of PasswordPluginTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
QDEBUG : PasswordPluginTest::initTestCase() 



 ----------------- initTestCase ----------------


QDEBUG : PasswordPluginTest::initTestCase() 

 ----------------- initTestCase DONE ----------------


PASS   : PasswordPluginTest::initTestCase()
QDEBUG : PasswordPluginTest::testPlugin() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPlugin() 



 ----------------- testPlugin ----------------


QDEBUG : PasswordPluginTest::testPlugin() Checking plugin integrity.
… 84 output lines omitted here; the complete original log is linked below …


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got result
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 311 :  ""
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 93 userActionFinished
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() got error 313 :  "userActionFinished error: 1"
QDEBUG : PasswordPluginTest::testPluginUserActionFinished() 

 ----------------- testPluginUserActionFinished DONE ----------------


QDEBUG : PasswordPluginTest::testPluginUserActionFinished() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginUserActionFinished()
QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 34 PasswordPlugin
QDEBUG : PasswordPluginTest::testPluginRefresh() 



 ----------------- testPluginRefresh ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() got ui request
QDEBUG : PasswordPluginTest::testPluginRefresh() 

 ----------------- testPluginRefresh DONE ----------------


QDEBUG : PasswordPluginTest::testPluginRefresh() ../../src/plugins/password/passwordplugin.cpp 39 ~PasswordPlugin
PASS   : PasswordPluginTest::testPluginRefresh()
QDEBUG : PasswordPluginTest::cleanupTestCase() 



 ----------------- cleanupTestCase ----------------


QDEBUG : PasswordPluginTest::cleanupTestCase() 

 ----------------- cleanupTestCase DONE ----------------


PASS   : PasswordPluginTest::cleanupTestCase()
Totals: 9 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
********* Finished testing of PasswordPluginTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_access_control — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR=/tmp/signon-test-fixture/extensions SSO_CONFIG_FILE_DIR=/tmp/signon-test-fixture/config SSO_PLUGINS_DIR=/usr/lib64/signon
cd /tmp/signon-test-fixture
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control
```

Exit: 0.

**Output:**

```text
********* Start testing of SignOnTests::AccessControlTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : SignOnTests::AccessControlTest::initTestCase()
QDEBUG : SignOnTests::AccessControlTest::testOwner() Owner: "/usr/lib64/signon/tst_access_control"
PASS   : SignOnTests::AccessControlTest::testOwner()
QDEBUG : SignOnTests::AccessControlTest::testAccessDenied() Identity was created: 2
PASS   : SignOnTests::AccessControlTest::testAccessDenied()
QDEBUG : SignOnTests::AccessControlTest::testAccessDeniedSession() Identity was created: 3
PASS   : SignOnTests::AccessControlTest::testAccessDeniedSession()
QDEBUG : SignOnTests::AccessControlTest::testAccessAllowed() Identity was created: 4
PASS   : SignOnTests::AccessControlTest::testAccessAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowed() Identity was created: 5
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowed()
QDEBUG : SignOnTests::AccessControlTest::testAccessRequestAllowedSession() Identity was created: 6
PASS   : SignOnTests::AccessControlTest::testAccessRequestAllowedSession()
PASS   : SignOnTests::AccessControlTest::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 10365ms
********* Finished testing of SignOnTests::AccessControlTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_access_control_manager — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager
```

Exit: 0.

**Output:**

```text
********* Start testing of AccessControlManagerTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerTest::initTestCase()
PASS   : AccessControlManagerTest::test_abstract()
PASS   : AccessControlManagerTest::test_abstractRequest()
PASS   : AccessControlManagerTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 11ms
********* Finished testing of AccessControlManagerTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_access_control_manager_helper — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_access_control_manager_helper
```

Exit: 0.

**Output:**

```text
********* Start testing of AccessControlManagerHelperTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerHelperTest::initTestCase()
PASS   : AccessControlManagerHelperTest::testOwnership(DB error)
PASS   : AccessControlManagerHelperTest::testOwnership(empty)
PASS   : AccessControlManagerHelperTest::testOwnership(is only owner)
PASS   : AccessControlManagerHelperTest::testOwnership(is co-owner)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(DB error)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL empty)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, not in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, in ACL)
PASS   : AccessControlManagerHelperTest::testIdentityAccess(is owner, ACL=*)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL empty)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, not in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, in ACL)
QCRITICAL: AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*) ../../src/signond/accesscontrolmanagerhelper.cpp 154 peerHasOneOfAccesses given peer does not have needed permissions
PASS   : AccessControlManagerHelperTest::testIdentityAccess(not owner, ACL=*)
PASS   : AccessControlManagerHelperTest::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 1ms
********* Finished testing of AccessControlManagerHelperTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_database — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_database
```

Exit: 0.

**Output:**

```text
********* Start testing of TestDatabase *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestDatabase::initTestCase()
PASS   : TestDatabase::createTableStructureTest()
PASS   : TestDatabase::queryListTest()
QDEBUG : TestDatabase::insertMethodsTest() QList("Test", "Test2")
QDEBUG : TestDatabase::insertMethodsTest() QList("M1", "M2")
PASS   : TestDatabase::insertMethodsTest()
PASS   : TestDatabase::methodsTest()
PASS   : TestDatabase::checkPasswordTest()
QDEBUG : TestDatabase::credentialsTest() 3 "Caption"
QDEBUG : TestDatabase::credentialsTest() 4 "Caption"
PASS   : TestDatabase::credentialsTest()
PASS   : TestDatabase::insertCredentialsTest()
PASS   : TestDatabase::updateCredentialsTest()
PASS   : TestDatabase::removeCredentialsTest()
PASS   : TestDatabase::clearTest()
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(QString, "tokenval")))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QDEBUG : TestDatabase::dataTest() QMap(("token", QVariant(Invalid))("token2", QVariant(Invalid)))
QCRITICAL: TestDatabase::dataTest() ../../src/signond/default-secrets-storage.cpp 210 storeData storing data max size exceeded
PASS   : TestDatabase::dataTest()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
QDEBUG : TestDatabase::referenceTest() QList("ref1")
QDEBUG : TestDatabase::referenceTest() QList()
PASS   : TestDatabase::referenceTest()
PASS   : TestDatabase::cacheTest()
QDEBUG : TestDatabase::accessControlListTest() QList("AID::12345678", "AID::87654321", "test::property")
PASS   : TestDatabase::accessControlListTest()
PASS   : TestDatabase::credentialsOwnerSecurityTokenTest()
PASS   : TestDatabase::cleanupTestCase()
Totals: 17 passed, 0 failed, 0 skipped, 0 blacklisted, 951ms
********* Finished testing of TestDatabase *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_pluginproxy — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_pluginproxy
```

Exit: 0.

**Output:**

```text
********* Start testing of TestPluginProxy *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TestPluginProxy::initTestCase()
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  1  :  QProcess::NormalExit
QDEBUG : TestPluginProxy::create_nonexisting() ../../src/signond/pluginproxy.cpp 156 createNewPluginProxy The process cannot load plugin
PASS   : TestPluginProxy::create_nonexisting()
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 76 PluginProxy
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 498 queryMechanisms
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 521 queryMechanisms QList("mech1", "mech2", "mech3", "BLOB")
QDEBUG : TestPluginProxy::create_dummy() ../../src/signond/pluginproxy.cpp 174 createNewPluginProxy The process is started
PASS   : TestPluginProxy::create_dummy()
PASS   : TestPluginProxy::type_for_dummy()
PASS   : TestPluginProxy::mechanisms_for_dummy()
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
… 80 output lines omitted here; the complete original log is linked below …
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 329 onReadStandardOutput PROXY EXPECTED DATA SIZE: 40
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 5
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 367 handlePluginResponse PLUGIN_RESPONSE_UI
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 396 handlePluginResponse open ui
PASS   : TestPluginProxy::processUi_for_dummy()
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_wrong_mech_for_dummy() 301   "The given mechanism is unavailable"
PASS   : TestPluginProxy::process_wrong_mech_for_dummy()
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 4
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 426 handlePluginResponse PLUGIN_RESPONSE_SIGNAL
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 236 cancel
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 308 onReadStandardOutput PROXY RESULT OPERATION: 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 345 handlePluginResponse 3
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() ../../src/signond/pluginproxy.cpp 410 handlePluginResponse PLUGIN_RESPONSE_ERROR
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() 311
QDEBUG : TestPluginProxy::process_and_cancel_for_dummy() "The operation is canceled"
PASS   : TestPluginProxy::process_and_cancel_for_dummy()
SKIP   : TestPluginProxy::wrong_user_for_dummy() This test need to be run as root
   Loc: [testpluginproxy.cpp(300)]
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 243 stop
QDEBUG : TestPluginProxy::cleanupTestCase() ../../src/signond/pluginproxy.cpp 454 onExit Plugin process exit with code  0  :  QProcess::NormalExit
PASS   : TestPluginProxy::cleanupTestCase()
Totals: 10 passed, 0 failed, 1 skipped, 0 blacklisted, 3219ms
********* Finished testing of TestPluginProxy *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/signon/tst_timeouts — Passed (exit 0)</summary>

Prerequisites: private D-Bus session and signond daemon; upstream SSO timeout/storage environment in a fresh per-entry HOME; test authentication plugins and identity-tool helpers must also be present for integration assertions; missing installed artifacts are recorded in output.

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'set -eu
export HOME=$(mktemp -d /tmp/signon-acceptance-XXXXXX)
export XDG_RUNTIME_DIR="$HOME/runtime" SSO_STORAGE_PATH="$HOME" SSO_LOGGING_LEVEL=2 SSO_LOGGING_OUTPUT=stdout SSO_DAEMON_TIMEOUT=5 SSO_IDENTITY_TIMEOUT=5 SSO_AUTHSESSION_TIMEOUT=5 QT_QPA_PLATFORM=offscreen
umask 077
mkdir -p "$XDG_RUNTIME_DIR" "$HOME/empty-extensions"
chmod 0700 "$XDG_RUNTIME_DIR"
export SSO_EXTENSIONS_DIR="$HOME/empty-extensions"
signond > "$HOME/daemon.log" 2>&1 & daemon=$!
trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/daemon.log"'"'"' EXIT
sleep 1
"$@"
' sh /usr/lib64/signon/tst_timeouts
```

Exit: 0.

**Output:**

```text
********* Start testing of TimeoutsTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (riscv64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TimeoutsTest::initTestCase()
QDEBUG : TimeoutsTest::identityTimeout() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_0"
PASS   : TimeoutsTest::identityTimeout()
QWARN  : TimeoutsTest::identityRegisterTwice() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
PASS   : TimeoutsTest::identityRegisterTwice()
PASS   : TimeoutsTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12258ms
********* Finished testing of TimeoutsTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

