# ibus — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 12 | 12 | 0 |
| Passed with upstream skips | 2 | 2 | 0 |
| Skipped by upstream | 1 | 1 | 0 |
| Manual interaction required | 1 | 0 | 1 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201off.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.4 MiB/s |  23.2 MiB |  00m01s
Repositories loaded.
Package "glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.3.or.riscv64" is already installed.

Package                        Arch    Version                                 Repository        Size
Upgrading:
 glibc                         riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           4.0 MiB
   replacing glibc             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           4.0 MiB
 glibc-locale-base             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           6.2 MiB
   replacing glibc-locale-base riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           6.2 MiB
 systemd-libs                  riscv64 0:262.2-29.2.or                         Base           2.1 MiB
   replacing systemd-libs      riscv64 0:261.1-25.2.or                         Base           2.0 MiB
Installing:
 dbus-tools                    riscv64 0:1.16.2-18.1.or                        Base         312.2 KiB
 glibc-locale                  riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base         985.6 MiB
 ibus                          riscv64 0:1.5.35-1.1.nor.it20261201off          @commandline   4.7 MiB
 which                         riscv64 0:2.23-3.23.or                          Base          77.7 KiB
 xorg-server-xvfb              riscv64 0:21.1.21-5.6.or                        Base           1.7 MiB
Installing dependencies:
 at-spi2-core                  riscv64 0:2.58.2-5.13.or                        Base         984.0 KiB
 audit                         riscv64 0:4.2.1-9.2.or                          Base         923.9 KiB
 brotli                        riscv64 0:1.2.1-13.2.or                         Base         786.8 KiB
 cairo                         riscv64 0:1.18.4-3.42.or                        Base           1.6 MiB
… 209 output lines omitted here; the complete original log is linked below …
[43/88] Installing cairo-0:1.18.4-3.42. 100% |  63.1 MiB/s |   1.6 MiB |  00m00s
[44/88] Installing cairo-gobject-0:1.18 100% |   3.8 MiB/s |  38.6 KiB |  00m00s
[45/88] Installing shared-mime-info-0:2 100% |  62.3 MiB/s |   2.6 MiB |  00m00s
[46/88] Installing gdk-pixbuf-0:2.44.6- 100% |  16.0 MiB/s | 523.8 KiB |  00m00s
[47/88] Installing libnotify-0:0.8.7-4. 100% |   5.7 MiB/s | 116.6 KiB |  00m00s
[48/88] Installing libepoxy-0:1.5.10-5. 100% |  54.2 MiB/s |   1.1 MiB |  00m00s
[49/88] Installing wayland-egl-0:1.26.0 100% | 727.4 KiB/s |   6.5 KiB |  00m00s
[50/88] Installing graphite2-0:1.3.15-6 100% |  13.3 MiB/s | 163.3 KiB |  00m00s
[51/88] Installing harfbuzz-0:15.1.0-7. 100% |  64.8 MiB/s |   3.3 MiB |  00m00s
[52/88] Installing keyutils-0:1.6.3-6.3 100% |   8.2 MiB/s | 227.6 KiB |  00m00s
[53/88] Installing lmdb-libs-0:0.9.36-1 100% |   7.4 MiB/s |  83.2 KiB |  00m00s
[54/88] Installing mpfr-0:4.2.2-3.25.or 100% |  32.6 MiB/s | 501.0 KiB |  00m00s
[55/88] Installing gawk-0:5.4.0-7.9.or. 100% |  50.5 MiB/s |   3.0 MiB |  00m00s
[56/88] Installing audit-0:4.2.1-9.2.or 100% |  23.0 MiB/s | 941.4 KiB |  00m00s
[57/88] Installing dbus-broker-0:37-7.2 100% |   5.4 MiB/s | 209.6 KiB |  00m00s
[58/88] Installing json-glib-0:1.10.8-1 100% |   4.4 MiB/s | 229.7 KiB |  00m00s
[59/88] Installing libdatrie-0:0.2.13-3 100% |   5.2 MiB/s |  52.9 KiB |  00m00s
[60/88] Installing libthai-0:0.1.29-6.9 100% |  50.4 MiB/s | 774.8 KiB |  00m00s
[61/88] Installing pango-0:1.57.0-6.17. 100% |  38.6 MiB/s | 949.5 KiB |  00m00s
[62/88] Installing libev-0:4.33-6.2.or. 100% |  23.7 MiB/s | 315.6 KiB |  00m00s
[63/88] Installing libverto-libev-0:0.3 100% |   1.0 MiB/s |  10.7 KiB |  00m00s
[64/88] Installing systemd-pam-0:262.2- 100% |  65.0 MiB/s |   1.1 MiB |  00m00s
[65/88] Installing dbus-tools-0:1.16.2- 100% |  16.2 MiB/s | 316.0 KiB |  00m00s
[66/88] Installing systemd-0:262.2-29.2 100% |  14.5 MiB/s |  10.5 MiB |  00m01s
[67/88] Installing dbus-0:1.16.2-18.1.o 100% |  10.4 MiB/s | 575.7 KiB |  00m00s
[68/88] Installing dbus-common-0:1.16.2 100% | 434.8 KiB/s |  19.6 KiB |  00m00s
[69/88] Installing at-spi2-core-0:2.58. 100% |  22.5 MiB/s | 990.8 KiB |  00m00s
[70/88] Installing krb5-0:1.22.3-17.1.o 100% |  31.1 MiB/s |  21.7 MiB |  00m01s
[71/88] Installing libtirpc-0:1.3.7-4.3 100% |   4.3 MiB/s | 176.0 KiB |  00m00s
[72/88] Installing libsoup-0:3.7.1-9.13 100% |  17.8 MiB/s | 856.7 KiB |  00m00s
[73/88] Installing tinysparql-0:3.10.1- 100% |  35.7 MiB/s |   3.0 MiB |  00m00s
[74/88] Installing libpkgconf8-0:3.0.11 100% |   2.5 MiB/s | 103.5 KiB |  00m00s
[75/88] Installing pkgconf-0:3.0.11-9.1 100% |   4.5 MiB/s | 207.5 KiB |  00m00s
[76/88] Installing pkgconf-m4-0:3.0.11- 100% | 445.3 KiB/s |  15.1 KiB |  00m00s
[77/88] Installing pkgconf-pkg-config-0 100% |  56.4 KiB/s |   2.2 KiB |  00m00s
[78/88] Installing hicolor-icon-theme-0 100% |   1.2 MiB/s | 195.0 KiB |  00m00s
[79/88] Installing gtk3-0:3.24.51-10.13 100% |  93.4 MiB/s |  14.1 MiB |  00m00s
[80/88] Installing xkeyboard-config-0:2 100% |   5.5 MiB/s |   3.3 MiB |  00m01s
[81/88] Installing xorg-server-xvfb-0:2 100% |  40.6 MiB/s |   1.7 MiB |  00m00s
[82/88] Installing ibus-0:1.5.35-1.1.no 100% |  58.3 MiB/s |   4.7 MiB |  00m00s
[83/88] Installing which-0:2.23-3.23.or 100% |   1.3 MiB/s |  79.8 KiB |  00m00s
[84/88] Installing glibc-locale-0:2.44+ 100% | 160.4 MiB/s | 986.7 MiB |  00m06s
[85/88] Upgrading glibc-locale-base-0:2 100% | 719.2 KiB/s |   6.2 MiB |  00m09s
[86/88] Removing glibc-locale-base-0:2. 100% |  18.0   B/s |  44.0   B |  00m02s
[87/88] Removing systemd-libs-0:261.1-2 100% |   5.0   B/s |  16.0   B |  00m03s
[88/88] Removing glibc-0:2.44+git202611 100% |   6.0   B/s | 125.0   B |  00m18s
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
xorg-server-xvfb-21.1.21-5.6.or.riscv64
which-2.23-3.23.or.riscv64
dbus-tools-1.16.2-18.1.or.riscv64
glibc-locale-2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus
```

Exit: 0.

```text
ibus-1.5.35-1.1.nor.it20261201off.riscv64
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
update-alternatives 0:1.33-12.10.or.riscv64
lzo 0:2.10-4.3.or.riscv64
cairo 0:1.18.4-3.42.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
gdk-pixbuf 0:2.44.6-14.4.or.riscv64
libnotify 0:0.8.7-4.37.or.riscv64
libepoxy 0:1.5.10-5.2.or.riscv64
wayland-egl 0:1.26.0-10.2.or.riscv64
graphite2 0:1.3.15-6.1.or.riscv64
harfbuzz 0:15.1.0-7.3.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
lmdb-libs 0:0.9.36-12.5.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
gawk 0:5.4.0-7.9.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
dbus-broker 0:37-7.2.or.riscv64
json-glib 0:1.10.8-11.12.or.riscv64
libdatrie 0:0.2.13-3.17.or.riscv64
libthai 0:0.1.29-6.9.or.riscv64
pango 0:1.57.0-6.17.or.riscv64
… 92 output lines omitted here; the complete original log is linked below …
pcre2 0:10.49-15.2.or.riscv64
xz 0:5.8.4-7.3.or.riscv64
libunistring 0:1.4.2-6.9.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
which 0:2.23-3.23.or.riscv64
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
libxkbcommon 0:1.13.0-5.37.or.riscv64
wayland 0:1.26.0-10.2.or.riscv64
libcom_err 0:1.47.4-9.17.or.riscv64
libjpeg-turbo 0:3.2.1-10.1.or.riscv64
fribidi 0:1.0.16-7.11.or.riscv64
icu4c 0:79.1-9.2.or.riscv64
brotli 0:1.2.1-13.2.or.riscv64
freetype 0:2.14.3-7.10.or.riscv64
libverto 0:0.3.2-5.2.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
xkeyboard-config 0:2.46-3.40.or.riscv64
glibc-locale 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/ibus/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/ibus-1.5.35-1.1.nor.it20261201on.riscv64.rpm /bundle/rpms/ibus-devel-1.5.35-1.1.nor.it20261201on.riscv64.rpm xorg-server-xvfb which dbus-tools glibc-locale glibc-locale-base
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.7 MiB/s |  23.1 MiB |  00m01s
Repositories loaded.
Package "glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.3.or.riscv64" is already installed.

Package                        Arch    Version                                 Repository        Size
Upgrading:
 glib                          riscv64 0:2.87.1-17.5.or                        Base           5.5 MiB
   replacing glib              riscv64 0:2.87.1-17.1.or                        Base           5.5 MiB
 glibc                         riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           4.0 MiB
   replacing glibc             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           4.0 MiB
 glibc-locale-base             riscv64 0:2.44+git20261107.c5c6fc6f449d-26.4.or Base           6.2 MiB
   replacing glibc-locale-base riscv64 0:2.44+git20261107.c5c6fc6f449d-26.3.or Base           6.2 MiB
 libblkid                      riscv64 0:2.42.4-17.5.or                        Base         238.7 KiB
   replacing libblkid          riscv64 0:2.42.4-17.2.or                        Base         238.7 KiB
 libmount                      riscv64 0:2.42.4-17.5.or                        Base         342.5 KiB
   replacing libmount          riscv64 0:2.42.4-17.2.or                        Base         342.5 KiB
 libselinux                    riscv64 0:3.10-8.22.or                          Base         183.1 KiB
   replacing libselinux        riscv64 0:3.10-8.14.or                          Base         183.1 KiB
 libsmartcols                  riscv64 0:2.42.4-17.5.or                        Base         141.9 KiB
   replacing libsmartcols      riscv64 0:2.42.4-17.2.or                        Base         141.9 KiB
 libuuid                       riscv64 0:2.42.4-17.5.or                        Base          48.0 KiB
   replacing libuuid           riscv64 0:2.42.4-17.2.or                        Base          48.0 KiB
 pcre2                         riscv64 0:10.49-15.7.or                         Base           2.2 MiB
… 334 output lines omitted here; the complete original log is linked below …
[ 88/133] Installing libsoup-0:3.7.1-9. 100% |  20.9 MiB/s | 856.7 KiB |  00m00s
[ 89/133] Installing tinysparql-0:3.10. 100% |  45.3 MiB/s |   3.0 MiB |  00m00s
[ 90/133] Installing libsepol-0:3.10-5. 100% |  30.7 MiB/s | 628.0 KiB |  00m00s
[ 91/133] Installing gzip-0:1.14-4.25.o 100% |   7.9 MiB/s | 361.8 KiB |  00m00s
[ 92/133] Installing cracklib-0:2.10.3- 100% | 126.8 MiB/s |   9.0 MiB |  00m00s
[ 93/133] Installing pam-0:1.7.1-11.12. 100% |   9.4 MiB/s | 861.9 KiB |  00m00s
[ 94/133] Installing libpwquality-0:1.4 100% |   4.2 MiB/s |  93.6 KiB |  00m00s
[ 95/133] Installing openruyi-authselec 100% | 222.3 KiB/s |   4.7 KiB |  00m00s
[ 96/133] Installing liblastlog2-0:2.42 100% | 555.3 KiB/s |  25.5 KiB |  00m00s
[ 97/133] Upgrading libsmartcols-0:2.42 100% |   7.3 MiB/s | 142.8 KiB |  00m00s
[ 98/133] Installing linux-headers-0:7. 100% |  24.7 MiB/s |   7.1 MiB |  00m00s
[ 99/133] Installing cmake-filesystem-0 100% | 301.3 KiB/s |   9.9 KiB |  00m00s
[100/133] Installing pkgconf-m4-0:3.0.1 100% | 890.6 KiB/s |  15.1 KiB |  00m00s
[101/133] Installing pkgconf-pkg-config 100% | 146.6 KiB/s |   2.2 KiB |  00m00s
[102/133] Installing pcre2-devel-0:10.4 100% | 205.4 MiB/s |  79.9 MiB |  00m00s
[103/133] Installing zlib-ng-compat-dev 100% |  61.0 MiB/s |   6.1 MiB |  00m00s
[104/133] Installing hicolor-icon-theme 100% |   1.5 MiB/s | 195.0 KiB |  00m00s
[105/133] Installing gtk3-0:3.24.51-10. 100% |  78.8 MiB/s |  14.1 MiB |  00m00s
[106/133] Installing libffi-devel-0:3.8 100% |   1.4 MiB/s |  35.6 KiB |  00m00s
[107/133] Installing sqlite-devel-0:3.5 100% |  28.9 MiB/s | 739.9 KiB |  00m00s
[108/133] Installing libxcrypt-devel-0: 100% |   1.1 MiB/s |  35.0 KiB |  00m00s
[109/133] Installing glibc-devel-0:2.44 100% |  16.2 MiB/s |   2.8 MiB |  00m00s
[110/133] Installing libsepol-devel-0:3 100% |   3.3 MiB/s | 129.0 KiB |  00m00s
[111/133] Installing libselinux-devel-0 100% |   1.8 MiB/s | 162.7 KiB |  00m00s
[112/133] Installing util-linux-devel-0 100% | 213.0 MiB/s |  72.2 MiB |  00m00s
[113/133] Installing glib-devel-0:2.87. 100% | 217.1 MiB/s | 190.4 MiB |  00m01s
[114/133] Installing iso-codes-0:4.18.0 100% |  46.3 MiB/s |  21.6 MiB |  00m00s
[115/133] Installing ibus-0:1.5.35-1.1. 100% |  42.5 MiB/s |   4.9 MiB |  00m00s
[116/133] Installing ibus-devel-0:1.5.3 100% |  48.2 MiB/s |   3.0 MiB |  00m00s
[117/133] Installing xkeyboard-config-0 100% |  26.5 MiB/s |   3.3 MiB |  00m00s
[118/133] Installing xorg-server-xvfb-0 100% |  43.8 MiB/s |   1.7 MiB |  00m00s
[119/133] Installing which-0:2.23-3.23. 100% |   1.3 MiB/s |  79.8 KiB |  00m00s
[120/133] Installing glibc-locale-0:2.4 100% |  74.1 MiB/s | 986.7 MiB |  00m13s
[121/133] Upgrading glibc-locale-base-0 100% | 433.3 KiB/s |   6.2 MiB |  00m15s
[122/133] Removing glibc-locale-base-0: 100% |   1.2 KiB/s |  44.0   B |  00m00s
[123/133] Removing glib-0:2.87.1-17.1.o 100% |   1.3 KiB/s |  67.0   B |  00m00s
[124/133] Removing libmount-0:2.42.4-17 100% |  97.0   B/s |   4.0   B |  00m00s
[125/133] Removing sqlite-0:3.54.1-11.2 100% | 229.0   B/s |  14.0   B |  00m00s
[126/133] Removing libselinux-0:3.10-8. 100% |  36.0   B/s |   4.0   B |  00m00s
[127/133] Removing systemd-libs-0:261.1 100% | 500.0   B/s |  16.0   B |  00m00s
[128/133] Removing pcre2-0:10.49-15.2.o 100% |   1.0 KiB/s |  33.0   B |  00m00s
[129/133] Removing libblkid-0:2.42.4-17 100% | 119.0   B/s |   5.0   B |  00m00s
[130/133] Removing libuuid-0:2.42.4-17. 100% |  89.0   B/s |   6.0   B |  00m00s
[131/133] Removing libsmartcols-0:2.42. 100% | 108.0   B/s |   4.0   B |  00m00s
[132/133] Removing zlib-ng-compat-0:2.3 100% | 357.0   B/s |  10.0   B |  00m00s
[133/133] Removing glibc-0:2.44+git2026 100% |   2.0   B/s | 125.0   B |  00m45s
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
xorg-server-xvfb-21.1.21-5.6.or.riscv64
which-2.23-3.23.or.riscv64
dbus-tools-1.16.2-18.1.or.riscv64
glibc-locale-2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
glibc-locale-base-2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' ibus ibus-devel
```

Exit: 0.

```text
ibus-1.5.35-1.1.nor.it20261201on.riscv64
ibus-devel-1.5.35-1.1.nor.it20261201on.riscv64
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
libXcursor 0:1.2.3-4.2.or.riscv64
libXtst 0:1.2.5-5.4.or.riscv64
libXrandr 0:1.5.4-3.22.or.riscv64
libXinerama 0:1.1.6-8.7.or.riscv64
libglvnd 0:1.7.0-9.2.or.riscv64
libxkbfile 0:1.2.0-4.4.or.riscv64
xkbcomp 0:1.5.0-4.4.or.riscv64
libXcomposite 0:0.4.7-5.10.or.riscv64
python-pygobject 0:3.56.0-3.18.or.riscv64
shared-mime-info 0:2.4-5.21.or.riscv64
gdk-pixbuf 0:2.44.6-14.4.or.riscv64
libnotify 0:0.8.7-4.37.or.riscv64
json-glib 0:1.10.8-11.12.or.riscv64
libfdisk 0:2.42.4-17.5.or.riscv64
libXfont2 0:2.0.7-3.27.or.riscv64
libelf 0:0.196-18.8.or.riscv64
libmd 0:1.1.0-4.23.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
lzo 0:2.10-4.3.or.riscv64
… 119 output lines omitted here; the complete original log is linked below …
readline 0:8.3-5.6.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
python3-libs 0:3.14.9-14.2.or.riscv64
libxcb 0:1.17.0-6.13.or.riscv64
libX11 0:1.8.13-9.5.or.riscv64
pixman 0:0.46.4-10.2.or.riscv64
libcap-ng 0:0.8.5-4.26.or.riscv64
libxkbcommon 0:1.13.0-5.37.or.riscv64
wayland 0:1.26.0-10.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
tinysparql 0:3.10.1-8.12.or.riscv64
libsepol 0:3.10-5.28.or.riscv64
gzip 0:1.14-4.25.or.riscv64
cracklib 0:2.10.3-5.2.or.riscv64
pam 0:1.7.1-11.12.or.riscv64
libpwquality 0:1.4.5-10.11.or.riscv64
openruyi-authselect-profiles 0:1.6.1-13.6.or.noarch
liblastlog2 0:2.42.4-17.5.or.riscv64
libsmartcols 0:2.42.4-17.5.or.riscv64
linux-headers 0:7.3.5-14.2.or.riscv64
cmake-filesystem 0:4.4.5-19.3.or.riscv64
pkgconf-m4 0:3.0.11-9.1.or.noarch
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
pcre2-devel 0:10.49-15.7.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.11.or.riscv64
hicolor-icon-theme 0:0.18-5.2.or.noarch
gtk3 0:3.24.51-10.13.or.riscv64
libffi-devel 0:3.8.0-8.3.or.riscv64
sqlite-devel 0:3.54.1-11.3.or.riscv64
libxcrypt-devel 0:4.5.2-7.11.or.riscv64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libsepol-devel 0:3.10-5.28.or.riscv64
libselinux-devel 0:3.10-8.22.or.riscv64
util-linux-devel 0:2.42.4-17.5.or.riscv64
glib-devel 0:2.87.1-17.5.or.riscv64
iso-codes 0:4.18.0-7.12.or.noarch
ibus 0:1.5.35-1.1.nor.it20261201on.riscv64
ibus-devel 0:1.5.35-1.1.nor.it20261201on.riscv64
xkeyboard-config 0:2.46-3.40.or.riscv64
glibc-locale 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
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
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S5d441f7abc771c307f6da380459b0448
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
# slow test /ibus/async-apis executed in 2.23 secs
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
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
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=182 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S3c51af4669acd579b38eec1a4b60b1c7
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
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin2 # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
# Finished LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
ls: cannot access '*.cache': No such file or directory
# Starting LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S9ca995671b39adeeeba7c3c9fc4cda16
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 7 output lines omitted here; the complete original log is linked below …
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
… 5 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 7 output lines omitted here; the complete original log is linked below …
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
… 5 output lines omitted here; the complete original log is linked below …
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
ok 2 /ibus-compose/C.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S97b25ffd2f26aefd2cb123815b679b51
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
ok 2 /ibus-compose/C.UTF-8:ibus-compose.emoji:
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
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=307 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S397594c5633e6b852b8eb4303a3aa96e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=315 comm="/usr/libexec/ibus-dconf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'ca.desrt.dconf'
ok 2 /ibus/config-set-get
# End of ibus tests
```

#### entry-00003

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-configservice /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=357 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sd1d226dc02d2f9bbdc1297e1e23bdfb1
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
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=402 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S7e5075fd657c919db5bc79221f039214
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
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=451 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S2558e413630bfc63f35633f5fb16b6c1
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.00 secs
# End of ibus tests
```

#### entry-00006

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext-create /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=496 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sbf41b8d9d9df06f0d301d178a9e2c294
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/input_context_async_create_success
# DEBUG: error = The connection is closed
ok 2 /ibus/input_context_async_create_failed
# End of ibus tests
```

#### entry-00007

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-inputcontext /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=542 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sf87a6f7de9b22c508410b85b81284c86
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
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=587 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S26c3aa8c6f0831fd50309795e0cda069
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
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=629 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdc9362419aa727455a5e565d850e4f62
1..1
ok 1 /ibus-registry
```

#### entry-00010

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-serializable /usr/share/installed-tests/ibus --tap
```

Exit: 0.

```text
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=671 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S3f1fb8bc4822db18fb5e6901efd687a2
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
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=713 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S1690f74beea1030a4e5a7997cbb95e8e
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
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=755 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdddc2882ab1e62a7048751b184f3e2d6
1..1
ok 1 /ibus-util
```

#### entry-00013

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/xkb-latin-layouts /usr/share/installed-tests/ibus --tap
```

Exit: 77.

```text
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=797 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
which: no setxkbmap in (/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin)
# skip No setxkbmap
```

#### entry-00015

```sh
dbus-run-session -- sh -c 'ibus-daemon --replace --xim --panel=disable --config=default > "$HOME/ibus-daemon.log" 2>&1 & daemon=$!; trap '"'"'kill "$daemon" 2>/dev/null || :; cat "$HOME/ibus-daemon.log"'"'"' EXIT; ready=; for n in $(seq 1 100); do if ibus list-engine >/dev/null 2>&1; then ready=1; break; fi; sleep .1; done; test "$ready" = 1 || exit 125; backend=; for n in $(seq 1 100); do if gdbus call --address "$(ibus address)" --dest org.freedesktop.DBus --object-path /org/freedesktop/DBus --method org.freedesktop.DBus.NameHasOwner org.freedesktop.IBus.Config | grep -q true; then backend=1; break; fi; sleep .1; done; test "$backend" = 1 || exit 126; "$@"' sh /usr/libexec/installed-tests/ibus/ibus-compose
```

Exit: 0.

```text
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=841 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S88eb6830e0fbed5e3273a33a545ed14d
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/672ebd92633154b399432a714269d5a0ed00c782/artifacts/pr-ready-remaining-20261218/builds/ibus/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/ibus/ibus-compose-locales.test — Passed with upstream skips (exit 0)</summary>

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
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=182 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[180]: [session uid=2000 pid=180 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
# Starting LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S3c51af4669acd579b38eec1a4b60b1c7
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
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin2 # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
# Finished LANG=el_GR.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
ls: cannot access '*.cache': No such file or directory
# Starting LANG=fi_FI.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S9ca995671b39adeeeba7c3c9fc4cda16
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 7 output lines omitted here; the complete original log is linked below …
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
… 5 output lines omitted here; the complete original log is linked below …
# GLib-DEBUG: unsetenv() is not thread-safe and should not be used after threads are created
1..2
# Start of ibus-compose tests
… 7 output lines omitted here; the complete original log is linked below …
# engine_focus_in_cb
ok 2 /ibus-compose/C.UTF-8::ibus-compose.usmin # SKIP Your locale uses en_US compose table.
# End of ibus-compose tests
… 5 output lines omitted here; the complete original log is linked below …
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
ok 2 /ibus-compose/C.UTF-8:ibus-compose.basic2:ibus-compose.usmin
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 NO_LOAD_COMPOSE_FILE=ibus-compose.usmin COMPOSE_FILE=ibus-compose.basic2 /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 159826e8.cache
# Starting LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap
TAP version 14
# random seed: R02S97b25ffd2f26aefd2cb123815b679b51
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
ok 2 /ibus-compose/C.UTF-8:ibus-compose.emoji:
# End of ibus-compose tests
# Finished LANG=en_US.UTF-8 COMPOSE_FILE=ibus-compose.emoji /usr/libexec/installed-tests/ibus/ibus-compose /usr/share/installed-tests/ibus /usr/share/installed-tests/ibus --tap with 0
Clean 2f6ff528.cache
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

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
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=797 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[795]: [session uid=2000 pid=795 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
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
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=841 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[839]: [session uid=2000 pid=839 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S88eb6830e0fbed5e3273a33a545ed14d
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
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S5d441f7abc771c307f6da380459b0448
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
# slow test /ibus/async-apis executed in 2.23 secs
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.3' (uid=2000 pid=109 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
ok 11 /ibus/bus-new-async
# Start of bus-new-async tests
dbus-daemon[107]: [session uid=2000 pid=107 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
ok 12 /ibus/bus-new-async/list-engines
ok 13 /ibus/bus-new-async/list-active-engines
# DEBUG: name_owner_changed_cb: bus=:1.2, old=, new=:1.2
# DEBUG: name_owner_changed_cb: bus=:1.3, old=, new=:1.3
# DEBUG: name_owner_changed_cb: bus=:1.4, old=, new=:1.4
# DEBUG: name_owner_changed_cb: bus=org.freedesktop.IBus.Config, old=, new=:1.2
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
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=307 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S397594c5633e6b852b8eb4303a3aa96e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/create-config-async
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Activating service name='ca.desrt.dconf' requested by ':1.1' (uid=2000 pid=315 comm="/usr/libexec/ibus-dconf" label="kernel")
dbus-daemon[305]: [session uid=2000 pid=305 pidfd=5] Successfully activated service 'ca.desrt.dconf'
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
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=357 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[355]: [session uid=2000 pid=355 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sd1d226dc02d2f9bbdc1297e1e23bdfb1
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
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=402 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[400]: [session uid=2000 pid=400 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S7e5075fd657c919db5bc79221f039214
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
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=451 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[449]: [session uid=2000 pid=449 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S2558e413630bfc63f35633f5fb16b6c1
1..1
# Start of ibus tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 1 /ibus/factory
# slow test /ibus/factory executed in 1.00 secs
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
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=496 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[494]: [session uid=2000 pid=494 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sbf41b8d9d9df06f0d301d178a9e2c294
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
1..2
# Start of ibus tests
ok 1 /ibus/input_context_async_create_success
# DEBUG: error = The connection is closed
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
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=542 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[540]: [session uid=2000 pid=540 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sf87a6f7de9b22c508410b85b81284c86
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
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=587 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[585]: [session uid=2000 pid=585 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S26c3aa8c6f0831fd50309795e0cda069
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
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=629 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[627]: [session uid=2000 pid=627 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdc9362419aa727455a5e565d850e4f62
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
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=671 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[669]: [session uid=2000 pid=669 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S3f1fb8bc4822db18fb5e6901efd687a2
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
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=713 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[711]: [session uid=2000 pid=711 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02S1690f74beea1030a4e5a7997cbb95e8e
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
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Activating service name='org.freedesktop.portal.IBus' requested by ':1.0' (uid=2000 pid=755 comm="ibus-daemon --replace --xim --panel=disable --conf" label="kernel")
dbus-daemon[753]: [session uid=2000 pid=753 pidfd=5] Successfully activated service 'org.freedesktop.portal.IBus'
TAP version 14
# random seed: R02Sdddc2882ab1e62a7048751b184f3e2d6
1..1
ok 1 /ibus-util
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

