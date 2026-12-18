# libsoup — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 34 | 34 | 0 |
| Passed with upstream skips | 2 | 2 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |   8.8 MiB/s |  23.3 MiB |  00m03s
Repositories loaded.
Package                   Arch    Version                       Repository        Size
Upgrading:
 systemd-libs             riscv64 0:262.2-29.2.or               Base           2.1 MiB
   replacing systemd-libs riscv64 0:261.1-25.2.or               Base           2.0 MiB
Installing:
 libsoup                  riscv64 0:3.7.1-3.1.nor.it20261201off @commandline 846.5 KiB
Installing dependencies:
 audit                    riscv64 0:4.2.1-9.2.or                Base         923.9 KiB
 brotli                   riscv64 0:1.2.1-13.2.or               Base         786.8 KiB
 dbus                     riscv64 0:1.16.2-18.1.or              Base         571.8 KiB
 dbus-broker              riscv64 0:37-7.2.or                   Base         208.7 KiB
 dbus-common              noarch  0:1.16.2-18.1.or              Base          16.0 KiB
 dbus-tools               riscv64 0:1.16.2-18.1.or              Base         312.2 KiB
 gawk                     riscv64 0:5.4.0-7.9.or                Base           3.0 MiB
 keyutils                 riscv64 0:1.6.3-6.3.or                Base         216.4 KiB
 krb5                     riscv64 0:1.22.3-17.1.or              Base          21.3 MiB
 libcap-ng                riscv64 0:0.8.5-4.26.or               Base          53.9 KiB
 libcom_err               riscv64 0:1.47.4-9.17.or              Base          39.7 KiB
 libev                    riscv64 0:4.33-6.2.or                 Base         314.0 KiB
 libverto                 riscv64 0:0.3.2-5.2.or                Base          23.6 KiB
 libverto-libev           riscv64 0:0.3.2-5.2.or                Base           9.9 KiB
… 20 output lines omitted here; the complete original log is linked below …
[ 6/22] lmdb-libs-0:0.9.36-12.5.or.risc 100% |   2.2 MiB/s |  61.3 KiB |  00m00s
[ 7/22] libev-0:4.33-6.2.or.riscv64     100% |   2.9 MiB/s | 129.0 KiB |  00m00s
[ 8/22] dbus-0:1.16.2-18.1.or.riscv64   100% |   3.3 MiB/s | 307.9 KiB |  00m00s
[ 9/22] systemd-pam-0:262.2-29.2.or.ris 100% |   4.2 MiB/s | 501.9 KiB |  00m00s
[10/22] krb5-0:1.22.3-17.1.or.riscv64   100% |   7.4 MiB/s |   5.4 MiB |  00m01s
[11/22] systemd-0:262.2-29.2.or.riscv64 100% |   6.0 MiB/s |   3.8 MiB |  00m01s
[12/22] systemd-sysusers-0:262.2-29.2.o 100% | 529.8 KiB/s |  39.2 KiB |  00m00s
[13/22] dbus-broker-0:37-7.2.or.riscv64 100% |   3.2 MiB/s | 117.4 KiB |  00m00s
[14/22] dbus-common-0:1.16.2-18.1.or.no 100% | 419.6 KiB/s |  15.1 KiB |  00m00s
[15/22] dbus-tools-0:1.16.2-18.1.or.ris 100% |   3.5 MiB/s | 141.5 KiB |  00m00s
[16/22] update-alternatives-0:1.33-12.1 100% | 898.5 KiB/s |  38.6 KiB |  00m00s
[17/22] libcap-ng-0:0.8.5-4.26.or.riscv 100% | 777.2 KiB/s |  31.1 KiB |  00m00s
[18/22] systemd-shared-0:262.2-29.2.or. 100% |   6.1 MiB/s |   3.1 MiB |  00m01s
[19/22] audit-0:4.2.1-9.2.or.riscv64    100% |   3.4 MiB/s | 386.4 KiB |  00m00s
[20/22] systemd-libs-0:262.2-29.2.or.ri 100% |   7.4 MiB/s |   1.0 MiB |  00m00s
[21/22] gawk-0:5.4.0-7.9.or.riscv64     100% |   6.9 MiB/s |   1.6 MiB |  00m00s
[22/22] mpfr-0:4.2.2-3.25.or.riscv64    100% |   1.2 MiB/s | 298.1 KiB |  00m00s
--------------------------------------------------------------------------------
[22/22] Total                           100% |  13.4 MiB/s |  17.5 MiB |  00m01s
Running transaction
[ 1/26] Verify package files            100% | 247.0   B/s |  23.0   B |  00m00s
[ 2/26] Prepare transaction             100% | 311.0   B/s |  24.0   B |  00m00s
[ 3/26] Upgrading systemd-libs-0:262.2- 100% |  54.7 MiB/s |   2.1 MiB |  00m00s
[ 4/26] Installing libcap-ng-0:0.8.5-4. 100% |   2.4 MiB/s |  55.7 KiB |  00m00s
[ 5/26] Installing systemd-shared-0:262 100% | 126.8 MiB/s |   7.6 MiB |  00m00s
[ 6/26] Installing libverto-0:0.3.2-5.2 100% |   1.2 MiB/s |  25.4 KiB |  00m00s
[ 7/26] Installing systemd-sysusers-0:2 100% |   3.2 MiB/s |  65.5 KiB |  00m00s
[ 8/26] Installing mpfr-0:4.2.2-3.25.or 100% |  21.3 MiB/s | 501.0 KiB |  00m00s
[ 9/26] Installing gawk-0:5.4.0-7.9.or. 100% |  42.1 MiB/s |   3.0 MiB |  00m00s
[10/26] Installing audit-0:4.2.1-9.2.or 100% |  20.0 MiB/s | 941.4 KiB |  00m00s
[11/26] Installing dbus-broker-0:37-7.2 100% |  13.6 MiB/s | 209.6 KiB |  00m00s
[12/26] Installing update-alternatives- 100% |   3.5 MiB/s |  57.9 KiB |  00m00s
[13/26] Installing systemd-pam-0:262.2- 100% |  35.6 MiB/s |   1.1 MiB |  00m00s
[14/26] Installing systemd-0:262.2-29.2 100% |  13.8 MiB/s |  10.5 MiB |  00m01s
[15/26] Installing dbus-tools-0:1.16.2- 100% |  10.3 MiB/s | 316.0 KiB |  00m00s
[16/26] Installing dbus-common-0:1.16.2 100% | 416.3 KiB/s |  19.6 KiB |  00m00s
[17/26] Installing dbus-0:1.16.2-18.1.o 100% |  11.5 MiB/s | 575.7 KiB |  00m00s
[18/26] Installing libev-0:4.33-6.2.or. 100% |  12.8 MiB/s | 315.6 KiB |  00m00s
[19/26] Installing libverto-libev-0:0.3 100% | 466.4 KiB/s |  10.7 KiB |  00m00s
[20/26] Installing lmdb-libs-0:0.9.36-1 100% |   3.4 MiB/s |  83.2 KiB |  00m00s
[21/26] Installing libcom_err-0:1.47.4- 100% |   1.7 MiB/s |  41.1 KiB |  00m00s
[22/26] Installing keyutils-0:1.6.3-6.3 100% |   5.2 MiB/s | 227.6 KiB |  00m00s
[23/26] Installing krb5-0:1.22.3-17.1.o 100% |  37.5 MiB/s |  21.7 MiB |  00m01s
[24/26] Installing brotli-0:1.2.1-13.2. 100% |  29.7 MiB/s | 789.7 KiB |  00m00s
[25/26] Installing libsoup-0:3.7.1-3.1. 100% |  34.5 MiB/s | 848.6 KiB |  00m00s
[26/26] Removing systemd-libs-0:261.1-2 100% |  14.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
```

Exit: 0.

```text
libsoup-3.7.1-3.1.nor.it20261201off.riscv64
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
systemd 0:262.2-29.2.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
libverto 0:0.3.2-5.2.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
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
… 34 output lines omitted here; the complete original log is linked below …
rpm-config-openruyi 0:20251216-41.1.or.noarch
audit 0:4.2.1-9.2.or.riscv64
update-alternatives 0:1.33-12.10.or.riscv64
systemd-pam 0:262.2-29.2.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
dbus 0:1.16.2-18.1.or.riscv64
pcre2 0:10.49-15.2.or.riscv64
xz 0:5.8.4-7.3.or.riscv64
libunistring 0:1.4.2-6.9.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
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
libev 0:4.33-6.2.or.riscv64
lmdb-libs 0:0.9.36-12.5.or.riscv64
libcom_err 0:1.47.4-9.17.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
brotli 0:1.2.1-13.2.or.riscv64
libsoup 0:3.7.1-3.1.nor.it20261201off.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libsoup/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  22.2 MiB/s |  33.4 MiB |  00m02s
Repositories loaded.
Package                   Arch    Version                      Repository        Size
Upgrading:
 systemd-libs             riscv64 0:262.2-29.2.or              Base           2.1 MiB
   replacing systemd-libs riscv64 0:261.1-25.2.or              Base           2.0 MiB
Installing:
 libsoup                  riscv64 0:3.7.1-3.1.nor.it20261201on @commandline   3.7 MiB
Installing dependencies:
 audit                    riscv64 0:4.2.1-9.2.or               Base         923.9 KiB
 brotli                   riscv64 0:1.2.1-13.2.or              Base         786.8 KiB
 dbus                     riscv64 0:1.16.2-18.1.or             Base         571.8 KiB
 dbus-broker              riscv64 0:37-7.2.or                  Base         208.7 KiB
 dbus-common              noarch  0:1.16.2-18.1.or             Base          16.0 KiB
 dbus-tools               riscv64 0:1.16.2-18.1.or             Base         312.2 KiB
 duktape                  riscv64 0:2.7.0-6.4.or               Base         508.4 KiB
 gawk                     riscv64 0:5.4.0-7.9.or               Base           3.0 MiB
 glib-networking          riscv64 0:2.80.1-8.12.or             Base         219.6 KiB
 keyutils                 riscv64 0:1.6.3-6.3.or               Base         216.4 KiB
 krb5                     riscv64 0:1.22.3-17.1.or             Base          21.3 MiB
 libcap-ng                riscv64 0:0.8.5-4.26.or              Base          53.9 KiB
 libcom_err               riscv64 0:1.47.4-9.17.or             Base          39.7 KiB
 libev                    riscv64 0:4.33-6.2.or                Base         314.0 KiB
… 29 output lines omitted here; the complete original log is linked below …
[12/25] systemd-pam-0:262.2-29.2.or.ris 100% |   5.1 MiB/s | 501.9 KiB |  00m00s
[13/25] systemd-0:262.2-29.2.or.riscv64 100% |   7.6 MiB/s |   3.8 MiB |  00m01s
[14/25] systemd-sysusers-0:262.2-29.2.o 100% | 980.1 KiB/s |  39.2 KiB |  00m00s
[15/25] dbus-broker-0:37-7.2.or.riscv64 100% |   2.3 MiB/s | 117.4 KiB |  00m00s
[16/25] dbus-common-0:1.16.2-18.1.or.no 100% | 359.7 KiB/s |  15.1 KiB |  00m00s
[17/25] krb5-0:1.22.3-17.1.or.riscv64   100% |   5.5 MiB/s |   5.4 MiB |  00m01s
[18/25] systemd-shared-0:262.2-29.2.or. 100% |   5.8 MiB/s |   3.1 MiB |  00m01s
[19/25] dbus-tools-0:1.16.2-18.1.or.ris 100% | 827.4 KiB/s | 141.5 KiB |  00m00s
[20/25] update-alternatives-0:1.33-12.1 100% |   1.4 MiB/s |  38.6 KiB |  00m00s
[21/25] libcap-ng-0:0.8.5-4.26.or.riscv 100% | 888.3 KiB/s |  31.1 KiB |  00m00s
[22/25] audit-0:4.2.1-9.2.or.riscv64    100% |   6.3 MiB/s | 386.4 KiB |  00m00s
[23/25] mpfr-0:4.2.2-3.25.or.riscv64    100% |   3.6 MiB/s | 298.1 KiB |  00m00s
[24/25] systemd-libs-0:262.2-29.2.or.ri 100% |   6.7 MiB/s |   1.0 MiB |  00m00s
[25/25] gawk-0:5.4.0-7.9.or.riscv64     100% |   7.2 MiB/s |   1.6 MiB |  00m00s
--------------------------------------------------------------------------------
[25/25] Total                           100% |  13.2 MiB/s |  17.8 MiB |  00m01s
Running transaction
[ 1/29] Verify package files            100% | 252.0   B/s |  26.0   B |  00m00s
[ 2/29] Prepare transaction             100% | 360.0   B/s |  27.0   B |  00m00s
[ 3/29] Upgrading systemd-libs-0:262.2- 100% |  46.2 MiB/s |   2.1 MiB |  00m00s
[ 4/29] Installing libcap-ng-0:0.8.5-4. 100% |   2.7 MiB/s |  55.7 KiB |  00m00s
[ 5/29] Installing systemd-shared-0:262 100% | 120.8 MiB/s |   7.6 MiB |  00m00s
[ 6/29] Installing libverto-0:0.3.2-5.2 100% |   1.1 MiB/s |  25.4 KiB |  00m00s
[ 7/29] Installing systemd-sysusers-0:2 100% |   2.9 MiB/s |  65.5 KiB |  00m00s
[ 8/29] Installing mpfr-0:4.2.2-3.25.or 100% |  21.3 MiB/s | 501.0 KiB |  00m00s
[ 9/29] Installing gawk-0:5.4.0-7.9.or. 100% |  42.7 MiB/s |   3.0 MiB |  00m00s
[10/29] Installing audit-0:4.2.1-9.2.or 100% |  18.8 MiB/s | 941.4 KiB |  00m00s
[11/29] Installing dbus-broker-0:37-7.2 100% |  11.4 MiB/s | 209.6 KiB |  00m00s
[12/29] Installing update-alternatives- 100% |   3.1 MiB/s |  57.9 KiB |  00m00s
[13/29] Installing systemd-pam-0:262.2- 100% |  36.8 MiB/s |   1.1 MiB |  00m00s
[14/29] Installing systemd-0:262.2-29.2 100% |  14.1 MiB/s |  10.5 MiB |  00m01s
[15/29] Installing dbus-tools-0:1.16.2- 100% |  11.4 MiB/s | 316.0 KiB |  00m00s
[16/29] Installing dbus-common-0:1.16.2 100% | 434.8 KiB/s |  19.6 KiB |  00m00s
[17/29] Installing dbus-0:1.16.2-18.1.o 100% |  13.4 MiB/s | 575.7 KiB |  00m00s
[18/29] Installing libev-0:4.33-6.2.or. 100% |  14.7 MiB/s | 315.6 KiB |  00m00s
[19/29] Installing libverto-libev-0:0.3 100% | 510.8 KiB/s |  10.7 KiB |  00m00s
[20/29] Installing duktape-0:2.7.0-6.4. 100% |  23.7 MiB/s | 510.4 KiB |  00m00s
[21/29] Installing libproxy-0:0.5.12-7. 100% |   4.4 MiB/s |  95.6 KiB |  00m00s
[22/29] Installing glib-networking-0:2. 100% |   5.4 MiB/s | 222.6 KiB |  00m00s
[23/29] Installing lmdb-libs-0:0.9.36-1 100% |   4.5 MiB/s |  83.2 KiB |  00m00s
[24/29] Installing libcom_err-0:1.47.4- 100% |   2.9 MiB/s |  41.1 KiB |  00m00s
[25/29] Installing keyutils-0:1.6.3-6.3 100% |   5.4 MiB/s | 227.6 KiB |  00m00s
[26/29] Installing krb5-0:1.22.3-17.1.o 100% |  37.5 MiB/s |  21.7 MiB |  00m01s
[27/29] Installing brotli-0:1.2.1-13.2. 100% |  27.5 MiB/s | 789.7 KiB |  00m00s
[28/29] Installing libsoup-0:3.7.1-3.1. 100% |  36.5 MiB/s |   3.7 MiB |  00m00s
[29/29] Removing systemd-libs-0:261.1-2 100% |  13.0   B/s |  16.0   B |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libsoup
```

Exit: 0.

```text
libsoup-3.7.1-3.1.nor.it20261201on.riscv64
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
systemd 0:262.2-29.2.or.riscv64
krb5 0:1.22.3-17.1.or.riscv64
libgomp 0:16.2.0-16.3.or.riscv64
systemd-shared 0:262.2-29.2.or.riscv64
libverto 0:0.3.2-5.2.or.riscv64
systemd-sysusers 0:262.2-29.2.or.riscv64
mpfr 0:4.2.2-3.25.or.riscv64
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
libsoup 0:3.7.1-3.1.nor.it20261201on.riscv64
glib 0:2.87.1-17.1.or.riscv64
… 37 output lines omitted here; the complete original log is linked below …
update-alternatives 0:1.33-12.10.or.riscv64
systemd-pam 0:262.2-29.2.or.riscv64
dbus-tools 0:1.16.2-18.1.or.riscv64
dbus-common 0:1.16.2-18.1.or.noarch
dbus 0:1.16.2-18.1.or.riscv64
pcre2 0:10.49-15.2.or.riscv64
xz 0:5.8.4-7.3.or.riscv64
libunistring 0:1.4.2-6.9.or.riscv64
libidn2 0:2.3.8-6.7.or.riscv64
libksba 0:1.8.1-6.2.or.riscv64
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
libev 0:4.33-6.2.or.riscv64
duktape 0:2.7.0-6.4.or.riscv64
libproxy 0:0.5.12-7.17.or.riscv64
glib-networking 0:2.80.1-8.12.or.riscv64
lmdb-libs 0:0.9.36-12.5.or.riscv64
libcom_err 0:1.47.4-9.17.or.riscv64
keyutils 0:1.6.3-6.3.or.riscv64
brotli 0:1.2.1-13.2.or.riscv64
filesystem 0:3.18-16.10.or.riscv64
coreutils 0:9.11-13.10.or.riscv64
grep 0:3.12-3.21.or.riscv64
ca-certificates 0:20251015-3.34.or.riscv64
ca-certificates-mozilla 0:2.92-6.2.or.riscv64
lua 0:5.4.8-6.12.or.riscv64
pinentry 0:1.3.2-5.10.or.riscv64
gdbm-libs 0:1.26-4.30.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/libsoup-3.0/cache-test /usr/libexec/installed-tests/libsoup-3.0/chunk-io-test /usr/libexec/installed-tests/libsoup-3.0/coding-test /usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.br /usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.zst /usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.br /usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.zst /usr/libexec/installed-tests/libsoup-3.0/compressed-data/uncompressed.txt /usr/libexec/installed-tests/libsoup-3.0/context-test /usr/libexec/installed-tests/libsoup-3.0/continue-test /usr/libexec/installed-tests/libsoup-3.0/cookies-test /usr/libexec/installed-tests/libsoup-3.0/date-test /usr/libexec/installed-tests/libsoup-3.0/decompressor-test /usr/libexec/installed-tests/libsoup-3.0/forms-test /usr/libexec/installed-tests/libsoup-3.0/header-parsing-test /usr/libexec/installed-tests/libsoup-3.0/hsts-db-test /usr/libexec/installed-tests/libsoup-3.0/hsts-test /usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test /usr/libexec/installed-tests/libsoup-3.0/http2-test /usr/libexec/installed-tests/libsoup-3.0/index.txt /usr/libexec/installed-tests/libsoup-3.0/libtest-utils.so /usr/libexec/installed-tests/libsoup-3.0/logger-test /usr/libexec/installed-tests/libsoup-3.0/misc-test /usr/libexec/installed-tests/libsoup-3.0/mock-pkcs11.so /usr/libexec/installed-tests/libsoup-3.0/multipart-test /usr/libexec/installed-tests/libsoup-3.0/multithread-test /usr/libexec/installed-tests/libsoup-3.0/no-ssl-test /usr/libexec/installed-tests/libsoup-3.0/ntlm-test /usr/libexec/installed-tests/libsoup-3.0/ntlm-test-helper /usr/libexec/installed-tests/libsoup-3.0/range-test /usr/libexec/installed-tests/libsoup-3.0/redirect-test /usr/libexec/installed-tests/libsoup-3.0/request-body-test /usr/libexec/installed-tests/libsoup-3.0/samesite-test /usr/libexec/installed-tests/libsoup-3.0/server-auth-test /usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test /usr/libexec/installed-tests/libsoup-3.0/server-test /usr/libexec/installed-tests/libsoup-3.0/session-test /usr/libexec/installed-tests/libsoup-3.0/sniffing-test /usr/libexec/installed-tests/libsoup-3.0/soup-tests.gresource /usr/libexec/installed-tests/libsoup-3.0/ssl-test /usr/libexec/installed-tests/libsoup-3.0/streaming-test /usr/libexec/installed-tests/libsoup-3.0/test-cert-2.pem /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem /usr/libexec/installed-tests/libsoup-3.0/test-key-2.pem /usr/libexec/installed-tests/libsoup-3.0/test-key.pem /usr/libexec/installed-tests/libsoup-3.0/timeout-test /usr/libexec/installed-tests/libsoup-3.0/tld-test /usr/libexec/installed-tests/libsoup-3.0/unix-socket-test /usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test /usr/libexec/installed-tests/libsoup-3.0/websocket-test /usr/libexec/installed-tests/libsoup-3.0/ws-test-helper /usr/share/installed-tests/libsoup-3.0/cache-test.test /usr/share/installed-tests/libsoup-3.0/chunk-io-test.test /usr/share/installed-tests/libsoup-3.0/coding-test.test /usr/share/installed-tests/libsoup-3.0/context-test.test /usr/share/installed-tests/libsoup-3.0/continue-test.test /usr/share/installed-tests/libsoup-3.0/cookies-test.test /usr/share/installed-tests/libsoup-3.0/date-test.test /usr/share/installed-tests/libsoup-3.0/decompressor-test.test /usr/share/installed-tests/libsoup-3.0/forms-test.test /usr/share/installed-tests/libsoup-3.0/header-parsing-test.test /usr/share/installed-tests/libsoup-3.0/hsts-db-test.test /usr/share/installed-tests/libsoup-3.0/hsts-test.test /usr/share/installed-tests/libsoup-3.0/http2-body-stream-test.test /usr/share/installed-tests/libsoup-3.0/http2-test.test /usr/share/installed-tests/libsoup-3.0/logger-test.test /usr/share/installed-tests/libsoup-3.0/misc-test.test /usr/share/installed-tests/libsoup-3.0/multipart-test.test /usr/share/installed-tests/libsoup-3.0/multithread-test.test /usr/share/installed-tests/libsoup-3.0/no-ssl-test.test /usr/share/installed-tests/libsoup-3.0/ntlm-test.test /usr/share/installed-tests/libsoup-3.0/range-test.test /usr/share/installed-tests/libsoup-3.0/redirect-test.test /usr/share/installed-tests/libsoup-3.0/request-body-test.test /usr/share/installed-tests/libsoup-3.0/samesite-test.test /usr/share/installed-tests/libsoup-3.0/server-auth-test.test /usr/share/installed-tests/libsoup-3.0/server-mem-limit-test.test /usr/share/installed-tests/libsoup-3.0/server-test.test /usr/share/installed-tests/libsoup-3.0/session-test.test /usr/share/installed-tests/libsoup-3.0/sniffing-test.test /usr/share/installed-tests/libsoup-3.0/ssl-test.test /usr/share/installed-tests/libsoup-3.0/streaming-test.test /usr/share/installed-tests/libsoup-3.0/timeout-test.test /usr/share/installed-tests/libsoup-3.0/tld-test.test /usr/share/installed-tests/libsoup-3.0/unix-socket-test.test /usr/share/installed-tests/libsoup-3.0/uri-parsing-test.test /usr/share/installed-tests/libsoup-3.0/websocket-test.test
```

Exit: 0.

```text
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
… 15 output lines omitted here; the complete original log is linked below …
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
```

#### rpm-verify

```sh
rpm -V libsoup
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libsoup-3.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/libsoup-3.0/cache-test /usr/libexec/installed-tests/libsoup-3.0/chunk-io-test /usr/libexec/installed-tests/libsoup-3.0/coding-test /usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.br /usr/libexec/installed-tests/libsoup-3.0/compressed-data/compressed.zst /usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.br /usr/libexec/installed-tests/libsoup-3.0/compressed-data/corrupt.zst /usr/libexec/installed-tests/libsoup-3.0/compressed-data/uncompressed.txt /usr/libexec/installed-tests/libsoup-3.0/context-test /usr/libexec/installed-tests/libsoup-3.0/continue-test /usr/libexec/installed-tests/libsoup-3.0/cookies-test /usr/libexec/installed-tests/libsoup-3.0/date-test /usr/libexec/installed-tests/libsoup-3.0/decompressor-test /usr/libexec/installed-tests/libsoup-3.0/forms-test /usr/libexec/installed-tests/libsoup-3.0/header-parsing-test /usr/libexec/installed-tests/libsoup-3.0/hsts-db-test /usr/libexec/installed-tests/libsoup-3.0/hsts-test /usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test /usr/libexec/installed-tests/libsoup-3.0/http2-test /usr/libexec/installed-tests/libsoup-3.0/index.txt /usr/libexec/installed-tests/libsoup-3.0/libtest-utils.so /usr/libexec/installed-tests/libsoup-3.0/logger-test /usr/libexec/installed-tests/libsoup-3.0/misc-test /usr/libexec/installed-tests/libsoup-3.0/mock-pkcs11.so /usr/libexec/installed-tests/libsoup-3.0/multipart-test /usr/libexec/installed-tests/libsoup-3.0/multithread-test /usr/libexec/installed-tests/libsoup-3.0/no-ssl-test /usr/libexec/installed-tests/libsoup-3.0/ntlm-test /usr/libexec/installed-tests/libsoup-3.0/ntlm-test-helper /usr/libexec/installed-tests/libsoup-3.0/range-test /usr/libexec/installed-tests/libsoup-3.0/redirect-test /usr/libexec/installed-tests/libsoup-3.0/request-body-test /usr/libexec/installed-tests/libsoup-3.0/samesite-test /usr/libexec/installed-tests/libsoup-3.0/server-auth-test /usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test /usr/libexec/installed-tests/libsoup-3.0/server-test /usr/libexec/installed-tests/libsoup-3.0/session-test /usr/libexec/installed-tests/libsoup-3.0/sniffing-test /usr/libexec/installed-tests/libsoup-3.0/soup-tests.gresource /usr/libexec/installed-tests/libsoup-3.0/ssl-test /usr/libexec/installed-tests/libsoup-3.0/streaming-test /usr/libexec/installed-tests/libsoup-3.0/test-cert-2.pem /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem /usr/libexec/installed-tests/libsoup-3.0/test-key-2.pem /usr/libexec/installed-tests/libsoup-3.0/test-key.pem /usr/libexec/installed-tests/libsoup-3.0/timeout-test /usr/libexec/installed-tests/libsoup-3.0/tld-test /usr/libexec/installed-tests/libsoup-3.0/unix-socket-test /usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test /usr/libexec/installed-tests/libsoup-3.0/websocket-test /usr/libexec/installed-tests/libsoup-3.0/ws-test-helper /usr/share/installed-tests/libsoup-3.0/cache-test.test /usr/share/installed-tests/libsoup-3.0/chunk-io-test.test /usr/share/installed-tests/libsoup-3.0/coding-test.test /usr/share/installed-tests/libsoup-3.0/context-test.test /usr/share/installed-tests/libsoup-3.0/continue-test.test /usr/share/installed-tests/libsoup-3.0/cookies-test.test /usr/share/installed-tests/libsoup-3.0/date-test.test /usr/share/installed-tests/libsoup-3.0/decompressor-test.test /usr/share/installed-tests/libsoup-3.0/forms-test.test /usr/share/installed-tests/libsoup-3.0/header-parsing-test.test /usr/share/installed-tests/libsoup-3.0/hsts-db-test.test /usr/share/installed-tests/libsoup-3.0/hsts-test.test /usr/share/installed-tests/libsoup-3.0/http2-body-stream-test.test /usr/share/installed-tests/libsoup-3.0/http2-test.test /usr/share/installed-tests/libsoup-3.0/logger-test.test /usr/share/installed-tests/libsoup-3.0/misc-test.test /usr/share/installed-tests/libsoup-3.0/multipart-test.test /usr/share/installed-tests/libsoup-3.0/multithread-test.test /usr/share/installed-tests/libsoup-3.0/no-ssl-test.test /usr/share/installed-tests/libsoup-3.0/ntlm-test.test /usr/share/installed-tests/libsoup-3.0/range-test.test /usr/share/installed-tests/libsoup-3.0/redirect-test.test /usr/share/installed-tests/libsoup-3.0/request-body-test.test /usr/share/installed-tests/libsoup-3.0/samesite-test.test /usr/share/installed-tests/libsoup-3.0/server-auth-test.test /usr/share/installed-tests/libsoup-3.0/server-mem-limit-test.test /usr/share/installed-tests/libsoup-3.0/server-test.test /usr/share/installed-tests/libsoup-3.0/session-test.test /usr/share/installed-tests/libsoup-3.0/sniffing-test.test /usr/share/installed-tests/libsoup-3.0/ssl-test.test /usr/share/installed-tests/libsoup-3.0/streaming-test.test /usr/share/installed-tests/libsoup-3.0/timeout-test.test /usr/share/installed-tests/libsoup-3.0/tld-test.test /usr/share/installed-tests/libsoup-3.0/unix-socket-test.test /usr/share/installed-tests/libsoup-3.0/uri-parsing-test.test /usr/share/installed-tests/libsoup-3.0/websocket-test.test
```

Exit: 0.

```text
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
… 15 output lines omitted here; the complete original log is linked below …
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
libsoup
```

#### inventory-rpm-integrity

```sh
rpm -V libsoup
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/libexec/installed-tests/libsoup-3.0/cache-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S8ccb0e6a36fdff7d43cae9ad360ceb5f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of cache tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731880 and GSocketClientAsyncConnectData 0x2acf734220
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acf7384f0 for GSocketClientAsyncConnectData 0x2acf734220
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731880 and GSocketClientAsyncConnectData 0x3f78001b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acf733be0 for GSocketClientAsyncConnectData 0x3f78001b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731400 and GSocketClientAsyncConnectData 0x2acf738440
… 76 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f70003280 and GSocketClientAsyncConnectData 0x3f70002f90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78003770 for GSocketClientAsyncConnectData 0x2acf719e40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f70003200 for GSocketClientAsyncConnectData 0x3f70002f90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003410 and GSocketClientAsyncConnectData 0x3f78007650
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f6c009370 and GSocketClientAsyncConnectData 0x3f6c009260
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78003360 for GSocketClientAsyncConnectData 0x3f78007650
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f6c002c60 for GSocketClientAsyncConnectData 0x3f6c009260
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003e30 and GSocketClientAsyncConnectData 0x2acf739070
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78008130 for GSocketClientAsyncConnectData 0x2acf739070
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f6c0036d0 and GSocketClientAsyncConnectData 0x3f6c004db0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f6c005ad0 for GSocketClientAsyncConnectData 0x3f6c004db0
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 7 /cache/threads
# End of cache tests
```

#### entry-00001

```sh
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S914df9635a93f8eab835583bc5f2dd11
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
ok 1 /chunk-io
# slow test /chunk-io executed in 0.69 secs
```

#### entry-00002

```sh
/usr/libexec/installed-tests/libsoup-3.0/coding-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S37532afdb12cbacd890a482c09df7331
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..11
# Start of coding tests
# Start of message tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /coding/message/plain
ok 2 /coding/message/gzip
ok 3 /coding/message/deflate
ok 4 /coding/message/deflate-raw
# Bug Reference: https://bugzilla.gnome.org/697527
ok 5 /coding/message/empty
# Start of gzip tests
ok 6 /coding/message/gzip/metrics
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 7 /coding/message/gzip/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 8 /coding/message/gzip/bad-server
# End of gzip tests
# Start of deflate tests
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 9 /coding/message/deflate/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 10 /coding/message/deflate/bad-server
# End of deflate tests
# Start of deflate-raw tests
# Bug Reference: https://bugzilla.gnome.org/613361
ok 11 /coding/message/deflate-raw/bad-server
# End of deflate-raw tests
# End of message tests
# End of coding tests
```

#### entry-00003

```sh
/usr/libexec/installed-tests/libsoup-3.0/context-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S26f322aa114d94cc72490b3333a45fe0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of context tests
# Start of blocking tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f7c00feb0 and GSocketClientAsyncConnectData 0x3f7c01a190
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c010e60 for GSocketClientAsyncConnectData 0x3f7c01a190
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /context/blocking/thread-default
# End of blocking tests
# Start of nested tests
ok 2 /context/nested/thread-default
# End of nested tests
# End of context tests
```

#### entry-00004

```sh
/usr/libexec/installed-tests/libsoup-3.0/continue-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sdb64fe8e8d3e03cc2bacb7a848840801
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of continue tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167fff0 and GSocketClientAsyncConnectData 0x2ae167d200
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae16852f0 for GSocketClientAsyncConnectData 0x2ae167d200
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /continue/unauth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae168d760 and GSocketClientAsyncConnectData 0x2ae1684c00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae1678ca0 for GSocketClientAsyncConnectData 0x2ae1684c00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /continue/unauth_long_noexpect_nopass
… 75 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae16940f0 and GSocketClientAsyncConnectData 0x2ae167f010
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168e7e0 for GSocketClientAsyncConnectData 0x2ae167f010
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /continue/auth_long_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167a880 and GSocketClientAsyncConnectData 0x2ae1690da0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168c3f0 for GSocketClientAsyncConnectData 0x2ae1690da0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167a580 and GSocketClientAsyncConnectData 0x2ae167b410
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae1687360 for GSocketClientAsyncConnectData 0x2ae167b410
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /continue/auth_short_expect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae1693eb0 and GSocketClientAsyncConnectData 0x2ae167f3f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae16888d0 for GSocketClientAsyncConnectData 0x2ae167f3f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae1693bb0 and GSocketClientAsyncConnectData 0x2ae16881c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168c8b0 for GSocketClientAsyncConnectData 0x2ae16881c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 12 /continue/auth_long_expect_pass
# End of continue tests
```

#### entry-00005

```sh
/usr/libexec/installed-tests/libsoup-3.0/cookies-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sfff8c06a1ab8fce7ede780786be4ddc0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..33
# Start of cookies tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /cookies/accept-policy
# Bug Reference: https://bugzilla.gnome.org/792130
ok 2 /cookies/accept-policy-subdomains
# Bug Reference: https://bugzilla.gnome.org/678753
ok 3 /cookies/parsing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acd658fa0 and GSocketClientAsyncConnectData 0x2acd64d730
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acd6509c0 for GSocketClientAsyncConnectData 0x2acd64d730
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /cookies/remove-feature
ok 5 /cookies/secure-cookies
ok 6 /cookies/prefix
ok 7 /cookies/threads
# Start of parsing tests
ok 8 /cookies/parsing/no-path-null-origin
ok 9 /cookies/parsing/max-age-int32-overflow
ok 10 /cookies/parsing/max-age-long-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /cookies/parsing/int32-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/459
ok 12 /cookies/parsing/invalid-timezone
ok 13 /cookies/parsing/equal-nullpath
ok 14 /cookies/parsing/control-characters
ok 15 /cookies/parsing/name-value-max-size
# End of parsing tests
# Start of get-cookies tests
ok 16 /cookies/get-cookies/empty-host
# End of get-cookies tests
# Start of db-jar tests
ok 17 /cookies/db-jar/init-failure
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 18 /cookies/db-jar/persistence
# Start of persistence tests
ok 19 /cookies/db-jar/persistence/max-size-default
# Start of max-size-storage tests
ok 20 /cookies/db-jar/persistence/max-size-storage/0
ok 21 /cookies/db-jar/persistence/max-size-storage/1
ok 22 /cookies/db-jar/persistence/max-size-storage/2
# End of max-size-storage tests
# Start of max-size-storage-at-object-creation tests
ok 23 /cookies/db-jar/persistence/max-size-storage-at-object-creation/0
ok 24 /cookies/db-jar/persistence/max-size-storage-at-object-creation/1
ok 25 /cookies/db-jar/persistence/max-size-storage-at-object-creation/2
# End of max-size-storage-at-object-creation tests
# Start of max-size-values tests
ok 26 /cookies/db-jar/persistence/max-size-values/0
ok 27 /cookies/db-jar/persistence/max-size-values/1
ok 28 /cookies/db-jar/persistence/max-size-values/2
ok 29 /cookies/db-jar/persistence/max-size-values/3
# End of max-size-values tests
# Start of max-size-notify tests
ok 30 /cookies/db-jar/persistence/max-size-notify/0
ok 31 /cookies/db-jar/persistence/max-size-notify/1
ok 32 /cookies/db-jar/persistence/max-size-notify/2
ok 33 /cookies/db-jar/persistence/max-size-notify/3
# End of max-size-notify tests
# End of persistence tests
# End of db-jar tests
# End of cookies tests
```

#### entry-00006

```sh
/usr/libexec/installed-tests/libsoup-3.0/date-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S19bdb64d87c368f48b5d64334cd8f144
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..87
# Start of date tests
# Start of good tests
ok 1 /date/good/Sat, 06 Nov 2004 08:09:07 GMT
ok 2 /date/good/Sat, 06-Nov-2004 08:09:07 GMT
# End of good tests
# Start of ok tests
ok 3 /date/ok/Sat, 06 Nov 2004 08:09:07 GMT
ok 4 /date/ok/Sat, 6 Nov 2004 08:09:07 GMT
ok 5 /date/ok/Sat,  6 Nov 2004 08:09:07 GMT
ok 6 /date/ok/Sat, 06 Nov 2004 08:09:07
ok 7 /date/ok/06 Nov 2004 08:09:07 GMT
# Bug Reference: https://bugzilla.gnome.org/644048
ok 8 /date/ok/SAT, 06 NOV 2004 08:09:07 +1000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 9 /date/ok/Sat, 06-Nov-2004 08:09:07 -10000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 10 /date/ok/Sat, 06-Nov-2004 08:09:07 +01:30
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /date/ok/Sat, 06-Nov-2004 08:09:07 +0:180
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
… 38 output lines omitted here; the complete original log is linked below …
ok 45 /date/bad/Sat, 06 Nov 2004 :09:07 GMT
ok 46 /date/bad/Sat, 06 Nov 2004 09:07 GMT
ok 47 /date/bad/Sat, 06 Nov 2004 08::07 GMT
ok 48 /date/bad/Sat, 06 Nov 2004 08:09: GMT
ok 49 /date/bad/, 06-Nov-04 08:09:07 GMT
ok 50 /date/bad/Saturday, -Nov-04 08:09:07 GMT
ok 51 /date/bad/Saturday, Nov-04 08:09:07 GMT
ok 52 /date/bad/Saturday, 06-04 08:09:07 GMT
ok 53 /date/bad/Saturday, 06--04 08:09:07 GMT
ok 54 /date/bad/Saturday, 06-Nov- 08:09:07 GMT
ok 55 /date/bad/Saturday, 06-Nov 08:09:07 GMT
ok 56 /date/bad/Saturday, 06-Nov-04 :09:07 GMT
ok 57 /date/bad/Saturday, 06-Nov-04 09:07 GMT
ok 58 /date/bad/Saturday, 06-Nov-04 08::07 GMT
ok 59 /date/bad/Saturday, 06-Nov-04 08:09: GMT
ok 60 /date/bad/Nov  6 08:09:07 2004
ok 61 /date/bad/Sat  6 08:09:07 2004
ok 62 /date/bad/Sat Nov 08:09:07 2004
ok 63 /date/bad/Sat Nov  6 :09:07 2004
ok 64 /date/bad/Sat Nov  6 09:07 2004
ok 65 /date/bad/Sat Nov  6 08::07 2004
ok 66 /date/bad/Sat Nov  6 08:09: 2004
ok 67 /date/bad/Sat Nov  6 08:09:07
ok 68 /date/bad/Sat Nov  6 08:09:07 GMT 2004
ok 69 /date/bad/Sat, 00-Nov-2004 08:09:07 GMT
ok 70 /date/bad/Sat, 32-Nov-2004 08:09:07 GMT
ok 71 /date/bad/Sat, 06-Nov-0 08:09:07 GMT
ok 72 /date/bad/Sat, 06-Nov-9999 08:09:07 GMT
ok 73 /date/bad/Sat, 06-Nov-2004 0-1:09:07 GMT
ok 74 /date/bad/(Sat), Nov  6 -1:09:07 2004
ok 75 /date/bad/Sat, 06-Nov-2004 24:09:07 GMT
ok 76 /date/bad/Sat, 06-Nov-2004 08:-1:07 GMT
ok 77 /date/bad/Sat, 06-Nov-2004 08:60:07 GMT
ok 78 /date/bad/Sat, 06-Nov-2004 08:09:-10 GMT
ok 79 /date/bad/Sat, 06-Nov-2004 08:09:60 GMT
ok 80 /date/bad/Sat, 06-Nov-71 08:09:99 UTC
ok 81 /date/bad/Sat, 31-Feb-2004 08:09:07 UTC
# libsoup-DEBUG: Unsupported format passed to soup_date_time_new_from_http_string(): 2004-11-06T08:09:07Z
ok 82 /date/bad/2004-11-06T08:09:07Z
# End of bad tests
# Start of conversions tests
ok 83 /date/conversions/Sat, 06 Nov 2004 08:09:07 GMT
ok 84 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0000
ok 85 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0430
ok 86 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0430
ok 87 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0000
# End of conversions tests
# End of date tests
```

#### entry-00007

```sh
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S383d92b4e3e0321f652439e683e7fa63
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..8
# Start of brotli tests
ok 1 /brotli/basic
ok 2 /brotli/corrupt
ok 3 /brotli/reset
ok 4 /brotli/truncated
# End of brotli tests
# Start of zstd tests
ok 5 /zstd/basic
ok 6 /zstd/corrupt
ok 7 /zstd/reset
ok 8 /zstd/truncated
# End of zstd tests
```

#### entry-00008

```sh
/usr/libexec/installed-tests/libsoup-3.0/forms-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S12bae0ef6226c104a10ac5423dc24336
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..6
# Start of forms tests
ok 1 /forms/decode
ok 2 /forms/decodemultipart
# Start of hello tests
ok 3 /forms/hello/curl
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 4 /forms/hello/libsoup
# End of hello tests
# Start of md5 tests
ok 5 /forms/md5/curl
# Bug Reference: https://bugzilla.gnome.org/601640
ok 6 /forms/md5/libsoup
# End of md5 tests
# End of forms tests
```

#### entry-00009

```sh
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sbc424afe30f880912f1b56fd9ba19bbc
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of header-parsing tests
ok 1 /header-parsing/request
ok 2 /header-parsing/response
ok 3 /header-parsing/qvalue
ok 4 /header-parsing/param-list
# Bug Reference: https://bugzilla.gnome.org/641280
ok 5 /header-parsing/content-disposition
# Bug Reference: https://bugzilla.gnome.org/576760
# Bug Reference: https://bugzilla.gnome.org/577630
ok 6 /header-parsing/content-type
# Bug Reference: https://bugzilla.gnome.org/577728
ok 7 /header-parsing/append-param
ok 8 /header-parsing/bad
ok 9 /header-parsing/case-sensitive
ok 10 /header-parsing/append-duplicate-host
ok 11 /header-parsing/append-duplicate-content-length
ok 12 /header-parsing/content-length
# End of header-parsing tests
```

#### entry-00010

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S2de60108f15e60f9109be2a103c6846a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of hsts-db tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts-db/basic
ok 2 /hsts-db/subdomains
ok 3 /hsts-db/large-max-age
# End of hsts-db tests
```

#### entry-00011

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S8708487957971ad176e73890d9787564
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..25
# Start of hsts tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts/case-insensitive-header
ok 2 /hsts/basic
ok 3 /hsts/expire
# slow test /hsts/expire executed in 3.01 secs
ok 4 /hsts/delete
ok 5 /hsts/replace
# slow test /hsts/replace executed in 3.01 secs
ok 6 /hsts/update
# slow test /hsts/update executed in 4.01 secs
ok 7 /hsts/set_and_delete
ok 8 /hsts/no_hsts_header
ok 9 /hsts/persistency
ok 10 /hsts/subdomains
ok 11 /hsts/superdomain
ok 12 /hsts/multiple-headers
# slow test /hsts/multiple-headers executed in 2.01 secs
ok 13 /hsts/insecure-sts
ok 14 /hsts/missing-values
ok 15 /hsts/invalid-values
ok 16 /hsts/extra-values
ok 17 /hsts/duplicated-directives
ok 18 /hsts/case-insensitive-directives
ok 19 /hsts/optional-quotations
ok 20 /hsts/ip-address
ok 21 /hsts/utf8-address
ok 22 /hsts/session-policy
ok 23 /hsts/idna-addresses
ok 24 /hsts/get-domains
ok 25 /hsts/get-policies
# End of hsts tests
```

#### entry-00012

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sdbcbe0b1c990f1fb4397eb01212ce114
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of body_stream tests
ok 1 /body_stream/large_data
# slow test /body_stream/large_data executed in 4.50 secs
ok 2 /body_stream/multiple_chunks
ok 3 /body_stream/skip_async
# End of body_stream tests
```

#### entry-00013

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sb6346e7f39012297935290670734175a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..40
# Start of http2 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad773d0c0 and GSocketClientAsyncConnectData 0x2ad773c440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad7739240 for GSocketClientAsyncConnectData 0x2ad773c440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Conn (0) = 0x2ad773acd0
# Conn (1) = 0x2ad773acd0
# Conn (2) = 0x2ad773acd0
# Conn (3) = 0x2ad773acd0
# Conn (4) = 0x2ad773acd0
# Conn (5) = 0x2ad773acd0
# Conn (6) = 0x2ad773acd0
# Conn (7) = 0x2ad773acd0
# Conn (8) = 0x2ad773acd0
# Conn (9) = 0x2ad773acd0
… 359 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad7705040 for GSocketClientAsyncConnectData 0x2ad7e78780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 33 /http2/invalid-header-received/async
ok 34 /http2/invalid-header-received/sync
# End of invalid-header-received tests
# Start of invalid-header-rfc9113-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad76f9210 and GSocketClientAsyncConnectData 0x2ad77254d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad77106d0 for GSocketClientAsyncConnectData 0x2ad77254d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 35 /http2/invalid-header-rfc9113-received/async
ok 36 /http2/invalid-header-rfc9113-received/sync
# End of invalid-header-rfc9113-received tests
# Start of sniffer tests
# Start of with-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad7707a00 and GSocketClientAsyncConnectData 0x2ad76f3300
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c014ca0 for GSocketClientAsyncConnectData 0x2ad76f3300
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 37 /http2/sniffer/with-sniffer/async
ok 38 /http2/sniffer/with-sniffer/sync
# End of with-sniffer tests
# Start of no-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad771a370 and GSocketClientAsyncConnectData 0x2ad7e58560
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad77088a0 for GSocketClientAsyncConnectData 0x2ad7e58560
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 39 /http2/sniffer/no-sniffer/async
ok 40 /http2/sniffer/no-sniffer/sync
# End of no-sniffer tests
# End of sniffer tests
# End of http2 tests
```

#### entry-00014

```sh
/usr/libexec/installed-tests/libsoup-3.0/logger-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S36323a4cbf1c14e61a691adb36148747
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of logger tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /logger/minimal
ok 2 /logger/headers
ok 3 /logger/body
ok 4 /logger/filters
ok 5 /logger/cookies
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adb7703e0 and GSocketClientAsyncConnectData 0x2adb769230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adb74fe10 for GSocketClientAsyncConnectData 0x2adb769230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /logger/preconnect
ok 7 /logger/long-invalid-body-length
# slow test /logger/long-invalid-body-length executed in 12.36 secs
# End of logger tests
```

#### entry-00015

```sh
/usr/libexec/installed-tests/libsoup-3.0/misc-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sf7b1e6933e8248f7a056d7828c10a706
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..19
# Start of misc tests
# Bug Reference: https://bugzilla.gnome.org/792173
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /misc/bigheader
# Bug Reference: https://bugzilla.gnome.org/539803
ok 2 /misc/host
# Bug Reference: https://bugzilla.gnome.org/559054
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa08e970 and GSocketClientAsyncConnectData 0x2afa084ee0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08a8c0 for GSocketClientAsyncConnectData 0x2afa084ee0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /misc/msg-reuse
# Bug Reference: https://bugzilla.gnome.org/602547
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
… 110 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08e410 for GSocketClientAsyncConnectData 0x2afa08e970
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /misc/early-abort/msg
# End of early-abort tests
# Start of cancel-while-reading tests
# Bug Reference: https://bugzilla.gnome.org/637741
# Bug Reference: https://bugzilla.gnome.org/676038
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03a0c0 and GSocketClientAsyncConnectData 0x2afa0273e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa03a420 for GSocketClientAsyncConnectData 0x2afa0273e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /misc/cancel-while-reading/msg
# Start of req tests
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03b520 and GSocketClientAsyncConnectData 0x2afa0822c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 16 /misc/cancel-while-reading/req/immediate
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa08b910 and GSocketClientAsyncConnectData 0x2afa082fe0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08a510 for GSocketClientAsyncConnectData 0x2afa082fe0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /misc/cancel-while-reading/req/delayed
# Bug Reference: https://bugzilla.gnome.org/637039
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03bca0 and GSocketClientAsyncConnectData 0x2afa0358e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 18 /misc/cancel-while-reading/req/preemptive
# End of req tests
# End of cancel-while-reading tests
# Start of response tests
# Start of informational tests
ok 19 /misc/response/informational/content-length
# End of informational tests
# End of response tests
# End of misc tests
```

#### entry-00016

```sh
/usr/libexec/installed-tests/libsoup-3.0/multipart-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Scaa81336ef9fec331ede502a5f0d5d37
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..9
# Start of multipart tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc92240 and GSocketClientAsyncConnectData 0x2adcc96470
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9a7b0 for GSocketClientAsyncConnectData 0x2adcc96470
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /multipart/no
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc91e80 and GSocketClientAsyncConnectData 0x2adcc9ca70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9fd60 for GSocketClientAsyncConnectData 0x2adcc9ca70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multipart/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc92a80 and GSocketClientAsyncConnectData 0x2adcc9e510
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9e580 for GSocketClientAsyncConnectData 0x2adcc9e510
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multipart/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc929c0 and GSocketClientAsyncConnectData 0x3f8c002f50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9fd00 for GSocketClientAsyncConnectData 0x3f8c002f50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /multipart/async-small-reads
ok 5 /multipart/bounds-good
ok 6 /multipart/bounds-bad
ok 7 /multipart/bounds-bad-2
ok 8 /multipart/bounds-bad-3
ok 9 /multipart/too-large
# End of multipart tests
```

#### entry-00017

```sh
/usr/libexec/installed-tests/libsoup-3.0/multithread-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sf3b87211962302f080c29fded510e7ca
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..21
# Start of multithread tests
ok 1 /multithread/no-main-context # SKIP apache is not available
# Start of basic tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afb9fbfa0 and GSocketClientAsyncConnectData 0x2afba01780
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003620 and GSocketClientAsyncConnectData 0x3f780032a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f780035a0 for GSocketClientAsyncConnectData 0x3f780032a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afba06070 for GSocketClientAsyncConnectData 0x2afba01780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 11 output lines omitted here; the complete original log is linked below …
# Start of basic-ssl tests
ok 4 /multithread/basic-ssl/async # SKIP apache is not available
ok 5 /multithread/basic-ssl/sync # SKIP apache is not available
# End of basic-ssl tests
# Start of basic-proxy tests
ok 6 /multithread/basic-proxy/async # SKIP apache is not available
ok 7 /multithread/basic-proxy/sync # SKIP apache is not available
# End of basic-proxy tests
… 20 output lines omitted here; the complete original log is linked below …
# Start of basic-ssl-proxy tests
ok 10 /multithread/basic-ssl-proxy/async # SKIP apache is not available
ok 11 /multithread/basic-ssl-proxy/sync # SKIP apache is not available
# End of basic-ssl-proxy tests
# Start of basic-http2 tests
ok 12 /multithread/basic-http2/async # SKIP apache is not available
ok 13 /multithread/basic-http2/sync # SKIP apache is not available
# End of basic-http2 tests
# Start of basic-no-main-thread-http2 tests
ok 14 /multithread/basic-no-main-thread-http2/async # SKIP apache is not available
ok 15 /multithread/basic-no-main-thread-http2/sync # SKIP apache is not available
# End of basic-no-main-thread-http2 tests
# Start of basic-max-conns tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0a860 and GSocketClientAsyncConnectData 0x2afba003c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f640055a0 for GSocketClientAsyncConnectData 0x2afba003c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /multithread/basic-max-conns/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0e2e0 and GSocketClientAsyncConnectData 0x2afba05a80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9f8bf0 for GSocketClientAsyncConnectData 0x2afba05a80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /multithread/basic-max-conns/sync
# End of basic-max-conns tests
# Start of connections tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0bc10 and GSocketClientAsyncConnectData 0x2afb9fc8f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9ff660 for GSocketClientAsyncConnectData 0x2afb9fc8f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /multithread/connections/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba13810 and GSocketClientAsyncConnectData 0x2afba13390
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9de2d0 for GSocketClientAsyncConnectData 0x2afba13390
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /multithread/connections/sync
# End of connections tests
# Start of connections-http2 tests
ok 20 /multithread/connections-http2/async # SKIP apache is not available
ok 21 /multithread/connections-http2/sync # SKIP apache is not available
# End of connections-http2 tests
# End of multithread tests
```

#### entry-00018

```sh
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S4ab73f0cdf8afea2ae12d900f4d5d82b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyTlsBackend) for ‘gio-tls-backend’
1..1
# Start of no-ssl tests
# Bug Reference: https://bugzilla.gnome.org/700518
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /no-ssl/request-error
# End of no-ssl tests
```

#### entry-00019

```sh
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S4b155d33b5bc8d295aa3955fd24c8081
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..22
# Start of ntlm tests
# Bug Reference: https://bugzilla.gnome.org/693222
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /ntlm/retry
ok 2 /ntlm/long-password
# Start of builtin tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 3 /ntlm/builtin/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 4 /ntlm/builtin/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 5 /ntlm/builtin/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 6 /ntlm/builtin/basic
# End of builtin tests
# Start of winbind tests
ok 7 /ntlm/winbind/none # SKIP /usr/bin/ntlm_auth is not available
ok 8 /ntlm/winbind/alice # SKIP /usr/bin/ntlm_auth is not available
ok 9 /ntlm/winbind/bob # SKIP /usr/bin/ntlm_auth is not available
ok 10 /ntlm/winbind/basic # SKIP /usr/bin/ntlm_auth is not available
# End of winbind tests
# Start of fallback tests
ok 11 /ntlm/fallback/none # SKIP /usr/bin/ntlm_auth is not available
ok 12 /ntlm/fallback/alice # SKIP /usr/bin/ntlm_auth is not available
ok 13 /ntlm/fallback/bob # SKIP /usr/bin/ntlm_auth is not available
ok 14 /ntlm/fallback/basic # SKIP /usr/bin/ntlm_auth is not available
# End of fallback tests
# Start of ssp tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 15 /ntlm/ssp/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 16 /ntlm/ssp/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 17 /ntlm/ssp/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 18 /ntlm/ssp/basic
# End of ssp tests
# Start of v2 tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 19 /ntlm/v2/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 20 /ntlm/v2/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 21 /ntlm/v2/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 22 /ntlm/v2/basic
# End of v2 tests
# End of ntlm tests
```

#### entry-00020

```sh
/usr/libexec/installed-tests/libsoup-3.0/range-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S29a5bd268ceb06f4c5ef8f79f7766218
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of ranges tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acffdb980 and GSocketClientAsyncConnectData 0x2acffe8d60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acffed0f0 for GSocketClientAsyncConnectData 0x2acffe8d60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /ranges/libsoup
# End of ranges tests
```

#### entry-00021

```sh
/usr/libexec/installed-tests/libsoup-3.0/redirect-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S77715b2898bd1d7307e6840f7b4f69e3
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of redirect tests
# Start of msg tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2503cf0 and GSocketClientAsyncConnectData 0x2ad2508e30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad250d160 for GSocketClientAsyncConnectData 0x2ad2508e30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /redirect/msg/0-GET-301
ok 2 /redirect/msg/1-GET-302
ok 3 /redirect/msg/2-GET-303
ok 4 /redirect/msg/3-GET-307
ok 5 /redirect/msg/4-GET-308
# Bug Reference: https://bugzilla.gnome.org/551190
ok 6 /redirect/msg/5-HEAD-301
# Bug Reference: https://bugzilla.gnome.org/551190
ok 7 /redirect/msg/6-HEAD-302
… 44 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 21 /redirect/msg/20-POST-301
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504230 and GSocketClientAsyncConnectData 0x2ad2512450
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511600 for GSocketClientAsyncConnectData 0x2ad2512450
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /redirect/msg/21-POST-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504bf0 and GSocketClientAsyncConnectData 0x2ad250f630
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511c80 for GSocketClientAsyncConnectData 0x2ad250f630
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /redirect/msg/22-POST-303
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504230 and GSocketClientAsyncConnectData 0x2ad25083e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511940 for GSocketClientAsyncConnectData 0x2ad25083e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 24 /redirect/msg/23-POST-307
# Bug Reference: https://bugzilla.gnome.org/566530
ok 25 /redirect/msg/24-GET-302
# Bug Reference: https://bugzilla.gnome.org/528882
ok 26 /redirect/msg/25-GET-302
ok 27 /redirect/msg/26-GET-302
# Bug Reference: https://bugzilla.gnome.org/604383
ok 28 /redirect/msg/27-GET-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504530 and GSocketClientAsyncConnectData 0x2ad250fd40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511fa0 for GSocketClientAsyncConnectData 0x2ad250fd40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 29 /redirect/msg/28-GET-302
# End of msg tests
# End of redirect tests
```

#### entry-00022

```sh
/usr/libexec/installed-tests/libsoup-3.0/request-body-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S6c7f227d7674be1ea2c27f2627468f48
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..18
# Start of request-body tests
# Start of sync tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /request-body/sync/stream
ok 2 /request-body/sync/bytes
ok 3 /request-body/sync/restart-stream
ok 4 /request-body/sync/restart-bytes
ok 5 /request-body/sync/large
ok 6 /request-body/sync/empty
ok 7 /request-body/sync/no-content-type-stream
ok 8 /request-body/sync/no-content-type-bytes
ok 9 /request-body/sync/null
# End of sync tests
# Start of async tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af9cab910 and GSocketClientAsyncConnectData 0x2af9cb60e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af9cb6910 for GSocketClientAsyncConnectData 0x2af9cb60e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /request-body/async/stream
ok 11 /request-body/async/bytes
ok 12 /request-body/async/restart-stream
ok 13 /request-body/async/restart-bytes
ok 14 /request-body/async/large
ok 15 /request-body/async/empty
ok 16 /request-body/async/no-content-type-stream
ok 17 /request-body/async/no-content-type-bytes
ok 18 /request-body/async/null
# End of async tests
# End of request-body tests
```

#### entry-00023

```sh
/usr/libexec/installed-tests/libsoup-3.0/samesite-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sb38fcc80c70b40a8de5177127631ab03
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..16
# Start of same-site tests
ok 1 /same-site/top-level-to-same-site
ok 2 /same-site/top-level-to-same-site-js
ok 3 /same-site/cross-top-level-to-same-site
ok 4 /same-site/cross-top-level-to-same-site-js
ok 5 /same-site/top-level
ok 6 /same-site/top-level-js
ok 7 /same-site/cross-top-level
ok 8 /same-site/cross-top-level-js
ok 9 /same-site/cross-unsafe-method-top-level-js
ok 10 /same-site/cross-basic
ok 11 /same-site/cross-basic-js
ok 12 /same-site/cross-unsafe-method
ok 13 /same-site/cross-unsafe-method-js
ok 14 /same-site/cross-unsafe-method-top-level
ok 15 /same-site/unsafe-method
ok 16 /same-site/unsafe-method-js
# End of same-site tests
```

#### entry-00024

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S6f83dd955cb94676b2618b6138bb9c84
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of server-auth tests
# Start of none tests
ok 1 /server-auth/none/bad-user
# Start of good-user tests
ok 2 /server-auth/none/good-user/bad-password
ok 3 /server-auth/none/good-user/good-password
# End of good-user tests
# End of none tests
# Start of basic tests
ok 4 /server-auth/basic/bad-user
# Start of good-user tests
ok 5 /server-auth/basic/good-user/bad-password
ok 6 /server-auth/basic/good-user/good-password
# End of good-user tests
# End of basic tests
# Start of digest tests
ok 7 /server-auth/digest/bad-user
# Start of good-user tests
ok 8 /server-auth/digest/good-user/bad-password
ok 9 /server-auth/digest/good-user/good-password
# End of good-user tests
# End of digest tests
# Start of basic+digest tests
ok 10 /server-auth/basic+digest/bad-user
# Start of good-user tests
ok 11 /server-auth/basic+digest/good-user/bad-password
ok 12 /server-auth/basic+digest/good-user/good-password
# End of good-user tests
# End of basic+digest tests
# End of server-auth tests
```

#### entry-00025

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S7c7c33271b7c4f91b5135e8605de375d
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of server-mem tests
# Bug Reference: https://bugzilla.gnome.org/428
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server-mem/range-overlaps
# slow test /server-mem/range-overlaps executed in 1.30 secs
# End of server-mem tests
```

#### entry-00026

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S1f6bd73773368018d841744ae5bfbeae
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..20
# Start of server tests
# Bug Reference: https://bugzilla.gnome.org/590751
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server/OPTIONS *
# Bug Reference: https://bugzilla.gnome.org/667635
ok 2 /server/..-in-path
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/262
ok 3 /server/invalid-percent-encoding-paths
# Bug Reference: https://bugzilla.gnome.org/666399
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2add854640 and GSocketClientAsyncConnectData 0x2add871860
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add85c2b0 for GSocketClientAsyncConnectData 0x2add871860
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /server/ipv6
ok 5 /server/idle-connection-closed
ok 6 /server/chunked
… 75 output lines omitted here; the complete original log is linked below …
ok 13 /server/accept/iostream
# End of accept tests
# Start of fail tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2addfb2a60 and GSocketClientAsyncConnectData 0x2addf75cd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add871a30 for GSocketClientAsyncConnectData 0x2addf75cd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /server/fail/404
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2add862620 and GSocketClientAsyncConnectData 0x2addfc3f50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add867ab0 for GSocketClientAsyncConnectData 0x2addfc3f50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /server/fail/500
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2addf82d60 and GSocketClientAsyncConnectData 0x2addf95fc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add85d9d0 for GSocketClientAsyncConnectData 0x2addf95fc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /server/fail/500-pause
# End of fail tests
# Start of early tests
ok 17 /server/early/stream
ok 18 /server/early/respond
ok 19 /server/early/multi
# End of early tests
# Start of steal tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f68006090 and GSocketClientAsyncConnectData 0x3f68005e50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f68006010 for GSocketClientAsyncConnectData 0x3f68005e50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 20 /server/steal/CONNECT
# End of steal tests
# End of server tests
```

#### entry-00027

```sh
/usr/libexec/installed-tests/libsoup-3.0/session-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S8014c78acec8327f8420b262a6558ecf
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of session tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /session/SoupSession
# Bug Reference: https://bugzilla.gnome.org/696277
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54b370 and GSocketClientAsyncConnectData 0x2aed537390
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed53afd0 for GSocketClientAsyncConnectData 0x2aed537390
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54b8b0 and GSocketClientAsyncConnectData 0x2aed51f210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed5445e0 for GSocketClientAsyncConnectData 0x2aed51f210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 18 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed53f690 for GSocketClientAsyncConnectData 0x2aed54c370
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54c630 and GSocketClientAsyncConnectData 0x2aed5475b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed54c5d0 for GSocketClientAsyncConnectData 0x2aed5475b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /session/priority-change
# Bug Reference: https://bugzilla.gnome.org/708696
ok 4 /session/property
ok 5 /session/features
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc63980 and GSocketClientAsyncConnectData 0x2aed5bd4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aedc5e480 for GSocketClientAsyncConnectData 0x2aed5bd4c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc65280 and GSocketClientAsyncConnectData 0x2aedc808a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aedc61040 for GSocketClientAsyncConnectData 0x2aedc808a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc89c80 and GSocketClientAsyncConnectData 0x2aed5c0490
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed5bbbb0 for GSocketClientAsyncConnectData 0x2aed5c0490
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /session/queue-order
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
ok 7 /session/user-agent
# End of session tests
```

#### entry-00028

```sh
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02See61793d5e1081be4e5fc895d7299852
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..38
# Start of sniffing tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af4424910 and GSocketClientAsyncConnectData 0x2af4429dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af442e0b0 for GSocketClientAsyncConnectData 0x2af4429dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /sniffing/nosniff
ok 2 /sniffing/multiple-headers
ok 3 /sniffing/parameters
# Bug Reference: https://bugzilla.gnome.org/574773
ok 4 /sniffing/disabled
ok 5 /sniffing/whitespace
# Start of signals tests
ok 6 /sniffing/signals/no-sniffer
ok 7 /sniffing/signals/with-sniffer
# End of signals tests
# Start of apache-bug tests
ok 8 /sniffing/apache-bug/binary
ok 9 /sniffing/apache-bug/text
# End of apache-bug tests
# Start of type tests
ok 10 /sniffing/type/gif
ok 11 /sniffing/type/mbox
ok 12 /sniffing/type/html-in-text-context
ok 13 /sniffing/type/text-binary
ok 14 /sniffing/type/html-binary
ok 15 /sniffing/type/ps
ok 16 /sniffing/type/unknown-html
ok 17 /sniffing/type/unknown-gif
ok 18 /sniffing/type/unknown-mbox
ok 19 /sniffing/type/unknown-empty
ok 20 /sniffing/type/unknown-binary
ok 21 /sniffing/type/unknown-leading-space
ok 22 /sniffing/type/unknown-xml
ok 23 /sniffing/type/xml
ok 24 /sniffing/type/xml+xml
ok 25 /sniffing/type/application-xml
# Start of html tests
ok 26 /sniffing/type/html/html
ok 27 /sniffing/type/html/rss
ok 28 /sniffing/type/html/atom
ok 29 /sniffing/type/html/rdf
# End of html tests
# Start of image tests
ok 30 /sniffing/type/image/gif
ok 31 /sniffing/type/image/png
ok 32 /sniffing/type/image/jpeg
ok 33 /sniffing/type/image/webp
# End of image tests
# Start of audio tests
ok 34 /sniffing/type/audio/wav
ok 35 /sniffing/type/audio/aiff
ok 36 /sniffing/type/audio/ogg
# End of audio tests
# Start of video tests
ok 37 /sniffing/type/video/webm
ok 38 /sniffing/type/video/mp4
# End of video tests
# End of type tests
# End of sniffing tests
```

#### entry-00029

```sh
/usr/libexec/installed-tests/libsoup-3.0/ssl-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sada063792a30e85b16749a1ed611c326
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem - Success.
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-key.pem - Success.
1..7
# Start of ssl tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af2fb44d0 and GSocketClientAsyncConnectData 0x2af2fb8540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af2fbcb60 for GSocketClientAsyncConnectData 0x2af2fb8540
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af371c470 and GSocketClientAsyncConnectData 0x2af3704800
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af36f36e0 for GSocketClientAsyncConnectData 0x2af3704800
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 112 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af36ec430 and GSocketClientAsyncConnectData 0x3f78012eb0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af3040090 for GSocketClientAsyncConnectData 0x3f78012eb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af36f8f90 and GSocketClientAsyncConnectData 0x3f7c004070
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c00b010 for GSocketClientAsyncConnectData 0x3f7c004070
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af303bc10 and GSocketClientAsyncConnectData 0x3f78017cc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af36d00f0 for GSocketClientAsyncConnectData 0x3f78017cc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
ok 3 /ssl/tls-interaction/preconnect
# End of tls-interaction tests
# Start of strictness tests
# Start of strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 4 /ssl/strictness/strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 5 /ssl/strictness/strict/without-ca
# End of strict tests
# Start of non-strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 6 /ssl/strictness/non-strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 7 /ssl/strictness/non-strict/without-ca
# End of non-strict tests
# End of strictness tests
# End of ssl tests
```

#### entry-00030

```sh
/usr/libexec/installed-tests/libsoup-3.0/streaming-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S06c2ca65c8a5c6fa98a7536e80790dd7
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..4
# Start of streaming tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfec7980 and GSocketClientAsyncConnectData 0x2adfecc1b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed0480 for GSocketClientAsyncConnectData 0x2adfecc1b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /streaming/chunked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfed8860 and GSocketClientAsyncConnectData 0x2adfecbff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed3130 for GSocketClientAsyncConnectData 0x2adfecbff0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /streaming/content-length
# Bug Reference: https://bugzilla.gnome.org/572153
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfedb4f0 and GSocketClientAsyncConnectData 0x3fb0000b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed30d0 for GSocketClientAsyncConnectData 0x3fb0000b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /streaming/eof
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfed3940 and GSocketClientAsyncConnectData 0x2adfebbd60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfeba7d0 for GSocketClientAsyncConnectData 0x2adfebbd60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /streaming/skip
# End of streaming tests
```

#### entry-00031

```sh
/usr/libexec/installed-tests/libsoup-3.0/timeout-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S09becd174d3758004eb4428c5afc9357
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72a1dd0 and GSocketClientAsyncConnectData 0x2af72a5140
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72a93f0 for GSocketClientAsyncConnectData 0x2af72a5140
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
1..4
# Start of timeout tests
# Start of http tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72ba130 and GSocketClientAsyncConnectData 0x2af72b8780
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72a4bb0 for GSocketClientAsyncConnectData 0x2af72b8780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72baa30 and GSocketClientAsyncConnectData 0x2af72b85b0
… 51 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af79eef00 and GSocketClientAsyncConnectData 0x2af7a0fc80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72cd440 for GSocketClientAsyncConnectData 0x2af7a0fc80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7351b90 and GSocketClientAsyncConnectData 0x2af7351ee0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72cd440 for GSocketClientAsyncConnectData 0x2af7351ee0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af79dee30 and GSocketClientAsyncConnectData 0x2af79dedc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af79f6c60 for GSocketClientAsyncConnectData 0x2af79dedc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /timeout/https/async
# slow test /timeout/https/async executed in 1.16 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7a2be50 and GSocketClientAsyncConnectData 0x2af72b2540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af7259af0 for GSocketClientAsyncConnectData 0x2af72b2540
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7347aa0 and GSocketClientAsyncConnectData 0x2af7290190
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72d02c0 for GSocketClientAsyncConnectData 0x2af7290190
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /timeout/https/sync
# slow test /timeout/https/sync executed in 1.03 secs
# End of https tests
# End of timeout tests
```

#### entry-00032

```sh
/usr/libexec/installed-tests/libsoup-3.0/tld-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sb4c1e1182c75b0c35606eef16e994850
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of tld tests
ok 1 /tld/inet
# Bug Reference: https://bugzilla.gnome.org/679230
# Bug Reference: https://bugzilla.gnome.org/681085
ok 2 /tld/non-inet
# End of tld tests
```

#### entry-00033

```sh
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S18bdefd53982e02cb7c668aea70c9bcb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of unix-socket tests
ok 1 /unix-socket/load-uri
# End of unix-socket tests
```

#### entry-00034

```sh
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sfa7d2497a9bded1522649699731ec0d9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..5
ok 1 /data
ok 2 /path_and_query
# Start of uri tests
ok 3 /uri/equality
ok 4 /uri/copy
ok 5 /uri/valid
# End of uri tests
```

#### entry-00035

```sh
/usr/libexec/installed-tests/libsoup-3.0/websocket-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sc622a60fbd8a90f9c763ee9c995fc962
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..68
# Start of websocket tests
# Start of soup tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc82380 and GSocketClientAsyncConnectData 0x2affc866b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc8a490 for GSocketClientAsyncConnectData 0x2affc866b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 1 /websocket/soup/handshake
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc950b0 and GSocketClientAsyncConnectData 0x2affc44db0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
… 1932 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc73370 for GSocketClientAsyncConnectData 0x2affc70940
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 67 /websocket/direct/bad-length-masked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc72220 and GSocketClientAsyncConnectData 0x2affc7cae0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc72900 for GSocketClientAsyncConnectData 0x2affc7cae0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 68 /websocket/direct/bad-length-unmasked
# End of direct tests
# End of websocket tests
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libsoup/riscv64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/libsoup-3.0/multithread-test.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/multithread-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sf3b87211962302f080c29fded510e7ca
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..21
# Start of multithread tests
ok 1 /multithread/no-main-context # SKIP apache is not available
# Start of basic tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afb9fbfa0 and GSocketClientAsyncConnectData 0x2afba01780
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003620 and GSocketClientAsyncConnectData 0x3f780032a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f780035a0 for GSocketClientAsyncConnectData 0x3f780032a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afba06070 for GSocketClientAsyncConnectData 0x2afba01780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 11 output lines omitted here; the complete original log is linked below …
# Start of basic-ssl tests
ok 4 /multithread/basic-ssl/async # SKIP apache is not available
ok 5 /multithread/basic-ssl/sync # SKIP apache is not available
# End of basic-ssl tests
# Start of basic-proxy tests
ok 6 /multithread/basic-proxy/async # SKIP apache is not available
ok 7 /multithread/basic-proxy/sync # SKIP apache is not available
# End of basic-proxy tests
… 20 output lines omitted here; the complete original log is linked below …
# Start of basic-ssl-proxy tests
ok 10 /multithread/basic-ssl-proxy/async # SKIP apache is not available
ok 11 /multithread/basic-ssl-proxy/sync # SKIP apache is not available
# End of basic-ssl-proxy tests
# Start of basic-http2 tests
ok 12 /multithread/basic-http2/async # SKIP apache is not available
ok 13 /multithread/basic-http2/sync # SKIP apache is not available
# End of basic-http2 tests
# Start of basic-no-main-thread-http2 tests
ok 14 /multithread/basic-no-main-thread-http2/async # SKIP apache is not available
ok 15 /multithread/basic-no-main-thread-http2/sync # SKIP apache is not available
# End of basic-no-main-thread-http2 tests
# Start of basic-max-conns tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0a860 and GSocketClientAsyncConnectData 0x2afba003c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f640055a0 for GSocketClientAsyncConnectData 0x2afba003c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /multithread/basic-max-conns/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0e2e0 and GSocketClientAsyncConnectData 0x2afba05a80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9f8bf0 for GSocketClientAsyncConnectData 0x2afba05a80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /multithread/basic-max-conns/sync
# End of basic-max-conns tests
# Start of connections tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba0bc10 and GSocketClientAsyncConnectData 0x2afb9fc8f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9ff660 for GSocketClientAsyncConnectData 0x2afb9fc8f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /multithread/connections/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afba13810 and GSocketClientAsyncConnectData 0x2afba13390
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afb9de2d0 for GSocketClientAsyncConnectData 0x2afba13390
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 19 /multithread/connections/sync
# End of connections tests
# Start of connections-http2 tests
ok 20 /multithread/connections-http2/async # SKIP apache is not available
ok 21 /multithread/connections-http2/sync # SKIP apache is not available
# End of connections-http2 tests
# End of multithread tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details open>
<summary>/usr/share/installed-tests/libsoup-3.0/ntlm-test.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/ntlm-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S4b155d33b5bc8d295aa3955fd24c8081
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..22
# Start of ntlm tests
# Bug Reference: https://bugzilla.gnome.org/693222
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /ntlm/retry
ok 2 /ntlm/long-password
# Start of builtin tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 3 /ntlm/builtin/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 4 /ntlm/builtin/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 5 /ntlm/builtin/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 6 /ntlm/builtin/basic
# End of builtin tests
# Start of winbind tests
ok 7 /ntlm/winbind/none # SKIP /usr/bin/ntlm_auth is not available
ok 8 /ntlm/winbind/alice # SKIP /usr/bin/ntlm_auth is not available
ok 9 /ntlm/winbind/bob # SKIP /usr/bin/ntlm_auth is not available
ok 10 /ntlm/winbind/basic # SKIP /usr/bin/ntlm_auth is not available
# End of winbind tests
# Start of fallback tests
ok 11 /ntlm/fallback/none # SKIP /usr/bin/ntlm_auth is not available
ok 12 /ntlm/fallback/alice # SKIP /usr/bin/ntlm_auth is not available
ok 13 /ntlm/fallback/bob # SKIP /usr/bin/ntlm_auth is not available
ok 14 /ntlm/fallback/basic # SKIP /usr/bin/ntlm_auth is not available
# End of fallback tests
# Start of ssp tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 15 /ntlm/ssp/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 16 /ntlm/ssp/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 17 /ntlm/ssp/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 18 /ntlm/ssp/basic
# End of ssp tests
# Start of v2 tests
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 19 /ntlm/v2/none
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 20 /ntlm/v2/alice
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 21 /ntlm/v2/bob
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
ok 22 /ntlm/v2/basic
# End of v2 tests
# End of ntlm tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/cache-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/cache-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S8ccb0e6a36fdff7d43cae9ad360ceb5f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of cache tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731880 and GSocketClientAsyncConnectData 0x2acf734220
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acf7384f0 for GSocketClientAsyncConnectData 0x2acf734220
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731880 and GSocketClientAsyncConnectData 0x3f78001b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acf733be0 for GSocketClientAsyncConnectData 0x3f78001b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acf731400 and GSocketClientAsyncConnectData 0x2acf738440
… 76 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f70003280 and GSocketClientAsyncConnectData 0x3f70002f90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78003770 for GSocketClientAsyncConnectData 0x2acf719e40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f70003200 for GSocketClientAsyncConnectData 0x3f70002f90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003410 and GSocketClientAsyncConnectData 0x3f78007650
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f6c009370 and GSocketClientAsyncConnectData 0x3f6c009260
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78003360 for GSocketClientAsyncConnectData 0x3f78007650
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f6c002c60 for GSocketClientAsyncConnectData 0x3f6c009260
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f78003e30 and GSocketClientAsyncConnectData 0x2acf739070
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f78008130 for GSocketClientAsyncConnectData 0x2acf739070
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f6c0036d0 and GSocketClientAsyncConnectData 0x3f6c004db0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f6c005ad0 for GSocketClientAsyncConnectData 0x3f6c004db0
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 7 /cache/threads
# End of cache tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/chunk-io-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/chunk-io-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S914df9635a93f8eab835583bc5f2dd11
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
ok 1 /chunk-io
# slow test /chunk-io executed in 0.69 secs
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/coding-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/coding-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S37532afdb12cbacd890a482c09df7331
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..11
# Start of coding tests
# Start of message tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /coding/message/plain
ok 2 /coding/message/gzip
ok 3 /coding/message/deflate
ok 4 /coding/message/deflate-raw
# Bug Reference: https://bugzilla.gnome.org/697527
ok 5 /coding/message/empty
# Start of gzip tests
ok 6 /coding/message/gzip/metrics
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 7 /coding/message/gzip/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 8 /coding/message/gzip/bad-server
# End of gzip tests
# Start of deflate tests
# Bug Reference: https://bugzilla.gnome.org/606352
# Bug Reference: https://bugzilla.gnome.org/676477
ok 9 /coding/message/deflate/with-junk
# Bug Reference: https://bugzilla.gnome.org/613361
ok 10 /coding/message/deflate/bad-server
# End of deflate tests
# Start of deflate-raw tests
# Bug Reference: https://bugzilla.gnome.org/613361
ok 11 /coding/message/deflate-raw/bad-server
# End of deflate-raw tests
# End of message tests
# End of coding tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/context-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/context-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S26f322aa114d94cc72490b3333a45fe0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of context tests
# Start of blocking tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f7c00feb0 and GSocketClientAsyncConnectData 0x3f7c01a190
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c010e60 for GSocketClientAsyncConnectData 0x3f7c01a190
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /context/blocking/thread-default
# End of blocking tests
# Start of nested tests
ok 2 /context/nested/thread-default
# End of nested tests
# End of context tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/continue-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/continue-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sdb64fe8e8d3e03cc2bacb7a848840801
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of continue tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167fff0 and GSocketClientAsyncConnectData 0x2ae167d200
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae16852f0 for GSocketClientAsyncConnectData 0x2ae167d200
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /continue/unauth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae168d760 and GSocketClientAsyncConnectData 0x2ae1684c00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae1678ca0 for GSocketClientAsyncConnectData 0x2ae1684c00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /continue/unauth_long_noexpect_nopass
… 75 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae16940f0 and GSocketClientAsyncConnectData 0x2ae167f010
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168e7e0 for GSocketClientAsyncConnectData 0x2ae167f010
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /continue/auth_long_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167a880 and GSocketClientAsyncConnectData 0x2ae1690da0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168c3f0 for GSocketClientAsyncConnectData 0x2ae1690da0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae167a580 and GSocketClientAsyncConnectData 0x2ae167b410
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae1687360 for GSocketClientAsyncConnectData 0x2ae167b410
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /continue/auth_short_expect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae1693eb0 and GSocketClientAsyncConnectData 0x2ae167f3f0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae16888d0 for GSocketClientAsyncConnectData 0x2ae167f3f0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ae1693bb0 and GSocketClientAsyncConnectData 0x2ae16881c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ae168c8b0 for GSocketClientAsyncConnectData 0x2ae16881c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 12 /continue/auth_long_expect_pass
# End of continue tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/cookies-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/cookies-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sfff8c06a1ab8fce7ede780786be4ddc0
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..33
# Start of cookies tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /cookies/accept-policy
# Bug Reference: https://bugzilla.gnome.org/792130
ok 2 /cookies/accept-policy-subdomains
# Bug Reference: https://bugzilla.gnome.org/678753
ok 3 /cookies/parsing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acd658fa0 and GSocketClientAsyncConnectData 0x2acd64d730
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acd6509c0 for GSocketClientAsyncConnectData 0x2acd64d730
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /cookies/remove-feature
ok 5 /cookies/secure-cookies
ok 6 /cookies/prefix
ok 7 /cookies/threads
# Start of parsing tests
ok 8 /cookies/parsing/no-path-null-origin
ok 9 /cookies/parsing/max-age-int32-overflow
ok 10 /cookies/parsing/max-age-long-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /cookies/parsing/int32-overflow
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/459
ok 12 /cookies/parsing/invalid-timezone
ok 13 /cookies/parsing/equal-nullpath
ok 14 /cookies/parsing/control-characters
ok 15 /cookies/parsing/name-value-max-size
# End of parsing tests
# Start of get-cookies tests
ok 16 /cookies/get-cookies/empty-host
# End of get-cookies tests
# Start of db-jar tests
ok 17 /cookies/db-jar/init-failure
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 18 /cookies/db-jar/persistence
# Start of persistence tests
ok 19 /cookies/db-jar/persistence/max-size-default
# Start of max-size-storage tests
ok 20 /cookies/db-jar/persistence/max-size-storage/0
ok 21 /cookies/db-jar/persistence/max-size-storage/1
ok 22 /cookies/db-jar/persistence/max-size-storage/2
# End of max-size-storage tests
# Start of max-size-storage-at-object-creation tests
ok 23 /cookies/db-jar/persistence/max-size-storage-at-object-creation/0
ok 24 /cookies/db-jar/persistence/max-size-storage-at-object-creation/1
ok 25 /cookies/db-jar/persistence/max-size-storage-at-object-creation/2
# End of max-size-storage-at-object-creation tests
# Start of max-size-values tests
ok 26 /cookies/db-jar/persistence/max-size-values/0
ok 27 /cookies/db-jar/persistence/max-size-values/1
ok 28 /cookies/db-jar/persistence/max-size-values/2
ok 29 /cookies/db-jar/persistence/max-size-values/3
# End of max-size-values tests
# Start of max-size-notify tests
ok 30 /cookies/db-jar/persistence/max-size-notify/0
ok 31 /cookies/db-jar/persistence/max-size-notify/1
ok 32 /cookies/db-jar/persistence/max-size-notify/2
ok 33 /cookies/db-jar/persistence/max-size-notify/3
# End of max-size-notify tests
# End of persistence tests
# End of db-jar tests
# End of cookies tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/date-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/date-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S19bdb64d87c368f48b5d64334cd8f144
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..87
# Start of date tests
# Start of good tests
ok 1 /date/good/Sat, 06 Nov 2004 08:09:07 GMT
ok 2 /date/good/Sat, 06-Nov-2004 08:09:07 GMT
# End of good tests
# Start of ok tests
ok 3 /date/ok/Sat, 06 Nov 2004 08:09:07 GMT
ok 4 /date/ok/Sat, 6 Nov 2004 08:09:07 GMT
ok 5 /date/ok/Sat,  6 Nov 2004 08:09:07 GMT
ok 6 /date/ok/Sat, 06 Nov 2004 08:09:07
ok 7 /date/ok/06 Nov 2004 08:09:07 GMT
# Bug Reference: https://bugzilla.gnome.org/644048
ok 8 /date/ok/SAT, 06 NOV 2004 08:09:07 +1000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 9 /date/ok/Sat, 06-Nov-2004 08:09:07 -10000
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 10 /date/ok/Sat, 06-Nov-2004 08:09:07 +01:30
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
ok 11 /date/ok/Sat, 06-Nov-2004 08:09:07 +0:180
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/448
… 38 output lines omitted here; the complete original log is linked below …
ok 45 /date/bad/Sat, 06 Nov 2004 :09:07 GMT
ok 46 /date/bad/Sat, 06 Nov 2004 09:07 GMT
ok 47 /date/bad/Sat, 06 Nov 2004 08::07 GMT
ok 48 /date/bad/Sat, 06 Nov 2004 08:09: GMT
ok 49 /date/bad/, 06-Nov-04 08:09:07 GMT
ok 50 /date/bad/Saturday, -Nov-04 08:09:07 GMT
ok 51 /date/bad/Saturday, Nov-04 08:09:07 GMT
ok 52 /date/bad/Saturday, 06-04 08:09:07 GMT
ok 53 /date/bad/Saturday, 06--04 08:09:07 GMT
ok 54 /date/bad/Saturday, 06-Nov- 08:09:07 GMT
ok 55 /date/bad/Saturday, 06-Nov 08:09:07 GMT
ok 56 /date/bad/Saturday, 06-Nov-04 :09:07 GMT
ok 57 /date/bad/Saturday, 06-Nov-04 09:07 GMT
ok 58 /date/bad/Saturday, 06-Nov-04 08::07 GMT
ok 59 /date/bad/Saturday, 06-Nov-04 08:09: GMT
ok 60 /date/bad/Nov  6 08:09:07 2004
ok 61 /date/bad/Sat  6 08:09:07 2004
ok 62 /date/bad/Sat Nov 08:09:07 2004
ok 63 /date/bad/Sat Nov  6 :09:07 2004
ok 64 /date/bad/Sat Nov  6 09:07 2004
ok 65 /date/bad/Sat Nov  6 08::07 2004
ok 66 /date/bad/Sat Nov  6 08:09: 2004
ok 67 /date/bad/Sat Nov  6 08:09:07
ok 68 /date/bad/Sat Nov  6 08:09:07 GMT 2004
ok 69 /date/bad/Sat, 00-Nov-2004 08:09:07 GMT
ok 70 /date/bad/Sat, 32-Nov-2004 08:09:07 GMT
ok 71 /date/bad/Sat, 06-Nov-0 08:09:07 GMT
ok 72 /date/bad/Sat, 06-Nov-9999 08:09:07 GMT
ok 73 /date/bad/Sat, 06-Nov-2004 0-1:09:07 GMT
ok 74 /date/bad/(Sat), Nov  6 -1:09:07 2004
ok 75 /date/bad/Sat, 06-Nov-2004 24:09:07 GMT
ok 76 /date/bad/Sat, 06-Nov-2004 08:-1:07 GMT
ok 77 /date/bad/Sat, 06-Nov-2004 08:60:07 GMT
ok 78 /date/bad/Sat, 06-Nov-2004 08:09:-10 GMT
ok 79 /date/bad/Sat, 06-Nov-2004 08:09:60 GMT
ok 80 /date/bad/Sat, 06-Nov-71 08:09:99 UTC
ok 81 /date/bad/Sat, 31-Feb-2004 08:09:07 UTC
# libsoup-DEBUG: Unsupported format passed to soup_date_time_new_from_http_string(): 2004-11-06T08:09:07Z
ok 82 /date/bad/2004-11-06T08:09:07Z
# End of bad tests
# Start of conversions tests
ok 83 /date/conversions/Sat, 06 Nov 2004 08:09:07 GMT
ok 84 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0000
ok 85 /date/conversions/Sat, 6 Nov 2004 08:09:07 +0430
ok 86 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0430
ok 87 /date/conversions/Sat, 6 Nov 2004 08:09:07 -0000
# End of conversions tests
# End of date tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/decompressor-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/decompressor-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S383d92b4e3e0321f652439e683e7fa63
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..8
# Start of brotli tests
ok 1 /brotli/basic
ok 2 /brotli/corrupt
ok 3 /brotli/reset
ok 4 /brotli/truncated
# End of brotli tests
# Start of zstd tests
ok 5 /zstd/basic
ok 6 /zstd/corrupt
ok 7 /zstd/reset
ok 8 /zstd/truncated
# End of zstd tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/forms-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/forms-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S12bae0ef6226c104a10ac5423dc24336
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..6
# Start of forms tests
ok 1 /forms/decode
ok 2 /forms/decodemultipart
# Start of hello tests
ok 3 /forms/hello/curl
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 4 /forms/hello/libsoup
# End of hello tests
# Start of md5 tests
ok 5 /forms/md5/curl
# Bug Reference: https://bugzilla.gnome.org/601640
ok 6 /forms/md5/libsoup
# End of md5 tests
# End of forms tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/header-parsing-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/header-parsing-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sbc424afe30f880912f1b56fd9ba19bbc
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of header-parsing tests
ok 1 /header-parsing/request
ok 2 /header-parsing/response
ok 3 /header-parsing/qvalue
ok 4 /header-parsing/param-list
# Bug Reference: https://bugzilla.gnome.org/641280
ok 5 /header-parsing/content-disposition
# Bug Reference: https://bugzilla.gnome.org/576760
# Bug Reference: https://bugzilla.gnome.org/577630
ok 6 /header-parsing/content-type
# Bug Reference: https://bugzilla.gnome.org/577728
ok 7 /header-parsing/append-param
ok 8 /header-parsing/bad
ok 9 /header-parsing/case-sensitive
ok 10 /header-parsing/append-duplicate-host
ok 11 /header-parsing/append-duplicate-content-length
ok 12 /header-parsing/content-length
# End of header-parsing tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/hsts-db-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-db-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S2de60108f15e60f9109be2a103c6846a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of hsts-db tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts-db/basic
ok 2 /hsts-db/subdomains
ok 3 /hsts-db/large-max-age
# End of hsts-db tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/hsts-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/hsts-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S8708487957971ad176e73890d9787564
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..25
# Start of hsts tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /hsts/case-insensitive-header
ok 2 /hsts/basic
ok 3 /hsts/expire
# slow test /hsts/expire executed in 3.01 secs
ok 4 /hsts/delete
ok 5 /hsts/replace
# slow test /hsts/replace executed in 3.01 secs
ok 6 /hsts/update
# slow test /hsts/update executed in 4.01 secs
ok 7 /hsts/set_and_delete
ok 8 /hsts/no_hsts_header
ok 9 /hsts/persistency
ok 10 /hsts/subdomains
ok 11 /hsts/superdomain
ok 12 /hsts/multiple-headers
# slow test /hsts/multiple-headers executed in 2.01 secs
ok 13 /hsts/insecure-sts
ok 14 /hsts/missing-values
ok 15 /hsts/invalid-values
ok 16 /hsts/extra-values
ok 17 /hsts/duplicated-directives
ok 18 /hsts/case-insensitive-directives
ok 19 /hsts/optional-quotations
ok 20 /hsts/ip-address
ok 21 /hsts/utf8-address
ok 22 /hsts/session-policy
ok 23 /hsts/idna-addresses
ok 24 /hsts/get-domains
ok 25 /hsts/get-policies
# End of hsts tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/http2-body-stream-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-body-stream-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sdbcbe0b1c990f1fb4397eb01212ce114
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of body_stream tests
ok 1 /body_stream/large_data
# slow test /body_stream/large_data executed in 4.50 secs
ok 2 /body_stream/multiple_chunks
ok 3 /body_stream/skip_async
# End of body_stream tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/http2-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/http2-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sb6346e7f39012297935290670734175a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..40
# Start of http2 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad773d0c0 and GSocketClientAsyncConnectData 0x2ad773c440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad7739240 for GSocketClientAsyncConnectData 0x2ad773c440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Conn (0) = 0x2ad773acd0
# Conn (1) = 0x2ad773acd0
# Conn (2) = 0x2ad773acd0
# Conn (3) = 0x2ad773acd0
# Conn (4) = 0x2ad773acd0
# Conn (5) = 0x2ad773acd0
# Conn (6) = 0x2ad773acd0
# Conn (7) = 0x2ad773acd0
# Conn (8) = 0x2ad773acd0
# Conn (9) = 0x2ad773acd0
… 359 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad7705040 for GSocketClientAsyncConnectData 0x2ad7e78780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 33 /http2/invalid-header-received/async
ok 34 /http2/invalid-header-received/sync
# End of invalid-header-received tests
# Start of invalid-header-rfc9113-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad76f9210 and GSocketClientAsyncConnectData 0x2ad77254d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad77106d0 for GSocketClientAsyncConnectData 0x2ad77254d0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 35 /http2/invalid-header-rfc9113-received/async
ok 36 /http2/invalid-header-rfc9113-received/sync
# End of invalid-header-rfc9113-received tests
# Start of sniffer tests
# Start of with-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad7707a00 and GSocketClientAsyncConnectData 0x2ad76f3300
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c014ca0 for GSocketClientAsyncConnectData 0x2ad76f3300
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 37 /http2/sniffer/with-sniffer/async
ok 38 /http2/sniffer/with-sniffer/sync
# End of with-sniffer tests
# Start of no-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad771a370 and GSocketClientAsyncConnectData 0x2ad7e58560
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad77088a0 for GSocketClientAsyncConnectData 0x2ad7e58560
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 39 /http2/sniffer/no-sniffer/async
ok 40 /http2/sniffer/no-sniffer/sync
# End of no-sniffer tests
# End of sniffer tests
# End of http2 tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/logger-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/logger-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S36323a4cbf1c14e61a691adb36148747
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of logger tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /logger/minimal
ok 2 /logger/headers
ok 3 /logger/body
ok 4 /logger/filters
ok 5 /logger/cookies
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adb7703e0 and GSocketClientAsyncConnectData 0x2adb769230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adb74fe10 for GSocketClientAsyncConnectData 0x2adb769230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /logger/preconnect
ok 7 /logger/long-invalid-body-length
# slow test /logger/long-invalid-body-length executed in 12.36 secs
# End of logger tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/misc-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/misc-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sf7b1e6933e8248f7a056d7828c10a706
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..19
# Start of misc tests
# Bug Reference: https://bugzilla.gnome.org/792173
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /misc/bigheader
# Bug Reference: https://bugzilla.gnome.org/539803
ok 2 /misc/host
# Bug Reference: https://bugzilla.gnome.org/559054
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa08e970 and GSocketClientAsyncConnectData 0x2afa084ee0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08a8c0 for GSocketClientAsyncConnectData 0x2afa084ee0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /misc/msg-reuse
# Bug Reference: https://bugzilla.gnome.org/602547
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
# GLib-DEBUG: setenv()/putenv() are not thread-safe and should not be used after threads are created
… 110 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08e410 for GSocketClientAsyncConnectData 0x2afa08e970
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /misc/early-abort/msg
# End of early-abort tests
# Start of cancel-while-reading tests
# Bug Reference: https://bugzilla.gnome.org/637741
# Bug Reference: https://bugzilla.gnome.org/676038
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03a0c0 and GSocketClientAsyncConnectData 0x2afa0273e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa03a420 for GSocketClientAsyncConnectData 0x2afa0273e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /misc/cancel-while-reading/msg
# Start of req tests
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03b520 and GSocketClientAsyncConnectData 0x2afa0822c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 16 /misc/cancel-while-reading/req/immediate
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa08b910 and GSocketClientAsyncConnectData 0x2afa082fe0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2afa08a510 for GSocketClientAsyncConnectData 0x2afa082fe0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /misc/cancel-while-reading/req/delayed
# Bug Reference: https://bugzilla.gnome.org/637039
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2afa03bca0 and GSocketClientAsyncConnectData 0x2afa0358e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 18 /misc/cancel-while-reading/req/preemptive
# End of req tests
# End of cancel-while-reading tests
# Start of response tests
# Start of informational tests
ok 19 /misc/response/informational/content-length
# End of informational tests
# End of response tests
# End of misc tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/multipart-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/multipart-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Scaa81336ef9fec331ede502a5f0d5d37
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..9
# Start of multipart tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc92240 and GSocketClientAsyncConnectData 0x2adcc96470
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9a7b0 for GSocketClientAsyncConnectData 0x2adcc96470
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /multipart/no
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc91e80 and GSocketClientAsyncConnectData 0x2adcc9ca70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9fd60 for GSocketClientAsyncConnectData 0x2adcc9ca70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multipart/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc92a80 and GSocketClientAsyncConnectData 0x2adcc9e510
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9e580 for GSocketClientAsyncConnectData 0x2adcc9e510
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multipart/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adcc929c0 and GSocketClientAsyncConnectData 0x3f8c002f50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adcc9fd00 for GSocketClientAsyncConnectData 0x3f8c002f50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /multipart/async-small-reads
ok 5 /multipart/bounds-good
ok 6 /multipart/bounds-bad
ok 7 /multipart/bounds-bad-2
ok 8 /multipart/bounds-bad-3
ok 9 /multipart/too-large
# End of multipart tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/no-ssl-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/no-ssl-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S4ab73f0cdf8afea2ae12d900f4d5d82b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyTlsBackend) for ‘gio-tls-backend’
1..1
# Start of no-ssl tests
# Bug Reference: https://bugzilla.gnome.org/700518
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /no-ssl/request-error
# End of no-ssl tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/range-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/range-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S29a5bd268ceb06f4c5ef8f79f7766218
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of ranges tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2acffdb980 and GSocketClientAsyncConnectData 0x2acffe8d60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2acffed0f0 for GSocketClientAsyncConnectData 0x2acffe8d60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /ranges/libsoup
# End of ranges tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/redirect-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/redirect-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S77715b2898bd1d7307e6840f7b4f69e3
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of redirect tests
# Start of msg tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2503cf0 and GSocketClientAsyncConnectData 0x2ad2508e30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad250d160 for GSocketClientAsyncConnectData 0x2ad2508e30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /redirect/msg/0-GET-301
ok 2 /redirect/msg/1-GET-302
ok 3 /redirect/msg/2-GET-303
ok 4 /redirect/msg/3-GET-307
ok 5 /redirect/msg/4-GET-308
# Bug Reference: https://bugzilla.gnome.org/551190
ok 6 /redirect/msg/5-HEAD-301
# Bug Reference: https://bugzilla.gnome.org/551190
ok 7 /redirect/msg/6-HEAD-302
… 44 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 21 /redirect/msg/20-POST-301
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504230 and GSocketClientAsyncConnectData 0x2ad2512450
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511600 for GSocketClientAsyncConnectData 0x2ad2512450
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /redirect/msg/21-POST-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504bf0 and GSocketClientAsyncConnectData 0x2ad250f630
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511c80 for GSocketClientAsyncConnectData 0x2ad250f630
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /redirect/msg/22-POST-303
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504230 and GSocketClientAsyncConnectData 0x2ad25083e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511940 for GSocketClientAsyncConnectData 0x2ad25083e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 24 /redirect/msg/23-POST-307
# Bug Reference: https://bugzilla.gnome.org/566530
ok 25 /redirect/msg/24-GET-302
# Bug Reference: https://bugzilla.gnome.org/528882
ok 26 /redirect/msg/25-GET-302
ok 27 /redirect/msg/26-GET-302
# Bug Reference: https://bugzilla.gnome.org/604383
ok 28 /redirect/msg/27-GET-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2ad2504530 and GSocketClientAsyncConnectData 0x2ad250fd40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2ad2511fa0 for GSocketClientAsyncConnectData 0x2ad250fd40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 29 /redirect/msg/28-GET-302
# End of msg tests
# End of redirect tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/request-body-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/request-body-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S6c7f227d7674be1ea2c27f2627468f48
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..18
# Start of request-body tests
# Start of sync tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /request-body/sync/stream
ok 2 /request-body/sync/bytes
ok 3 /request-body/sync/restart-stream
ok 4 /request-body/sync/restart-bytes
ok 5 /request-body/sync/large
ok 6 /request-body/sync/empty
ok 7 /request-body/sync/no-content-type-stream
ok 8 /request-body/sync/no-content-type-bytes
ok 9 /request-body/sync/null
# End of sync tests
# Start of async tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af9cab910 and GSocketClientAsyncConnectData 0x2af9cb60e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af9cb6910 for GSocketClientAsyncConnectData 0x2af9cb60e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /request-body/async/stream
ok 11 /request-body/async/bytes
ok 12 /request-body/async/restart-stream
ok 13 /request-body/async/restart-bytes
ok 14 /request-body/async/large
ok 15 /request-body/async/empty
ok 16 /request-body/async/no-content-type-stream
ok 17 /request-body/async/no-content-type-bytes
ok 18 /request-body/async/null
# End of async tests
# End of request-body tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/samesite-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/samesite-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sb38fcc80c70b40a8de5177127631ab03
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..16
# Start of same-site tests
ok 1 /same-site/top-level-to-same-site
ok 2 /same-site/top-level-to-same-site-js
ok 3 /same-site/cross-top-level-to-same-site
ok 4 /same-site/cross-top-level-to-same-site-js
ok 5 /same-site/top-level
ok 6 /same-site/top-level-js
ok 7 /same-site/cross-top-level
ok 8 /same-site/cross-top-level-js
ok 9 /same-site/cross-unsafe-method-top-level-js
ok 10 /same-site/cross-basic
ok 11 /same-site/cross-basic-js
ok 12 /same-site/cross-unsafe-method
ok 13 /same-site/cross-unsafe-method-js
ok 14 /same-site/cross-unsafe-method-top-level
ok 15 /same-site/unsafe-method
ok 16 /same-site/unsafe-method-js
# End of same-site tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/server-auth-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-auth-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S6f83dd955cb94676b2618b6138bb9c84
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of server-auth tests
# Start of none tests
ok 1 /server-auth/none/bad-user
# Start of good-user tests
ok 2 /server-auth/none/good-user/bad-password
ok 3 /server-auth/none/good-user/good-password
# End of good-user tests
# End of none tests
# Start of basic tests
ok 4 /server-auth/basic/bad-user
# Start of good-user tests
ok 5 /server-auth/basic/good-user/bad-password
ok 6 /server-auth/basic/good-user/good-password
# End of good-user tests
# End of basic tests
# Start of digest tests
ok 7 /server-auth/digest/bad-user
# Start of good-user tests
ok 8 /server-auth/digest/good-user/bad-password
ok 9 /server-auth/digest/good-user/good-password
# End of good-user tests
# End of digest tests
# Start of basic+digest tests
ok 10 /server-auth/basic+digest/bad-user
# Start of good-user tests
ok 11 /server-auth/basic+digest/good-user/bad-password
ok 12 /server-auth/basic+digest/good-user/good-password
# End of good-user tests
# End of basic+digest tests
# End of server-auth tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/server-mem-limit-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-mem-limit-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S7c7c33271b7c4f91b5135e8605de375d
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of server-mem tests
# Bug Reference: https://bugzilla.gnome.org/428
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server-mem/range-overlaps
# slow test /server-mem/range-overlaps executed in 1.30 secs
# End of server-mem tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/server-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S1f6bd73773368018d841744ae5bfbeae
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..20
# Start of server tests
# Bug Reference: https://bugzilla.gnome.org/590751
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server/OPTIONS *
# Bug Reference: https://bugzilla.gnome.org/667635
ok 2 /server/..-in-path
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/262
ok 3 /server/invalid-percent-encoding-paths
# Bug Reference: https://bugzilla.gnome.org/666399
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2add854640 and GSocketClientAsyncConnectData 0x2add871860
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add85c2b0 for GSocketClientAsyncConnectData 0x2add871860
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /server/ipv6
ok 5 /server/idle-connection-closed
ok 6 /server/chunked
… 75 output lines omitted here; the complete original log is linked below …
ok 13 /server/accept/iostream
# End of accept tests
# Start of fail tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2addfb2a60 and GSocketClientAsyncConnectData 0x2addf75cd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add871a30 for GSocketClientAsyncConnectData 0x2addf75cd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /server/fail/404
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2add862620 and GSocketClientAsyncConnectData 0x2addfc3f50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add867ab0 for GSocketClientAsyncConnectData 0x2addfc3f50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /server/fail/500
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2addf82d60 and GSocketClientAsyncConnectData 0x2addf95fc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2add85d9d0 for GSocketClientAsyncConnectData 0x2addf95fc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /server/fail/500-pause
# End of fail tests
# Start of early tests
ok 17 /server/early/stream
ok 18 /server/early/respond
ok 19 /server/early/multi
# End of early tests
# Start of steal tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x3f68006090 and GSocketClientAsyncConnectData 0x3f68005e50
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f68006010 for GSocketClientAsyncConnectData 0x3f68005e50
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 20 /server/steal/CONNECT
# End of steal tests
# End of server tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/session-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/session-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S8014c78acec8327f8420b262a6558ecf
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of session tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /session/SoupSession
# Bug Reference: https://bugzilla.gnome.org/696277
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54b370 and GSocketClientAsyncConnectData 0x2aed537390
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed53afd0 for GSocketClientAsyncConnectData 0x2aed537390
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54b8b0 and GSocketClientAsyncConnectData 0x2aed51f210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed5445e0 for GSocketClientAsyncConnectData 0x2aed51f210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 18 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed53f690 for GSocketClientAsyncConnectData 0x2aed54c370
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aed54c630 and GSocketClientAsyncConnectData 0x2aed5475b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed54c5d0 for GSocketClientAsyncConnectData 0x2aed5475b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /session/priority-change
# Bug Reference: https://bugzilla.gnome.org/708696
ok 4 /session/property
ok 5 /session/features
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc63980 and GSocketClientAsyncConnectData 0x2aed5bd4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aedc5e480 for GSocketClientAsyncConnectData 0x2aed5bd4c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc65280 and GSocketClientAsyncConnectData 0x2aedc808a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aedc61040 for GSocketClientAsyncConnectData 0x2aedc808a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2aedc89c80 and GSocketClientAsyncConnectData 0x2aed5c0490
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2aed5bbbb0 for GSocketClientAsyncConnectData 0x2aed5c0490
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /session/queue-order
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
# Bug Reference: https://gitlab.gnome.org/GNOME/libsoup/-/issues/405
ok 7 /session/user-agent
# End of session tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/sniffing-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/sniffing-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02See61793d5e1081be4e5fc895d7299852
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..38
# Start of sniffing tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af4424910 and GSocketClientAsyncConnectData 0x2af4429dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af442e0b0 for GSocketClientAsyncConnectData 0x2af4429dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /sniffing/nosniff
ok 2 /sniffing/multiple-headers
ok 3 /sniffing/parameters
# Bug Reference: https://bugzilla.gnome.org/574773
ok 4 /sniffing/disabled
ok 5 /sniffing/whitespace
# Start of signals tests
ok 6 /sniffing/signals/no-sniffer
ok 7 /sniffing/signals/with-sniffer
# End of signals tests
# Start of apache-bug tests
ok 8 /sniffing/apache-bug/binary
ok 9 /sniffing/apache-bug/text
# End of apache-bug tests
# Start of type tests
ok 10 /sniffing/type/gif
ok 11 /sniffing/type/mbox
ok 12 /sniffing/type/html-in-text-context
ok 13 /sniffing/type/text-binary
ok 14 /sniffing/type/html-binary
ok 15 /sniffing/type/ps
ok 16 /sniffing/type/unknown-html
ok 17 /sniffing/type/unknown-gif
ok 18 /sniffing/type/unknown-mbox
ok 19 /sniffing/type/unknown-empty
ok 20 /sniffing/type/unknown-binary
ok 21 /sniffing/type/unknown-leading-space
ok 22 /sniffing/type/unknown-xml
ok 23 /sniffing/type/xml
ok 24 /sniffing/type/xml+xml
ok 25 /sniffing/type/application-xml
# Start of html tests
ok 26 /sniffing/type/html/html
ok 27 /sniffing/type/html/rss
ok 28 /sniffing/type/html/atom
ok 29 /sniffing/type/html/rdf
# End of html tests
# Start of image tests
ok 30 /sniffing/type/image/gif
ok 31 /sniffing/type/image/png
ok 32 /sniffing/type/image/jpeg
ok 33 /sniffing/type/image/webp
# End of image tests
# Start of audio tests
ok 34 /sniffing/type/audio/wav
ok 35 /sniffing/type/audio/aiff
ok 36 /sniffing/type/audio/ogg
# End of audio tests
# Start of video tests
ok 37 /sniffing/type/video/webm
ok 38 /sniffing/type/video/mp4
# End of video tests
# End of type tests
# End of sniffing tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/ssl-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/ssl-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sada063792a30e85b16749a1ed611c326
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem - Success.
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-key.pem - Success.
1..7
# Start of ssl tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af2fb44d0 and GSocketClientAsyncConnectData 0x2af2fb8540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af2fbcb60 for GSocketClientAsyncConnectData 0x2af2fb8540
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af371c470 and GSocketClientAsyncConnectData 0x2af3704800
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af36f36e0 for GSocketClientAsyncConnectData 0x2af3704800
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 112 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af36ec430 and GSocketClientAsyncConnectData 0x3f78012eb0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af3040090 for GSocketClientAsyncConnectData 0x3f78012eb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af36f8f90 and GSocketClientAsyncConnectData 0x3f7c004070
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x3f7c00b010 for GSocketClientAsyncConnectData 0x3f7c004070
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af303bc10 and GSocketClientAsyncConnectData 0x3f78017cc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af36d00f0 for GSocketClientAsyncConnectData 0x3f78017cc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
ok 3 /ssl/tls-interaction/preconnect
# End of tls-interaction tests
# Start of strictness tests
# Start of strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 4 /ssl/strictness/strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 5 /ssl/strictness/strict/without-ca
# End of strict tests
# Start of non-strict tests
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 6 /ssl/strictness/non-strict/with-ca
# Bug Reference: https://bugzilla.gnome.org/690176
# Bug Reference: https://bugzilla.gnome.org/665182
ok 7 /ssl/strictness/non-strict/without-ca
# End of non-strict tests
# End of strictness tests
# End of ssl tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/streaming-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/streaming-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S06c2ca65c8a5c6fa98a7536e80790dd7
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..4
# Start of streaming tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfec7980 and GSocketClientAsyncConnectData 0x2adfecc1b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed0480 for GSocketClientAsyncConnectData 0x2adfecc1b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /streaming/chunked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfed8860 and GSocketClientAsyncConnectData 0x2adfecbff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed3130 for GSocketClientAsyncConnectData 0x2adfecbff0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /streaming/content-length
# Bug Reference: https://bugzilla.gnome.org/572153
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfedb4f0 and GSocketClientAsyncConnectData 0x3fb0000b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfed30d0 for GSocketClientAsyncConnectData 0x3fb0000b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /streaming/eof
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2adfed3940 and GSocketClientAsyncConnectData 0x2adfebbd60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2adfeba7d0 for GSocketClientAsyncConnectData 0x2adfebbd60
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /streaming/skip
# End of streaming tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/timeout-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/timeout-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S09becd174d3758004eb4428c5afc9357
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72a1dd0 and GSocketClientAsyncConnectData 0x2af72a5140
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72a93f0 for GSocketClientAsyncConnectData 0x2af72a5140
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
1..4
# Start of timeout tests
# Start of http tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72ba130 and GSocketClientAsyncConnectData 0x2af72b8780
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72a4bb0 for GSocketClientAsyncConnectData 0x2af72b8780
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af72baa30 and GSocketClientAsyncConnectData 0x2af72b85b0
… 51 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af79eef00 and GSocketClientAsyncConnectData 0x2af7a0fc80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72cd440 for GSocketClientAsyncConnectData 0x2af7a0fc80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7351b90 and GSocketClientAsyncConnectData 0x2af7351ee0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72cd440 for GSocketClientAsyncConnectData 0x2af7351ee0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af79dee30 and GSocketClientAsyncConnectData 0x2af79dedc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af79f6c60 for GSocketClientAsyncConnectData 0x2af79dedc0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /timeout/https/async
# slow test /timeout/https/async executed in 1.16 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7a2be50 and GSocketClientAsyncConnectData 0x2af72b2540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af7259af0 for GSocketClientAsyncConnectData 0x2af72b2540
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2af7347aa0 and GSocketClientAsyncConnectData 0x2af7290190
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2af72d02c0 for GSocketClientAsyncConnectData 0x2af7290190
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /timeout/https/sync
# slow test /timeout/https/sync executed in 1.03 secs
# End of https tests
# End of timeout tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/tld-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/tld-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sb4c1e1182c75b0c35606eef16e994850
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of tld tests
ok 1 /tld/inet
# Bug Reference: https://bugzilla.gnome.org/679230
# Bug Reference: https://bugzilla.gnome.org/681085
ok 2 /tld/non-inet
# End of tld tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/unix-socket-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/unix-socket-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S18bdefd53982e02cb7c668aea70c9bcb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of unix-socket tests
ok 1 /unix-socket/load-uri
# End of unix-socket tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/uri-parsing-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/uri-parsing-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sfa7d2497a9bded1522649699731ec0d9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..5
ok 1 /data
ok 2 /path_and_query
# Start of uri tests
ok 3 /uri/equality
ok 4 /uri/copy
ok 5 /uri/valid
# End of uri tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/libsoup-3.0/websocket-test.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/libsoup-3.0/websocket-test --tap
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sc622a60fbd8a90f9c763ee9c995fc962
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..68
# Start of websocket tests
# Start of soup tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc82380 and GSocketClientAsyncConnectData 0x2affc866b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc8a490 for GSocketClientAsyncConnectData 0x2affc866b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: closing io stream
ok 1 /websocket/soup/handshake
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc950b0 and GSocketClientAsyncConnectData 0x2affc44db0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
… 1932 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc73370 for GSocketClientAsyncConnectData 0x2affc70940
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: queued 8 frame of len 4
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: received control frame 8 with 2 payload
# libsoup-DEBUG: responding to close request
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: closed: completed io stream close
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: peer has closed socket
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 67 /websocket/direct/bad-length-masked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x2affc72220 and GSocketClientAsyncConnectData 0x2affc7cae0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x2affc72900 for GSocketClientAsyncConnectData 0x2affc7cae0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: requesting close due to error
# libsoup-DEBUG: sent frame
# libsoup-DEBUG: error shutting down io stream: Unable to shutdown socket: Transport endpoint is not connected
# libsoup-DEBUG: waiting 5 seconds for peer to close io
# libsoup-DEBUG: queued 8 frame of len 8
# libsoup-DEBUG: stopping input source
# libsoup-DEBUG: already closing/closed, ignoring error
# libsoup-DEBUG: connection unexpectedly closed by peer
# libsoup-DEBUG: closing io stream
# libsoup-DEBUG: closed: completed io stream close
ok 68 /websocket/direct/bad-length-unmasked
# End of direct tests
# End of websocket tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

