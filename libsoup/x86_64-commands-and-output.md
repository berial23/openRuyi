# libsoup — x86_64 commands and output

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.6 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                   Arch   Version                       Repository              Size
Upgrading:
 systemd-libs             x86_64 0:262.2-29.10.or              Base                 2.4 MiB
   replacing systemd-libs x86_64 0:262.2-29.1.or               openruyi-bootstrap   2.4 MiB
Installing:
 libsoup                  x86_64 0:3.7.1-3.1.nor.it20261201off @commandline       886.8 KiB
Installing dependencies:
 audit                    x86_64 0:4.2.1-9.3.or                Base                 1.0 MiB
 brotli                   x86_64 0:1.2.1-13.3.or               Base               915.7 KiB
 dbus                     x86_64 0:1.16.6-20.2.or              Base               618.2 KiB
 dbus-broker              x86_64 0:37-7.3.or                   Base               236.8 KiB
 dbus-common              noarch 0:1.16.6-20.2.or              Base                16.0 KiB
 dbus-tools               x86_64 0:1.16.6-20.2.or              Base               357.5 KiB
 gawk                     x86_64 0:5.4.0-7.72.or               Base                 3.2 MiB
 keyutils                 x86_64 0:1.6.3-6.5.or                Base               241.2 KiB
 krb5                     x86_64 0:1.22.3-17.2.or              Base                21.4 MiB
 libcap-ng                x86_64 0:0.8.5-4.111.or              Base                66.4 KiB
 libcom_err               x86_64 0:1.47.4-9.88.or              Base                52.1 KiB
 libev                    x86_64 0:4.33-6.3.or                 Base               322.3 KiB
 libverto                 x86_64 0:0.3.2-5.3.or                Base                27.8 KiB
 libverto-libev           x86_64 0:0.3.2-5.3.or                Base                14.2 KiB
… 33 output lines omitted here; the complete original log is linked below …
[19/22] mpfr-0:4.2.2-3.98.or.x86_64     100% |   6.2 MiB/s | 388.4 KiB |  00m00s
[20/22] systemd-0:262.2-29.10.or.x86_64 100% |   5.3 MiB/s |   3.9 MiB |  00m01s
[21/22] systemd-libs-0:262.2-29.10.or.x 100% |  10.8 MiB/s |   1.0 MiB |  00m00s
[22/22] gawk-0:5.4.0-7.72.or.x86_64     100% |   7.4 MiB/s |   1.6 MiB |  00m00s
--------------------------------------------------------------------------------
[22/22] Total                           100% |  15.1 MiB/s |  17.9 MiB |  00m01s
Running transaction
[ 1/26] Verify package files            100% | 116.0   B/s |  23.0   B |  00m00s
[ 2/26] Prepare transaction             100% | 393.0   B/s |  24.0   B |  00m00s
[ 3/26] Upgrading systemd-libs-0:262.2- 100% |  43.6 MiB/s |   2.4 MiB |  00m00s
[ 4/26] Installing libcap-ng-0:0.8.5-4. 100% |   4.7 MiB/s |  68.1 KiB |  00m00s
[ 5/26] Installing systemd-shared-0:262 100% | 193.9 MiB/s |   8.1 MiB |  00m00s
[ 6/26] Installing libverto-0:0.3.2-5.3 100% |   2.4 MiB/s |  29.6 KiB |  00m00s
[ 7/26] Installing systemd-sysusers-0:2 100% |   5.5 MiB/s |  73.6 KiB |  00m00s
[ 8/26] Installing mpfr-0:4.2.2-3.98.or 100% |  43.2 MiB/s | 796.7 KiB |  00m00s
[ 9/26] Installing gawk-0:5.4.0-7.72.or 100% |  73.2 MiB/s |   3.2 MiB |  00m00s
[10/26] Installing audit-0:4.2.1-9.3.or 100% |  26.2 MiB/s |   1.0 MiB |  00m00s
[11/26] Installing dbus-broker-0:37-7.3 100% |  19.4 MiB/s | 237.8 KiB |  00m00s
[12/26] Installing update-alternatives- 100% |   5.0 MiB/s |  66.0 KiB |  00m00s
[13/26] Installing systemd-pam-0:262.2- 100% |  68.0 MiB/s |   1.3 MiB |  00m00s
[14/26] Installing systemd-0:262.2-29.1 100% |  17.6 MiB/s |  11.8 MiB |  00m01s
>>> Running %post scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %post scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'empower' with GID 999.
>>> Creating group 'clock' with GID 998.
>>> Creating group 'systemd-journal' with GID 997.
>>> Creating group 'systemd-coredump' with GID 996.
>>> Creating user 'systemd-coredump' (systemd Core Dumper) with UID 996 and GID 996.
>>> Creating group 'systemd-imds' with GID 995.
>>> Creating user 'systemd-imds' (systemd Instance Metadata) with UID 995 and GID 995.
>>> Creating group 'systemd-oom' with GID 994.
>>> Creating user 'systemd-oom' (systemd Userspace OOM Killer) with UID 994 and GID 994.
>>> 
[15/26] Installing dbus-tools-0:1.16.6- 100% |  15.3 MiB/s | 361.1 KiB |  00m00s
[16/26] Installing dbus-common-0:1.16.6 100% | 514.9 KiB/s |  19.6 KiB |  00m00s
[17/26] Installing dbus-0:1.16.6-20.2.o 100% |  10.3 MiB/s | 622.2 KiB |  00m00s
[18/26] Installing libev-0:4.33-6.3.or. 100% |  10.2 MiB/s | 323.9 KiB |  00m00s
[19/26] Installing libverto-libev-0:0.3 100% | 789.1 KiB/s |  15.0 KiB |  00m00s
[20/26] Installing lmdb-libs-0:0.9.36-1 100% |   3.9 MiB/s |  95.5 KiB |  00m00s
[21/26] Installing libcom_err-0:1.47.4- 100% |   2.2 MiB/s |  53.4 KiB |  00m00s
[22/26] Installing keyutils-0:1.6.3-6.5 100% |   5.4 MiB/s | 252.4 KiB |  00m00s
[23/26] Installing krb5-0:1.22.3-17.2.o 100% |  34.8 MiB/s |  21.8 MiB |  00m01s
[24/26] Installing brotli-0:1.2.1-13.3. 100% |  49.8 MiB/s | 918.4 KiB |  00m00s
[25/26] Installing libsoup-0:3.7.1-3.1. 100% |  66.8 MiB/s | 889.0 KiB |  00m00s
[26/26] Removing systemd-libs-0:262.2-2 100% |  46.0   B/s |  14.0   B |  00m00s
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
libsoup-3.7.1-3.1.nor.it20261201off.x86_64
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
… 31 output lines omitted here; the complete original log is linked below …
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
systemd-libs 0:262.2-29.10.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
systemd-shared 0:262.2-29.10.or.x86_64
libverto 0:0.3.2-5.3.or.x86_64
systemd-sysusers 0:262.2-29.10.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
update-alternatives 0:1.33-12.18.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
systemd 0:262.2-29.10.or.x86_64
dbus-tools 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
dbus 0:1.16.6-20.2.or.x86_64
libev 0:4.33-6.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
lmdb-libs 0:0.9.36-12.25.or.x86_64
libcom_err 0:1.47.4-9.88.or.x86_64
keyutils 0:1.6.3-6.5.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
libsoup 0:3.7.1-3.1.nor.it20261201off.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libsoup/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libsoup-3.7.1-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  13.7 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package                   Arch   Version                      Repository              Size
Upgrading:
 systemd-libs             x86_64 0:262.2-29.10.or             Base                 2.4 MiB
   replacing systemd-libs x86_64 0:262.2-29.1.or              openruyi-bootstrap   2.4 MiB
Installing:
 libsoup                  x86_64 0:3.7.1-3.1.nor.it20261201on @commandline         3.9 MiB
Installing dependencies:
 audit                    x86_64 0:4.2.1-9.3.or               Base                 1.0 MiB
 brotli                   x86_64 0:1.2.1-13.3.or              Base               915.7 KiB
 dbus                     x86_64 0:1.16.6-20.2.or             Base               618.2 KiB
 dbus-broker              x86_64 0:37-7.3.or                  Base               236.8 KiB
 dbus-common              noarch 0:1.16.6-20.2.or             Base                16.0 KiB
 dbus-tools               x86_64 0:1.16.6-20.2.or             Base               357.5 KiB
 duktape                  x86_64 0:2.7.0-6.3.or               Base               564.8 KiB
 gawk                     x86_64 0:5.4.0-7.72.or              Base                 3.2 MiB
 glib-networking          x86_64 0:2.80.1-8.21.or             Base               232.3 KiB
 keyutils                 x86_64 0:1.6.3-6.5.or               Base               241.2 KiB
 krb5                     x86_64 0:1.22.3-17.2.or             Base                21.4 MiB
 libcap-ng                x86_64 0:0.8.5-4.111.or             Base                66.4 KiB
 libcom_err               x86_64 0:1.47.4-9.88.or             Base                52.1 KiB
 libev                    x86_64 0:4.33-6.3.or                Base               322.3 KiB
… 42 output lines omitted here; the complete original log is linked below …
[25/25] systemd-libs-0:262.2-29.10.or.x 100% |  10.8 MiB/s |   1.0 MiB |  00m00s
--------------------------------------------------------------------------------
[25/25] Total                           100% |  14.9 MiB/s |  18.2 MiB |  00m01s
Running transaction
[ 1/29] Verify package files            100% | 185.0   B/s |  26.0   B |  00m00s
[ 2/29] Prepare transaction             100% | 551.0   B/s |  27.0   B |  00m00s
[ 3/29] Upgrading systemd-libs-0:262.2- 100% |  95.9 MiB/s |   2.4 MiB |  00m00s
[ 4/29] Installing libcap-ng-0:0.8.5-4. 100% |   5.1 MiB/s |  68.1 KiB |  00m00s
[ 5/29] Installing systemd-shared-0:262 100% | 159.7 MiB/s |   8.1 MiB |  00m00s
[ 6/29] Installing libverto-0:0.3.2-5.3 100% |   2.1 MiB/s |  29.6 KiB |  00m00s
[ 7/29] Installing systemd-sysusers-0:2 100% |   5.1 MiB/s |  73.6 KiB |  00m00s
[ 8/29] Installing mpfr-0:4.2.2-3.98.or 100% |  51.9 MiB/s | 796.7 KiB |  00m00s
[ 9/29] Installing gawk-0:5.4.0-7.72.or 100% |  76.7 MiB/s |   3.2 MiB |  00m00s
[10/29] Installing audit-0:4.2.1-9.3.or 100% |  28.4 MiB/s |   1.0 MiB |  00m00s
[11/29] Installing dbus-broker-0:37-7.3 100% |  21.1 MiB/s | 237.8 KiB |  00m00s
[12/29] Installing update-alternatives- 100% |   5.9 MiB/s |  66.0 KiB |  00m00s
[13/29] Installing systemd-pam-0:262.2- 100% |  86.1 MiB/s |   1.3 MiB |  00m00s
[14/29] Installing systemd-0:262.2-29.1 100% |  20.9 MiB/s |  11.8 MiB |  00m01s
>>> Running %post scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Finished %post scriptlet: systemd-0:262.2-29.10.or.x86_64
>>> Scriptlet output:
>>> Creating group 'empower' with GID 999.
>>> Creating group 'clock' with GID 998.
>>> Creating group 'systemd-journal' with GID 997.
>>> Creating group 'systemd-coredump' with GID 996.
>>> Creating user 'systemd-coredump' (systemd Core Dumper) with UID 996 and GID 996.
>>> Creating group 'systemd-imds' with GID 995.
>>> Creating user 'systemd-imds' (systemd Instance Metadata) with UID 995 and GID 995.
>>> Creating group 'systemd-oom' with GID 994.
>>> Creating user 'systemd-oom' (systemd Userspace OOM Killer) with UID 994 and GID 994.
>>> 
[15/29] Installing dbus-tools-0:1.16.6- 100% |  16.8 MiB/s | 361.1 KiB |  00m00s
[16/29] Installing dbus-common-0:1.16.6 100% | 514.9 KiB/s |  19.6 KiB |  00m00s
[17/29] Installing dbus-0:1.16.6-20.2.o 100% |  18.4 MiB/s | 622.2 KiB |  00m00s
[18/29] Installing libev-0:4.33-6.3.or. 100% |  22.6 MiB/s | 323.9 KiB |  00m00s
[19/29] Installing libverto-libev-0:0.3 100% |   1.3 MiB/s |  15.0 KiB |  00m00s
[20/29] Installing duktape-0:2.7.0-6.3. 100% |  39.5 MiB/s | 566.7 KiB |  00m00s
[21/29] Installing libproxy-0:0.5.12-7. 100% |   5.2 MiB/s | 112.3 KiB |  00m00s
[22/29] Installing glib-networking-0:2. 100% |   6.4 MiB/s | 235.2 KiB |  00m00s
[23/29] Installing lmdb-libs-0:0.9.36-1 100% |   9.3 MiB/s |  95.5 KiB |  00m00s
[24/29] Installing libcom_err-0:1.47.4- 100% |   3.5 MiB/s |  53.4 KiB |  00m00s
[25/29] Installing keyutils-0:1.6.3-6.5 100% |   6.7 MiB/s | 252.4 KiB |  00m00s
[26/29] Installing krb5-0:1.22.3-17.2.o 100% |  31.1 MiB/s |  21.8 MiB |  00m01s
[27/29] Installing brotli-0:1.2.1-13.3. 100% |  40.8 MiB/s | 918.4 KiB |  00m00s
[28/29] Installing libsoup-0:3.7.1-3.1. 100% |  60.2 MiB/s |   4.0 MiB |  00m00s
[29/29] Removing systemd-libs-0:262.2-2 100% |  36.0   B/s |  14.0   B |  00m00s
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
libsoup-3.7.1-3.1.nor.it20261201on.x86_64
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
… 34 output lines omitted here; the complete original log is linked below …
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
systemd-libs 0:262.2-29.10.or.x86_64
libcap-ng 0:0.8.5-4.111.or.x86_64
systemd-shared 0:262.2-29.10.or.x86_64
libverto 0:0.3.2-5.3.or.x86_64
systemd-sysusers 0:262.2-29.10.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
dbus-broker 0:37-7.3.or.x86_64
update-alternatives 0:1.33-12.18.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
systemd 0:262.2-29.10.or.x86_64
dbus-tools 0:1.16.6-20.2.or.x86_64
dbus-common 0:1.16.6-20.2.or.noarch
dbus 0:1.16.6-20.2.or.x86_64
libev 0:4.33-6.3.or.x86_64
libverto-libev 0:0.3.2-5.3.or.x86_64
duktape 0:2.7.0-6.3.or.x86_64
libproxy 0:0.5.12-7.26.or.x86_64
glib-networking 0:2.80.1-8.21.or.x86_64
lmdb-libs 0:0.9.36-12.25.or.x86_64
libcom_err 0:1.47.4-9.88.or.x86_64
keyutils 0:1.6.3-6.5.or.x86_64
krb5 0:1.22.3-17.2.or.x86_64
libsoup 0:3.7.1-3.1.nor.it20261201on.x86_64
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
# random seed: R02Sf0036a48e5cb6bfc6ae266d4ff8f9169
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of cache tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db714b0 for GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db71ef0 for GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db69fe0 and GSocketClientAsyncConnectData 0x7f7f6c001b00
… 76 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f64003340 and GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f640032c0 for GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f6c003b70 for GSocketClientAsyncConnectData 0x7f7f6c003990
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c004c20 and GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68004ba0 and GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68004b20 for GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c004ba0 for GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68003a60 and GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68002380 for GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c003be0 and GSocketClientAsyncConnectData 0x7f7f5c003030
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c007d10 for GSocketClientAsyncConnectData 0x7f7f5c003030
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
# random seed: R02Sbb0bebb50c486298e2d16c3da4231002
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
ok 1 /chunk-io
```

#### entry-00002

```sh
/usr/libexec/installed-tests/libsoup-3.0/coding-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S60219cb189713b31f5b15d3a1f12d4a9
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
# random seed: R02S13ff99ee3ff719b3e5624a1dd146643a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of context tests
# Start of blocking tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f4acc00f730 and GSocketClientAsyncConnectData 0x7f4acc018340
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f4acc010e60 for GSocketClientAsyncConnectData 0x7f4acc018340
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
# random seed: R02Sf55fab003e5185e58c9e2bedba5dfb73
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of continue tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47efe7d0 and GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f03300 for GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /continue/unauth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0b960 and GSocketClientAsyncConnectData 0x55af47efbff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef6880 for GSocketClientAsyncConnectData 0x55af47efbff0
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f11520 and GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0ba70 for GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /continue/auth_long_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f121e0 and GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0c0c0 for GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0e590 and GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef60e0 for GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /continue/auth_short_expect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f850 and GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f07030 for GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f550 and GSocketClientAsyncConnectData 0x55af47f061d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0a2a0 for GSocketClientAsyncConnectData 0x55af47f061d0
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
# random seed: R02S72007a0192971c328634a6ee2ee0fc8c
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..33
# Start of cookies tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /cookies/accept-policy
# Bug Reference: https://bugzilla.gnome.org/792130
ok 2 /cookies/accept-policy-subdomains
# Bug Reference: https://bugzilla.gnome.org/678753
ok 3 /cookies/parsing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5638cbdf9bb0 and GSocketClientAsyncConnectData 0x5638cbdd3c40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5638cbdf3330 for GSocketClientAsyncConnectData 0x5638cbdd3c40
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
# random seed: R02Sc50246e89e517ebe26cdc563e8b8bef8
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
# random seed: R02S68354dc3acec1c4d96e94551ce767aea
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
# random seed: R02S3a6fdd0fec611416eb9d0e464c58d799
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
# random seed: R02Sf0f37c0e51e1244b1c9380ed328f57bb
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
# random seed: R02S41dd79a62ba0aa8372eae00667e369f9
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
# random seed: R02S3b471e06bfbe59f4062257d786ecd538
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
# slow test /hsts/update executed in 4.02 secs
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
# random seed: R02S892ff06f53b4b149efcaca3be203e423
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of body_stream tests
ok 1 /body_stream/large_data
# slow test /body_stream/large_data executed in 3.65 secs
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
# random seed: R02Sf2387be349db982a6f856f0fce851f89
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..40
# Start of http2 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541e5ce0 and GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541e1e60 for GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Conn (0) = 0x55f1541e38f0
# Conn (1) = 0x55f1541e38f0
# Conn (2) = 0x55f1541e38f0
# Conn (3) = 0x55f1541e38f0
# Conn (4) = 0x55f1541e38f0
# Conn (5) = 0x55f1541e38f0
# Conn (6) = 0x55f1541e38f0
# Conn (7) = 0x55f1541e38f0
# Conn (8) = 0x55f1541e38f0
# Conn (9) = 0x55f1541e38f0
… 359 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15492bb60 for GSocketClientAsyncConnectData 0x55f1541a4670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 33 /http2/invalid-header-received/async
ok 34 /http2/invalid-header-received/sync
# End of invalid-header-received tests
# Start of invalid-header-rfc9113-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c8b70 and GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541a9a80 for GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 35 /http2/invalid-header-rfc9113-received/async
ok 36 /http2/invalid-header-rfc9113-received/sync
# End of invalid-header-rfc9113-received tests
# Start of sniffer tests
# Start of with-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541a3380 and GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541c3d10 for GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 37 /http2/sniffer/with-sniffer/async
ok 38 /http2/sniffer/with-sniffer/sync
# End of with-sniffer tests
# Start of no-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c5e20 and GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541d44d0 for GSocketClientAsyncConnectData 0x55f1548fa4c0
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
# random seed: R02S5bc44ffcc48006aec0f860ff9e8f3afb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of logger tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /logger/minimal
ok 2 /logger/headers
ok 3 /logger/body
ok 4 /logger/filters
ok 5 /logger/cookies
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x558bebce42e0 and GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558bebcca2e0 for GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /logger/preconnect
ok 7 /logger/long-invalid-body-length
# slow test /logger/long-invalid-body-length executed in 84.96 secs
# End of logger tests
```

#### entry-00015

```sh
/usr/libexec/installed-tests/libsoup-3.0/misc-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sbb490280ae73ba0bf2e309dc98185054
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..19
# Start of misc tests
# Bug Reference: https://bugzilla.gnome.org/792173
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /misc/bigheader
# Bug Reference: https://bugzilla.gnome.org/539803
ok 2 /misc/host
# Bug Reference: https://bugzilla.gnome.org/559054
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd037d0 and GSocketClientAsyncConnectData 0x55650cca25d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccfa330 for GSocketClientAsyncConnectData 0x55650cca25d0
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
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd07800 for GSocketClientAsyncConnectData 0x55650cca9e70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /misc/early-abort/msg
# End of early-abort tests
# Start of cancel-while-reading tests
# Bug Reference: https://bugzilla.gnome.org/637741
# Bug Reference: https://bugzilla.gnome.org/676038
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd00b90 and GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd076f0 for GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /misc/cancel-while-reading/msg
# Start of req tests
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09ca0 and GSocketClientAsyncConnectData 0x55650cc9bfc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 16 /misc/cancel-while-reading/req/immediate
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca6a50 and GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd09880 for GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /misc/cancel-while-reading/req/delayed
# Bug Reference: https://bugzilla.gnome.org/637039
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09d60 and GSocketClientAsyncConnectData 0x55650cca9e70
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
# random seed: R02S259bd7c82821178fda7ff8602ace63c4
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..9
# Start of multipart tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d120 and GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558688245790 for GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /multipart/no
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823ca60 and GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824abd0 for GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multipart/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d660 and GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5586882494b0 for GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multipart/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d5a0 and GSocketClientAsyncConnectData 0x7f3f4c002ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824ab70 for GSocketClientAsyncConnectData 0x7f3f4c002ed0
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
# random seed: R02S1186f671abda013a5632a0b5d2398ae2
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..21
# Start of multithread tests
ok 1 /multithread/no-main-context # SKIP apache is not available
# Start of basic tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ecdd00 and GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7ff4800035b0 and GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed7410 for GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7ff480004680 for GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec8740 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1c20 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /multithread/basic-max-conns/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee0d00 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1b30 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /multithread/basic-max-conns/sync
# End of basic-max-conns tests
# Start of connections tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec4200 and GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed1850 for GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /multithread/connections/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee66b0 and GSocketClientAsyncConnectData 0x557838ece3c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ee6650 for GSocketClientAsyncConnectData 0x557838ece3c0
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
# random seed: R02S83710c7dcbb915b8c8d8ba4ab491cf87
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
# random seed: R02Sfa44fa10dcb8a15bf51b633a9b830dce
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
# random seed: R02Sd1ee5befacba199ced6c2a6fcffd1f55
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of ranges tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b6944a1960 and GSocketClientAsyncConnectData 0x55b6944b2940
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b6944b70b0 for GSocketClientAsyncConnectData 0x55b6944b2940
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
# random seed: R02S2e431d54bbbcdb523ac729bbd6710934
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of redirect tests
# Start of msg tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6774d0 and GSocketClientAsyncConnectData 0x56129e67ba10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e680110 for GSocketClientAsyncConnectData 0x56129e67ba10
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e67b390 for GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /redirect/msg/21-POST-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e677110 and GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e678f60 for GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /redirect/msg/22-POST-303
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e62c100 for GSocketClientAsyncConnectData 0x56129e678a70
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6768d0 and GSocketClientAsyncConnectData 0x56129e682540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e684d50 for GSocketClientAsyncConnectData 0x56129e682540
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
# random seed: R02S1c415625cdb45e6b59d90ffd0275783f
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5571149270f0 and GSocketClientAsyncConnectData 0x5571149326e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557114930440 for GSocketClientAsyncConnectData 0x5571149326e0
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
# random seed: R02Sab0021774d8eac19efc0635d5eb76c5e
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
# random seed: R02S0ae418719f8f03debea3cc00dcf4556f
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
# random seed: R02S13d38f63ea5aad2e8fadae74628dcd85
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of server-mem tests
# Bug Reference: https://bugzilla.gnome.org/428
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server-mem/range-overlaps
# slow test /server-mem/range-overlaps executed in 0.79 secs
# End of server-mem tests
```

#### entry-00026

```sh
/usr/libexec/installed-tests/libsoup-3.0/server-test --tap
```

Exit: 0.

```text
TAP version 14
# random seed: R02S350f98ed07a25bead8d9762bdf231001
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893c70a0 and GSocketClientAsyncConnectData 0x55f0893c4d60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893d23f0 for GSocketClientAsyncConnectData 0x55f0893c4d60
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089463730 and GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f089b520e0 for GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /server/fail/404
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b234c0 and GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893dad90 for GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /server/fail/500
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893e48f0 and GSocketClientAsyncConnectData 0x55f089b52a40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e4fa0 for GSocketClientAsyncConnectData 0x55f089b52a40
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7fa4f0003d50 and GSocketClientAsyncConnectData 0x7fa4f0003b10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7fa4f0003cd0 for GSocketClientAsyncConnectData 0x7fa4f0003b10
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
# random seed: R02S59a776d61bcc8564cc8c469404cd948b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of session tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /session/SoupSession
# Bug Reference: https://bugzilla.gnome.org/696277
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c2e0 and GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5bbb0 for GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c820 and GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e65520 for GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 18 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e57c60 for GSocketClientAsyncConnectData 0x55b258e57d70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6d720 and GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5a110 for GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /session/priority-change
# Bug Reference: https://bugzilla.gnome.org/708696
ok 4 /session/property
ok 5 /session/features
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259577790 and GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b2595cb960 and GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259587300 and GSocketClientAsyncConnectData 0x55b259593f80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b2595a14f0 for GSocketClientAsyncConnectData 0x55b259593f80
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
# random seed: R02Scaca97bd2929d9ac6af7e4c266b24094
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..38
# Start of sniffing tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55fa4fd0e0f0 and GSocketClientAsyncConnectData 0x55fa4fd129b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55fa4fd17070 for GSocketClientAsyncConnectData 0x55fa4fd129b0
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
# random seed: R02S07faa28d47cbd46efd427d9c99b2507f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem - Success.
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-key.pem - Success.
1..7
# Start of ssl tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04ab5c590 and GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab643e0 for GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2b9070 and GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b274880 for GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 112 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2a1440 and GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2a1990 for GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b280930 and GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2d3d30 for GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b29e000 and GSocketClientAsyncConnectData 0x55e04b2a0dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2b0310 for GSocketClientAsyncConnectData 0x55e04b2a0dd0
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
# random seed: R02Sb4dc9e0d01f2d9d86ce0bf57f9a90807
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..4
# Start of streaming tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f079160 and GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f081440 for GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /streaming/chunked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f089a60 and GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084080 for GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /streaming/content-length
# Bug Reference: https://bugzilla.gnome.org/572153
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f08c110 and GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084020 for GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /streaming/eof
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f084410 and GSocketClientAsyncConnectData 0x55e49f08c460
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f07a9d0 for GSocketClientAsyncConnectData 0x55e49f08c460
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
# random seed: R02S8101879ce6b8823d07de556092346be9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9405b0 and GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9473a0 for GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
1..4
# Start of timeout tests
# Start of http tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958080 and GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df956940 for GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958980 and GSocketClientAsyncConnectData 0x5594df956640
… 51 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e009a930 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df94ada0 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e007d970 and GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e0098a40 for GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e00b49e0 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e00d8460 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /timeout/https/async
# slow test /timeout/https/async executed in 1.13 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df961030 and GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df937050 for GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9e1b70 and GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e007ab30 for GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /timeout/https/sync
# slow test /timeout/https/sync executed in 1.02 secs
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
# random seed: R02Sd3ae5aab1c7971275a406943f47f5c4b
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
# random seed: R02S725ae81bce2d30b7506d59bb50243753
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
# random seed: R02S4c7d67a1a5e6350f87f510af7a81b2a9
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
# random seed: R02Sc11f90bc4138d46177400ec40ef30223
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..68
# Start of websocket tests
# Start of soup tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b8250 and GSocketClientAsyncConnectData 0x556aae0bc280
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c0360 for GSocketClientAsyncConnectData 0x556aae0bc280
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cab30 and GSocketClientAsyncConnectData 0x556aae0c54e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
… 1932 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0ce7d0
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd850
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libsoup/x86_64-tests-on/manifest.json).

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
# random seed: R02S1186f671abda013a5632a0b5d2398ae2
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..21
# Start of multithread tests
ok 1 /multithread/no-main-context # SKIP apache is not available
# Start of basic tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ecdd00 and GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7ff4800035b0 and GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed7410 for GSocketClientAsyncConnectData 0x557838ed1eb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7ff480004680 for GSocketClientAsyncConnectData 0x7ff480003230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec8740 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1c20 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 16 /multithread/basic-max-conns/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee0d00 and GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ec1b30 for GSocketClientAsyncConnectData 0x557838eddd00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /multithread/basic-max-conns/sync
# End of basic-max-conns tests
# Start of connections tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ec4200 and GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ed1850 for GSocketClientAsyncConnectData 0x557838edd0b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 18 /multithread/connections/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x557838ee66b0 and GSocketClientAsyncConnectData 0x557838ece3c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557838ee6650 for GSocketClientAsyncConnectData 0x557838ece3c0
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
# random seed: R02Sfa44fa10dcb8a15bf51b633a9b830dce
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
# random seed: R02Sf0036a48e5cb6bfc6ae266d4ff8f9169
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of cache tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db714b0 for GSocketClientAsyncConnectData 0x556d9db6ce00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db6a760 and GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556d9db71ef0 for GSocketClientAsyncConnectData 0x7f7f6c0016a0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556d9db69fe0 and GSocketClientAsyncConnectData 0x7f7f6c001b00
… 76 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f64003340 and GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f640032c0 for GSocketClientAsyncConnectData 0x7f7f64003050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f6c003b70 for GSocketClientAsyncConnectData 0x7f7f6c003990
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c004c20 and GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68004ba0 and GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68004b20 for GSocketClientAsyncConnectData 0x7f7f680048b0
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c004ba0 for GSocketClientAsyncConnectData 0x7f7f5c004a90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f68003a60 and GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f68002380 for GSocketClientAsyncConnectData 0x7f7f680061c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f7f5c003be0 and GSocketClientAsyncConnectData 0x7f7f5c003030
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f7f5c007d10 for GSocketClientAsyncConnectData 0x7f7f5c003030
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
# random seed: R02Sbb0bebb50c486298e2d16c3da4231002
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
ok 1 /chunk-io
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
# random seed: R02S60219cb189713b31f5b15d3a1f12d4a9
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
# random seed: R02S13ff99ee3ff719b3e5624a1dd146643a
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..2
# Start of context tests
# Start of blocking tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7f4acc00f730 and GSocketClientAsyncConnectData 0x7f4acc018340
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7f4acc010e60 for GSocketClientAsyncConnectData 0x7f4acc018340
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
# random seed: R02Sf55fab003e5185e58c9e2bedba5dfb73
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of continue tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47efe7d0 and GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f03300 for GSocketClientAsyncConnectData 0x55af47efade0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /continue/unauth_short_noexpect_nopass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0b960 and GSocketClientAsyncConnectData 0x55af47efbff0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef6880 for GSocketClientAsyncConnectData 0x55af47efbff0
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f11520 and GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0ba70 for GSocketClientAsyncConnectData 0x55af47efd210
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 10 /continue/auth_long_noexpect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f121e0 and GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0c0c0 for GSocketClientAsyncConnectData 0x55af47f03d30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0e590 and GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47ef60e0 for GSocketClientAsyncConnectData 0x55af47f083e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 11 /continue/auth_short_expect_pass
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f850 and GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f07030 for GSocketClientAsyncConnectData 0x55af47f0d610
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55af47f0f550 and GSocketClientAsyncConnectData 0x55af47f061d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55af47f0a2a0 for GSocketClientAsyncConnectData 0x55af47f061d0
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
# random seed: R02S72007a0192971c328634a6ee2ee0fc8c
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..33
# Start of cookies tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /cookies/accept-policy
# Bug Reference: https://bugzilla.gnome.org/792130
ok 2 /cookies/accept-policy-subdomains
# Bug Reference: https://bugzilla.gnome.org/678753
ok 3 /cookies/parsing
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5638cbdf9bb0 and GSocketClientAsyncConnectData 0x5638cbdd3c40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5638cbdf3330 for GSocketClientAsyncConnectData 0x5638cbdd3c40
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
# random seed: R02Sc50246e89e517ebe26cdc563e8b8bef8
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
# random seed: R02S68354dc3acec1c4d96e94551ce767aea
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
# random seed: R02S3a6fdd0fec611416eb9d0e464c58d799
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
# random seed: R02Sf0f37c0e51e1244b1c9380ed328f57bb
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
# random seed: R02S41dd79a62ba0aa8372eae00667e369f9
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
# random seed: R02S3b471e06bfbe59f4062257d786ecd538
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
# slow test /hsts/update executed in 4.02 secs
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
# random seed: R02S892ff06f53b4b149efcaca3be203e423
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..3
# Start of body_stream tests
ok 1 /body_stream/large_data
# slow test /body_stream/large_data executed in 3.65 secs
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
# random seed: R02Sf2387be349db982a6f856f0fce851f89
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..40
# Start of http2 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541e5ce0 and GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541e1e60 for GSocketClientAsyncConnectData 0x55f1541e5060
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# Conn (0) = 0x55f1541e38f0
# Conn (1) = 0x55f1541e38f0
# Conn (2) = 0x55f1541e38f0
# Conn (3) = 0x55f1541e38f0
# Conn (4) = 0x55f1541e38f0
# Conn (5) = 0x55f1541e38f0
# Conn (6) = 0x55f1541e38f0
# Conn (7) = 0x55f1541e38f0
# Conn (8) = 0x55f1541e38f0
# Conn (9) = 0x55f1541e38f0
… 359 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f15492bb60 for GSocketClientAsyncConnectData 0x55f1541a4670
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 33 /http2/invalid-header-received/async
ok 34 /http2/invalid-header-received/sync
# End of invalid-header-received tests
# Start of invalid-header-rfc9113-received tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c8b70 and GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541a9a80 for GSocketClientAsyncConnectData 0x55f1549811e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 35 /http2/invalid-header-rfc9113-received/async
ok 36 /http2/invalid-header-rfc9113-received/sync
# End of invalid-header-rfc9113-received tests
# Start of sniffer tests
# Start of with-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541a3380 and GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541c3d10 for GSocketClientAsyncConnectData 0x55f1541de9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 37 /http2/sniffer/with-sniffer/async
ok 38 /http2/sniffer/with-sniffer/sync
# End of with-sniffer tests
# Start of no-sniffer tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f1541c5e20 and GSocketClientAsyncConnectData 0x55f1548fa4c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f1541d44d0 for GSocketClientAsyncConnectData 0x55f1548fa4c0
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
# random seed: R02S5bc44ffcc48006aec0f860ff9e8f3afb
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of logger tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /logger/minimal
ok 2 /logger/headers
ok 3 /logger/body
ok 4 /logger/filters
ok 5 /logger/cookies
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x558bebce42e0 and GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558bebcca2e0 for GSocketClientAsyncConnectData 0x558bebcdbb80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 6 /logger/preconnect
ok 7 /logger/long-invalid-body-length
# slow test /logger/long-invalid-body-length executed in 84.96 secs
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
# random seed: R02Sbb490280ae73ba0bf2e309dc98185054
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..19
# Start of misc tests
# Bug Reference: https://bugzilla.gnome.org/792173
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /misc/bigheader
# Bug Reference: https://bugzilla.gnome.org/539803
ok 2 /misc/host
# Bug Reference: https://bugzilla.gnome.org/559054
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd037d0 and GSocketClientAsyncConnectData 0x55650cca25d0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650ccfa330 for GSocketClientAsyncConnectData 0x55650cca25d0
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
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd07800 for GSocketClientAsyncConnectData 0x55650cca9e70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /misc/early-abort/msg
# End of early-abort tests
# Start of cancel-while-reading tests
# Bug Reference: https://bugzilla.gnome.org/637741
# Bug Reference: https://bugzilla.gnome.org/676038
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd00b90 and GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd076f0 for GSocketClientAsyncConnectData 0x55650cd03530
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /misc/cancel-while-reading/msg
# Start of req tests
# Bug Reference: https://bugzilla.gnome.org/692310
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09ca0 and GSocketClientAsyncConnectData 0x55650cc9bfc0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Connection failed: Operation was cancelled
ok 16 /misc/cancel-while-reading/req/immediate
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cca6a50 and GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55650cd09880 for GSocketClientAsyncConnectData 0x55650cd00dd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 17 /misc/cancel-while-reading/req/delayed
# Bug Reference: https://bugzilla.gnome.org/637039
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55650cd09d60 and GSocketClientAsyncConnectData 0x55650cca9e70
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
# random seed: R02S259bd7c82821178fda7ff8602ace63c4
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..9
# Start of multipart tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d120 and GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x558688245790 for GSocketClientAsyncConnectData 0x558688241050
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /multipart/no
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823ca60 and GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824abd0 for GSocketClientAsyncConnectData 0x5586882479c0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /multipart/sync
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d660 and GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5586882494b0 for GSocketClientAsyncConnectData 0x558688249440
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /multipart/async
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55868823d5a0 and GSocketClientAsyncConnectData 0x7f3f4c002ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55868824ab70 for GSocketClientAsyncConnectData 0x7f3f4c002ed0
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
# random seed: R02S83710c7dcbb915b8c8d8ba4ab491cf87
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
# random seed: R02Sd1ee5befacba199ced6c2a6fcffd1f55
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of ranges tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b6944a1960 and GSocketClientAsyncConnectData 0x55b6944b2940
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b6944b70b0 for GSocketClientAsyncConnectData 0x55b6944b2940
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
# random seed: R02S2e431d54bbbcdb523ac729bbd6710934
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of redirect tests
# Start of msg tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6774d0 and GSocketClientAsyncConnectData 0x56129e67ba10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e680110 for GSocketClientAsyncConnectData 0x56129e67ba10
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e67b390 for GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 22 /redirect/msg/21-POST-302
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e677110 and GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e678f60 for GSocketClientAsyncConnectData 0x56129e62be40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 23 /redirect/msg/22-POST-303
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e676b10 and GSocketClientAsyncConnectData 0x56129e678a70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e62c100 for GSocketClientAsyncConnectData 0x56129e678a70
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x56129e6768d0 and GSocketClientAsyncConnectData 0x56129e682540
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x56129e684d50 for GSocketClientAsyncConnectData 0x56129e682540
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
# random seed: R02S1c415625cdb45e6b59d90ffd0275783f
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5571149270f0 and GSocketClientAsyncConnectData 0x5571149326e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x557114930440 for GSocketClientAsyncConnectData 0x5571149326e0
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
# random seed: R02Sab0021774d8eac19efc0635d5eb76c5e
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
# random seed: R02S0ae418719f8f03debea3cc00dcf4556f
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
# random seed: R02S13d38f63ea5aad2e8fadae74628dcd85
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..1
# Start of server-mem tests
# Bug Reference: https://bugzilla.gnome.org/428
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /server-mem/range-overlaps
# slow test /server-mem/range-overlaps executed in 0.79 secs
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
# random seed: R02S350f98ed07a25bead8d9762bdf231001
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893c70a0 and GSocketClientAsyncConnectData 0x55f0893c4d60
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893d23f0 for GSocketClientAsyncConnectData 0x55f0893c4d60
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089463730 and GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f089b520e0 for GSocketClientAsyncConnectData 0x55f089a72b30
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 14 /server/fail/404
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f089b234c0 and GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893dad90 for GSocketClientAsyncConnectData 0x55f089b53c00
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 15 /server/fail/500
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55f0893e48f0 and GSocketClientAsyncConnectData 0x55f089b52a40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55f0893e4fa0 for GSocketClientAsyncConnectData 0x55f089b52a40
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x7fa4f0003d50 and GSocketClientAsyncConnectData 0x7fa4f0003b10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x7fa4f0003cd0 for GSocketClientAsyncConnectData 0x7fa4f0003b10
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
# random seed: R02S59a776d61bcc8564cc8c469404cd948b
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..7
# Start of session tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
ok 1 /session/SoupSession
# Bug Reference: https://bugzilla.gnome.org/696277
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c2e0 and GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5bbb0 for GSocketClientAsyncConnectData 0x55b258e57f10
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6c820 and GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e65520 for GSocketClientAsyncConnectData 0x55b258e6b110
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 18 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e57c60 for GSocketClientAsyncConnectData 0x55b258e57d70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b258e6d720 and GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b258e5a110 for GSocketClientAsyncConnectData 0x55b258e66d40
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /session/priority-change
# Bug Reference: https://bugzilla.gnome.org/708696
ok 4 /session/property
ok 5 /session/features
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259577790 and GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b25957e2e0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b2595cb960 and GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b259583290 for GSocketClientAsyncConnectData 0x55b2595c9020
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55b259587300 and GSocketClientAsyncConnectData 0x55b259593f80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55b2595a14f0 for GSocketClientAsyncConnectData 0x55b259593f80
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
# random seed: R02Scaca97bd2929d9ac6af7e4c266b24094
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..38
# Start of sniffing tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55fa4fd0e0f0 and GSocketClientAsyncConnectData 0x55fa4fd129b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55fa4fd17070 for GSocketClientAsyncConnectData 0x55fa4fd129b0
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
# random seed: R02S07faa28d47cbd46efd427d9c99b2507f
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-cert.pem - Success.
# MockPKCS11-DEBUG: Loading /usr/libexec/installed-tests/libsoup-3.0/test-key.pem - Success.
1..7
# Start of ssl tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04ab5c590 and GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04ab643e0 for GSocketClientAsyncConnectData 0x55e04ab5f9b0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2b9070 and GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b274880 for GSocketClientAsyncConnectData 0x55e04abdbfb0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
… 112 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b2a1440 and GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2a1990 for GSocketClientAsyncConnectData 0x55e04b286270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b280930 and GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2d3d30 for GSocketClientAsyncConnectData 0x7f509c005690
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# MockPKCS11-INFO: Ignoring search template for 258
# MockPKCS11-INFO: Ignoring search template for 128
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e04b29e000 and GSocketClientAsyncConnectData 0x55e04b2a0dd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e04b2b0310 for GSocketClientAsyncConnectData 0x55e04b2a0dd0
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
# random seed: R02Sb4dc9e0d01f2d9d86ce0bf57f9a90807
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..4
# Start of streaming tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f079160 and GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f081440 for GSocketClientAsyncConnectData 0x55e49f07cd90
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 1 /streaming/chunked
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f089a60 and GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084080 for GSocketClientAsyncConnectData 0x55e49f07cbd0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 2 /streaming/content-length
# Bug Reference: https://bugzilla.gnome.org/572153
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f08c110 and GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f084020 for GSocketClientAsyncConnectData 0x7f8328000b80
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /streaming/eof
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x55e49f084410 and GSocketClientAsyncConnectData 0x55e49f08c460
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x55e49f07a9d0 for GSocketClientAsyncConnectData 0x55e49f08c460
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
# random seed: R02S8101879ce6b8823d07de556092346be9
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9405b0 and GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df9473a0 for GSocketClientAsyncConnectData 0x5594df942d20
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
1..4
# Start of timeout tests
# Start of http tests
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958080 and GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df956940 for GSocketClientAsyncConnectData 0x5594df956840
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df958980 and GSocketClientAsyncConnectData 0x5594df956640
… 51 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e009a930 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df94ada0 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e007d970 and GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e0098a40 for GSocketClientAsyncConnectData 0x5594e00a8230
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594e00b49e0 and GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e00d8460 for GSocketClientAsyncConnectData 0x5594e00a1270
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 3 /timeout/https/async
# slow test /timeout/https/async executed in 1.13 secs
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df961030 and GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594df937050 for GSocketClientAsyncConnectData 0x5594df92dd70
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x5594df9e1b70 and GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x5594e007ab30 for GSocketClientAsyncConnectData 0x5594e00b3ed0
# GLib-GIO-DEBUG: GSocketClient: Starting TCP connection attempt
# GLib-GIO-DEBUG: GSocketClient: TCP connection successful
# GLib-GIO-DEBUG: GSocketClient: Starting application layer connection
# GLib-GIO-DEBUG: GSocketClient: Connection successful!
ok 4 /timeout/https/sync
# slow test /timeout/https/sync executed in 1.02 secs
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
# random seed: R02Sd3ae5aab1c7971275a406943f47f5c4b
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
# random seed: R02S725ae81bce2d30b7506d59bb50243753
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
# random seed: R02S4c7d67a1a5e6350f87f510af7a81b2a9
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
# random seed: R02Sc11f90bc4138d46177400ec40ef30223
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..68
# Start of websocket tests
# Start of soup tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation dummy (GDummyProxyResolver) for ‘gio-proxy-resolver’
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0b8250 and GSocketClientAsyncConnectData 0x556aae0bc280
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c0360 for GSocketClientAsyncConnectData 0x556aae0bc280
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0cab30 and GSocketClientAsyncConnectData 0x556aae0c54e0
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
… 1932 output lines omitted here; the complete original log is linked below …
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# libsoup-DEBUG: closed: completed io stream close
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c2250 for GSocketClientAsyncConnectData 0x556aae0ce7d0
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
# GLib-GIO-DEBUG: g_socket_client_connect_async: starting new g_socket_client_connect_async() with GTask 0x556aae0ce900 and GSocketClientAsyncConnectData 0x556aae0cd850
# GLib-GIO-DEBUG: GSocketClient: Starting new address enumeration
# GLib-GIO-DEBUG: GSocketClient: Address enumeration succeeded
# GLib-GIO-DEBUG: g_socket_client_enumerator_callback: starting connection attempt 0x556aae0c8bb0 for GSocketClientAsyncConnectData 0x556aae0cd850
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

