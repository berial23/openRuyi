# python-dbus-python — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 7 | 7 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.5 MiB/s |  23.3 MiB |  00m02s
Repositories loaded.
Package                                 Arch    Version                       Repository        Size
Upgrading:
 libffi                                 riscv64 0:3.8.0-8.5.or                @commandline  35.0 KiB
   replacing libffi                     riscv64 0:3.8.0-8.3.or                Base          35.0 KiB
 python-unversioned-command             noarch  0:3.15.2-18.14.or             @commandline  23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or              Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or             @commandline  23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or              Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or             @commandline  46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or              Base          43.1 MiB
Installing:
 at-spi2-core                           riscv64 0:2.58.2-5.14.or              @commandline 971.6 KiB
 python-dbus-python                     riscv64 0:1.5.1-2.1.nor.it20261201off @commandline 548.4 KiB
 python-packaging                       noarch  0:26.4-7.2.or                 @commandline   1.2 MiB
 python-pygobject                       riscv64 0:3.56.0-3.20.or              @commandline   1.2 MiB
Installing dependencies:
 audit                                  riscv64 0:4.2.1-9.2.or                Base         923.9 KiB
 dbus                                   riscv64 0:1.16.2-18.1.or              Base         571.8 KiB
 dbus-broker                            riscv64 0:37-7.2.or                   Base         208.7 KiB
 dbus-common                            noarch  0:1.16.2-18.1.or              Base          16.0 KiB
 dbus-tools                             riscv64 0:1.16.2-18.1.or              Base         312.2 KiB
… 31 output lines omitted here; the complete original log is linked below …
[10/19] libXext-0:1.3.7-7.11.or.riscv64 100% |   1.4 MiB/s |  41.6 KiB |  00m00s
[11/19] audit-0:4.2.1-9.2.or.riscv64    100% |   7.1 MiB/s | 386.4 KiB |  00m00s
[12/19] libcap-ng-0:0.8.5-4.26.or.riscv 100% |   1.0 MiB/s |  31.1 KiB |  00m00s
[13/19] libXau-0:1.0.12-8.4.or.riscv64  100% |   1.2 MiB/s |  34.4 KiB |  00m00s
[14/19] systemd-pam-0:262.2-29.2.or.ris 100% |   4.3 MiB/s | 501.9 KiB |  00m00s
[15/19] gawk-0:5.4.0-7.9.or.riscv64     100% |   6.7 MiB/s |   1.6 MiB |  00m00s
[16/19] systemd-sysusers-0:262.2-29.2.o 100% |   1.0 MiB/s |  39.2 KiB |  00m00s
[17/19] mpfr-0:4.2.2-3.25.or.riscv64    100% |   3.3 MiB/s | 298.1 KiB |  00m00s
[18/19] systemd-0:262.2-29.2.or.riscv64 100% |   7.3 MiB/s |   3.8 MiB |  00m01s
[19/19] systemd-shared-0:262.2-29.2.or. 100% |   7.4 MiB/s |   3.1 MiB |  00m00s
--------------------------------------------------------------------------------
[19/19] Total                           100% |  13.9 MiB/s |  11.6 MiB |  00m01s
Running transaction
[ 1/33] Verify package files            100% | 209.0   B/s |  27.0   B |  00m00s
[ 2/33] Prepare transaction             100% | 360.0   B/s |  31.0   B |  00m00s
[ 3/33] Upgrading libffi-0:3.8.0-8.5.or 100% |   1.3 MiB/s |  36.1 KiB |  00m00s
[ 4/33] Installing systemd-shared-0:262 100% | 135.9 MiB/s |   7.6 MiB |  00m00s
[ 5/33] Installing libcap-ng-0:0.8.5-4. 100% |   3.6 MiB/s |  55.7 KiB |  00m00s
[ 6/33] Installing systemd-sysusers-0:2 100% |   2.6 MiB/s |  65.5 KiB |  00m00s
[ 7/33] Upgrading python3-libs-0:3.15.2 100% |  66.5 MiB/s |  47.0 MiB |  00m01s
[ 8/33] Upgrading python3-0:3.15.2-18.1 100% |   1.4 MiB/s |  25.0 KiB |  00m00s
[ 9/33] Installing mpfr-0:4.2.2-3.25.or 100% |  30.6 MiB/s | 501.0 KiB |  00m00s
[10/33] Installing gawk-0:5.4.0-7.9.or. 100% |  54.2 MiB/s |   3.0 MiB |  00m00s
[11/33] Installing audit-0:4.2.1-9.2.or 100% |  20.4 MiB/s | 941.4 KiB |  00m00s
[12/33] Installing dbus-broker-0:37-7.2 100% |  17.1 MiB/s | 209.6 KiB |  00m00s
[13/33] Installing systemd-pam-0:262.2- 100% |  58.1 MiB/s |   1.1 MiB |  00m00s
[14/33] Installing libXau-0:1.0.12-8.4. 100% |   4.5 MiB/s |  68.8 KiB |  00m00s
[15/33] Installing libxcb-0:1.17.0-6.13 100% |   6.9 MiB/s |   1.0 MiB |  00m00s
[16/33] Installing libX11-0:1.8.13-9.5. 100% |  27.5 MiB/s |   2.4 MiB |  00m00s
[17/33] Installing libXext-0:1.3.7-7.11 100% |   5.2 MiB/s |  80.1 KiB |  00m00s
[18/33] Installing libXi-0:1.8.3-5.4.or 100% |   4.4 MiB/s |  67.3 KiB |  00m00s
[19/33] Installing libXtst-0:1.2.5-5.4. 100% |   2.2 MiB/s |  28.7 KiB |  00m00s
[20/33] Installing update-alternatives- 100% |   2.8 MiB/s |  57.9 KiB |  00m00s
[21/33] Installing systemd-0:262.2-29.2 100% |  13.7 MiB/s |  10.5 MiB |  00m01s
[22/33] Installing dbus-tools-0:1.16.2- 100% |   6.3 MiB/s | 316.0 KiB |  00m00s
[23/33] Installing dbus-0:1.16.2-18.1.o 100% |  12.8 MiB/s | 575.7 KiB |  00m00s
[24/33] Installing dbus-common-0:1.16.2 100% | 489.2 KiB/s |  19.6 KiB |  00m00s
[25/33] Installing python-dbus-python-0 100% |  16.6 MiB/s | 559.9 KiB |  00m00s
[26/33] Installing at-spi2-core-0:2.58. 100% |  25.8 MiB/s | 978.4 KiB |  00m00s
[27/33] Installing python-pygobject-0:3 100% |  35.8 MiB/s |   1.3 MiB |  00m00s
[28/33] Installing python-packaging-0:2 100% |  25.6 MiB/s |   1.2 MiB |  00m00s
[29/33] Upgrading python-unversioned-co 100% |  46.0 KiB/s | 424.0   B |  00m00s
[30/33] Removing python-unversioned-com 100% | 333.0   B/s |   2.0   B |  00m00s
[31/33] Removing python3-0:3.14.9-16.5. 100% | 705.0   B/s |  12.0   B |  00m00s
[32/33] Removing python3-libs-0:3.14.9- 100% |   7.7 KiB/s |   2.3 KiB |  00m00s
[33/33] Removing libffi-0:3.8.0-8.3.or. 100% |   6.0   B/s |   7.0   B |  00m01s
Warning: skipped OpenPGP checks for 8 packages from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text
python-dbus-python-1.5.1-2.1.nor.it20261201off.riscv64
python3-3.15.2-18.14.or.riscv64
python3-libs-3.15.2-18.14.or.riscv64
python-pygobject-3.56.0-3.20.or.riscv64
libffi-3.8.0-8.5.or.riscv64
python-unversioned-command-3.15.2-18.14.or.noarch
python-packaging-26.4-7.2.or.noarch
at-spi2-core-2.58.2-5.14.or.riscv64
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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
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
… 35 output lines omitted here; the complete original log is linked below …
gdbm-libs 0:1.26-4.30.or.riscv64
popt 0:1.19-5.2.or.riscv64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
libX11 0:1.8.13-9.5.or.riscv64
libXext 0:1.3.7-7.11.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
python-packaging 0:26.4-7.2.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
libcap-ng 0:0.8.5-4.26.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
at-spi2-core 0:2.58.2-5.14.or.riscv64
python-pygobject 0:3.56.0-3.20.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
libXtst 0:1.2.5-5.4.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### smoke-0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

```text
1.5.1
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/repairs/python-dbus-python/validation/builds/python-dbus-python/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/python-dbus-python-1.5.1-2.1.nor.it20261201on.riscv64.rpm /bundle/rpms/python3-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python3-libs-3.15.2-18.14.or.riscv64.rpm /bundle/rpms/python-pygobject-3.56.0-3.20.or.riscv64.rpm /bundle/rpms/libffi-3.8.0-8.5.or.riscv64.rpm /bundle/rpms/python-unversioned-command-3.15.2-18.14.or.noarch.rpm /bundle/rpms/python-packaging-26.4-7.2.or.noarch.rpm /bundle/rpms/at-spi2-core-2.58.2-5.14.or.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  11.8 MiB/s |  23.5 MiB |  00m02s
Repositories loaded.
Package                                 Arch    Version                      Repository        Size
Upgrading:
 libffi                                 riscv64 0:3.8.0-8.5.or               @commandline  35.0 KiB
   replacing libffi                     riscv64 0:3.8.0-8.3.or               Base          35.0 KiB
 python-unversioned-command             noarch  0:3.15.2-18.14.or            @commandline  23.0   B
   replacing python-unversioned-command noarch  0:3.14.9-16.5.or             Base          23.0   B
 python3                                riscv64 0:3.15.2-18.14.or            @commandline  23.2 KiB
   replacing python3                    riscv64 0:3.14.9-16.5.or             Base          23.3 KiB
 python3-libs                           riscv64 0:3.15.2-18.14.or            @commandline  46.6 MiB
   replacing python3-libs               riscv64 0:3.14.9-16.5.or             Base          43.1 MiB
Installing:
 at-spi2-core                           riscv64 0:2.58.2-5.14.or             @commandline 971.6 KiB
 python-dbus-python                     riscv64 0:1.5.1-2.1.nor.it20261201on @commandline 876.6 KiB
 python-packaging                       noarch  0:26.4-7.2.or                @commandline   1.2 MiB
 python-pygobject                       riscv64 0:3.56.0-3.20.or             @commandline   1.2 MiB
Installing dependencies:
 audit                                  riscv64 0:4.2.1-9.2.or               Base         923.9 KiB
 dbus                                   riscv64 0:1.16.2-18.1.or             Base         571.8 KiB
 dbus-broker                            riscv64 0:37-7.2.or                  Base         208.7 KiB
 dbus-common                            noarch  0:1.16.2-18.1.or             Base          16.0 KiB
 dbus-tools                             riscv64 0:1.16.2-18.1.or             Base         312.2 KiB
… 31 output lines omitted here; the complete original log is linked below …
[10/19] audit-0:4.2.1-9.2.or.riscv64    100% | 676.7 KiB/s | 386.4 KiB |  00m01s
[11/19] libxcb-0:1.17.0-6.13.or.riscv64 100% | 701.4 KiB/s | 271.4 KiB |  00m00s
[12/19] libXext-0:1.3.7-7.11.or.riscv64 100% | 146.9 KiB/s |  41.6 KiB |  00m00s
[13/19] libXau-0:1.0.12-8.4.or.riscv64  100% |  27.7 KiB/s |  34.4 KiB |  00m01s
[14/19] systemd-pam-0:262.2-29.2.or.ris 100% | 932.9 KiB/s | 501.9 KiB |  00m01s
[15/19] gawk-0:5.4.0-7.9.or.riscv64     100% | 529.2 KiB/s |   1.6 MiB |  00m03s
[16/19] systemd-sysusers-0:262.2-29.2.o 100% | 108.3 KiB/s |  39.2 KiB |  00m00s
[17/19] mpfr-0:4.2.2-3.25.or.riscv64    100% |   1.5 MiB/s | 298.1 KiB |  00m00s
[18/19] systemd-0:262.2-29.2.or.riscv64 100% | 961.1 KiB/s |   3.8 MiB |  00m04s
[19/19] systemd-shared-0:262.2-29.2.or. 100% |   1.3 MiB/s |   3.1 MiB |  00m02s
--------------------------------------------------------------------------------
[19/19] Total                           100% |   1.4 MiB/s |  11.6 MiB |  00m08s
Running transaction
[ 1/33] Verify package files            100% | 207.0   B/s |  27.0   B |  00m00s
[ 2/33] Prepare transaction             100% | 348.0   B/s |  31.0   B |  00m00s
[ 3/33] Upgrading libffi-0:3.8.0-8.5.or 100% | 948.9 KiB/s |  36.1 KiB |  00m00s
[ 4/33] Upgrading python3-libs-0:3.15.2 100% |  64.9 MiB/s |  47.0 MiB |  00m01s
[ 5/33] Upgrading python3-0:3.15.2-18.1 100% |   1.0 MiB/s |  25.0 KiB |  00m00s
[ 6/33] Installing systemd-shared-0:262 100% | 126.8 MiB/s |   7.6 MiB |  00m00s
[ 7/33] Installing libcap-ng-0:0.8.5-4. 100% |   2.5 MiB/s |  55.7 KiB |  00m00s
[ 8/33] Installing systemd-sysusers-0:2 100% |   2.9 MiB/s |  65.5 KiB |  00m00s
[ 9/33] Installing python-pygobject-0:3 100% |  29.2 MiB/s |   1.3 MiB |  00m00s
[10/33] Upgrading python-unversioned-co 100% |  29.6 KiB/s | 424.0   B |  00m00s
[11/33] Installing mpfr-0:4.2.2-3.25.or 100% |  16.9 MiB/s | 501.0 KiB |  00m00s
[12/33] Installing gawk-0:5.4.0-7.9.or. 100% |  45.9 MiB/s |   3.0 MiB |  00m00s
[13/33] Installing audit-0:4.2.1-9.2.or 100% |  18.8 MiB/s | 941.4 KiB |  00m00s
[14/33] Installing dbus-broker-0:37-7.2 100% |   9.7 MiB/s | 209.6 KiB |  00m00s
[15/33] Installing systemd-pam-0:262.2- 100% |  39.4 MiB/s |   1.1 MiB |  00m00s
[16/33] Installing libXau-0:1.0.12-8.4. 100% |   2.2 MiB/s |  68.8 KiB |  00m00s
[17/33] Installing libxcb-0:1.17.0-6.13 100% |  13.5 MiB/s |   1.0 MiB |  00m00s
[18/33] Installing libX11-0:1.8.13-9.5. 100% |  26.0 MiB/s |   2.4 MiB |  00m00s
[19/33] Installing libXext-0:1.3.7-7.11 100% |   3.6 MiB/s |  80.1 KiB |  00m00s
[20/33] Installing libXi-0:1.8.3-5.4.or 100% |   3.5 MiB/s |  67.3 KiB |  00m00s
[21/33] Installing libXtst-0:1.2.5-5.4. 100% |   1.6 MiB/s |  28.7 KiB |  00m00s
[22/33] Installing update-alternatives- 100% |   2.1 MiB/s |  57.9 KiB |  00m00s
[23/33] Installing systemd-0:262.2-29.2 100% |  11.2 MiB/s |  10.5 MiB |  00m01s
[24/33] Installing dbus-tools-0:1.16.2- 100% |   2.8 MiB/s | 316.0 KiB |  00m00s
[25/33] Installing dbus-0:1.16.2-18.1.o 100% |   5.3 MiB/s | 575.7 KiB |  00m00s
[26/33] Installing dbus-common-0:1.16.2 100% | 193.7 KiB/s |  19.6 KiB |  00m00s
[27/33] Installing python-dbus-python-0 100% |   4.1 MiB/s | 896.8 KiB |  00m00s
[28/33] Installing at-spi2-core-0:2.58. 100% |   6.8 MiB/s | 978.4 KiB |  00m00s
[29/33] Installing python-packaging-0:2 100% |  11.1 MiB/s |   1.2 MiB |  00m00s
[30/33] Removing python-unversioned-com 100% |  43.0   B/s |   2.0   B |  00m00s
[31/33] Removing python3-0:3.14.9-16.5. 100% | 141.0   B/s |  12.0   B |  00m00s
[32/33] Removing python3-libs-0:3.14.9- 100% |   4.9 KiB/s |   2.3 KiB |  00m00s
[33/33] Removing libffi-0:3.8.0-8.3.or. 100% |   0.0   B/s |   7.0   B |  00m09s
Warning: skipped OpenPGP checks for 8 packages from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text
python-dbus-python-1.5.1-2.1.nor.it20261201on.riscv64
python3-3.15.2-18.14.or.riscv64
python3-libs-3.15.2-18.14.or.riscv64
python-pygobject-3.56.0-3.20.or.riscv64
libffi-3.8.0-8.5.or.riscv64
python-unversioned-command-3.15.2-18.14.or.noarch
python-packaging-26.4-7.2.or.noarch
at-spi2-core-2.58.2-5.14.or.riscv64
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
gpgme 0:2.3.1-8.1.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
audit 0:4.2.1-9.2.or.riscv64
jitterentropy 0:3.6.3-3.31.or.riscv64
ncurses 0:6.5-9.6.or.riscv64
tzdata 0:2026f-10.2.or.riscv64
libmount 0:2.42.4-17.5.or.riscv64
glib 0:2.87.1-17.5.or.riscv64
rpm 0:6.0.1-22.1.or.riscv64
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
… 35 output lines omitted here; the complete original log is linked below …
glibc 0:2.44+git20261107.c5c6fc6f449d-26.4.or.riscv64
libeconf 0:0.7.8-4.45.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
libX11 0:1.8.13-9.5.or.riscv64
libXext 0:1.3.7-7.11.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
bash 0:5.3.3-9.4.or.riscv64
xz 0:5.8.4-7.4.or.riscv64
pcre2 0:10.49-15.7.or.riscv64
libselinux 0:3.10-8.22.or.riscv64
at-spi2-core 0:2.58.2-5.14.or.riscv64
python-packaging 0:26.4-7.2.or.noarch
libidn2 0:2.3.8-6.7.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
libcap-ng 0:0.8.5-4.26.or.riscv64
python-unversioned-command 0:3.15.2-18.14.or.noarch
nettle 0:3.10.2-3.27.or.riscv64
libgcrypt 0:1.12.4-5.2.or.riscv64
attr 0:2.6.0-9.2.or.riscv64
acl 0:2.3.2-10.9.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
python-dbus-python 0:1.5.1-2.1.nor.it20261201on.riscv64
libXi 0:1.8.3-5.4.or.riscv64
libtasn1 0:4.21.0-6.12.or.riscv64
python3 0:3.15.2-18.14.or.riscv64
gnutls-libs 0:3.8.13-11.18.or.riscv64
sed 0:4.9-3.27.or.riscv64
sdbus-cpp 0:2.1.0-4.28.or.riscv64
libpsl 0:0.21.5-4.57.or.riscv64
findutils 0:4.10.0-3.29.or.riscv64
lz4 0:1.10.0-8.8.or.riscv64
python3-libs 0:3.15.2-18.14.or.riscv64
libxml2 0:2.14.5-8.14.or.riscv64
libblkid 0:2.42.4-17.5.or.riscv64
libarchive 0:3.8.9-9.5.or.riscv64
grep 0:3.12-3.22.or.riscv64
sqlite 0:3.54.1-11.3.or.riscv64
p11-kit 0:0.26.5-10.8.or.riscv64
ca-certificates 0:20251015-3.35.or.riscv64
python-pip-wheel 0:26.2.2-11.5.or.noarch
libcap 0:2.78-9.1.or.riscv64
systemd-pam 0:262.2-29.2.or.riscv64
libXau 0:1.0.12-8.4.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-riscv64-linux-gnu.so /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py /usr/share/installed-tests/dbus-python/run-test.sh.test /usr/share/installed-tests/dbus-python/test-client.py.test /usr/share/installed-tests/dbus-python/test-exception-py3.py.test /usr/share/installed-tests/dbus-python/test-import-repeatedly.test /usr/share/installed-tests/dbus-python/test-p2p.py.test /usr/share/installed-tests/dbus-python/test-signals.py.test /usr/share/installed-tests/dbus-python/test-standalone.py.test /usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test
```

Exit: 0.

```text
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
```

#### rpm-verify

```sh
rpm -V python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import dbus; print(dbus.__version__)'
```

Exit: 0.

```text
1.5.1
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/cross-test-server.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/crosstest.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/dbus_test_utils.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-client.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-exception-py3.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-p2p.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-service.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-signals.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-standalone.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/test-unusable-main-loop.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/__pycache__/wait-for-name.cpython-315.pyc /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/crosstest.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_py_test.cpython-315-riscv64-linux-gnu.so /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/dbus_test_utils.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/services/TestSuitePythonService.service /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/wait-for-name.py /usr/share/installed-tests/dbus-python/run-test.sh.test /usr/share/installed-tests/dbus-python/test-client.py.test /usr/share/installed-tests/dbus-python/test-exception-py3.py.test /usr/share/installed-tests/dbus-python/test-import-repeatedly.test /usr/share/installed-tests/dbus-python/test-p2p.py.test /usr/share/installed-tests/dbus-python/test-signals.py.test /usr/share/installed-tests/dbus-python/test-standalone.py.test /usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test
```

Exit: 0.

```text
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
python-dbus-python
```

#### inventory-rpm-integrity

```sh
rpm -V python-dbus-python python3 python3-libs python-pygobject libffi python-unversioned-command python-packaging at-spi2-core
```

Exit: 0.

```text

```

#### entry-00000

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```

Exit: 0.

```text
# DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# PYTHONPATH=
# PYTHON=/usr/bin/python3
# running cross-test (for better diagnostics use mjj29's dbus-test)
dbus-daemon[56]: [session uid=2000 pid=56 pidfd=5] Connection :1.0 (uid=2000 pid=60 comm="dbus-monitor" label="kernel") became a monitor.
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-server:running...
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-client:running...
… 174 output lines omitted here; the complete original log is linked below …
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.InvertMapping ok
#    org.freedesktop.DBus.Binding.Tests.DeStruct ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Trigger ok
#    org.freedesktop.DBus.Binding.TestSignals.Trigger ok
#    org.freedesktop.DBus.Binding.Tests.Exit ok
# ==== end ====
1..5
```

#### entry-00001

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=78 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
… 10 output lines omitted here; the complete original log is linked below …
....ERROR:dbus.service:Unable to append (('', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ([],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ({},) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
INFO:test-service:Emitting SignalOneString with ('',)
… 12 output lines omitted here; the complete original log is linked below …
INFO:test-service:SignalOneString(['', '', ''])
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
INFO:test-service:Emitting SignalTwoStrings with ('',)
… 8 output lines omitted here; the complete original log is linked below …
INFO:test-service:ReturnStruct(dbus.UInt32(0)) -> ''
ERROR:dbus.service:Unable to append ('',) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(1)) -> ('', '')
INFO:test-service:ReturnStruct(dbus.UInt32(2)) -> ('', '', '')
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(3)) -> []
ERROR:dbus.service:Unable to append ([],) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(4)) -> {}
ERROR:dbus.service:Unable to append ({},) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(5)) -> ['', '']
INFO:test-service:ReturnStruct(dbus.UInt32(6)) -> ['', '', '']
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:Emitting SignalStruct with ('',)
… 19 output lines omitted here; the complete original log is linked below …
INFO:test-service:Emitting SignalArray with (['', '', ''],)
ERROR:dbus.service:Unable to append (('', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
INFO:test-service:Emitting SignalDict with ('',)
… 12 output lines omitted here; the complete original log is linked below …
OK
1..1

… 35 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with True True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 4 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with False True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 163 output lines omitted here; the complete original log is linked below …
    </method>
    <method name="RaiseDBusExceptionNoTraceback">
    </method>
    <method name="RaiseDBusExceptionWithTraceback">
    </method>
… 55 output lines omitted here; the complete original log is linked below …
ReturnOneString('') returned dbus.String('')
ReturnOneString(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnTwoStrings
ReturnTwoStrings('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(('', '')) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 740, in _message_cb
… 4 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(['', '']) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnStruct
ReturnStruct('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(('', '')) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(['', '']) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 36 output lines omitted here; the complete original log is linked below …
ReturnDict('') returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict([]) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict({}) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str

ReturnDict(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str


Trying correct emission of SignalDict
EmitSignal(SignalDict, '') appeared to succeed
EmitSignal(SignalDict, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, []) appeared to succeed
EmitSignal(SignalDict, {}) appeared to succeed
EmitSignal(SignalDict, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

ok 1 - <unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)
```

#### entry-00002

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

Exit: 0.

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)
```

#### entry-00003

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

Exit: 0.

```text
1..1
ok 1 # SKIP https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55
```

#### entry-00004

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=92 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
....
----------------------------------------------------------------------
Ran 4 tests in 0.359s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)
```

#### entry-00005

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:36: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:test-signals:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-signals:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-riscv64-linux-gnu.so'
INFO:test-signals:Starting unit test
INFO:test-signals:setUp()
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=97 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
… 100 output lines omitted here; the complete original log is linked below …
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.
----------------------------------------------------------------------
Ran 10 tests in 4.423s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)
```

#### entry-00006

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

Exit: 0.

```text
INFO:test-standalone:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-standalone:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-riscv64-linux-gnu.so'
....................................................
----------------------------------------------------------------------
Ran 52 tests in 0.014s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)
```

#### entry-00007

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

Exit: 0.

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.002s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)
```

</details>

**Recorded OBS failed:** Version 1.5.1 installs test helpers beneath Python sitearch/dbus/installed-tests/test, while the conditional %files list still requires /usr/libexec/installed-tests/dbus-python. Both ON builds fail RPM file-list processing.

```text
[  111s] ++ jobs -p
[  111s] + exit 0
[  111s] Processing files: python-dbus-python-1.5.1-1.1.nor.it20261201on.riscv64
[  111s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests
[  111s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests/dbus-python
[  111s] Executing(%doc): /usr/bin/bash -e /var/tmp/rpm-tmp.ntMVNk
[  111s] + umask 022
[  111s] + cd /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build
[  111s] + cd python-dbus-python-1.5.1
[  111s] + DOCDIR=/home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/share/doc/python-dbus-python
[  111s] + exit 0
[  111s] Processing files: python-dbus-python-1.5.1-1.1.nor.it20261201on.riscv64
[  111s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests
[  111s] error: Directory not found: /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/libexec/installed-tests/dbus-python
[  111s] Executing(%doc): /usr/bin/bash -e /var/tmp/rpm-tmp.ntMVNk
[  111s] + umask 022
[  111s] + cd /home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build
[  111s] + cd python-dbus-python-1.5.1
[  111s] + DOCDIR=/home/abuild/rpmbuild/BUILD/python-dbus-python-1.5.1-build/BUILDROOT/usr/share/doc/python-dbus-python
[  111s] + export LC_ALL=C.UTF-8
```

[Current build metadata and diagnosis](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/build-failures/python-dbus-python/riscv64/ON/diagnosis.json).

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/repairs/python-dbus-python/validation/builds/python-dbus-python/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/dbus-python/test-import-repeatedly.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-import-repeatedly-3.15
```

Exit: 0.

**Output:**

```text
1..1
ok 1 # SKIP https://gitlab.freedesktop.org/dbus/dbus-python/-/issues/55
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/dbus-python/run-test.sh.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/run-test.sh
```

Exit: 0.

**Output:**

```text
# DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests
# PYTHONPATH=
# PYTHON=/usr/bin/python3
# running cross-test (for better diagnostics use mjj29's dbus-test)
dbus-daemon[56]: [session uid=2000 pid=56 pidfd=5] Connection :1.0 (uid=2000 pid=60 comm="dbus-monitor" label="kernel") became a monitor.
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-server.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-server:running...
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/cross-test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:cross-test-client:running...
… 174 output lines omitted here; the complete original log is linked below …
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64 ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDouble ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityByteArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityBoolArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt16Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt32Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityUInt64Array ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityDoubleArray ok
#    org.freedesktop.DBus.Binding.Tests.IdentityStringArray ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.Sum ok
#    org.freedesktop.DBus.Binding.Tests.InvertMapping ok
#    org.freedesktop.DBus.Binding.Tests.DeStruct ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Primitize ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Invert ok
#    org.freedesktop.DBus.Binding.Tests.Trigger ok
#    org.freedesktop.DBus.Binding.TestSignals.Trigger ok
#    org.freedesktop.DBus.Binding.Tests.Exit ok
# ==== end ====
1..5
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-client.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-client.py:38: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=78 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[77]: [session uid=2000 pid=77 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
… 10 output lines omitted here; the complete original log is linked below …
....ERROR:dbus.service:Unable to append (('', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ([],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append ({},) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature s: <class 'TypeError'>: Expected a string or unicode object
INFO:test-service:Emitting SignalOneString with ('',)
… 12 output lines omitted here; the complete original log is linked below …
INFO:test-service:SignalOneString(['', '', ''])
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append () to message with signature ss: <class 'TypeError'>: More items found in D-Bus signature than in Python arguments
ERROR:dbus.service:Unable to append ('', '', '') to message with signature ss: <class 'TypeError'>: Fewer items found in D-Bus signature than in Python arguments
INFO:test-service:Emitting SignalTwoStrings with ('',)
… 8 output lines omitted here; the complete original log is linked below …
INFO:test-service:ReturnStruct(dbus.UInt32(0)) -> ''
ERROR:dbus.service:Unable to append ('',) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(1)) -> ('', '')
INFO:test-service:ReturnStruct(dbus.UInt32(2)) -> ('', '', '')
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(3)) -> []
ERROR:dbus.service:Unable to append ([],) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(4)) -> {}
ERROR:dbus.service:Unable to append ({},) to message with signature (ss): <class 'TypeError'>: More items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:ReturnStruct(dbus.UInt32(5)) -> ['', '']
INFO:test-service:ReturnStruct(dbus.UInt32(6)) -> ['', '', '']
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature (ss): <class 'TypeError'>: Fewer items found in struct's D-Bus signature than in Python arguments 
INFO:test-service:Emitting SignalStruct with ('',)
… 19 output lines omitted here; the complete original log is linked below …
INFO:test-service:Emitting SignalArray with (['', '', ''],)
ERROR:dbus.service:Unable to append (('', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (('', '', ''),) to message with signature a{ss}: <class 'TypeError'>: tuple indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
ERROR:dbus.service:Unable to append (['', '', ''],) to message with signature a{ss}: <class 'TypeError'>: list indices must be integers or slices, not str
INFO:test-service:Emitting SignalDict with ('',)
… 12 output lines omitted here; the complete original log is linked below …
OK
1..1

… 35 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with True True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 4 output lines omitted here; the complete original log is linked below …
calling AsynchronousMethod with False True ('a', 1, False, [1, 2], {1: 2})
Expected failure: <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.RuntimeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py", line 298, in AsynchronousMethod
… 163 output lines omitted here; the complete original log is linked below …
    </method>
    <method name="RaiseDBusExceptionNoTraceback">
    </method>
    <method name="RaiseDBusExceptionWithTraceback">
    </method>
… 55 output lines omitted here; the complete original log is linked below …
ReturnOneString('') returned dbus.String('')
ReturnOneString(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnOneString(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnTwoStrings
ReturnTwoStrings('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(('', '')) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnTwoStrings({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 740, in _message_cb
… 4 output lines omitted here; the complete original log is linked below …
ReturnTwoStrings(['', '']) returned (dbus.String(''), dbus.String(''))
ReturnTwoStrings(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 17 output lines omitted here; the complete original log is linked below …
Trying correct behaviour of ReturnStruct
ReturnStruct('') raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(('', '')) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct([]) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 6 output lines omitted here; the complete original log is linked below …

ReturnStruct({}) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 7 output lines omitted here; the complete original log is linked below …
ReturnStruct(['', '']) returned dbus.Struct((dbus.String(''), dbus.String('')), signature=None)
ReturnStruct(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
… 36 output lines omitted here; the complete original log is linked below …
ReturnDict('') returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(('', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict(('', '', '')) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: tuple indices must be integers or slices, not str

ReturnDict([]) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict({}) returned dbus.Dictionary({}, signature=dbus.Signature('ss'))
ReturnDict(['', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str

ReturnDict(['', '', '']) raised <class 'dbus.exceptions.DBusException'>: org.freedesktop.DBus.Python.TypeError: Traceback (most recent call last):
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 756, in _message_cb
    _method_reply_return(connection, message, method_name, signature, *retval)
    ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib64/python3.15/site-packages/dbus/service.py", line 257, in _method_reply_return
    reply.append(signature=signature, *retval)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: list indices must be integers or slices, not str


Trying correct emission of SignalDict
EmitSignal(SignalDict, '') appeared to succeed
EmitSignal(SignalDict, ('', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ('', '', '')) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, []) appeared to succeed
EmitSignal(SignalDict, {}) appeared to succeed
EmitSignal(SignalDict, ['', '']) raised <class 'dbus.exceptions.DBusException'>
EmitSignal(SignalDict, ['', '', '']) raised <class 'dbus.exceptions.DBusException'>

ok 1 - <unittest.runner.TextTestResult run=39 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-exception-py3.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-exception-py3.py
```

Exit: 0.

**Output:**

```text
..
----------------------------------------------------------------------
Ran 2 tests in 0.001s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-p2p.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-p2p.py:35: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=92 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
INFO:test-service:getting session bus
INFO:test-service:getting bus name org.freedesktop.DBus.TestSuitePythonService
dbus-daemon[91]: [session uid=2000 pid=91 pidfd=5] Successfully activated service 'org.freedesktop.DBus.TestSuitePythonService'
INFO:test-service:making TestObject
INFO:test-service:making TestGObject
INFO:test-service:making Fallback
INFO:test-service:creating mainloop
INFO:test-service:running
....
----------------------------------------------------------------------
Ran 4 tests in 0.359s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=4 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-signals.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-signals.py:36: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
INFO:test-signals:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-signals:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-riscv64-linux-gnu.so'
INFO:test-signals:Starting unit test
INFO:test-signals:setUp()
dbus-daemon[96]: [session uid=2000 pid=96 pidfd=5] Activating service name='org.freedesktop.DBus.TestSuitePythonService' requested by ':1.0' (uid=2000 pid=97 comm="/usr/bin/python3 /usr/lib64/python3.15/site-packag" label="kernel")
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:50: DeprecationWarning: Importing dbus.glib to use the GLib main loop with dbus-python is deprecated.
Instead, use this sequence:

    from dbus.mainloop.glib import DBusGMainLoop

    DBusGMainLoop(set_as_default=True)

  import dbus.glib
/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-service.py:116: DeprecationWarning: dbus.service.signal::path_keyword has been deprecated since dbus-python 0.82.0, and will not work on objects that support multiple object paths
  @dbus.service.signal(IFACE, signature='ss', path_keyword='path')
INFO:test-service:entering main
… 100 output lines omitted here; the complete original log is linked below …
  GLib.source_remove(source_id)
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing SignalAgain
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for SignalAgain: current state SignalAgain
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.INFO:test-signals:setUp()
INFO:test-signals:Testing Signal
INFO:test-signals:Waiting for signal...
INFO:test-service:Emitting SignalOneString with ('',)
INFO:test-service:SignalOneString('')
/usr/lib64/python3.15/site-packages/gi/events.py:890: DeprecationWarning: 'asyncio.get_event_loop_policy' is deprecated and slated for removal in Python 3.16
  if not isinstance(_get_event_loop_policy(), GLibEventLoopPolicy):
DEBUG:test-signals:_signal_handler for Signal: current state Signal
INFO:test-signals:Received signal from :1.1:/org/freedesktop/DBus/TestSuitePythonObject, argument is dbus.String('')
DEBUG:test-signals:Removing match
.
----------------------------------------------------------------------
Ran 10 tests in 4.423s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=10 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-standalone.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-standalone.py
```

Exit: 0.

**Output:**

```text
INFO:test-standalone:dbus found at '/usr/lib64/python3.15/site-packages/dbus/__init__.py'
INFO:test-standalone:_dbus_bindings found at '/usr/lib64/python3.15/site-packages/_dbus_bindings.cpython-315-riscv64-linux-gnu.so'
....................................................
----------------------------------------------------------------------
Ran 52 tests in 0.014s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=52 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/dbus-python/test-unusable-main-loop.py.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env PYTHON=/usr/bin/python3 DBUS_TOP_SRCDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests DBUS_TOP_BUILDDIR=/usr/lib64/python3.15/site-packages/dbus/installed-tests /bin/dbus-run-session --config-file=/usr/lib64/python3.15/site-packages/dbus/installed-tests/test/tmp-session-bus.conf -- /usr/bin/python3 /usr/lib64/python3.15/site-packages/dbus/installed-tests/test/test-unusable-main-loop.py
```

Exit: 0.

**Output:**

```text
.
----------------------------------------------------------------------
Ran 1 test in 0.002s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=1 errors=0 failures=0> (tap module not available)
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

