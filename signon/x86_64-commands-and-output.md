# signon — x86_64 commands and output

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

<a id="x86_64-off"></a>

### tests OFF

<details>
<summary>Installation, payload verification, environment preparation and smoke commands</summary>

#### architecture

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```text
x86_64
```

#### baseline-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.3.or.x86_64
zlib-ng-compat 0:2.3.3-10.57.or.x86_64
libgcc-s 0:16.2.0-16.4.or.x86_64
libstdc++ 0:16.2.0-16.4.or.x86_64
libgpg-error 0:1.61-6.2.or.x86_64
ncurses 0:6.5-9.46.or.x86_64
bash 0:5.3.3-9.3.or.x86_64
bzip2 0:1.0.8-3.107.or.x86_64
zstd 0:1.5.7-5.7.or.x86_64
readline 0:8.3-5.72.or.x86_64
xz 0:5.8.4-7.3.or.x86_64
sqlite 0:3.54.1-11.2.or.x86_64
libxml2 0:2.14.5-8.70.or.x86_64
pcre2 0:10.49-15.2.or.x86_64
libselinux 0:3.10-8.84.or.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
gmp 0:6.3.0-3.105.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
… 9 output lines omitted here; the complete original log is linked below …
json-c 0:0.19-8.1.or.x86_64
libtasn1 0:4.21.0-6.86.or.x86_64
p11-kit 0:0.26.5-10.79.or.x86_64
libuuid 0:2.42.4-17.2.or.x86_64
libeconf 0:0.7.8-4.129.or.x86_64
libblkid 0:2.42.4-17.2.or.x86_64
libmount 0:2.42.4-17.2.or.x86_64
glib 0:2.87.1-17.1.or.x86_64
gnutls-libs 0:3.8.13-11.56.or.x86_64
coreutils 0:9.11-13.80.or.x86_64
sed 0:4.9-3.114.or.x86_64
libpsl 0:0.21.5-4.134.or.x86_64
sdbus-cpp 0:2.1.0-4.45.or.x86_64
pinentry 0:1.3.2-5.17.or.x86_64
gpgme 0:2.3.1-8.1.or.x86_64
findutils 0:4.10.0-3.107.or.x86_64
grep 0:3.12-3.31.or.x86_64
ca-certificates 0:20251015-3.114.or.x86_64
ca-certificates-mozilla 0:2.92-6.2.or.x86_64
python-pip-wheel 0:26.2.2-11.2.or.noarch
lua 0:5.4.8-6.75.or.x86_64
tzdata 0:2026f-10.1.or.x86_64
libksba 0:1.8.1-6.2.or.x86_64
libgomp 0:16.2.0-16.4.or.x86_64
popt 0:1.19-5.2.or.x86_64
npth 0:1.8-5.2.or.x86_64
gnupg 0:2.5.24-17.2.or.x86_64
lz4 0:1.10.0-8.76.or.x86_64
libsmartcols 0:2.42.4-17.2.or.x86_64
expat 0:2.11.0-16.1.or.x86_64
gdbm-libs 0:1.26-4.103.or.x86_64
mpdecimal 0:4.0.1-5.2.or.x86_64
jitterentropy 0:3.6.3-3.106.or.x86_64
openssl 0:4.1.0-22.1.or.x86_64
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

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201off.x86_64.rpm dbus-tools
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.6 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                                  Repository              Size
Upgrading:
 glibc                        x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.4 MiB
   replacing glibc            x86_64 0:2.44+git20261107.c5c6fc6f449d-26.3.or  openruyi-bootstrap   6.5 MiB
 libxml2                      x86_64 0:2.14.5-8.71.or                         Base                 1.5 MiB
   replacing libxml2          x86_64 0:2.14.5-8.70.or                         openruyi-bootstrap   1.5 MiB
 python3                      x86_64 0:3.15.2-18.10.or                        Base                31.5 KiB
   replacing python3          x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  31.5 KiB
 python3-libs                 x86_64 0:3.15.2-18.10.or                        Base                47.6 MiB
   replacing python3-libs     x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  44.1 MiB
 systemd-libs                 x86_64 0:262.2-29.10.or                         Base                 2.4 MiB
   replacing systemd-libs     x86_64 0:262.2-29.1.or                          openruyi-bootstrap   2.4 MiB
 xz                           x86_64 0:5.8.4-7.5.or                           Base               679.9 KiB
   replacing xz               x86_64 0:5.8.4-7.3.or                           openruyi-bootstrap 692.2 KiB
 zlib-ng-compat               x86_64 0:2.3.3-10.61.or                         Base               178.6 KiB
   replacing zlib-ng-compat   x86_64 0:2.3.3-10.57.or                         openruyi-bootstrap 178.7 KiB
Installing:
 dbus-tools                   x86_64 0:1.16.6-20.2.or                         Base               357.5 KiB
 signon                       x86_64 0:8.61-3.1.nor.it20261201off             @commandline         1.2 MiB
Installing dependencies:
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base                 1.0 MiB
… 414 output lines omitted here; the complete original log is linked below …
[107/138] Installing linux-headers-0:7. 100% |  33.9 MiB/s |   7.2 MiB |  00m00s
[108/138] Installing pkgconf-m4-0:3.0.1 100% |   1.8 MiB/s |  15.1 KiB |  00m00s
[109/138] Installing pkgconf-pkg-config 100% | 182.9 KiB/s |   2.2 KiB |  00m00s
[110/138] Installing hicolor-icon-theme 100% |   2.8 MiB/s | 195.0 KiB |  00m00s
[111/138] Installing xorgproto-0:2025.1 100% |  30.1 MiB/s |   1.5 MiB |  00m00s
[112/138] Installing libXau-devel-0:1.0 100% | 851.6 KiB/s |   9.4 KiB |  00m00s
[113/138] Installing libxcb-devel-0:1.1 100% |  78.9 MiB/s |   2.1 MiB |  00m00s
[114/138] Installing xcb-util-devel-0:0 100% |   1.7 MiB/s |  16.0 KiB |  00m00s
[115/138] Installing xz-devel-0:5.8.4-7 100% |  24.2 MiB/s | 248.2 KiB |  00m00s
[116/138] Installing zlib-ng-compat-dev 100% | 145.1 MiB/s |   2.8 MiB |  00m00s
[117/138] Installing libxcrypt-devel-0: 100% |   2.6 MiB/s |  35.0 KiB |  00m00s
[118/138] Installing glibc-devel-0:2.44 100% |  26.2 MiB/s |   2.9 MiB |  00m00s
[119/138] Installing libxml2-devel-0:2. 100% |  62.2 MiB/s |   2.9 MiB |  00m00s
[120/138] Installing libxkbcommon-devel 100% |  35.1 MiB/s | 395.0 KiB |  00m00s
[121/138] Installing libxkbcommon-x11-d 100% |   4.2 MiB/s |  56.4 KiB |  00m00s
[122/138] Installing libwacom-data-0:2. 100% |  12.5 MiB/s |   1.5 MiB |  00m00s
[123/138] Installing libwacom-0:2.17.0- 100% |   8.9 MiB/s |  99.8 KiB |  00m00s
[124/138] Installing libinput-0:1.32.0- 100% |  23.6 MiB/s | 724.2 KiB |  00m00s
[125/138] Installing color-rpm-macros-0 100% |  30.5 KiB/s |   1.2 KiB |  00m00s
>>> Running %pre scriptlet: colord-0:1.4.8-10.23.or.x86_64
>>> Finished %pre scriptlet: colord-0:1.4.8-10.23.or.x86_64
>>> Scriptlet output:
>>> Creating group 'colord' with GID 992.
>>> Creating user 'colord' (colord colour management daemon) with UID 992 and GID 992.
>>> 
[126/138] Installing colord-0:1.4.8-10. 100% |  21.0 MiB/s |   2.5 MiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[127/138] Installing avahi-0:0.9~rc5-9. 100% |  22.2 MiB/s |   1.4 MiB |  00m00s
[128/138] Installing cups-0:2.4.20-17.3 100% |  73.0 MiB/s |  13.3 MiB |  00m00s
[129/138] Installing gtk3-0:3.24.52-12. 100% | 146.2 MiB/s |  14.8 MiB |  00m00s
[130/138] Installing qt6-qtbase-gui-0:6 100% | 174.0 MiB/s |  26.3 MiB |  00m00s
[131/138] Installing signon-0:8.61-3.1. 100% |  61.1 MiB/s |   1.2 MiB |  00m00s
[132/138] Removing systemd-libs-0:262.2 100% |   2.0 KiB/s |  14.0   B |  00m00s
[133/138] Removing libxml2-0:2.14.5-8.7 100% |   2.5 KiB/s |  18.0   B |  00m00s
[134/138] Removing python3-0:3.14.9-16. 100% |   1.2 KiB/s |  12.0   B |  00m00s
[135/138] Removing python3-libs-0:3.14. 100% |  10.6 KiB/s |   2.3 KiB |  00m00s
[136/138] Removing xz-0:5.8.4-7.3.or.x8 100% |  13.3 KiB/s |  82.0   B |  00m00s
[137/138] Removing zlib-ng-compat-0:2.3 100% |   2.0 KiB/s |  10.0   B |  00m00s
[138/138] Removing glibc-0:2.44+git2026 100% |   5.0   B/s | 126.0   B |  00m22s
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
dbus-tools-1.16.6-20.2.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon
```

Exit: 0.

```text
signon-8.61-3.1.nor.it20261201off.x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
publicsuffix-list 0:20260701-6.9.or.x86_64
openruyi-release 0:2-11.9.or.x86_64
setup 0:2.15-11.30.or.noarch
filesystem 0:3.18-16.18.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
libgcc-s 0:16.2.0-16.4.or.x86_64
libstdc++ 0:16.2.0-16.4.or.x86_64
libgpg-error 0:1.61-6.2.or.x86_64
ncurses 0:6.5-9.46.or.x86_64
bash 0:5.3.3-9.3.or.x86_64
bzip2 0:1.0.8-3.107.or.x86_64
zstd 0:1.5.7-5.7.or.x86_64
readline 0:8.3-5.72.or.x86_64
sqlite 0:3.54.1-11.2.or.x86_64
pcre2 0:10.49-15.2.or.x86_64
libselinux 0:3.10-8.84.or.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
gmp 0:6.3.0-3.105.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
libffi 0:3.8.0-8.10.or.x86_64
libunistring 0:1.4.2-6.10.or.x86_64
libidn2 0:2.3.8-6.8.or.x86_64
… 131 output lines omitted here; the complete original log is linked below …
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
libdaemon 0:0.14-9.3.or.x86_64
libevent 0:2.1.12-3.111.or.x86_64
lzo 0:2.10-4.4.or.x86_64
pixman 0:0.46.4-10.3.or.x86_64
cairo 0:1.18.6-5.1.or.x86_64
harfbuzz 0:15.1.0-7.4.or.x86_64
cairo-gobject 0:1.18.6-5.1.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
gzip 0:1.14-4.112.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
polkit 0:126-8.3.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
systemd-udev 0:262.2-29.10.or.x86_64
libusb 0:1.0.29-5.3.or.x86_64
libgudev 0:238-6.3.or.x86_64
libgusb 0:0.4.9-4.26.or.x86_64
cmake-filesystem 0:4.4.5-19.4.or.x86_64
linux-headers 0:7.3.5-14.2.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
xorgproto 0:2025.1-7.6.or.noarch
libXau-devel 0:1.0.12-8.6.or.x86_64
libxcb-devel 0:1.17.0-6.20.or.x86_64
xcb-util-devel 0:0.4.1-5.27.or.x86_64
xz-devel 0:5.8.4-7.5.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
libxcrypt-devel 0:4.5.2-7.24.or.x86_64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
libxml2-devel 0:2.14.5-8.71.or.x86_64
libxkbcommon-devel 0:1.13.0-5.58.or.x86_64
libxkbcommon-x11-devel 0:1.13.0-5.58.or.x86_64
libwacom-data 0:2.17.0-7.26.or.noarch
libwacom 0:2.17.0-7.26.or.x86_64
libinput 0:1.32.0-13.3.or.x86_64
color-rpm-macros 0:1-2.27.or.noarch
colord 0:1.4.8-10.23.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/signon/x86_64/manifest.json).

<a id="x86_64-on"></a>

### tests ON

<details>
<summary>Installation, payload verification, environment preparation and smoke commands</summary>

#### architecture

```sh
rpm --eval '%{_arch}'
```

Exit: 0.

```text
x86_64
```

#### baseline-rpms

```sh
rpm -qa --qf '%{NAME} %{EPOCHNUM}:%{VERSION}-%{RELEASE}.%{ARCH}
'
```

Exit: 0.

```text
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
curl 0:8.23.0-14.2.or.x86_64
libpsl 0:0.21.5-4.135.or.x86_64
gpgme 0:2.3.1-8.2.or.x86_64
sdbus-cpp 0:2.1.0-4.46.or.x86_64
lua 0:5.4.8-6.76.or.x86_64
… 9 output lines omitted here; the complete original log is linked below …
libksba 0:1.8.1-6.3.or.x86_64
openssl 0:4.1.0-22.20.or.x86_64
expat 0:2.11.0-16.2.or.x86_64
gnupg 0:2.5.24-17.3.or.x86_64
sed 0:4.9-3.115.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
openruyi-repos 0:4-6.3.or.x86_64
publicsuffix-list 0:20260701-6.10.or.x86_64
openruyi-release 0:2-11.10.or.x86_64
setup 0:2.15-11.33.or.noarch
filesystem 0:3.18-16.19.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libgcc-s 0:16.2.0-16.23.or.x86_64
libstdc++ 0:16.2.0-16.23.or.x86_64
libgpg-error 0:1.61-6.4.or.x86_64
ncurses 0:6.5-9.48.or.x86_64
bash 0:5.3.3-9.5.or.x86_64
bzip2 0:1.0.8-3.126.or.x86_64
zstd 0:1.5.7-5.13.or.x86_64
readline 0:8.3-5.76.or.x86_64
xz 0:5.8.4-7.5.or.x86_64
libxml2 0:2.14.5-8.71.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libassuan 0:3.0.2-6.3.or.x86_64
fmt 0:12.1.0-7.19.or.x86_64
gmp 0:6.3.0-3.109.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libunistring 0:1.4.2-6.12.or.x86_64
libidn2 0:2.3.8-6.9.or.x86_64
systemd-libs 0:262.2-29.10.or.x86_64
nettle 0:3.10.2-3.106.or.x86_64
libgcrypt 0:1.12.4-5.3.or.x86_64
attr 0:2.6.0-9.3.or.x86_64
acl 0:2.3.2-10.76.or.x86_64
json-c 0:0.19-8.19.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/signon-8.61-3.1.nor.it20261201on.x86_64.rpm /bundle/rpms/signon-devel-8.61-3.1.nor.it20261201on.x86_64.rpm dbus-tools gcc-c++ make qt6-qtbase-devel pkgconfig
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.1 MiB/s |  23.8 MiB |  00m01s
Repositories loaded.
Package                       Arch   Version                                  Repository        Size
Installing:
 dbus-tools                   x86_64 0:1.16.6-20.2.or                         Base         357.5 KiB
 gcc-c++                      x86_64 0:16-11.4.or                             Base          34.0   B
 make                         x86_64 0:4.4.1-3.105.or                         Base         602.5 KiB
 pkgconf-pkg-config           x86_64 0:3.0.11-9.2.or                          Base           1.3 KiB
 qt6-qtbase-devel             x86_64 0:6.12.1-14.6.or                         Base          25.8 MiB
 signon                       x86_64 0:8.61-3.1.nor.it20261201on              @commandline   2.0 MiB
 signon-devel                 x86_64 0:8.61-3.1.nor.it20261201on              @commandline   3.0 MiB
Installing dependencies:
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base           1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base           1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base         226.4 KiB
 avahi                        x86_64 0:0.9~rc5-9.3.or                         Base           1.4 MiB
 binutils                     x86_64 0:2.47+git20261210.ff656a7c4936-16.14.or Base           8.8 MiB
 brotli                       x86_64 0:1.2.1-13.3.or                          Base         915.7 KiB
 cairo                        x86_64 0:1.18.6-5.1.or                          Base           1.8 MiB
 cairo-gobject                x86_64 0:1.18.6-5.1.or                          Base          41.9 KiB
 cmake                        x86_64 0:4.4.5-19.4.or                          Base          79.4 MiB
 cmake-data                   noarch 0:4.4.5-19.4.or                          Base           9.9 MiB
 cmake-filesystem             x86_64 0:4.4.5-19.4.or                          Base           0.0   B
… 480 output lines omitted here; the complete original log is linked below …
[122/159] Installing libitm-0:16.2.0-16 100% |   7.5 MiB/s |  99.3 KiB |  00m00s
[123/159] Installing libhwasan-0:16.2.0 100% |  45.7 MiB/s | 702.3 KiB |  00m00s
[124/159] Installing libatomic-0:16.2.0 100% |   3.1 MiB/s |  35.0 KiB |  00m00s
[125/159] Installing libasan-0:16.2.0-1 100% |  75.3 MiB/s |   1.8 MiB |  00m00s
[126/159] Installing libpkgconf8-0:3.0. 100% |  10.3 MiB/s | 115.8 KiB |  00m00s
[127/159] Installing pkgconf-0:3.0.11-9 100% |  16.7 MiB/s | 239.7 KiB |  00m00s
[128/159] Installing vulkan-loader-0:1. 100% |  28.6 MiB/s | 586.3 KiB |  00m00s
[129/159] Installing pkgconf-m4-0:3.0.1 100% |   1.3 MiB/s |  15.1 KiB |  00m00s
[130/159] Installing pkgconf-pkg-config 100% | 313.6 KiB/s |   2.2 KiB |  00m00s
[131/159] Installing xorgproto-0:2025.1 100% |  22.8 MiB/s |   1.5 MiB |  00m00s
[132/159] Installing libXau-devel-0:1.0 100% | 780.6 KiB/s |   9.4 KiB |  00m00s
[133/159] Installing libxcb-devel-0:1.1 100% |  44.6 MiB/s |   2.1 MiB |  00m00s
[134/159] Installing libX11-devel-0:1.8 100% | 108.2 MiB/s |  50.9 MiB |  00m00s
[135/159] Installing xcb-util-devel-0:0 100% | 891.1 KiB/s |  16.0 KiB |  00m00s
[136/159] Installing vulkan-loader-deve 100% | 380.4 KiB/s |   9.1 KiB |  00m00s
[137/159] Installing libglvnd-core-deve 100% |   3.3 MiB/s |  41.1 KiB |  00m00s
[138/159] Installing libglvnd-devel-0:1 100% |  47.1 MiB/s |   2.1 MiB |  00m00s
[139/159] Installing xz-devel-0:5.8.4-7 100% |  13.5 MiB/s | 248.2 KiB |  00m00s
[140/159] Installing zlib-ng-compat-dev 100% |  54.0 MiB/s |   2.8 MiB |  00m00s
[141/159] Installing hicolor-icon-theme 100% | 946.5 KiB/s | 195.0 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[142/159] Installing avahi-0:0.9~rc5-9. 100% |  13.9 MiB/s |   1.4 MiB |  00m00s
[143/159] Installing cups-0:2.4.20-17.3 100% |  25.7 MiB/s |  13.3 MiB |  00m01s
[144/159] Installing gtk3-0:3.24.52-12. 100% |  95.3 MiB/s |  14.8 MiB |  00m00s
[145/159] Installing libxcrypt-devel-0: 100% |   1.4 MiB/s |  35.0 KiB |  00m00s
[146/159] Installing glibc-devel-0:2.44 100% |  17.4 MiB/s |   2.9 MiB |  00m00s
[147/159] Installing gcc16-0:16.2.0-16. 100% | 135.3 MiB/s | 154.4 MiB |  00m01s
[148/159] Installing gcc-0:16-11.4.or.x 100% | 131.2 KiB/s |   2.6 KiB |  00m00s
[149/159] Installing libstdc++-devel-gc 100% |  57.5 MiB/s |  65.7 MiB |  00m01s
[150/159] Installing gcc16-c++-0:16.2.0 100% | 123.3 MiB/s |  50.0 MiB |  00m00s
[151/159] Installing libxml2-devel-0:2. 100% |   6.5 MiB/s |   2.9 MiB |  00m00s
[152/159] Installing libxkbcommon-devel 100% |   4.5 MiB/s | 395.0 KiB |  00m00s
[153/159] Installing libxkbcommon-x11-d 100% |   2.0 MiB/s |  56.4 KiB |  00m00s
[154/159] Installing qt6-qtbase-gui-0:6 100% |   8.1 MiB/s |  26.3 MiB |  00m03s
[155/159] Installing qt6-qtbase-devel-0 100% |   4.3 MiB/s |  26.5 MiB |  00m06s
[156/159] Installing signon-0:8.61-3.1. 100% |  18.2 MiB/s |   2.0 MiB |  00m00s
[157/159] Installing signon-devel-0:8.6 100% |   7.5 MiB/s |   3.1 MiB |  00m00s
[158/159] Installing gcc-c++-0:16-11.4. 100% |  48.3 KiB/s | 692.0   B |  00m00s
[159/159] Installing make-0:4.4.1-3.105 100% |  67.6 KiB/s | 605.1 KiB |  00m09s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --whatprovides --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' dbus-tools gcc-c++ make qt6-qtbase-devel pkgconfig
```

Exit: 0.

```text
dbus-tools-1.16.6-20.2.or.x86_64
gcc-c++-16-11.4.or.x86_64
make-4.4.1-3.105.or.x86_64
qt6-qtbase-devel-6.12.1-14.6.or.x86_64
pkgconf-pkg-config-3.0.11-9.2.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' signon signon-devel
```

Exit: 0.

```text
signon-8.61-3.1.nor.it20261201on.x86_64
signon-devel-8.61-3.1.nor.it20261201on.x86_64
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
gpg-pubkey 0:51101b1408f35f75be9c12807447da4c8d2e5d3a-6a5041a5.(none)
gpg-pubkey 0:0ecf7bb14ffa0e0f280c91833db57260939a6f60-6a59e7fe.(none)
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
libxkbcommon 0:1.13.0-5.58.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
cmake 0:4.4.5-19.4.or.x86_64
cmake-data 0:4.4.5-19.4.or.noarch
libICE 0:1.1.2-5.6.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
dbus-tools 0:1.16.6-20.2.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
libSM 0:1.2.6-5.6.or.x86_64
libproxy 0:0.5.12-7.26.or.x86_64
xcb-util-cursor 0:0.1.6-5.3.or.x86_64
libXcursor 0:1.2.3-4.3.or.x86_64
libXtst 0:1.2.5-5.6.or.x86_64
at-spi2-core 0:2.58.2-5.18.or.x86_64
libXrandr 0:1.5.4-3.32.or.x86_64
libXft 0:2.3.8-3.46.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
… 166 output lines omitted here; the complete original log is linked below …
unixODBC 0:2.3.14-7.28.or.x86_64
lmdb-libs 0:0.9.36-12.25.or.x86_64
libcom_err 0:1.47.4-9.88.or.x86_64
keyutils 0:1.6.3-6.5.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
qt6-qtbase 0:6.12.1-14.6.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
libubsan 0:16.2.0-16.23.or.x86_64
libtsan 0:16.2.0-16.23.or.x86_64
liblsan 0:16.2.0-16.23.or.x86_64
libitm 0:16.2.0-16.23.or.x86_64
libhwasan 0:16.2.0-16.23.or.x86_64
libatomic 0:16.2.0-16.23.or.x86_64
libasan 0:16.2.0-16.23.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
vulkan-loader 0:1.4.357.0-6.4.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
xorgproto 0:2025.1-7.6.or.noarch
libXau-devel 0:1.0.12-8.6.or.x86_64
libxcb-devel 0:1.17.0-6.20.or.x86_64
libX11-devel 0:1.8.13-9.11.or.x86_64
xcb-util-devel 0:0.4.1-5.27.or.x86_64
vulkan-loader-devel 0:1.4.357.0-6.4.or.x86_64
libglvnd-core-devel 0:1.7.0-9.3.or.x86_64
libglvnd-devel 0:1.7.0-9.3.or.x86_64
xz-devel 0:5.8.4-7.5.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
libxcrypt-devel 0:4.5.2-7.24.or.x86_64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
gcc16 0:16.2.0-16.23.or.x86_64
gcc 0:16-11.4.or.x86_64
libstdc++-devel-gcc16 0:16.2.0-16.23.or.x86_64
gcc16-c++ 0:16.2.0-16.23.or.x86_64
libxml2-devel 0:2.14.5-8.71.or.x86_64
libxkbcommon-devel 0:1.13.0-5.58.or.x86_64
libxkbcommon-x11-devel 0:1.13.0-5.58.or.x86_64
qt6-qtbase-gui 0:6.12.1-14.6.or.x86_64
qt6-qtbase-devel 0:6.12.1-14.6.or.x86_64
signon 0:8.61-3.1.nor.it20261201on.x86_64
signon-devel 0:8.61-3.1.nor.it20261201on.x86_64
make 0:4.4.1-3.105.or.x86_64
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
{"phases": [{"phase": "qmake-tool-version", "command": ["/usr/lib64/qt6/bin/qmake", "-query", "QT_VERSION"], "exit_code": 0, "log": "qmake-tool-version.log"}, {"phase": "identity-tool-qmake", "command": ["/usr/lib64/qt6/bin/qmake", "-o", "/evidence/signon-fixture-build/identity-tool/Makefile", "/evidence/signon-fixture-build/identity-tool/identity-tool.pro"], "exit_code": 0, "log": "identity-tool-qmake.log"}, {"phase": "identity-tool-make", "command": ["make", "-C", "/evidence/signon-fixture-build/identity-tool", "-j2"], "exit_code": 0, "log": "identity-tool-make.log"}, {"phase": "identity-ac-helper-qmake", "command": ["/usr/lib64/qt6/bin/qmake", "-o", "/evidence/signon-fixture-build/identity-ac-helper/Makefile", "/evidence/signon-fixture-build/identity-ac-helper/identity-ac-helper.pro"], "exit_code": 0, "log": "identity-ac-helper-qmake.log"}, {"phase": "identity-ac-helper-make", "command": ["make", "-C", "/evidence/signon-fixture-build/identity-ac-helper", "-j2"], "exit_code": 0, "log": "identity-ac-helper-make.log"}], "fixture_source": "3dd57c25e1bf1583b2cb857f96831e38e73d40264ff66ca43e63bb7233f76828", "installed_test_or_plugin_modified": false, "qmake_executable": "/usr/lib64/qt6/bin/qmake", "qmake_QT_VERSION": "6.12.1", "status": "PASS", "helper_directory": "/tmp/signon-test-fixture", "SSO_CONFIG_FILE_DIR": "/tmp/signon-test-fixture/config", "SSO_EXTENSIONS_DIR": "/tmp/signon-test-fixture/extensions", "SSO_PLUGINS_DIR": "/usr/lib64/signon", "embedded_identity_ac_helper": "/home/abuild/rpmbuild/BUILD/signon-8.61-build/signon-8.61/tests/signond-tests/mock-ac-plugin/identity-ac-helper", "compiled_helpers": [{"path": "/tmp/signon-test-fixture/identity-tool", "sha256": "81e242c9dd36af782c024aaa99fe396928de107d87d13c07bb2751faa67f4004"}, {"path": "/tmp/signon-test-fixture/identity-ac-helper", "sha256": "180c215aab72387a3c0ca5ed79f8fe3c7fd4e0a29d6472e41276246b0cd1fcf5"}], "plugin_sha256_before": "e73299bb83afe025d2f51697e82f74b1fa09fb0764b0ad1776c39d859336cf72", "plugin_sha256_after": "e73299bb83afe025d2f51697e82f74b1fa09fb0764b0ad1776c39d859336cf72"}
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
… 181 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::signOut()
SKIP   : SsoTestClient::remove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(402)]
… 13 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::sessionTest()
SKIP   : SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(628)]
SKIP   : SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(498)]
… 62 output lines omitted here; the complete original log is linked below …
QWARN  : TestAuthSession::process_after_timeout() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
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
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"
PASS   : TestAuthSession::processUi_with_existing_identity()
QWARN  : TestAuthSession::processUi_and_cancel() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_and_cancel() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_and_cancel() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"
PASS   : TestAuthSession::processUi_and_cancel()
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"
PASS   : TestAuthSession::windowId()
PASS   : TestAuthSession::cancel()
QDEBUG : TestAuthSession::cleanupTestCase() BYE!
PASS   : TestAuthSession::cleanupTestCase()
Totals: 21 passed, 0 failed, 1 skipped, 0 blacklisted, 43796ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 294ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerTest::initTestCase()
PASS   : AccessControlManagerTest::test_abstract()
PASS   : AccessControlManagerTest::test_abstractRequest()
PASS   : AccessControlManagerTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 17 passed, 0 failed, 0 skipped, 0 blacklisted, 939ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
… 82 output lines omitted here; the complete original log is linked below …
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
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 442 handlePluginResponse plugin has more to read after handling a response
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
Totals: 10 passed, 0 failed, 1 skipped, 0 blacklisted, 3212ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TimeoutsTest::initTestCase()
QDEBUG : TimeoutsTest::identityTimeout() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_0"
PASS   : TimeoutsTest::identityTimeout()
QWARN  : TimeoutsTest::identityRegisterTwice() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
PASS   : TimeoutsTest::identityRegisterTwice()
PASS   : TimeoutsTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12265ms
********* Finished testing of TimeoutsTest *********
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/signon/x86_64-tests-on/manifest.json).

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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
… 181 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::signOut()
SKIP   : SsoTestClient::remove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(402)]
… 13 output lines omitted here; the complete original log is linked below …
PASS   : SsoTestClient::sessionTest()
SKIP   : SsoTestClient::multipleRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(628)]
SKIP   : SsoTestClient::removeStoreRemove() Skipping until secure storage gets stabilized.
   Loc: [ssotestclient.cpp(498)]
… 62 output lines omitted here; the complete original log is linked below …
QWARN  : TestAuthSession::process_after_timeout() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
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
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("CaptchaImage", QVariant(QByteArray, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("Pid", QVariant(int, 172))("QueryMessageId", QVariant(int, 0))("QueryPassword", QVariant(bool, true))("QueryUserName", QVariant(bool, true))("Secret", QVariant(QString, "testSecret"))("StoredIdentity", QVariant(bool, false))("UserName", QVariant(QString, "testUsername"))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"))("watchdog", QVariant(QString, "reject")))
QDEBUG : TestAuthSession::processUi_with_existing_identity() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_f"
PASS   : TestAuthSession::processUi_with_existing_identity()
QWARN  : TestAuthSession::processUi_and_cancel() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::processUi_and_cancel() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::processUi_and_cancel() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_10"
PASS   : TestAuthSession::processUi_and_cancel()
QWARN  : TestAuthSession::windowId() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.AuthSession" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.yahoo.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() QVariantMap SignOnUI::queryDialog(const QVariantMap&) QMap(("AppId", QVariant(QString, ""))("ClientData", QVariant(QDBusArgument, ))("Identity", QVariant(uint, 0))("Mechanism", QVariant(QString, "mech1"))("Method", QVariant(QString, "ssotest2"))("OpenUrl", QVariant(QString, "www.google.com"))("Pid", QVariant(int, 172))("StoredIdentity", QVariant(bool, false))("requestId", QVariant(QString, "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"))("watchdog", QVariant(QString, "accept")))
QDEBUG : TestAuthSession::windowId() void SignOnUI::cancelUiRequest(const QString&) "/com/google/code/AccountsSSO/SingleSignOn/AuthSession_11"
PASS   : TestAuthSession::windowId()
PASS   : TestAuthSession::cancel()
QDEBUG : TestAuthSession::cleanupTestCase() BYE!
PASS   : TestAuthSession::cleanupTestCase()
Totals: 21 passed, 0 failed, 1 skipped, 0 blacklisted, 43796ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 294ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : AccessControlManagerTest::initTestCase()
PASS   : AccessControlManagerTest::test_abstract()
PASS   : AccessControlManagerTest::test_abstractRequest()
PASS   : AccessControlManagerTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 2ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
Totals: 17 passed, 0 failed, 0 skipped, 0 blacklisted, 939ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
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
… 82 output lines omitted here; the complete original log is linked below …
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
QDEBUG : TestPluginProxy::processUi_for_dummy() ../../src/signond/pluginproxy.cpp 442 handlePluginResponse plugin has more to read after handling a response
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
Totals: 10 passed, 0 failed, 1 skipped, 0 blacklisted, 3212ms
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
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.0), openruyi Creek
PASS   : TimeoutsTest::initTestCase()
QDEBUG : TimeoutsTest::identityTimeout() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_0"
PASS   : TimeoutsTest::identityTimeout()
QWARN  : TimeoutsTest::identityRegisterTwice() qt.dbus.integration: Could not disconnect "com.google.code.AccountsSSO.SingleSignOn.Identity" to "destroyed(QObject*)" : Pointers are not supported: QObject*
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
QDEBUG : TimeoutsTest::identityRegisterTwice() Got path "/com/google/code/AccountsSSO/SingleSignOn/Identity_4"
PASS   : TimeoutsTest::identityRegisterTwice()
PASS   : TimeoutsTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 12265ms
********* Finished testing of TimeoutsTest *********
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

