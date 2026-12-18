# ibus — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 13 | 13 | 0 |
| Skipped by upstream | 1 | 1 | 0 |
| Manual interaction required | 1 | 0 | 1 |
| Passed with upstream skips | 1 | 1 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201off.x86_64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                                  Repository              Size
Upgrading:
 glibc                        x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.4 MiB
   replacing glibc            x86_64 0:2.44+git20261107.c5c6fc6f449d-26.3.or  openruyi-bootstrap   6.5 MiB
 python3                      x86_64 0:3.15.2-18.10.or                        Base                31.5 KiB
   replacing python3          x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  31.5 KiB
 python3-libs                 x86_64 0:3.15.2-18.10.or                        Base                47.6 MiB
   replacing python3-libs     x86_64 0:3.14.9-16.1.or                         openruyi-bootstrap  44.1 MiB
 systemd-libs                 x86_64 0:262.2-29.10.or                         Base                 2.4 MiB
   replacing systemd-libs     x86_64 0:262.2-29.1.or                          openruyi-bootstrap   2.4 MiB
Installing:
 dbus-tools                   x86_64 0:1.16.6-20.2.or                         Base               357.5 KiB
 glibc-locale                 x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base               985.6 MiB
 glibc-locale-base            x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.2 MiB
 ibus                         x86_64 0:1.5.35-1.1.nor.it20261201off           @commandline         4.8 MiB
 which                        x86_64 0:2.23-3.32.or                           Base                82.0 KiB
 xorg-server-xvfb             x86_64 0:21.1.21-5.7.or                         Base                 1.9 MiB
Installing dependencies:
 at-spi2-core                 x86_64 0:2.58.2-5.18.or                         Base                 1.0 MiB
 audit                        x86_64 0:4.2.1-9.3.or                           Base                 1.0 MiB
 authselect                   x86_64 0:1.6.1-13.12.or                         Base               226.4 KiB
… 339 output lines omitted here; the complete original log is linked below …
>>> Failed to preset unit: Unit systemd-pcrlock-secureboot-policy.service does not exist
>>> Failed to preset unit: Unit systemd-pcrlock.socket does not exist
>>> Failed to preset unit: Unit systemd-pcrlock@.service does not exist
>>> Failed to preset unit: Unit systemd-pcrmachine.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-initrd.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase-sysinit.service does not exist
>>> Failed to preset unit: Unit systemd-pcrphase.service does not exist
>>> 
[ 89/112] Installing libusb-0:1.0.29-5. 100% |   9.6 MiB/s | 177.7 KiB |  00m00s
[ 90/112] Installing libgusb-0:0.4.9-4. 100% |   8.5 MiB/s | 165.6 KiB |  00m00s
[ 91/112] Installing libgudev-0:238-6.3 100% |   3.4 MiB/s |  87.7 KiB |  00m00s
[ 92/112] Upgrading python3-libs-0:3.15 100% |  44.1 MiB/s |  48.0 MiB |  00m01s
[ 93/112] Upgrading python3-0:3.15.2-18 100% |   1.8 MiB/s |  33.2 KiB |  00m00s
[ 94/112] Installing at-spi2-core-0:2.5 100% |  33.1 MiB/s |   1.0 MiB |  00m00s
[ 95/112] Installing pkgconf-m4-0:3.0.1 100% |   1.2 MiB/s |  15.1 KiB |  00m00s
[ 96/112] Installing pkgconf-pkg-config 100% | 115.5 KiB/s |   2.2 KiB |  00m00s
[ 97/112] Installing hicolor-icon-theme 100% |   1.4 MiB/s | 195.0 KiB |  00m00s
[ 98/112] Installing color-rpm-macros-0 100% |  20.5 KiB/s |   1.2 KiB |  00m00s
>>> Running %pre scriptlet: colord-0:1.4.8-10.23.or.x86_64
>>> Finished %pre scriptlet: colord-0:1.4.8-10.23.or.x86_64
>>> Scriptlet output:
>>> Creating group 'colord' with GID 992.
>>> Creating user 'colord' (colord colour management daemon) with UID 992 and GID 992.
>>> 
[ 99/112] Installing colord-0:1.4.8-10. 100% |  10.7 MiB/s |   2.5 MiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[100/112] Installing avahi-0:0.9~rc5-9. 100% |  15.5 MiB/s |   1.4 MiB |  00m00s
[101/112] Installing cups-0:2.4.20-17.3 100% |  33.8 MiB/s |  13.3 MiB |  00m00s
[102/112] Installing gtk3-0:3.24.52-12. 100% | 100.5 MiB/s |  14.8 MiB |  00m00s
[103/112] Installing xkeyboard-config-0 100% |  16.4 MiB/s |   3.3 MiB |  00m00s
[104/112] Installing xorg-server-xvfb-0 100% |  54.6 MiB/s |   1.9 MiB |  00m00s
[105/112] Installing ibus-0:1.5.35-1.1. 100% |  58.8 MiB/s |   4.8 MiB |  00m00s
[106/112] Installing which-0:2.23-3.32. 100% |   2.2 MiB/s |  84.0 KiB |  00m00s
[107/112] Installing glibc-locale-0:2.4 100% |  42.7 MiB/s | 986.7 MiB |  00m23s
[108/112] Installing glibc-locale-base- 100% | 135.2 MiB/s |   6.2 MiB |  00m00s
[109/112] Removing systemd-libs-0:262.2 100% | 341.0   B/s |  14.0   B |  00m00s
[110/112] Removing python3-0:3.14.9-16. 100% | 222.0   B/s |  12.0   B |  00m00s
[111/112] Removing python3-libs-0:3.14. 100% |   2.8 KiB/s |   2.3 KiB |  00m01s
[112/112] Removing glibc-0:2.44+git2026 100% |   9.0   B/s | 126.0   B |  00m14s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
xorg-server-xvfb-21.1.21-5.7.or.x86_64
which-2.23-3.32.or.x86_64
dbus-tools-1.16.6-20.2.or.x86_64
glibc-locale-2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus
```

Exit: 0.

```text
ibus-1.5.35-1.1.nor.it20261201off.x86_64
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
xorg-server-xvfb 0:21.1.21-5.7.or.x86_64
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
… 111 output lines omitted here; the complete original log is linked below …
lmdb-libs 0:0.9.36-12.25.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
dbus-tools 0:1.16.6-20.2.or.x86_64
systemd 0:262.2-29.10.or.x86_64
dbus 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
authselect 0:1.6.1-13.12.or.x86_64
libdatrie 0:0.2.13-3.26.or.x86_64
libthai 0:0.1.29-6.18.or.x86_64
pango 0:1.58.2-8.1.or.x86_64
libev 0:4.33-6.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
libtirpc 0:1.3.7-4.137.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
duktape 0:2.7.0-6.3.or.x86_64
libdaemon 0:0.14-9.3.or.x86_64
libevent 0:2.1.12-3.111.or.x86_64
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
libgusb 0:0.4.9-4.26.or.x86_64
libgudev 0:238-6.3.or.x86_64
python3-libs 0:3.15.2-18.10.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
at-spi2-core 0:2.58.2-5.18.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
color-rpm-macros 0:1-2.27.or.noarch
colord 0:1.4.8-10.23.or.x86_64
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
xkeyboard-config 0:2.46-3.58.or.x86_64
glibc-locale 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
```

#### smoke-0

```sh
ibus version
```

Exit: 0.

```text
IBus 1.5.35
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/ibus/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201on.x86_64.rpm /bundle/rpms/ibus-devel-1.5.35-1.1.nor.it20261201on.x86_64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  13.3 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                       Arch   Version                                  Repository              Size
Upgrading:
 glib                         x86_64 0:2.90.2-19.4.or                         Base                 5.8 MiB
   replacing glib             x86_64 0:2.87.1-17.1.or                         openruyi-bootstrap   5.8 MiB
 glibc                        x86_64 0:2.44+git20261107.c5c6fc6f449d-26.20.or Base                 6.4 MiB
   replacing glibc            x86_64 0:2.44+git20261107.c5c6fc6f449d-26.3.or  openruyi-bootstrap   6.5 MiB
 libblkid                     x86_64 0:2.42.4-17.11.or                        Base               263.0 KiB
   replacing libblkid         x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap 263.0 KiB
 libffi                       x86_64 0:3.8.0-8.11.or                          Base                51.3 KiB
   replacing libffi           x86_64 0:3.8.0-8.10.or                          openruyi-bootstrap  55.4 KiB
 libmount                     x86_64 0:2.42.4-17.11.or                        Base               374.7 KiB
   replacing libmount         x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap 378.8 KiB
 libselinux                   x86_64 0:3.10-8.94.or                           Base               195.4 KiB
   replacing libselinux       x86_64 0:3.10-8.84.or                           openruyi-bootstrap 195.5 KiB
 libsmartcols                 x86_64 0:2.42.4-17.11.or                        Base               162.1 KiB
   replacing libsmartcols     x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap 162.2 KiB
 libuuid                      x86_64 0:2.42.4-17.11.or                        Base                56.4 KiB
   replacing libuuid          x86_64 0:2.42.4-17.2.or                         openruyi-bootstrap  56.5 KiB
 pcre2                        x86_64 0:10.49-15.21.or                         Base                 2.6 MiB
   replacing pcre2            x86_64 0:10.49-15.2.or                          openruyi-bootstrap   2.6 MiB
 python3                      x86_64 0:3.15.2-18.10.or                        Base                31.5 KiB
… 448 output lines omitted here; the complete original log is linked below …
[115/152] Installing pkgconf-m4-0:3.0.1 100% |   1.8 MiB/s |  15.1 KiB |  00m00s
[116/152] Installing pkgconf-pkg-config 100% | 122.0 KiB/s |   2.2 KiB |  00m00s
[117/152] Installing pcre2-devel-0:10.4 100% | 133.5 MiB/s |  18.3 MiB |  00m00s
[118/152] Installing zlib-ng-compat-dev 100% | 106.0 MiB/s |   2.8 MiB |  00m00s
[119/152] Installing hicolor-icon-theme 100% |   1.3 MiB/s | 195.0 KiB |  00m00s
>>> Running %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Finished %pre scriptlet: avahi-0:0.9~rc5-9.3.or.x86_64
>>> Scriptlet output:
>>> Creating group 'avahi' with GID 70.
>>> Creating user 'avahi' (Avahi mDNS/DNS-SD Stack) with UID 70 and GID 70.
>>> Creating group 'avahi-autoipd' with GID 170.
>>> Creating user 'avahi-autoipd' (Avahi IPv4LL Stack) with UID 170 and GID 170.
>>> 
[120/152] Installing avahi-0:0.9~rc5-9. 100% |  18.6 MiB/s |   1.4 MiB |  00m00s
[121/152] Installing cups-0:2.4.20-17.3 100% |  49.2 MiB/s |  13.3 MiB |  00m00s
[122/152] Installing gtk3-0:3.24.52-12. 100% | 146.2 MiB/s |  14.8 MiB |  00m00s
[123/152] Installing libffi-devel-0:3.8 100% |   3.2 MiB/s |  38.9 KiB |  00m00s
[124/152] Installing sqlite-devel-0:3.5 100% |  42.5 MiB/s | 739.9 KiB |  00m00s
[125/152] Installing libxcrypt-devel-0: 100% |   2.4 MiB/s |  35.0 KiB |  00m00s
[126/152] Installing glibc-devel-0:2.44 100% |  18.6 MiB/s |   2.9 MiB |  00m00s
[127/152] Installing libsepol-devel-0:3 100% |   3.3 MiB/s | 129.0 KiB |  00m00s
[128/152] Installing libselinux-devel-0 100% |   2.4 MiB/s | 162.7 KiB |  00m00s
[129/152] Installing util-linux-devel-0 100% | 186.6 MiB/s |  25.9 MiB |  00m00s
[130/152] Installing glib-devel-0:2.90. 100% | 189.7 MiB/s |  76.1 MiB |  00m00s
[131/152] Installing iso-codes-0:4.18.0 100% |  53.5 MiB/s |  21.6 MiB |  00m00s
[132/152] Installing ibus-0:1.5.35-1.1. 100% |  71.0 MiB/s |   5.1 MiB |  00m00s
[133/152] Installing ibus-devel-0:1.5.3 100% |  94.9 MiB/s |   3.0 MiB |  00m00s
[134/152] Installing xkeyboard-config-0 100% |  36.5 MiB/s |   3.3 MiB |  00m00s
[135/152] Installing xorg-server-xvfb-0 100% |  83.1 MiB/s |   1.9 MiB |  00m00s
[136/152] Installing which-0:2.23-3.32. 100% |   4.1 MiB/s |  84.0 KiB |  00m00s
[137/152] Installing glibc-locale-0:2.4 100% | 174.8 MiB/s | 986.7 MiB |  00m06s
[138/152] Installing glibc-locale-base- 100% | 113.1 MiB/s |   6.2 MiB |  00m00s
[139/152] Removing glib-0:2.87.1-17.1.o 100% |   3.5 KiB/s |  68.0   B |  00m00s
[140/152] Removing libmount-0:2.42.4-17 100% | 357.0   B/s |   5.0   B |  00m00s
[141/152] Removing systemd-libs-0:262.2 100% |   1.5 KiB/s |  14.0   B |  00m00s
[142/152] Removing libselinux-0:3.10-8. 100% | 400.0   B/s |   4.0   B |  00m00s
[143/152] Removing libblkid-0:2.42.4-17 100% | 666.0   B/s |   4.0   B |  00m00s
[144/152] Removing libsmartcols-0:2.42. 100% | 571.0   B/s |   4.0   B |  00m00s
[145/152] Removing pcre2-0:10.49-15.2.o 100% |   4.5 KiB/s |  32.0   B |  00m00s
[146/152] Removing python3-0:3.14.9-16. 100% | 923.0   B/s |  12.0   B |  00m00s
[147/152] Removing python3-libs-0:3.14. 100% |   5.1 KiB/s |   2.3 KiB |  00m00s
[148/152] Removing sqlite-0:3.54.1-11.2 100% |   1.7 KiB/s |  14.0   B |  00m00s
[149/152] Removing libuuid-0:2.42.4-17. 100% | 875.0   B/s |   7.0   B |  00m00s
[150/152] Removing libffi-0:3.8.0-8.10. 100% | 700.0   B/s |   7.0   B |  00m00s
[151/152] Removing zlib-ng-compat-0:2.3 100% | 666.0   B/s |  10.0   B |  00m00s
[152/152] Removing glibc-0:2.44+git2026 100% |  36.0   B/s | 126.0   B |  00m03s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### test-prerequisites-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
xorg-server-xvfb-21.1.21-5.7.or.x86_64
which-2.23-3.32.or.x86_64
dbus-tools-1.16.6-20.2.or.x86_64
glibc-locale-2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus ibus-devel
```

Exit: 0.

```text
ibus-1.5.35-1.1.nor.it20261201on.x86_64
ibus-devel-1.5.35-1.1.nor.it20261201on.x86_64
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
ibus-devel 0:1.5.35-1.1.nor.it20261201on.x86_64
libgcc-s 0:16.2.0-16.4.or.x86_64
libstdc++ 0:16.2.0-16.4.or.x86_64
libgpg-error 0:1.61-6.2.or.x86_64
ncurses 0:6.5-9.46.or.x86_64
bash 0:5.3.3-9.3.or.x86_64
bzip2 0:1.0.8-3.107.or.x86_64
zstd 0:1.5.7-5.7.or.x86_64
readline 0:8.3-5.72.or.x86_64
xz 0:5.8.4-7.3.or.x86_64
libxml2 0:2.14.5-8.70.or.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
gmp 0:6.3.0-3.105.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
xorg-server-xvfb 0:21.1.21-5.7.or.x86_64
libunistring 0:1.4.2-6.10.or.x86_64
libidn2 0:2.3.8-6.8.or.x86_64
nettle 0:3.10.2-3.104.or.x86_64
… 131 output lines omitted here; the complete original log is linked below …
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
libev 0:4.33-6.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
libtirpc 0:1.3.7-4.137.or.x86_64
libsoup 0:3.7.1-9.20.or.x86_64
tinysparql 0:3.10.1-8.21.or.x86_64
duktape 0:2.7.0-6.3.or.x86_64
libdaemon 0:0.14-9.3.or.x86_64
libevent 0:2.1.12-3.111.or.x86_64
libsepol 0:3.10-5.104.or.x86_64
gzip 0:1.14-4.112.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
polkit 0:126-8.3.or.x86_64
liblastlog2 0:2.42.4-17.11.or.x86_64
kbd 0:2.9.0-8.21.or.x86_64
systemd-udev 0:262.2-29.10.or.x86_64
libusb 0:1.0.29-5.3.or.x86_64
libgusb 0:0.4.9-4.26.or.x86_64
libgudev 0:238-6.3.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
linux-headers 0:7.3.5-14.2.or.x86_64
cmake-filesystem 0:4.4.5-19.4.or.x86_64
color-rpm-macros 0:1-2.27.or.noarch
colord 0:1.4.8-10.23.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
pcre2-devel 0:10.49-15.21.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
hicolor-icon-theme 0:0.18-5.3.or.noarch
avahi 0:0.9~rc5-9.3.or.x86_64
cups 0:2.4.20-17.3.or.x86_64
gtk3 0:3.24.52-12.1.or.x86_64
libffi-devel 0:3.8.0-8.11.or.x86_64
sqlite-devel 0:3.54.1-11.4.or.x86_64
libxcrypt-devel 0:4.5.2-7.24.or.x86_64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
libsepol-devel 0:3.10-5.104.or.x86_64
libselinux-devel 0:3.10-8.94.or.x86_64
util-linux-devel 0:2.42.4-17.11.or.x86_64
glib-devel 0:2.90.2-19.4.or.x86_64
iso-codes 0:4.18.0-7.21.or.noarch
ibus 0:1.5.35-1.1.nor.it20261201on.x86_64
glibc-locale 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /etc/dconf/db/ibus.d/00-upstream-settings /etc/dconf/profile/ibus /usr/bin/ibus-desktop-testing-runner /usr/libexec/ibus-dconf /usr/libexec/ibus-desktop-testing-autostart /usr/libexec/ibus-desktop-testing-module /usr/libexec/installed-tests/ibus/ibus-bus /usr/libexec/installed-tests/ibus/ibus-compose /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/libexec/installed-tests/ibus/ibus-config /usr/libexec/installed-tests/ibus/ibus-configservice /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/libexec/installed-tests/ibus/ibus-factory /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/libexec/installed-tests/ibus/ibus-keynames /usr/libexec/installed-tests/ibus/ibus-registry /usr/libexec/installed-tests/ibus/ibus-serializable /usr/libexec/installed-tests/ibus/ibus-share /usr/libexec/installed-tests/ibus/ibus-util /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/GConf/gsettings/ibus.convert /usr/share/glib-2.0/schemas/org.freedesktop.ibus.gschema.xml /usr/share/ibus/component/dconf.xml /usr/share/ibus/tests/100-ibus-ci.rules /usr/share/ibus/tests/org.freedesktop.IBus.Desktop.Testing.desktop /usr/share/installed-tests/ibus/ibus-bus.test /usr/share/installed-tests/ibus/ibus-compose-locales.test /usr/share/installed-tests/ibus/ibus-compose.basic /usr/share/installed-tests/ibus/ibus-compose.basic2 /usr/share/installed-tests/ibus/ibus-compose.emoji /usr/share/installed-tests/ibus/ibus-compose.env /usr/share/installed-tests/ibus/ibus-compose.usmin /usr/share/installed-tests/ibus/ibus-compose.usmin2 /usr/share/installed-tests/ibus/ibus-config.test /usr/share/installed-tests/ibus/ibus-configservice.test /usr/share/installed-tests/ibus/ibus-engine-switch.test /usr/share/installed-tests/ibus/ibus-factory.test /usr/share/installed-tests/ibus/ibus-inputcontext-create.test /usr/share/installed-tests/ibus/ibus-inputcontext.test /usr/share/installed-tests/ibus/ibus-keynames.test /usr/share/installed-tests/ibus/ibus-registry.test /usr/share/installed-tests/ibus/ibus-serializable.test /usr/share/installed-tests/ibus/ibus-share.test /usr/share/installed-tests/ibus/ibus-util.test /usr/share/installed-tests/ibus/libinput-test.yml /usr/share/installed-tests/ibus/xkb-latin-layouts.test /usr/share/man/man5/00-upstream-settings.5.gz /usr/share/man/man5/ibus.5.gz
```

Exit: 0.

```text
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
```

#### rpm-verify

```sh
rpm -V ibus ibus-devel
```

Exit: 0.

```text

```

#### smoke-0

```sh
ibus version
```

Exit: 0.

```text
IBus 1.5.35
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /etc/dconf/db/ibus.d/00-upstream-settings /etc/dconf/profile/ibus /usr/bin/ibus-desktop-testing-runner /usr/libexec/ibus-dconf /usr/libexec/ibus-desktop-testing-autostart /usr/libexec/ibus-desktop-testing-module /usr/libexec/installed-tests/ibus/ibus-bus /usr/libexec/installed-tests/ibus/ibus-compose /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/libexec/installed-tests/ibus/ibus-config /usr/libexec/installed-tests/ibus/ibus-configservice /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/libexec/installed-tests/ibus/ibus-factory /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/libexec/installed-tests/ibus/ibus-keynames /usr/libexec/installed-tests/ibus/ibus-registry /usr/libexec/installed-tests/ibus/ibus-serializable /usr/libexec/installed-tests/ibus/ibus-share /usr/libexec/installed-tests/ibus/ibus-util /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/GConf/gsettings/ibus.convert /usr/share/glib-2.0/schemas/org.freedesktop.ibus.gschema.xml /usr/share/ibus/component/dconf.xml /usr/share/ibus/tests/100-ibus-ci.rules /usr/share/ibus/tests/org.freedesktop.IBus.Desktop.Testing.desktop /usr/share/installed-tests/ibus/ibus-bus.test /usr/share/installed-tests/ibus/ibus-compose-locales.test /usr/share/installed-tests/ibus/ibus-compose.basic /usr/share/installed-tests/ibus/ibus-compose.basic2 /usr/share/installed-tests/ibus/ibus-compose.emoji /usr/share/installed-tests/ibus/ibus-compose.env /usr/share/installed-tests/ibus/ibus-compose.usmin /usr/share/installed-tests/ibus/ibus-compose.usmin2 /usr/share/installed-tests/ibus/ibus-config.test /usr/share/installed-tests/ibus/ibus-configservice.test /usr/share/installed-tests/ibus/ibus-engine-switch.test /usr/share/installed-tests/ibus/ibus-factory.test /usr/share/installed-tests/ibus/ibus-inputcontext-create.test /usr/share/installed-tests/ibus/ibus-inputcontext.test /usr/share/installed-tests/ibus/ibus-keynames.test /usr/share/installed-tests/ibus/ibus-registry.test /usr/share/installed-tests/ibus/ibus-serializable.test /usr/share/installed-tests/ibus/ibus-share.test /usr/share/installed-tests/ibus/ibus-util.test /usr/share/installed-tests/ibus/libinput-test.yml /usr/share/installed-tests/ibus/xkb-latin-layouts.test /usr/share/man/man5/00-upstream-settings.5.gz /usr/share/man/man5/ibus.5.gz
```

Exit: 0.

```text
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
ibus
```

#### inventory-rpm-integrity

```sh
rpm -V ibus ibus-devel
```

Exit: 0.

```text

```

#### entry-00000

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-bus /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=136 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S551448b94769571c6a6a8248718b1cca
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..16
# Start of ibus tests
ok 1 /ibus/list-engines
ok 2 /ibus/list-active-engines
ok 3 /ibus/create-input-context-async
ok 4 /ibus/get-engines-by-names
ok 5 /ibus/get-address
ok 6 /ibus/get-current-input-context
ok 7 /ibus/get-engines
ok 8 /ibus/get-global-engine
ok 9 /ibus/set-preload-engines
# DEBUG: start
# DEBUG: request name returned 1: 
# DEBUG: got ownership
# DEBUG: ibus_bus_request_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=, new=:1.7
# DEBUG: ibus_bus_name_has_owner_async_finish: OK
# DEBUG: ibus_bus_name_get_name_owner_async_finish: OK
# DEBUG: ibus_bus_release_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=:1.7, new=
# DEBUG: ibus_bus_add_match_finish: OK
# DEBUG: ibus_bus_remove_match_finish: OK
# DEBUG: ibus_bus_current_input_context_finish: OK
# DEBUG: ibus_bus_list_engines_finish: OK
# DEBUG: ibus_bus_list_active_engines_finish: OK
# DEBUG: ibus_bus_get_use_sys_layout_finish: OK
# DEBUG: ibus_bus_get_use_global_engine_finish: OK
# DEBUG: ibus_bus_is_global_engine_enabled_finish: OK
# DEBUG: ibus_bus_set_global_engine_finish: OK
# DEBUG: ibus_bus_get_global_engine_finish: OK
# DEBUG: ibus_bus_preload_engines_async_finish: OK
# DEBUG: finish_get_address_async: OK
# DEBUG: finish_get_current_input_context_async: OK
# DEBUG: finish_get_engines_async: OK
# DEBUG: finish_get_prop_global_engine_async: OK
# DEBUG: finish_set_preload_engines_async: OK
# DEBUG: ibus_bus_exit_finish: OK socket file: monitored
# IBUS-DEBUG: _connection_closed_cb: Underlying GIOStream returned 0 bytes on an async read
# DEBUG: IBus socket file is deleted
# DEBUG: IBus socket file is created
# DEBUG: IBus socket file is changed
ok 10 /ibus/async-apis
# slow test /ibus/async-apis executed in 1.65 secs
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=136 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
ok 14 /ibus/bus-new-async/create-input-context-async
ok 15 /ibus/bus-new-async/get-engines-by-names
# DEBUG: start
ok 16 /ibus/bus-new-async/async-apis
# End of bus-new-async tests
# End of ibus tests
```

#### entry-00001

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[206]: [session uid=2000 pid=206 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=208 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[206]: [session uid=2000 pid=206 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S3b4b57e16e7b1c308d67259f9aa2ea89
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/01903 [0;32mPASS[0m expected: 1FEF typed: 1FEF
# 00002/01903 [0;32mPASS[0m expected: 0060 typed: 0060
# 00003/01903 [0;32mPASS[0m expected: 1FBA typed: 1FBA
# 00004/01903 [0;32mPASS[0m expected: 1FC8 typed: 1FC8
# 00005/01903 [0;32mPASS[0m expected: 1FCA typed: 1FCA
# 00006/01903 [0;32mPASS[0m expected: 1FDA typed: 1FDA
… 1912 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 384 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 38 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 35 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 11 output lines omitted here; the complete original log is linked below …
# 00002/00002 [0;32mPASS[0m expected: 04DD typed: 04DD
# 00001/00008 [0;32mPASS[0m expected: 005E typed: 005E
# 00002/00008 [0;32mPASS[0m expected: 00E2 typed: 00E2
# 00003/00008 [0;32mPASS[0m expected: 005E typed: 005E
# 00004/00008 [0;32mPASS[0m expected: 007E typed: 007E
# 00005/00008 [0;32mPASS[0m expected: 00E3 typed: 00E3
# 00006/00008 [0;32mPASS[0m expected: 007E typed: 007E
# 00007/00008 [0;32mPASS[0m expected: 00E2 typed: 00E2
# 00008/00008 [0;32mPASS[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S43675e306628395099fb49e7e1cbc4f7
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# IBUS-DEBUG: Deleting same compose output for same sequence.
# {U+61, } {U+61, }
# 
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00009 [0;32mPASS[0m expected: 0061 typed: 0061
# 00002/00009 [0;32mPASS[0m expected: 222D typed: 222D
# 00003/00009 [0;32mPASS[0m expected: 222C typed: 222C
# 00004/00009 [0;32mPASS[0m expected: 222B typed: 222B
# 00005/00009 [0;32mPASS[0m expected: 264C typed: 264C
# 00006/00009 [0;32mPASS[0m expected: 2230 typed: 2230
# 00007/00009 [0;32mPASS[0m expected: 222F typed: 222F
# 00008/00009 [0;32mPASS[0m expected: 222E typed: 222E
# 00009/00009 [0;32mPASS[0m expected: 264D typed: 264D
# 00001/00003 [0;32mPASS[0m expected: 1F5FC[1] typed: 1F5FC
# 00002/00003 [0;32mPASS[0m expected: 0028[6] typed: 0028
# 00003/00003 [0;32mPASS[0m expected: 002A[55] typed: 002A
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.emoji:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f6ff528.cache
```

#### entry-00002

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-config /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=336 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S14dbac3f4be8cdd8245a525fe3d559e0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=344 comm="/usr/libexec/ibus-dconf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Successfully activated service 'ca.desrt.dconf'
ok 2 /ibus/config-set-get
# End of ibus tests
```

#### entry-00003

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-configservice /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[384]: [session uid=2000 pid=384 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=386 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[384]: [session uid=2000 pid=384 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S31a38dc6c5f2e4da24f33267190ad5b2
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/configservice
# slow test /ibus/configservice executed in 1.01 secs
# End of ibus tests
```

#### entry-00004

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[429]: [session uid=2000 pid=429 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=431 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[429]: [session uid=2000 pid=429 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sa0bb408eb5290632e02c24c85b8eeaf4
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..5
# Start of ibus tests
# Start of engine-switch tests
# Test on (null)
ok 1 /ibus/engine-switch/test-init
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# Initial engine name: (null)
ok 2 /ibus/engine-switch/global-engine
ok 3 /ibus/engine-switch/context-engine
ok 4 /ibus/engine-switch/context-engine-set-by-global
ok 5 /ibus/engine-switch/context-engine-set-by-focus
# End of engine-switch tests
# End of ibus tests
```

#### entry-00005

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-factory /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[478]: [session uid=2000 pid=478 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=480 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[478]: [session uid=2000 pid=478 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S1ede19192e4ff39732184cd1193f181e
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.01 secs
# End of ibus tests
```

#### entry-00006

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[523]: [session uid=2000 pid=523 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=525 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[523]: [session uid=2000 pid=523 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sc0af8f3bcb35cefa6ca629e21e3d9d06
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/input_context_async_create_success
# DEBUG: error = Connection is closed.
ok 2 /ibus/input_context_async_create_failed
# End of ibus tests
```

#### entry-00007

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[569]: [session uid=2000 pid=569 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=571 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[569]: [session uid=2000 pid=569 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S60c27b4ccc5c9394f6f4148bc77dbd4b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# DEBUG: Use 'dummy' for testing.
ok 1 /ibus/input_context
# DEBUG: start
# DEBUG: ibus_context_get_engine_async_finish: OK
# DEBUG: ibus_context_process_key_event_async_finish: OK
ok 2 /ibus/input_context_async_with_callback
# End of ibus tests
```

#### entry-00008

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-keynames /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[614]: [session uid=2000 pid=614 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=616 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[614]: [session uid=2000 pid=614 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S76134fc8b62caa80ae60ec8c12fc7168
1..1
# Start of ibus tests
ok 1 /ibus/keyname
# End of ibus tests
```

#### entry-00009

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-registry /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[656]: [session uid=2000 pid=656 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=658 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[656]: [session uid=2000 pid=656 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S26a30739c72cfff631d8cbab8f3ec0b1
1..1
ok 1 /ibus-registry
```

#### entry-00010

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-serializable /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[698]: [session uid=2000 pid=698 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=700 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[698]: [session uid=2000 pid=698 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S82b7111f0c6f8a4fb39a0842011421d1
1..7
# Start of ibus tests
ok 1 /ibus/varianttypeinfo
ok 2 /ibus/attrlist
ok 3 /ibus/text
ok 4 /ibus/enginedesc
ok 5 /ibus/lookuptable
ok 6 /ibus/property
ok 7 /ibus/attachment
# End of ibus tests
```

#### entry-00011

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-share /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[740]: [session uid=2000 pid=740 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=742 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[740]: [session uid=2000 pid=740 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S36b259c02504cdf4f17d47c36ee6cde9
1..1
# Start of ibus tests
ok 1 /ibus/marchine-id
# End of ibus tests
```

#### entry-00012

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-util /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[782]: [session uid=2000 pid=782 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=784 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[782]: [session uid=2000 pid=782 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se56b8e389ce62ce5fa41510f17ab81e5
1..1
ok 1 /ibus-util
# slow test /ibus-util executed in 0.52 secs
```

#### entry-00013

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/installed-tests/ibus --tap
```

Exit: 77.

```text
dbus-daemon[824]: [session uid=2000 pid=824 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=826 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[824]: [session uid=2000 pid=824 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
which: no setxkbmap in (/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin)
# skip No setxkbmap
```

#### entry-00015

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose
```

Exit: 0.

```text
dbus-daemon[868]: [session uid=2000 pid=868 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=870 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[868]: [session uid=2000 pid=868 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se585f0b8ed945ce4d81d9e8661bbc7f2
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8:: # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/ibus/x86_64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/ibus/xkb-latin-layouts.test — Skipped by upstream (exit 77)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/installed-tests/ibus --tap
```

Exit: 77.

**Output:**

```text
dbus-daemon[824]: [session uid=2000 pid=824 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=826 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[824]: [session uid=2000 pid=824 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
which: no setxkbmap in (/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin)
# skip No setxkbmap
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/bin/ibus-desktop-testing-runner — Manual interaction required</summary>

Desktop integration runner needs an actual desktop/autostart session; private Xvfb compose tests are accounted separately.

Prerequisites: running desktop session with IBus autostart and configured input engines; operator desktop/input-method interaction.

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11"
}
```

**Candidate command and known arguments (not executed):**

```sh
/usr/bin/ibus-desktop-testing-runner
```

Exit: not applicable. No process output exists because the entry was not executed.

</details>

<details open>
<summary>/usr/libexec/installed-tests/ibus/ibus-compose — Passed with upstream skips (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose
```

Exit: 0.

**Output:**

```text
dbus-daemon[868]: [session uid=2000 pid=868 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=870 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[868]: [session uid=2000 pid=868 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se585f0b8ed945ce4d81d9e8661bbc7f2
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8:: # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/ibus/ibus-bus.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-bus /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=136 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S551448b94769571c6a6a8248718b1cca
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..16
# Start of ibus tests
ok 1 /ibus/list-engines
ok 2 /ibus/list-active-engines
ok 3 /ibus/create-input-context-async
ok 4 /ibus/get-engines-by-names
ok 5 /ibus/get-address
ok 6 /ibus/get-current-input-context
ok 7 /ibus/get-engines
ok 8 /ibus/get-global-engine
ok 9 /ibus/set-preload-engines
# DEBUG: start
# DEBUG: request name returned 1: 
# DEBUG: got ownership
# DEBUG: ibus_bus_request_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=, new=:1.7
# DEBUG: ibus_bus_name_has_owner_async_finish: OK
# DEBUG: ibus_bus_name_get_name_owner_async_finish: OK
# DEBUG: ibus_bus_release_name_async_finish: OK
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.IBusBusTest, old=:1.7, new=
# DEBUG: ibus_bus_add_match_finish: OK
# DEBUG: ibus_bus_remove_match_finish: OK
# DEBUG: ibus_bus_current_input_context_finish: OK
# DEBUG: ibus_bus_list_engines_finish: OK
# DEBUG: ibus_bus_list_active_engines_finish: OK
# DEBUG: ibus_bus_get_use_sys_layout_finish: OK
# DEBUG: ibus_bus_get_use_global_engine_finish: OK
# DEBUG: ibus_bus_is_global_engine_enabled_finish: OK
# DEBUG: ibus_bus_set_global_engine_finish: OK
# DEBUG: ibus_bus_get_global_engine_finish: OK
# DEBUG: ibus_bus_preload_engines_async_finish: OK
# DEBUG: finish_get_address_async: OK
# DEBUG: finish_get_current_input_context_async: OK
# DEBUG: finish_get_engines_async: OK
# DEBUG: finish_get_prop_global_engine_async: OK
# DEBUG: finish_set_preload_engines_async: OK
# DEBUG: ibus_bus_exit_finish: OK socket file: monitored
# IBUS-DEBUG: _connection_closed_cb: Underlying GIOStream returned 0 bytes on an async read
# DEBUG: IBus socket file is deleted
# DEBUG: IBus socket file is created
# DEBUG: IBus socket file is changed
ok 10 /ibus/async-apis
# slow test /ibus/async-apis executed in 1.65 secs
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=136 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[134]: [session uid=2000 pid=134 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
ok 14 /ibus/bus-new-async/create-input-context-async
ok 15 /ibus/bus-new-async/get-engines-by-names
# DEBUG: start
ok 16 /ibus/bus-new-async/async-apis
# End of bus-new-async tests
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-compose-locales.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose-locales /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[206]: [session uid=2000 pid=206 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=208 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[206]: [session uid=2000 pid=206 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S3b4b57e16e7b1c308d67259f9aa2ea89
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/01903 [0;32mPASS[0m expected: 1FEF typed: 1FEF
# 00002/01903 [0;32mPASS[0m expected: 0060 typed: 0060
# 00003/01903 [0;32mPASS[0m expected: 1FBA typed: 1FBA
# 00004/01903 [0;32mPASS[0m expected: 1FC8 typed: 1FC8
# 00005/01903 [0;32mPASS[0m expected: 1FCA typed: 1FCA
# 00006/01903 [0;32mPASS[0m expected: 1FDA typed: 1FDA
… 1912 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 384 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 38 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 35 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 11 output lines omitted here; the complete original log is linked below …
# 00002/00002 [0;32mPASS[0m expected: 04DD typed: 04DD
# 00001/00008 [0;32mPASS[0m expected: 005E typed: 005E
# 00002/00008 [0;32mPASS[0m expected: 00E2 typed: 00E2
# 00003/00008 [0;32mPASS[0m expected: 005E typed: 005E
# 00004/00008 [0;32mPASS[0m expected: 007E typed: 007E
# 00005/00008 [0;32mPASS[0m expected: 00E3 typed: 00E3
# 00006/00008 [0;32mPASS[0m expected: 007E typed: 007E
# 00007/00008 [0;32mPASS[0m expected: 00E2 typed: 00E2
# 00008/00008 [0;32mPASS[0m expected: 00E3 typed: 00E3
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S43675e306628395099fb49e7e1cbc4f7
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
# Test on (null)
ok 1 /ibus-compose/test-init
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# Entry emits "focus-in-event" signal
# set_engine() is calling
# IBUS-DEBUG: Deleting same compose output for same sequence.
# {U+61, } {U+61, }
# 
# engine_focus_in_cb
# engine_focus_out_cb
# engine_focus_in_cb
# 00001/00009 [0;32mPASS[0m expected: 0061 typed: 0061
# 00002/00009 [0;32mPASS[0m expected: 222D typed: 222D
# 00003/00009 [0;32mPASS[0m expected: 222C typed: 222C
# 00004/00009 [0;32mPASS[0m expected: 222B typed: 222B
# 00005/00009 [0;32mPASS[0m expected: 264C typed: 264C
# 00006/00009 [0;32mPASS[0m expected: 2230 typed: 2230
# 00007/00009 [0;32mPASS[0m expected: 222F typed: 222F
# 00008/00009 [0;32mPASS[0m expected: 222E typed: 222E
# 00009/00009 [0;32mPASS[0m expected: 264D typed: 264D
# 00001/00003 [0;32mPASS[0m expected: 1F5FC[1] typed: 1F5FC
# 00002/00003 [0;32mPASS[0m expected: 0028[6] typed: 0028
# 00003/00003 [0;32mPASS[0m expected: 002A[55] typed: 002A
ok 2 /ibus-compose/en_US.UTF-8:ibus-compose.emoji:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f6ff528.cache
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-config.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-config /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=336 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S14dbac3f4be8cdd8245a525fe3d559e0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=344 comm="/usr/libexec/ibus-dconf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[334]: [session uid=2000 pid=334 pidfd=5] Successfully activated service 'ca.desrt.dconf'
ok 2 /ibus/config-set-get
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-configservice.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-configservice /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[384]: [session uid=2000 pid=384 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=386 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[384]: [session uid=2000 pid=384 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S31a38dc6c5f2e4da24f33267190ad5b2
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/configservice
# slow test /ibus/configservice executed in 1.01 secs
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-engine-switch.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-engine-switch /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[429]: [session uid=2000 pid=429 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=431 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[429]: [session uid=2000 pid=429 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sa0bb408eb5290632e02c24c85b8eeaf4
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..5
# Start of ibus tests
# Start of engine-switch tests
# Test on (null)
ok 1 /ibus/engine-switch/test-init
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# Initial engine name: (null)
ok 2 /ibus/engine-switch/global-engine
ok 3 /ibus/engine-switch/context-engine
ok 4 /ibus/engine-switch/context-engine-set-by-global
ok 5 /ibus/engine-switch/context-engine-set-by-focus
# End of engine-switch tests
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-factory.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-factory /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[478]: [session uid=2000 pid=478 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=480 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[478]: [session uid=2000 pid=478 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S1ede19192e4ff39732184cd1193f181e
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.01 secs
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-inputcontext-create.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[523]: [session uid=2000 pid=523 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=525 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[523]: [session uid=2000 pid=523 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sc0af8f3bcb35cefa6ca629e21e3d9d06
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/input_context_async_create_success
# DEBUG: error = Connection is closed.
ok 2 /ibus/input_context_async_create_failed
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-inputcontext.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[569]: [session uid=2000 pid=569 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=571 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[569]: [session uid=2000 pid=569 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S60c27b4ccc5c9394f6f4148bc77dbd4b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
# IBUS-WARNING: ibus_bus_call_sync: org.freedesktop.DBus.Properties.Get: GDBus.Error:org.freedesktop.DBus.Error.Failed: No global engine.
# DEBUG: Use 'dummy' for testing.
ok 1 /ibus/input_context
# DEBUG: start
# DEBUG: ibus_context_get_engine_async_finish: OK
# DEBUG: ibus_context_process_key_event_async_finish: OK
ok 2 /ibus/input_context_async_with_callback
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-keynames.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-keynames /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[614]: [session uid=2000 pid=614 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=616 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[614]: [session uid=2000 pid=614 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S76134fc8b62caa80ae60ec8c12fc7168
1..1
# Start of ibus tests
ok 1 /ibus/keyname
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-registry.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-registry /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[656]: [session uid=2000 pid=656 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=658 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[656]: [session uid=2000 pid=656 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S26a30739c72cfff631d8cbab8f3ec0b1
1..1
ok 1 /ibus-registry
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-serializable.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-serializable /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[698]: [session uid=2000 pid=698 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=700 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[698]: [session uid=2000 pid=698 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S82b7111f0c6f8a4fb39a0842011421d1
1..7
# Start of ibus tests
ok 1 /ibus/varianttypeinfo
ok 2 /ibus/attrlist
ok 3 /ibus/text
ok 4 /ibus/enginedesc
ok 5 /ibus/lookuptable
ok 6 /ibus/property
ok 7 /ibus/attachment
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-share.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-share /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[740]: [session uid=2000 pid=740 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=742 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[740]: [session uid=2000 pid=740 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S36b259c02504cdf4f17d47c36ee6cde9
1..1
# Start of ibus tests
ok 1 /ibus/marchine-id
# End of ibus tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/ibus/ibus-util.test — Passed (exit 0)</summary>

Environment:

```json
{
  "GTK_IM_MODULE": "ibus",
  "XMODIFIERS": "@im=ibus",
  "GDK_BACKEND": "x11",
  "DISPLAY": ":99"
}
```

**Command and arguments:**

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-util /usr/share/installed-tests/ibus --tap
```

Exit: 0.

**Output:**

```text
dbus-daemon[782]: [session uid=2000 pid=782 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=784 comm="ibus-daemon --replace --xim --panel=disable --conf" label="unconfined_u:unconfined_r:spc_t:s0")
dbus-daemon[782]: [session uid=2000 pid=782 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Se56b8e389ce62ce5fa41510f17ab81e5
1..1
ok 1 /ibus-util
# slow test /ibus-util executed in 0.52 secs
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

