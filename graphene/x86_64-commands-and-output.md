# graphene — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 19 | 19 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.4 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package   Arch   Version                        Repository        Size
Installing:
 graphene x86_64 0:1.10.8-4.1.nor.it20261201off @commandline 156.1 KiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 69 KiB. Need to download 0 B.
After this operation, 156 KiB extra will be used (install 156 KiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |   1.0 KiB/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  26.0   B/s |   1.0   B |  00m00s
[3/3] Installing graphene-0:1.10.8-4.1. 100% | 327.3 KiB/s | 157.8 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene
```

Exit: 0.

```text
graphene-1.10.8-4.1.nor.it20261201off.x86_64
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
… 10 output lines omitted here; the complete original log is linked below …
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
graphene 0:1.10.8-4.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/graphene/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/graphene-1.10.8-4.1.nor.it20261201on.x86_64.rpm /bundle/rpms/graphene-devel-1.10.8-4.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.6 KiB/s |   1.6 KiB |  00m00s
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
… 115 output lines omitted here; the complete original log is linked below …
[17/62] Installing python-pygobject-0:3 100% |  11.7 MiB/s |   1.3 MiB |  00m00s
[18/62] Installing libfdisk-0:2.42.4-17 100% |   5.9 MiB/s | 371.1 KiB |  00m00s
[19/62] Installing libelf-0:0.196-18.50 100% |   2.2 MiB/s | 123.0 KiB |  00m00s
[20/62] Installing libpkgconf8-0:3.0.11 100% |   2.6 MiB/s | 115.8 KiB |  00m00s
[21/62] Installing pkgconf-0:3.0.11-9.2 100% |   4.0 MiB/s | 239.7 KiB |  00m00s
[22/62] Installing libsepol-0:3.10-5.10 100% |  15.9 MiB/s | 812.2 KiB |  00m00s
[23/62] Installing systemd-pam-0:262.2- 100% |  27.5 MiB/s |   1.3 MiB |  00m00s
[24/62] Installing mpfr-0:4.2.2-3.98.or 100% |  20.5 MiB/s | 796.7 KiB |  00m00s
[25/62] Installing gawk-0:5.4.0-7.72.or 100% |  27.3 MiB/s |   3.2 MiB |  00m00s
[26/62] Installing audit-0:4.2.1-9.3.or 100% |   8.7 MiB/s |   1.0 MiB |  00m00s
[27/62] Installing authselect-0:1.6.1-1 100% |   3.5 MiB/s | 234.4 KiB |  00m00s
[28/62] Installing gzip-0:1.14-4.112.or 100% |   7.8 MiB/s | 382.0 KiB |  00m00s
[29/62] Installing cracklib-0:2.10.3-5. 100% |  75.2 MiB/s |   9.0 MiB |  00m00s
[30/62] Installing pam-0:1.7.1-11.89.or 100% |   7.8 MiB/s |   1.1 MiB |  00m00s
[31/62] Installing libpwquality-0:1.4.5 100% |   3.4 MiB/s | 114.3 KiB |  00m00s
[32/62] Installing openruyi-authselect- 100% | 141.5 KiB/s |   4.7 KiB |  00m00s
[33/62] Installing liblastlog2-0:2.42.4 100% | 943.9 KiB/s |  34.0 KiB |  00m00s
[34/62] Upgrading libsmartcols-0:2.42.4 100% |   6.1 MiB/s | 163.0 KiB |  00m00s
[35/62] Installing linux-headers-0:7.3. 100% |  10.2 MiB/s |   7.2 MiB |  00m01s
[36/62] Installing cmake-filesystem-0:4 100% | 225.9 KiB/s |   9.9 KiB |  00m00s
[37/62] Installing pkgconf-m4-0:3.0.11- 100% | 540.7 KiB/s |  15.1 KiB |  00m00s
[38/62] Installing pkgconf-pkg-config-0 100% |  84.4 KiB/s |   2.2 KiB |  00m00s
[39/62] Installing pcre2-devel-0:10.49- 100% |  84.3 MiB/s |  18.3 MiB |  00m00s
[40/62] Installing zlib-ng-compat-devel 100% |  56.2 MiB/s |   2.8 MiB |  00m00s
[41/62] Installing libffi-devel-0:3.8.0 100% |   1.1 MiB/s |  38.9 KiB |  00m00s
[42/62] Installing sqlite-devel-0:3.54. 100% |  19.0 MiB/s | 739.9 KiB |  00m00s
[43/62] Installing libxcrypt-devel-0:4. 100% | 875.0 KiB/s |  35.0 KiB |  00m00s
[44/62] Installing glibc-devel-0:2.44+g 100% |   6.3 MiB/s |   2.9 MiB |  00m00s
[45/62] Installing libsepol-devel-0:3.1 100% |   1.5 MiB/s | 129.0 KiB |  00m00s
[46/62] Installing libselinux-devel-0:3 100% |   1.1 MiB/s | 162.7 KiB |  00m00s
[47/62] Installing util-linux-devel-0:2 100% | 153.5 MiB/s |  25.9 MiB |  00m00s
[48/62] Installing glib-devel-0:2.90.2- 100% | 132.1 MiB/s |  76.1 MiB |  00m01s
[49/62] Installing graphene-devel-0:1.1 100% |  19.6 MiB/s |   1.6 MiB |  00m00s
[50/62] Removing glib-0:2.87.1-17.1.or. 100% |   1.6 KiB/s |  68.0   B |  00m00s
[51/62] Removing libmount-0:2.42.4-17.2 100% | 172.0   B/s |   5.0   B |  00m00s
[52/62] Removing libselinux-0:3.10-8.84 100% | 307.0   B/s |   4.0   B |  00m00s
[53/62] Removing libblkid-0:2.42.4-17.2 100% | 250.0   B/s |   4.0   B |  00m00s
[54/62] Removing libsmartcols-0:2.42.4- 100% | 235.0   B/s |   4.0   B |  00m00s
[55/62] Removing pcre2-0:10.49-15.2.or. 100% |   1.2 KiB/s |  32.0   B |  00m00s
[56/62] Removing python3-0:3.14.9-16.1. 100% | 521.0   B/s |  12.0   B |  00m00s
[57/62] Removing python3-libs-0:3.14.9- 100% |   3.8 KiB/s |   2.3 KiB |  00m01s
[58/62] Removing sqlite-0:3.54.1-11.2.o 100% | 875.0   B/s |  14.0   B |  00m00s
[59/62] Removing libuuid-0:2.42.4-17.2. 100% | 388.0   B/s |   7.0   B |  00m00s
[60/62] Removing libffi-0:3.8.0-8.10.or 100% | 350.0   B/s |   7.0   B |  00m00s
[61/62] Removing zlib-ng-compat-0:2.3.3 100% | 434.0   B/s |  10.0   B |  00m00s
[62/62] Removing glibc-0:2.44+git202611 100% | 186.0   B/s | 126.0   B |  00m01s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' graphene graphene-devel
```

Exit: 0.

```text
graphene-1.10.8-4.1.nor.it20261201on.x86_64
graphene-devel-1.10.8-4.1.nor.it20261201on.x86_64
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
util-linux-devel 0:2.42.4-17.11.or.x86_64
libassuan 0:3.0.2-6.2.or.x86_64
gmp 0:6.3.0-3.105.or.x86_64
fmt 0:12.1.0-7.18.or.x86_64
systemd-libs 0:262.2-29.1.or.x86_64
libunistring 0:1.4.2-6.10.or.x86_64
libidn2 0:2.3.8-6.8.or.x86_64
nettle 0:3.10.2-3.104.or.x86_64
… 43 output lines omitted here; the complete original log is linked below …
libdnf5-cli 0:5.4.2.0-13.1.or.x86_64
dnf5 0:5.4.2.0-13.1.or.x86_64
openruyi-repos 0:4-6.2.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libxcrypt 0:4.5.2-7.24.or.x86_64
graphene 0:1.10.8-4.1.nor.it20261201on.x86_64
python3-libs 0:3.15.2-18.10.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
python-pygobject 0:3.56.0-3.30.or.x86_64
libfdisk 0:2.42.4-17.11.or.x86_64
libelf 0:0.196-18.50.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
pkgconf 0:3.0.11-9.2.or.x86_64
libsepol 0:3.10-5.104.or.x86_64
systemd-pam 0:262.2-29.10.or.x86_64
mpfr 0:4.2.2-3.98.or.x86_64
gawk 0:5.4.0-7.72.or.x86_64
audit 0:4.2.1-9.3.or.x86_64
authselect 0:1.6.1-13.12.or.x86_64
gzip 0:1.14-4.112.or.x86_64
cracklib 0:2.10.3-5.3.or.x86_64
pam 0:1.7.1-11.89.or.x86_64
libpwquality 0:1.4.5-10.84.or.x86_64
openruyi-authselect-profiles 0:1.6.1-13.12.or.noarch
liblastlog2 0:2.42.4-17.11.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
linux-headers 0:7.3.5-14.2.or.x86_64
cmake-filesystem 0:4.4.5-19.4.or.x86_64
pkgconf-m4 0:3.0.11-9.2.or.noarch
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
pcre2-devel 0:10.49-15.21.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
libffi-devel 0:3.8.0-8.11.or.x86_64
sqlite-devel 0:3.54.1-11.4.or.x86_64
libxcrypt-devel 0:4.5.2-7.24.or.x86_64
glibc-devel 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
libsepol-devel 0:3.10-5.104.or.x86_64
libselinux-devel 0:3.10-8.94.or.x86_64
glib-devel 0:2.90.2-19.4.or.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/graphene-1.0/box /usr/libexec/installed-tests/graphene-1.0/euler /usr/libexec/installed-tests/graphene-1.0/frustum /usr/libexec/installed-tests/graphene-1.0/introspection.py /usr/libexec/installed-tests/graphene-1.0/matrix /usr/libexec/installed-tests/graphene-1.0/plane /usr/libexec/installed-tests/graphene-1.0/point /usr/libexec/installed-tests/graphene-1.0/point3d /usr/libexec/installed-tests/graphene-1.0/quad /usr/libexec/installed-tests/graphene-1.0/quaternion /usr/libexec/installed-tests/graphene-1.0/ray /usr/libexec/installed-tests/graphene-1.0/rect /usr/libexec/installed-tests/graphene-1.0/simd /usr/libexec/installed-tests/graphene-1.0/size /usr/libexec/installed-tests/graphene-1.0/sphere /usr/libexec/installed-tests/graphene-1.0/triangle /usr/libexec/installed-tests/graphene-1.0/vec2 /usr/libexec/installed-tests/graphene-1.0/vec3 /usr/libexec/installed-tests/graphene-1.0/vec4 /usr/share/installed-tests/graphene-1.0/box.test /usr/share/installed-tests/graphene-1.0/euler.test /usr/share/installed-tests/graphene-1.0/frustum.test /usr/share/installed-tests/graphene-1.0/introspection.py.test /usr/share/installed-tests/graphene-1.0/matrix.test /usr/share/installed-tests/graphene-1.0/plane.test /usr/share/installed-tests/graphene-1.0/point.test /usr/share/installed-tests/graphene-1.0/point3d.test /usr/share/installed-tests/graphene-1.0/quad.test /usr/share/installed-tests/graphene-1.0/quaternion.test /usr/share/installed-tests/graphene-1.0/ray.test /usr/share/installed-tests/graphene-1.0/rect.test /usr/share/installed-tests/graphene-1.0/simd.test /usr/share/installed-tests/graphene-1.0/size.test /usr/share/installed-tests/graphene-1.0/sphere.test /usr/share/installed-tests/graphene-1.0/triangle.test /usr/share/installed-tests/graphene-1.0/vec2.test /usr/share/installed-tests/graphene-1.0/vec3.test /usr/share/installed-tests/graphene-1.0/vec4.test
```

Exit: 0.

```text
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
```

#### rpm-verify

```sh
rpm -V graphene graphene-devel
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libgraphene-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/graphene-1.0/box /usr/libexec/installed-tests/graphene-1.0/euler /usr/libexec/installed-tests/graphene-1.0/frustum /usr/libexec/installed-tests/graphene-1.0/introspection.py /usr/libexec/installed-tests/graphene-1.0/matrix /usr/libexec/installed-tests/graphene-1.0/plane /usr/libexec/installed-tests/graphene-1.0/point /usr/libexec/installed-tests/graphene-1.0/point3d /usr/libexec/installed-tests/graphene-1.0/quad /usr/libexec/installed-tests/graphene-1.0/quaternion /usr/libexec/installed-tests/graphene-1.0/ray /usr/libexec/installed-tests/graphene-1.0/rect /usr/libexec/installed-tests/graphene-1.0/simd /usr/libexec/installed-tests/graphene-1.0/size /usr/libexec/installed-tests/graphene-1.0/sphere /usr/libexec/installed-tests/graphene-1.0/triangle /usr/libexec/installed-tests/graphene-1.0/vec2 /usr/libexec/installed-tests/graphene-1.0/vec3 /usr/libexec/installed-tests/graphene-1.0/vec4 /usr/share/installed-tests/graphene-1.0/box.test /usr/share/installed-tests/graphene-1.0/euler.test /usr/share/installed-tests/graphene-1.0/frustum.test /usr/share/installed-tests/graphene-1.0/introspection.py.test /usr/share/installed-tests/graphene-1.0/matrix.test /usr/share/installed-tests/graphene-1.0/plane.test /usr/share/installed-tests/graphene-1.0/point.test /usr/share/installed-tests/graphene-1.0/point3d.test /usr/share/installed-tests/graphene-1.0/quad.test /usr/share/installed-tests/graphene-1.0/quaternion.test /usr/share/installed-tests/graphene-1.0/ray.test /usr/share/installed-tests/graphene-1.0/rect.test /usr/share/installed-tests/graphene-1.0/simd.test /usr/share/installed-tests/graphene-1.0/size.test /usr/share/installed-tests/graphene-1.0/sphere.test /usr/share/installed-tests/graphene-1.0/triangle.test /usr/share/installed-tests/graphene-1.0/vec2.test /usr/share/installed-tests/graphene-1.0/vec3.test /usr/share/installed-tests/graphene-1.0/vec4.test
```

Exit: 0.

```text
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
graphene-devel
```

#### inventory-rpm-integrity

```sh
rpm -V graphene graphene-devel
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/libexec/installed-tests/graphene-1.0/box
```

Exit: 0.

```text
# graphene_box_t
# initializes min/max points
ok 1 - init() does not return null
ok 2 - get_min() to be zero
ok 3 - get_max() to be one
ok 4 - init(null, null) to be zero-sized
ok 5 - init_from_vec3(zero, one).min() maps to point3d(zero)
ok 6 - init_from_vec3(zero, one).max() maps to point3d(one)
ok 7 - init_from_vec3(null, null) is equal to box(zero)
# initializes from points
ok 8 - init_from_points() does not return null
ok 9 - init_from_points().min() is (0, 0, 0)
ok 10 - init_from_points().max() is (2, 2, 2)
ok 11 - init_from_points() with one point sets min() to the same point
ok 12 - init_from_points() with one point sets max() to the same point
ok 13 - init_from_points() with no points is an empty box
# initializes from vectors
ok 14 - init_from_vectors().min() is (0, 0, 0)
ok 15 - init_from_vectors().max() is (2, 2, 2)
ok 16 - init_from_vectors() with one point sets min() to the same point
ok 17 - init_from_vectors() with one point sets max() to the same point
ok 18 - init_from_vectors() with no points is an empty box
# has the correct sizes
ok 19 - box(zero) to have a size of zero
… 8 output lines omitted here; the complete original log is linked below …
ok 27 - box(empty).center() to be in (0, 0, 0)
# has equality
ok 28 - equal(null, null) to be true
ok 29 - equal(null, box) to be false
ok 30 - equal(box, null) to be false
ok 31 - equal(box, box) to be true
# computes unions
ok 32 - union(zero, zero) to be equal to zero
ok 33 - union(zero, one) to be equal to one
ok 34 - union(-1, 1) to be equal to (-1, 1)
# computes intersections
ok 35 - intersection(empty, zero) to be empty
ok 36 - intersection((-1, 1), (1, 1)) to be (1, 1)
ok 37 - intersection(inf, (1, 1)) to be (1, 1)
ok 38 - horizontally separated boxes don't intersect
ok 39 - vertically separated boxes don't intersect
ok 40 - depth separated boxes don't intersect
# expands by point
ok 41 - initial size to be zero
ok 42 - expand(zero) does not expand
ok 43 - expand(1) expands to 1
ok 44 - expand(-1) expands to 2
# expands by vector
ok 45 - initial size to be zero
ok 46 - expand(zero) does not expand
ok 47 - expand(1) expands to 1
ok 48 - expand(-1) expands to 2
# expands by scalar
ok 49 - initial size to be zero
ok 50 - expand(zero) does not expand
ok 51 - expand(1) expands to 2
# contains point
ok 52 - box to contain its center
ok 53 - box to contain its vertices [0]
ok 54 - box to contain its vertices [1]
ok 55 - box to contain its vertices [2]
ok 56 - box to contain its vertices [3]
ok 57 - box to contain its vertices [4]
ok 58 - box to contain its vertices [5]
ok 59 - box to contain its vertices [6]
ok 60 - box to contain its vertices [7]
ok 61 - box to not contain a point outside its volume
# contains box
ok 62 - box(1) to not contain box(-1)
ok 63 - box(-1, 1) to contain box(1)
ok 64 - infinite box to contain any box
ok 65 - empty box to not contain any box
1..65
```

#### entry-00001

```sh
/usr/libexec/installed-tests/graphene-1.0/euler
```

Exit: 0.

```text
# graphene_euler_t
# initializes all components
ok 1 - graphene_euler_init() to set the x component
ok 2 - graphene_euler_init() to set the y component
ok 3 - graphene_euler_init() to set the z component
ok 4 - graphene_euler_to_vec3() to return a zero vector
# roundtrips between euler angles and quaternions
ok 5 - roundtrip: quaternion → euler → quaternion
ok 6 - roundtrip: quaternion → euler → quaternion
ok 7 - roundtrip: quaternion → euler → quaternion
# roundtrips between euler angles and matrices
ok 8 - roundtrip: matrix → euler → matrix
ok 9 - roundtrip: matrix → euler → matrix
ok 10 - roundtrip: matrix → euler → matrix
1..10
```

#### entry-00002

```sh
/usr/libexec/installed-tests/graphene-1.0/frustum
```

Exit: 0.

```text
# graphene_frustum_t
# initializes frustums from planes
ok 1 - init to use the given planes
# contains points in an orthographic frustum
ok 2 - (0, 0, 0) to be outside the frustum
ok 3 - (0, 0, -50) to be inside the frustum
ok 4 - (0, 0, -1.001) to be inside the frustum
ok 5 - (-1, -1, -1.001) to be inside the frustum
ok 6 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 7 - (1, 1, -1.001) to be inside the frustum
ok 8 - (1.1, 1.1, -1.001) to be outside the frustum
ok 9 - (0, 0, -100) to be inside the frustum
ok 10 - (-1, -1, -100) to be inside the frustum
ok 11 - (-1.1, -1.1, -100) to be outside the frustum
ok 12 - (1, 1, -100) to be inside the frustum
ok 13 - (1.1, 1.1, -100) to be outside the frustum
ok 14 - (0, 0, -101) to be outside the frustum
# contains points in a frustum matrix
ok 15 - (0, 0, 0) is to be outside the frustum
ok 16 - (0, 0, -50) to be inside the frustum
ok 17 - (0, 0, -1.001) to be inside the frustum
ok 18 - (-1, -1, -1.001) to be inside the frustum
ok 19 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 20 - (1, 1, -1.001) to be inside the frustum
ok 21 - (1.1, 1.1, -1.001) to be outside the frustum
1..21
```

#### entry-00003

```sh
/usr/libexec/installed-tests/graphene-1.0/introspection.py
```

Exit: 0.

```text
/usr/lib64/python3.15/site-packages/gi/overrides/__init__.py:159: PyGIDeprecationWarning: GLib.unix_signal_add_full is deprecated; use GLibUnix.signal_add_full instead
  value = getattr(proxy, attr)
..
----------------------------------------------------------------------
Ran 2 tests in 0.164s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0>
```

#### entry-00004

```sh
/usr/libexec/installed-tests/graphene-1.0/matrix
```

Exit: 0.

```text
# graphene_matrix_t
# can set and check identity
ok 1 - init_identity() to set an identity matrix
ok 2 - init_from_float() with an identity matrix to preserve the identity
ok 3 - init_from_vec4() with an identity matrix to preserve the identity
ok 4 - m.xx to be 1 on an identity matrix
ok 5 - m.yy to be 1 on an identity matrix
ok 6 - m.zz to be 1 on an identity matrix
ok 7 - m.ww to be 1 on an identity matrix
ok 8 - identity matrix to be all zeros except on the diagonal
ok 9 - transforming an identity matrix stops it from being an identity
# can check for equality and near equality
ok 10 - a matrix to be equal to itself
ok 11 - a matrix not to be equal to NULL
ok 12 - NULL not to be equal to a matrix
ok 13 - two identity matrices to be equal (fast version)
ok 14 - two identity matrices to be equal (full version)
ok 15 - scale(0.001) not to be equal to scale(0.002)
ok 16 - scale(0.001) to be within 0.01 of scale(0.002)
# can scale
ok 17 - scaling an identity and initializing a scale to result in the same matrix
ok 18 - scale factor on the X axis to be the same
ok 19 - scale factor on the Y axis to be the same
ok 20 - scale factor on the Z axis to be the same
… 19 output lines omitted here; the complete original log is linked below …
ok 34 - inverting a scale to return an identity
ok 35 - inverting a rotation to return an identity
ok 36 - inverting a translation to return an identity
# can interpolate
ok 37 - translate(100, 100, 100) is not a 2D transform
ok 38 - lerp(identity, translate(100, 100, 100), 0.0) = identity
ok 39 - lerp(identity, translate(100, 100, 100), 1.0) = translate(100, 100, 100)
ok 40 - lerp(identity, translate(100, 100, 100), 0.5) = translate(50, 50, 50)
# can interpolate a perspective transformation
ok 41 - lerp(perspective(200), perspective(800), 0.0) = perspective(200)
ok 42 - lerp(perspective(200), perspective(800), 1.0) = perspective(800)
ok 43 - lerp(perspective(200), perspective(800), 0.5) = perspective(400)
# can multiply itself
ok 44 - using the first operand as the result to be valid
ok 45 - using the second operand as the result to be valid
ok 46 - using the same operands as the result to be valid
# can be converted to an affine matrix
ok 47 - 2D matrices only change specific fields
# can set and check 2D identity
ok 48 - a 2D identity matrix to be a 2D matrix
ok 49 - a 2D identity matrix to be an identity matrix
ok 50 - A matrix initialized by init_from_2d() to be a 2D matrix
ok 51 - Not all 2D matrices to be identity matrices
# supports 2D transformations
ok 52 - scale(2, 2) translate(0.5, 0.5) to be a 2D transformation
ok 53 - scale(2, 2) translate(0.5, 0.5) to be [ 2 0 | 0 2 | .5 .5 ]
ok 54 - xx to be scale.x
ok 55 - yy to be scale.y
ok 56 - x0 to be translate.x
ok 57 - y0 to be translate.y
ok 58 - translate(50, 50), rotate(45deg), translate(-50,-50) to be a 2D transformation
ok 59 - perspective(500), rotateY(50deg) to not be a 2D transformation
# supports round-trips with affine matrices
ok 60 - roundtrip between init_from_2d and to_2d to result in the same matrix
# can interpolate 2D transformations
ok 61 - translating on the X and Y axis is a 2D transform
ok 62 - lerp(identity, translate(100, 100), 0.0) = identity
ok 63 - lerp(identity, translate(100, 100), 1.0) = translate(100, 100)
ok 64 - lerp(identity, translate(100, 100), 0.5) = translate(50, 50)
# can transform 2D bounds
ok 65 - identity to not transform the bounds
ok 66 - translate(100, 100, 0) to transform the origin of the bounds
ok 67 - translate(100, 100, 0) to not transform the size of the bounds
# can transform 3D points
ok 68 - mat(translation) × point(zero) = point(translation)
ok 69 - mat(translation) × point3d(zero) = point3d(translation)
ok 70 - mat(translation) × vec3(zero) = vec3(zero)
1..70
```

#### entry-00005

```sh
/usr/libexec/installed-tests/graphene-1.0/plane
```

Exit: 0.

```text
# graphene_plane_t
# initializes with a normal and a constant
ok 1 - init to set normal field
ok 2 - init to set constant field
ok 3 - init with null normal defaults to X axis
# initializes with a normal and a point
ok 4 - plane normal is set
ok 5 - plane constant is set
# normalizes
ok 6 - plane normal to be the X axis
ok 7 - length of plane normal to be 1
ok 8 - plane constant to be 1
# handles positive distances
ok 9 - distance(4, 0, 0) to be 3
ok 10 - distance(1, 0, 0) to be 0
ok 11 - distance(4, 0, 0) to be -3 after negating
ok 12 - distance(1, 0, 0) to be 0 after negating
# handles negative distances
ok 13 - distance(4, 0, 0) to be 5
1..13
```

#### entry-00006

```sh
/usr/libexec/installed-tests/graphene-1.0/point
```

Exit: 0.

```text
# graphene_point_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init from vec2 to set the X coordinate
ok 6 - init from vec2 to set the Y coordinate
# provides a zero point
ok 7 - graphene_point_zero() to not return null
ok 8 - graphene_point_zero() to return the same pointer
ok 9 - graphene_point_zero() to return (0, 0)
# has exact equality
ok 10 - a point to be equal to itself
ok 11 - a point to not be equal to null
ok 12 - null to not be equal to a point
ok 13 - two points initialized to the same coordinates to be equal
ok 14 - two points initialized to different coordinates not to be equal
# has near equality
ok 15 - a point to be near itself
ok 16 - (0.1, 0.1) to be within 0.2 units from (0, 0)
ok 17 - (0.1, 0.1) to not be within 0.001 from (0, 0)
# computes distances
ok 18 - the distance of a point from itself to be zero
ok 19 - the distance between (0, 0) and (1, 1) to be sqrt(2)
ok 20 - the distance between (0, 0) and (1, 1) to be 1 on the X axis
ok 21 - the distance between (0, 0) and (1, 1) to be 1 on the Y axis
# interpolates between values
ok 22 - lerp(0, 1, 0.0) = 0
ok 23 - lerp(0, 1, 0.5) = 0.5
ok 24 - lerp(0, 1, 1.0) = 1
1..24
```

#### entry-00007

```sh
/usr/libexec/installed-tests/graphene-1.0/point3d
```

Exit: 0.

```text
# graphene_point3d_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init to set the Z coordinate
ok 6 - init from vec3 to set the X coordinate
ok 7 - init from vec3 to set the Y coordinate
ok 8 - init from vec3 to set the Z coordinate
# provides a zero point
ok 9 - graphene_point3d_zero() to not return null
ok 10 - graphene_point3d_zero() to return the same pointer
ok 11 - graphene_point3d_zero() to return (0, 0, 0)
# has exact equality
ok 12 - a point to be equal to itself
ok 13 - a point to not be equal to null
ok 14 - null to not be equal to a point
ok 15 - two points initialized to the same coordinates to be equal
ok 16 - two points initialized to different coordinates not to be equal
# has near equality
ok 17 - a point to be near itself
ok 18 - (0.1, 0.1, 0.1) to be within 0.2 units from (0, 0, 0)
ok 19 - (0.1, 0.1, 0.1) to not be within 0.001 from (0, 0, 0)
# interpolates between values
ok 20 - lerp(0, 1, 0.0) = 0
ok 21 - lerp(0, 1, 0.5) = 0.5
ok 22 - lerp(0, 1, 1.0) = 1
# scales coordinates
ok 23 - scale(2) scales the X coordinate
ok 24 - scale(2) scales the Y coordinate
ok 25 - scale(2) scales the Z coordinate
ok 26 - scale(0.5) scales the X coordinate
ok 27 - scale(0.5) scales the Y coordinate
ok 28 - scale(0.5) scales the Z coordinate
# implements cross product
ok 29 - cross(a, b) matches both point3d and vec3
# implements dot product
ok 30 - dot(a, b) matches both point3d and vec3
# implements length
ok 31 - length is the square root of the sum components squared
# implements normalization
ok 32 - normalization to change the point
# allows normalizing within a viewport
ok 33 - original point and normalized point not to match
ok 34 - normalized X coordinate to be [-1, 1)
ok 35 - normalized Y coordinate to be [-1, 1)
ok 36 - normalized Z coordinate to be [-1, 1)
1..36
```

#### entry-00008

```sh
/usr/libexec/installed-tests/graphene-1.0/quad
```

Exit: 0.

```text
# graphene_quad_t
# has bounds
ok 1 - converting rect corners into a quad yields the same bounds
ok 2 - converting a rect into a quad yields the same bounds
ok 3 - point[0] to be top left
ok 4 - point[1] to be top right
ok 5 - point[2] to be bottom right
ok 6 - point[3] to be bottom left
# can contain points
ok 7 - quad to contain p[0]
ok 8 - quad to contain p[1]
ok 9 - quad to contain p[2]
ok 10 - quad to contain p[3]
ok 11 - quad to contain (0.5, 0.5)
ok 12 - quad to not contain (10, 10)
1..12
```

#### entry-00009

```sh
/usr/libexec/installed-tests/graphene-1.0/quaternion
```

Exit: 0.

```text
# graphene_quaternion_t
# initialize
ok 1 - identity to set (0, 0, 0, 1)
ok 2 - initialization sets all fields
ok 3 - initialization from quaternion makes a copy
# invert
ok 4 - inverting identity gives back an identity
ok 5 - inverting a quaternion flips the sign of the first three fields
# dot
ok 6 - dot(q, inv(q)) with q = (1, 1, 1, 1) to be -2
# equal
ok 7 - a quaternion to be equal to itself
ok 8 - a quaternion not to be equal to null
ok 9 - null not to be equal to a quaternion
ok 10 - two different quaternions not to be equal
ok 11 - a quaternion to be equal to its invert
# normalize
ok 12 - normalizing a quaternion is the same as normalizing the equivalent vec4
# converts to and from angles
ok 13 - roundtrip between init_from_angles and to_angles to yield the same yaw
ok 14 - roundtrip between init_from_angles and to_angles to yield the same pitch
ok 15 - roundtrip between init_from_angles and to_angles to yield the same roll
# converts to and from vec4
ok 16 - roundtrip between init_from_vec4 and to_vec4 to yield the same vector
# converts to and from matrix
ok 17 - initializing from an identity matrix yields an identity quaternion
ok 18 - initializing from a rotation matrix does not yield an identity quaternion
ok 19 - rotating a matrix with a quaternion yields the same quaternion
# converts to and from angle/axis
ok 20 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same angle
ok 21 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same axis
# slerp
ok 22 - initial and final states are different
ok 23 - interpolated result is different from the initial state
ok 24 - interpolated result is different from the final state
1..24
```

#### entry-00010

```sh
/usr/libexec/installed-tests/graphene-1.0/ray
```

Exit: 0.

```text
# graphene_ray_t
# can be initialized
ok 1 - initializing origin to null sets it to (0, 0, 0)
ok 2 - initializing direction to null uses a zero vector
# can compute the position of a point on the ray
ok 3 - querying a distance of 0 to return the origin
ok 4 - querying a negative distance to return a point behind the origin
ok 5 - querying a positive distance to return a point on the ray
# can compute the closest approach of a point from the ray
ok 6 - closest approach from (0, 0, 0) to be sqrt(3)
ok 7 - closest approach on the origin of the ray to be zero
ok 8 - closest approach from (0, 0, 50) to be sqrt(2)
# can compute the closest point to a point on the ray
ok 9 - closest point behind the origin is the origin
ok 10 - closest point in front of the ray to be on the ray
ok 11 - closest point on the ray to be the same point
# can be transformed
ok 12 - transforming a ray with an identity matrix does not change the ray
ok 13 - transforming a ray on the Z axis with a rotation on the Z axis does not change the ray
# can intersect triangles
ok 14 - no intersection if ray's direction is zero
ok 15 - intersection with backside faces
ok 16 - intersection without backside faces
ok 17 - intersection distance to be valid
# can intersect on axis
ok 18 - intersection kind should be NONE
ok 19 - intersection kind should still be NONE
ok 20 - intersection kind should be ENTER
ok 21 - intersection kind should still be ENTER
# can be used for picking
ok 22 - picking left of the box should not be in the box
ok 23 - picking right of the box should not be in the box
ok 24 - picking above the box should not be in the box
ok 25 - picking below the box should not be in the box
ok 26 - picking in the box should be a hit
1..26
```

#### entry-00011

```sh
/usr/libexec/installed-tests/graphene-1.0/rect
```

Exit: 0.

```text
# graphene_rect_t
# initializes origin and size
ok 1 - init to initialize the origin
ok 2 - init to initialize the size
ok 3 - initializing from a rectangle creates an equivalent rectangle
ok 4 - GRAPHENE_RECT_INIT_ZERO initializes a degenerate rectangle
# normalizes origin and size
ok 5 - normalizing(10, 10, -10, -10) will put the origin in (0, 0)
ok 6 - normalizing(10, 10, -10, -10) will make the width positive
ok 7 - normalizing(10, 10, -10, -10) will make the height positive
ok 8 - equality to operate on normalized rectangles
# can check for equality
ok 9 - a rectangle to be equal it itself
ok 10 - a rectangle to not be equal to null
ok 11 - null to not be equal to a rectangle
ok 12 - two rectangles with different values to not be equal
# can check for contained points
ok 13 - a rectangle to contain its top left corner
ok 14 - a rectangle to contain its top right corner
ok 15 - a rectangle to contain its bottom right corner
ok 16 - a rectangle to contain its bottom left corner
ok 17 - a rectangle to contain its center
ok 18 - a rectangle to not contain a point outside its boundaries
ok 19 - a rectangle to not contain a point outside its boundaries (right)
… 14 output lines omitted here; the complete original log is linked below …
ok 31 - union to take the minimum normalize origin
ok 32 - union to take the maximum normalized size
ok 33 - union rectangle to contain original rectangle A
ok 34 - union rectangle to contain original rectangle B
# can compute the area
ok 35 - area to be width × height
# can offset origin and size
ok 36 - offset to move the origin
ok 37 - offset to keep the size
# can inset origin and size
ok 38 - inset(2, 2) to move the origin
ok 39 - inset(2, 2) to shrink the size
ok 40 - inset(2, -2) to move back the origin
ok 41 - inset(2, -2) to shrink the width
ok 42 - inset(2, -2) to expand the height
# can round to the nearest integer
ok 43 - round() area is larger than or equal to the original rectangle's area
ok 44 - round() may not contain the original rectangle
ok 45 - round_to_pixel() may not contain the original rectangle
ok 46 - rounding is stable
# can round the extents of a rectangle to the nearest integer
ok 47 - round_extents()'s result to contain top-left corner of the original rectangle
ok 48 - round_extents()'s result to contain top-right corner of the original rectangle
ok 49 - round_extents()'s result to contain bottom-left corner of the original rectangle
ok 50 - round_extents()'s result to contain bottom-right corner of the original rectangle
ok 51 - round_extents()'s result to contain the original rectangle
ok 52 - round_extents()'s rounding to be stable
# can expand
ok 53 - expanding behind the origin changes the origin
ok 54 - expanding behind the origin does not change the size
ok 55 - expanded rectangle contains original rectangle
ok 56 - expanding after the anti-origin does not change the origin
ok 57 - expanding after the anti-origin changes the size
ok 58 - expanded rectangle contains original rectangle
ok 59 - expanding half in/half out does not change the origin
ok 60 - expanding horizontally inside the rectangle to not change width
ok 61 - expanding vertically outside the rectangle to change the height
ok 62 - expanded rectangle contains original rectangle
# can interpolate
ok 63 - lerp(0) to produce the initial rectangle
ok 64 - lerp(1) to produce the final rectangle
ok 65 - lerp(0.25) to produce the expect rectangle
# can scale
ok 66 - Scaling by 1 does not change the rectangle
ok 67 - Scaling by (2, 5) preserves the origin sign but changes the size sign
ok 68 - Scaling by a fraction moves the origin and reduces the size
ok 69 - Scaling by (0, -10) moves the origin in (0, 0) and flips the negative sign of the size
1..69
```

#### entry-00012

```sh
/usr/libexec/installed-tests/graphene-1.0/simd
```

Exit: 0.

```text
# graphene_simd4f_t
# can copy 4 components
ok 1 - dup_4f() to work with an array
ok 2 - dup_4f() to work with a structure
# can copy 3 components
ok 3 - dup_3f() to work with an array
ok 4 - dup_3f() to work with a structure
# can copy 2 components
ok 5 - dup_2f() to work with an array
ok 6 - dup_2f() to work with a structure
# can compare for equality
ok 7 - to be equal to itself
ok 8 - two vectors with the same values to be equal
ok 9 - two different vectors to be different
ok 10 - two different vectors to not be equal
# has less than ordering
ok 11 - a < b to be true if all components satisfy the order relation
ok 12 - a < b to be false if any component does not satify the order relation
# has less than or equal ordering
ok 13 - a ≤ b to be true if all components satisfy the order relation
ok 14 - a ≤ b to be false if any component does not satify the order relation
# has greater than or equal ordering
ok 15 - a ≤ b to be true if all components satisfy the order relation
ok 16 - a ≤ b to be false if any component does not satify the order relation
# has greater than ordering
ok 17 - a ≤ b to be true if all components satisfy the order relation
ok 18 - a ≤ b to be false if any component does not satify the order relation
# can compute the dot product
ok 19 - dot2() to compute the dot product of the first 2 components
ok 20 - dot3() to compute the dot product of the first 3 components
ok 21 - dot4() to compute the dot product of all four components
# can compute the minimum vector and scalar
ok 22 - min() to return the minimum of each component
ok 23 - min_val() to put the minimum value in the X component
# can compute the maximum vector and scalar
ok 24 - max() to return the maximum of each component
ok 25 - max_val() to put the maximum value in the X component
# can compute the reciprocal of vector
ok 26 - reciprocal() to return the reciprocal of the X component
ok 27 - reciprocal() to return the reciprocal of the Y component
ok 28 - reciprocal() to return the reciprocal of the Z component
ok 29 - reciprocal() to return the reciprocal of the W component
ok 30 - reciprocal() to return the approximate reciprocal of the X component
ok 31 - reciprocal() to return the approximate reciprocal of the Y component
ok 32 - reciprocal() to return the approximate reciprocal of the Z component
ok 33 - reciprocal() to return the approximate reciprocal of the W component
ok 34 - reciprocal() to return positive infinity in the X component
ok 35 - reciprocal() to return negative infinity in the Y component
1..35
```

#### entry-00013

```sh
/usr/libexec/installed-tests/graphene-1.0/size
```

Exit: 0.

```text
# graphene_size_t
# initializes components
ok 1 - graphene_size_init() does not return null
ok 2 - graphene_size_init() sets the width
ok 3 - graphene_size_init() sets the height
# has a valid zero size constant
ok 4 - graphene_size_zero() to not be null
ok 5 - graphene_size_zero().width is zero
ok 6 - graphene_size_zero().height is zero
ok 7 - graphene_size_zero() to return the same pointer
ok 8 - graphene_size_zero() to return its own pointer
ok 9 - graphene_size_zero() to match a zero size
# checks for null pointers in equal()
ok 10 - graphene_size_equal() works on the same pointer
ok 11 - graphene_size_equal() works when b is null
ok 12 - graphene_size_equal() works when a is null
# scales the size components
ok 13 - graphene_size_scale() changes the width
ok 14 - graphene_size_scale() changes the height
# interpolates size components
ok 15 - lerp(a, b, 0.0) = a
ok 16 - lerp(a, b, 0.5) = half
ok 17 - lerp(a, b, 1.0) = b
1..17
```

#### entry-00014

```sh
/usr/libexec/installed-tests/graphene-1.0/sphere
```

Exit: 0.

```text
# graphene_sphere_t
# initialize
ok 1 - alloc to not return null
ok 2 - unit sphere not to be empty
ok 3 - init to set the center
ok 4 - init to set the radius
ok 5 - null center to be the origin
# contains point
ok 6 - unit sphere to contain origin
ok 7 - unit sphere to contain x=1
ok 8 - unit sphere to contain y=-1
ok 9 - unit sphere to contain z=1
ok 10 - unit sphere to not contain (1, 1, 1)
# bounding box
ok 11 - bounding box for a unit sphere centered in (1, 1, 1) is (0, 2)
ok 12 - bounding box for degenerate sphere is degenerate box
# distance
ok 13 - distance of unit sphere from (0, 0, 0) is 0.7320
ok 14 - distance of unit sphere from (1, 1, 1) is -1
# translate
ok 15 - translating a unit sphere from (1, 1, 1) by -1 puts it at (0, 0, 0)
# empty
ok 16 - sphere with a radius of zero is empty
ok 17 - unit sphere is not empty
1..17
```

#### entry-00015

```sh
/usr/libexec/installed-tests/graphene-1.0/triangle
```

Exit: 0.

```text
# graphene_triangle_t
# initializes from points
ok 1 - triangle.a to match first point
ok 2 - triangle.b to match second point
ok 3 - triangle.c to match third point
ok 4 - a unit triangle to have an area of 2
ok 5 - triangle.a to be 0 when initialized to NULL
ok 6 - triangle.b to be 0 when initialized to NULL
ok 7 - triangle.c to be 0 when initialized to NULL
ok 8 - degenerate triangle to have an area of zero
# initializes from vectors
ok 9 - triangle.a to match first vector
ok 10 - triangle.b to match second vector
ok 11 - triangle.c to match third vector
ok 12 - a unit triangle to have an area of 2
ok 13 - triangle.a to be 0 when initialized to NULL
ok 14 - triangle.b to be 0 when initialized to NULL
ok 15 - triangle.c to be 0 when initialized to NULL
ok 16 - degenerate triangle to have an area of zero
# initialized from float arrays
ok 17 - triangle.a to match first vector
ok 18 - triangle.b to match second vector
ok 19 - triangle.c to match third vector
ok 20 - a unit triangle to have an area of 2
# contains points
ok 21 - triangle contains (0, 0, 0)
ok 22 - triangle does not contain (1, 1, 1)
ok 23 - triangle contains its midpoint
# defines planes
ok 24 - degenerate triangle point A sits on the triangle's plane
ok 25 - degenerate triangle point B sits on the triangle's plane
ok 26 - degenerate triangle point C sits on the triangle's plane
ok 27 - degenerate triangle normal is zero vector
ok 28 - degenerate triangle normal is equal to the plane normal
ok 29 - unit triangle point A sits on the triangle's plane
ok 30 - unit triangle point B sits on the triangle's plane
ok 31 - unit triangle point C sits on the triangle's plane
ok 32 - unit triangle normal is equal to the plane normal
ok 33 - triangle point A sits on the triangle's plane
ok 34 - triangle point B sits on the triangle's plane
ok 35 - triangle point C sits on the triangle's plane
ok 36 - triangle normal is equal to the plane normal
# defines barycoords
ok 37 - barycoords for unit triangle point A to exist
ok 38 - barycoords for unit triangle point A to be (0, 0)
ok 39 - barycoords for unit triangle point B to exist
ok 40 - barycoords for unit triangle point B to be (0, 1)
ok 41 - barycoords for unit triangle point C to exist
ok 42 - barycoords for unit triangle point C to be (1, 0)
ok 43 - barycoords for inside point (0.5, 0, 0) to exists
ok 44 - barycoords for inside point (0.5, 0, 0) to be (0, 0.5)
ok 45 - barycoords for inside point (0.5, 0.5, 0) to exists
ok 46 - barycoords for inside point (0.5, 0.5, 0) to be (0.5, 0)
ok 47 - barycoords for inside point (1, 0.5, 0) to exists
ok 48 - barycoords for inside point (1, 0.5, 0) to be (0.5, 0.5)
ok 49 - barycoords for outside point (2, 1, 0) to exists
ok 50 - barycoords for outside point (2, 1, 0) to be (1, 1)
ok 51 - barycoords for outside point (-1, 0, 0) to exists
ok 52 - barycoords for outside point (-1, 0, 0) to be (0, -1)
ok 53 - barycoords for point outside triangle plane to exist
ok 54 - barycoords for point outside triangle plane to be (0, 0)
# defines areas
ok 55 - area of unit triangle constructed counterclockwise to be 0.5
ok 56 - area of unit triangle constructed clockwise to be 0.5
1..56
```

#### entry-00016

```sh
/usr/libexec/installed-tests/graphene-1.0/vec2
```

Exit: 0.

```text
# graphene_vec2_t
# has constant vectors
ok 1 - zero() vec2 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - length(zero()) to be 0
ok 6 - one() to not return null
ok 7 - one() to return the same pointer
ok 8 - one().x to be 1
ok 9 - one().y to be 1
ok 10 - x_axis() to not return null
ok 11 - x_axis() to return the same pointer
ok 12 - x_axis().x to be 1
ok 13 - y_axis() to not return null
ok 14 - y_axis() to return the same pointer
ok 15 - y_axis().y to be 1
# initializes channels
ok 16 - init() to initialize x component
ok 17 - init() to initialize y component
ok 18 - init_from_vec2() to initialize x component
ok 19 - init_from_vec2() to initialize y component
ok 20 - init_from_float() to initialize x component
ok 21 - init_from_float() to initialize y component
ok 22 - roundtrip between init_from_float() and to_float()
# can add
ok 23 - add() to subtract each component
# can subtract
ok 24 - sub() to subtract each component
# can multiply
ok 25 - mul() to multiply each component
# can divide
ok 26 - divide() to divide each component
# can compute the dot product
ok 27 - dot() to compute the dot product of all component
# can scale
ok 28 - scale() to scale every component
# can negate
ok 29 - negate() to flip the sign on every component
# can compute the length
ok 30 - length() to be the square distance on all components
# can normalize
ok 31 - normalize() to scale components with the inverse of the length
# can compare
ok 32 - min() to return the minimum value in each channel
ok 33 - max() to return the maximum value in each channel
# can check for equality
ok 34 - a vector to be equal to itself
ok 35 - a vector not to be equal to null
ok 36 - null not to be equal to a vector
ok 37 - two different vectors to not be equal
1..37
```

#### entry-00017

```sh
/usr/libexec/installed-tests/graphene-1.0/vec3
```

Exit: 0.

```text
# graphene_vec3_t
# has constant vectors
ok 1 - zero() vec3 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - length(zero()) to be 0
ok 7 - one() to not return null
ok 8 - one() to return the same pointer
ok 9 - one().x to be 1
ok 10 - one().y to be 1
ok 11 - one().z to be 1
ok 12 - x_axis() to not return null
ok 13 - x_axis() to return the same pointer
ok 14 - x_axis().x to be 1
ok 15 - y_axis() to not return null
ok 16 - y_axis() to return the same pointer
ok 17 - y_axis().y to be 1
ok 18 - z_axis() to not return null
ok 19 - z_axis() to return the same pointer
ok 20 - z_axis().z to be 1
# initializes channels
ok 21 - init() to initialize x component
ok 22 - init() to initialize y component
ok 23 - init() to initialize z component
ok 24 - init_from_vec3() to initialize x component
ok 25 - init_from_vec3() to initialize y component
ok 26 - init_from_vec3() to initialize z component
ok 27 - init_from_float() to initialize x component
ok 28 - init_from_float() to initialize y component
ok 29 - init_from_float() to initialize z component
ok 30 - roundtrip between init_from_float() and to_float()
# can add
ok 31 - add() to subtract each component
# can subtract
ok 32 - sub() to subtract each component
# can multiply
ok 33 - mul() to multiply each component
# can divide
ok 34 - divide() to divide each component
# can compute the dot product
ok 35 - dot() to compute the dot product of all component
# can compute the cross product
ok 36 - cross() to compute the cross product of all component
# can scale
ok 37 - scale() to scale every component
# can negate
ok 38 - negate() to flip the sign on every component
# can compute the length
ok 39 - length() to be the square distance on all components
# can normalize
ok 40 - normalize() to scale components with the inverse of the length
# can compare
ok 41 - min() to return the minimum value in each channel
ok 42 - max() to return the maximum value in each channel
# can convert to other vector types
ok 43 - get_xy() to use the first two components
ok 44 - get_xy0() to use the first two components, and set the third to 0
ok 45 - get_xyz0() to use all three components, and set the fourth to 0
ok 46 - get_xyz1() to use all three components, and set the fourth to 1
ok 47 - get_xyzw() to use all three components, and set the fourth to the w argument
# can check for equality
ok 48 - a vector to be equal to itself
ok 49 - a vector not to be equal to null
ok 50 - null not to be equal to a vector
ok 51 - two different vectors to not be equal
1..51
```

#### entry-00018

```sh
/usr/libexec/installed-tests/graphene-1.0/vec4
```

Exit: 0.

```text
# graphene_vec4_t
# has constant vectors
ok 1 - zero() vec4 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - zero().w to be 0
ok 7 - length(zero()) to be 0
ok 8 - one() to not return null
ok 9 - one() to return the same pointer
ok 10 - one().x to be 1
ok 11 - one().y to be 1
ok 12 - one().z to be 1
ok 13 - one().w to be 1
ok 14 - x_axis() to not return null
ok 15 - x_axis() to return the same pointer
ok 16 - x_axis().x to be 1
ok 17 - y_axis() to not return null
ok 18 - y_axis() to return the same pointer
ok 19 - y_axis().y to be 1
ok 20 - z_axis() to not return null
ok 21 - z_axis() to return the same pointer
ok 22 - z_axis().z to be 1
… 7 output lines omitted here; the complete original log is linked below …
ok 29 - init() to initialize w component
ok 30 - init_from_vec4() to initialize x component
ok 31 - init_from_vec4() to initialize y component
ok 32 - init_from_vec4() to initialize z component
ok 33 - init_from_vec4() to initialize w component
ok 34 - init_from_vec3() to initialize x component
ok 35 - init_from_vec3() to initialize y component
ok 36 - init_from_vec3() to initialize z component
ok 37 - init_from_vec3() to initialize w component
ok 38 - init_from_vec2() to initialize x component
ok 39 - init_from_vec2() to initialize y component
ok 40 - init_from_vec2() to initialize z component
ok 41 - init_from_vec4() to initialize w component
ok 42 - init_from_float() to initialize x component
ok 43 - init_from_float() to initialize y component
ok 44 - init_from_float() to initialize z component
ok 45 - init_from_float() to initialize w component
ok 46 - roundtrip between init_from_float() and to_float()
# can add
ok 47 - add() to subtract each component
# can subtract
ok 48 - sub() to subtract each component
# can multiply
ok 49 - mul() to multiply each component
# can divide
ok 50 - divide() to divide each component
# can compute the dot product
ok 51 - dot() to compute the dot product of all component
# can scale
ok 52 - scale() to scale every component
# can negate
ok 53 - negate() to flip the sign on every component
# can compute the length
ok 54 - length() to be the square distance on all components
# can normalize
ok 55 - normalize() to scale components with the inverse of the length
# can compare
ok 56 - min() to return the minimum value in each channel
ok 57 - max() to return the maximum value in each channel
# can convert to other vector types
ok 58 - get_xy() to return the first two channels of a vec4
ok 59 - get_xyz() to return the first three channels of a vec4
# can check for equality
ok 60 - a vector to be equal to itself
ok 61 - a vector not to be equal to null
ok 62 - null not to be equal to a vector
ok 63 - two different vectors to not be equal
1..63
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/graphene/x86_64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/graphene-1.0/box.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/box
```

Exit: 0.

**Output:**

```text
# graphene_box_t
# initializes min/max points
ok 1 - init() does not return null
ok 2 - get_min() to be zero
ok 3 - get_max() to be one
ok 4 - init(null, null) to be zero-sized
ok 5 - init_from_vec3(zero, one).min() maps to point3d(zero)
ok 6 - init_from_vec3(zero, one).max() maps to point3d(one)
ok 7 - init_from_vec3(null, null) is equal to box(zero)
# initializes from points
ok 8 - init_from_points() does not return null
ok 9 - init_from_points().min() is (0, 0, 0)
ok 10 - init_from_points().max() is (2, 2, 2)
ok 11 - init_from_points() with one point sets min() to the same point
ok 12 - init_from_points() with one point sets max() to the same point
ok 13 - init_from_points() with no points is an empty box
# initializes from vectors
ok 14 - init_from_vectors().min() is (0, 0, 0)
ok 15 - init_from_vectors().max() is (2, 2, 2)
ok 16 - init_from_vectors() with one point sets min() to the same point
ok 17 - init_from_vectors() with one point sets max() to the same point
ok 18 - init_from_vectors() with no points is an empty box
# has the correct sizes
ok 19 - box(zero) to have a size of zero
… 8 output lines omitted here; the complete original log is linked below …
ok 27 - box(empty).center() to be in (0, 0, 0)
# has equality
ok 28 - equal(null, null) to be true
ok 29 - equal(null, box) to be false
ok 30 - equal(box, null) to be false
ok 31 - equal(box, box) to be true
# computes unions
ok 32 - union(zero, zero) to be equal to zero
ok 33 - union(zero, one) to be equal to one
ok 34 - union(-1, 1) to be equal to (-1, 1)
# computes intersections
ok 35 - intersection(empty, zero) to be empty
ok 36 - intersection((-1, 1), (1, 1)) to be (1, 1)
ok 37 - intersection(inf, (1, 1)) to be (1, 1)
ok 38 - horizontally separated boxes don't intersect
ok 39 - vertically separated boxes don't intersect
ok 40 - depth separated boxes don't intersect
# expands by point
ok 41 - initial size to be zero
ok 42 - expand(zero) does not expand
ok 43 - expand(1) expands to 1
ok 44 - expand(-1) expands to 2
# expands by vector
ok 45 - initial size to be zero
ok 46 - expand(zero) does not expand
ok 47 - expand(1) expands to 1
ok 48 - expand(-1) expands to 2
# expands by scalar
ok 49 - initial size to be zero
ok 50 - expand(zero) does not expand
ok 51 - expand(1) expands to 2
# contains point
ok 52 - box to contain its center
ok 53 - box to contain its vertices [0]
ok 54 - box to contain its vertices [1]
ok 55 - box to contain its vertices [2]
ok 56 - box to contain its vertices [3]
ok 57 - box to contain its vertices [4]
ok 58 - box to contain its vertices [5]
ok 59 - box to contain its vertices [6]
ok 60 - box to contain its vertices [7]
ok 61 - box to not contain a point outside its volume
# contains box
ok 62 - box(1) to not contain box(-1)
ok 63 - box(-1, 1) to contain box(1)
ok 64 - infinite box to contain any box
ok 65 - empty box to not contain any box
1..65
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/euler.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/euler
```

Exit: 0.

**Output:**

```text
# graphene_euler_t
# initializes all components
ok 1 - graphene_euler_init() to set the x component
ok 2 - graphene_euler_init() to set the y component
ok 3 - graphene_euler_init() to set the z component
ok 4 - graphene_euler_to_vec3() to return a zero vector
# roundtrips between euler angles and quaternions
ok 5 - roundtrip: quaternion → euler → quaternion
ok 6 - roundtrip: quaternion → euler → quaternion
ok 7 - roundtrip: quaternion → euler → quaternion
# roundtrips between euler angles and matrices
ok 8 - roundtrip: matrix → euler → matrix
ok 9 - roundtrip: matrix → euler → matrix
ok 10 - roundtrip: matrix → euler → matrix
1..10
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/frustum.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/frustum
```

Exit: 0.

**Output:**

```text
# graphene_frustum_t
# initializes frustums from planes
ok 1 - init to use the given planes
# contains points in an orthographic frustum
ok 2 - (0, 0, 0) to be outside the frustum
ok 3 - (0, 0, -50) to be inside the frustum
ok 4 - (0, 0, -1.001) to be inside the frustum
ok 5 - (-1, -1, -1.001) to be inside the frustum
ok 6 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 7 - (1, 1, -1.001) to be inside the frustum
ok 8 - (1.1, 1.1, -1.001) to be outside the frustum
ok 9 - (0, 0, -100) to be inside the frustum
ok 10 - (-1, -1, -100) to be inside the frustum
ok 11 - (-1.1, -1.1, -100) to be outside the frustum
ok 12 - (1, 1, -100) to be inside the frustum
ok 13 - (1.1, 1.1, -100) to be outside the frustum
ok 14 - (0, 0, -101) to be outside the frustum
# contains points in a frustum matrix
ok 15 - (0, 0, 0) is to be outside the frustum
ok 16 - (0, 0, -50) to be inside the frustum
ok 17 - (0, 0, -1.001) to be inside the frustum
ok 18 - (-1, -1, -1.001) to be inside the frustum
ok 19 - (-1.1, -1.1, -1.001) to be outside the frustum
ok 20 - (1, 1, -1.001) to be inside the frustum
ok 21 - (1.1, 1.1, -1.001) to be outside the frustum
1..21
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/introspection.py.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/introspection.py
```

Exit: 0.

**Output:**

```text
/usr/lib64/python3.15/site-packages/gi/overrides/__init__.py:159: PyGIDeprecationWarning: GLib.unix_signal_add_full is deprecated; use GLibUnix.signal_add_full instead
  value = getattr(proxy, attr)
..
----------------------------------------------------------------------
Ran 2 tests in 0.164s

OK
1..1
ok 1 - <unittest.runner.TextTestResult run=2 errors=0 failures=0>
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/matrix.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/matrix
```

Exit: 0.

**Output:**

```text
# graphene_matrix_t
# can set and check identity
ok 1 - init_identity() to set an identity matrix
ok 2 - init_from_float() with an identity matrix to preserve the identity
ok 3 - init_from_vec4() with an identity matrix to preserve the identity
ok 4 - m.xx to be 1 on an identity matrix
ok 5 - m.yy to be 1 on an identity matrix
ok 6 - m.zz to be 1 on an identity matrix
ok 7 - m.ww to be 1 on an identity matrix
ok 8 - identity matrix to be all zeros except on the diagonal
ok 9 - transforming an identity matrix stops it from being an identity
# can check for equality and near equality
ok 10 - a matrix to be equal to itself
ok 11 - a matrix not to be equal to NULL
ok 12 - NULL not to be equal to a matrix
ok 13 - two identity matrices to be equal (fast version)
ok 14 - two identity matrices to be equal (full version)
ok 15 - scale(0.001) not to be equal to scale(0.002)
ok 16 - scale(0.001) to be within 0.01 of scale(0.002)
# can scale
ok 17 - scaling an identity and initializing a scale to result in the same matrix
ok 18 - scale factor on the X axis to be the same
ok 19 - scale factor on the Y axis to be the same
ok 20 - scale factor on the Z axis to be the same
… 19 output lines omitted here; the complete original log is linked below …
ok 34 - inverting a scale to return an identity
ok 35 - inverting a rotation to return an identity
ok 36 - inverting a translation to return an identity
# can interpolate
ok 37 - translate(100, 100, 100) is not a 2D transform
ok 38 - lerp(identity, translate(100, 100, 100), 0.0) = identity
ok 39 - lerp(identity, translate(100, 100, 100), 1.0) = translate(100, 100, 100)
ok 40 - lerp(identity, translate(100, 100, 100), 0.5) = translate(50, 50, 50)
# can interpolate a perspective transformation
ok 41 - lerp(perspective(200), perspective(800), 0.0) = perspective(200)
ok 42 - lerp(perspective(200), perspective(800), 1.0) = perspective(800)
ok 43 - lerp(perspective(200), perspective(800), 0.5) = perspective(400)
# can multiply itself
ok 44 - using the first operand as the result to be valid
ok 45 - using the second operand as the result to be valid
ok 46 - using the same operands as the result to be valid
# can be converted to an affine matrix
ok 47 - 2D matrices only change specific fields
# can set and check 2D identity
ok 48 - a 2D identity matrix to be a 2D matrix
ok 49 - a 2D identity matrix to be an identity matrix
ok 50 - A matrix initialized by init_from_2d() to be a 2D matrix
ok 51 - Not all 2D matrices to be identity matrices
# supports 2D transformations
ok 52 - scale(2, 2) translate(0.5, 0.5) to be a 2D transformation
ok 53 - scale(2, 2) translate(0.5, 0.5) to be [ 2 0 | 0 2 | .5 .5 ]
ok 54 - xx to be scale.x
ok 55 - yy to be scale.y
ok 56 - x0 to be translate.x
ok 57 - y0 to be translate.y
ok 58 - translate(50, 50), rotate(45deg), translate(-50,-50) to be a 2D transformation
ok 59 - perspective(500), rotateY(50deg) to not be a 2D transformation
# supports round-trips with affine matrices
ok 60 - roundtrip between init_from_2d and to_2d to result in the same matrix
# can interpolate 2D transformations
ok 61 - translating on the X and Y axis is a 2D transform
ok 62 - lerp(identity, translate(100, 100), 0.0) = identity
ok 63 - lerp(identity, translate(100, 100), 1.0) = translate(100, 100)
ok 64 - lerp(identity, translate(100, 100), 0.5) = translate(50, 50)
# can transform 2D bounds
ok 65 - identity to not transform the bounds
ok 66 - translate(100, 100, 0) to transform the origin of the bounds
ok 67 - translate(100, 100, 0) to not transform the size of the bounds
# can transform 3D points
ok 68 - mat(translation) × point(zero) = point(translation)
ok 69 - mat(translation) × point3d(zero) = point3d(translation)
ok 70 - mat(translation) × vec3(zero) = vec3(zero)
1..70
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/plane.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/plane
```

Exit: 0.

**Output:**

```text
# graphene_plane_t
# initializes with a normal and a constant
ok 1 - init to set normal field
ok 2 - init to set constant field
ok 3 - init with null normal defaults to X axis
# initializes with a normal and a point
ok 4 - plane normal is set
ok 5 - plane constant is set
# normalizes
ok 6 - plane normal to be the X axis
ok 7 - length of plane normal to be 1
ok 8 - plane constant to be 1
# handles positive distances
ok 9 - distance(4, 0, 0) to be 3
ok 10 - distance(1, 0, 0) to be 0
ok 11 - distance(4, 0, 0) to be -3 after negating
ok 12 - distance(1, 0, 0) to be 0 after negating
# handles negative distances
ok 13 - distance(4, 0, 0) to be 5
1..13
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/point.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/point
```

Exit: 0.

**Output:**

```text
# graphene_point_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init from vec2 to set the X coordinate
ok 6 - init from vec2 to set the Y coordinate
# provides a zero point
ok 7 - graphene_point_zero() to not return null
ok 8 - graphene_point_zero() to return the same pointer
ok 9 - graphene_point_zero() to return (0, 0)
# has exact equality
ok 10 - a point to be equal to itself
ok 11 - a point to not be equal to null
ok 12 - null to not be equal to a point
ok 13 - two points initialized to the same coordinates to be equal
ok 14 - two points initialized to different coordinates not to be equal
# has near equality
ok 15 - a point to be near itself
ok 16 - (0.1, 0.1) to be within 0.2 units from (0, 0)
ok 17 - (0.1, 0.1) to not be within 0.001 from (0, 0)
# computes distances
ok 18 - the distance of a point from itself to be zero
ok 19 - the distance between (0, 0) and (1, 1) to be sqrt(2)
ok 20 - the distance between (0, 0) and (1, 1) to be 1 on the X axis
ok 21 - the distance between (0, 0) and (1, 1) to be 1 on the Y axis
# interpolates between values
ok 22 - lerp(0, 1, 0.0) = 0
ok 23 - lerp(0, 1, 0.5) = 0.5
ok 24 - lerp(0, 1, 1.0) = 1
1..24
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/point3d.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/point3d
```

Exit: 0.

**Output:**

```text
# graphene_point3d_t
# allocates and initializes data
ok 1 - allocation to not fail
ok 2 - init_from_point to copy the source
ok 3 - init to set the X coordinate
ok 4 - init to set the Y coordinate
ok 5 - init to set the Z coordinate
ok 6 - init from vec3 to set the X coordinate
ok 7 - init from vec3 to set the Y coordinate
ok 8 - init from vec3 to set the Z coordinate
# provides a zero point
ok 9 - graphene_point3d_zero() to not return null
ok 10 - graphene_point3d_zero() to return the same pointer
ok 11 - graphene_point3d_zero() to return (0, 0, 0)
# has exact equality
ok 12 - a point to be equal to itself
ok 13 - a point to not be equal to null
ok 14 - null to not be equal to a point
ok 15 - two points initialized to the same coordinates to be equal
ok 16 - two points initialized to different coordinates not to be equal
# has near equality
ok 17 - a point to be near itself
ok 18 - (0.1, 0.1, 0.1) to be within 0.2 units from (0, 0, 0)
ok 19 - (0.1, 0.1, 0.1) to not be within 0.001 from (0, 0, 0)
# interpolates between values
ok 20 - lerp(0, 1, 0.0) = 0
ok 21 - lerp(0, 1, 0.5) = 0.5
ok 22 - lerp(0, 1, 1.0) = 1
# scales coordinates
ok 23 - scale(2) scales the X coordinate
ok 24 - scale(2) scales the Y coordinate
ok 25 - scale(2) scales the Z coordinate
ok 26 - scale(0.5) scales the X coordinate
ok 27 - scale(0.5) scales the Y coordinate
ok 28 - scale(0.5) scales the Z coordinate
# implements cross product
ok 29 - cross(a, b) matches both point3d and vec3
# implements dot product
ok 30 - dot(a, b) matches both point3d and vec3
# implements length
ok 31 - length is the square root of the sum components squared
# implements normalization
ok 32 - normalization to change the point
# allows normalizing within a viewport
ok 33 - original point and normalized point not to match
ok 34 - normalized X coordinate to be [-1, 1)
ok 35 - normalized Y coordinate to be [-1, 1)
ok 36 - normalized Z coordinate to be [-1, 1)
1..36
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/quad.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/quad
```

Exit: 0.

**Output:**

```text
# graphene_quad_t
# has bounds
ok 1 - converting rect corners into a quad yields the same bounds
ok 2 - converting a rect into a quad yields the same bounds
ok 3 - point[0] to be top left
ok 4 - point[1] to be top right
ok 5 - point[2] to be bottom right
ok 6 - point[3] to be bottom left
# can contain points
ok 7 - quad to contain p[0]
ok 8 - quad to contain p[1]
ok 9 - quad to contain p[2]
ok 10 - quad to contain p[3]
ok 11 - quad to contain (0.5, 0.5)
ok 12 - quad to not contain (10, 10)
1..12
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/quaternion.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/quaternion
```

Exit: 0.

**Output:**

```text
# graphene_quaternion_t
# initialize
ok 1 - identity to set (0, 0, 0, 1)
ok 2 - initialization sets all fields
ok 3 - initialization from quaternion makes a copy
# invert
ok 4 - inverting identity gives back an identity
ok 5 - inverting a quaternion flips the sign of the first three fields
# dot
ok 6 - dot(q, inv(q)) with q = (1, 1, 1, 1) to be -2
# equal
ok 7 - a quaternion to be equal to itself
ok 8 - a quaternion not to be equal to null
ok 9 - null not to be equal to a quaternion
ok 10 - two different quaternions not to be equal
ok 11 - a quaternion to be equal to its invert
# normalize
ok 12 - normalizing a quaternion is the same as normalizing the equivalent vec4
# converts to and from angles
ok 13 - roundtrip between init_from_angles and to_angles to yield the same yaw
ok 14 - roundtrip between init_from_angles and to_angles to yield the same pitch
ok 15 - roundtrip between init_from_angles and to_angles to yield the same roll
# converts to and from vec4
ok 16 - roundtrip between init_from_vec4 and to_vec4 to yield the same vector
# converts to and from matrix
ok 17 - initializing from an identity matrix yields an identity quaternion
ok 18 - initializing from a rotation matrix does not yield an identity quaternion
ok 19 - rotating a matrix with a quaternion yields the same quaternion
# converts to and from angle/axis
ok 20 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same angle
ok 21 - roundtrip init_from_angle_vec3 and to_angle_vec3 yields the same axis
# slerp
ok 22 - initial and final states are different
ok 23 - interpolated result is different from the initial state
ok 24 - interpolated result is different from the final state
1..24
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/ray.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/ray
```

Exit: 0.

**Output:**

```text
# graphene_ray_t
# can be initialized
ok 1 - initializing origin to null sets it to (0, 0, 0)
ok 2 - initializing direction to null uses a zero vector
# can compute the position of a point on the ray
ok 3 - querying a distance of 0 to return the origin
ok 4 - querying a negative distance to return a point behind the origin
ok 5 - querying a positive distance to return a point on the ray
# can compute the closest approach of a point from the ray
ok 6 - closest approach from (0, 0, 0) to be sqrt(3)
ok 7 - closest approach on the origin of the ray to be zero
ok 8 - closest approach from (0, 0, 50) to be sqrt(2)
# can compute the closest point to a point on the ray
ok 9 - closest point behind the origin is the origin
ok 10 - closest point in front of the ray to be on the ray
ok 11 - closest point on the ray to be the same point
# can be transformed
ok 12 - transforming a ray with an identity matrix does not change the ray
ok 13 - transforming a ray on the Z axis with a rotation on the Z axis does not change the ray
# can intersect triangles
ok 14 - no intersection if ray's direction is zero
ok 15 - intersection with backside faces
ok 16 - intersection without backside faces
ok 17 - intersection distance to be valid
# can intersect on axis
ok 18 - intersection kind should be NONE
ok 19 - intersection kind should still be NONE
ok 20 - intersection kind should be ENTER
ok 21 - intersection kind should still be ENTER
# can be used for picking
ok 22 - picking left of the box should not be in the box
ok 23 - picking right of the box should not be in the box
ok 24 - picking above the box should not be in the box
ok 25 - picking below the box should not be in the box
ok 26 - picking in the box should be a hit
1..26
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/rect.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/rect
```

Exit: 0.

**Output:**

```text
# graphene_rect_t
# initializes origin and size
ok 1 - init to initialize the origin
ok 2 - init to initialize the size
ok 3 - initializing from a rectangle creates an equivalent rectangle
ok 4 - GRAPHENE_RECT_INIT_ZERO initializes a degenerate rectangle
# normalizes origin and size
ok 5 - normalizing(10, 10, -10, -10) will put the origin in (0, 0)
ok 6 - normalizing(10, 10, -10, -10) will make the width positive
ok 7 - normalizing(10, 10, -10, -10) will make the height positive
ok 8 - equality to operate on normalized rectangles
# can check for equality
ok 9 - a rectangle to be equal it itself
ok 10 - a rectangle to not be equal to null
ok 11 - null to not be equal to a rectangle
ok 12 - two rectangles with different values to not be equal
# can check for contained points
ok 13 - a rectangle to contain its top left corner
ok 14 - a rectangle to contain its top right corner
ok 15 - a rectangle to contain its bottom right corner
ok 16 - a rectangle to contain its bottom left corner
ok 17 - a rectangle to contain its center
ok 18 - a rectangle to not contain a point outside its boundaries
ok 19 - a rectangle to not contain a point outside its boundaries (right)
… 14 output lines omitted here; the complete original log is linked below …
ok 31 - union to take the minimum normalize origin
ok 32 - union to take the maximum normalized size
ok 33 - union rectangle to contain original rectangle A
ok 34 - union rectangle to contain original rectangle B
# can compute the area
ok 35 - area to be width × height
# can offset origin and size
ok 36 - offset to move the origin
ok 37 - offset to keep the size
# can inset origin and size
ok 38 - inset(2, 2) to move the origin
ok 39 - inset(2, 2) to shrink the size
ok 40 - inset(2, -2) to move back the origin
ok 41 - inset(2, -2) to shrink the width
ok 42 - inset(2, -2) to expand the height
# can round to the nearest integer
ok 43 - round() area is larger than or equal to the original rectangle's area
ok 44 - round() may not contain the original rectangle
ok 45 - round_to_pixel() may not contain the original rectangle
ok 46 - rounding is stable
# can round the extents of a rectangle to the nearest integer
ok 47 - round_extents()'s result to contain top-left corner of the original rectangle
ok 48 - round_extents()'s result to contain top-right corner of the original rectangle
ok 49 - round_extents()'s result to contain bottom-left corner of the original rectangle
ok 50 - round_extents()'s result to contain bottom-right corner of the original rectangle
ok 51 - round_extents()'s result to contain the original rectangle
ok 52 - round_extents()'s rounding to be stable
# can expand
ok 53 - expanding behind the origin changes the origin
ok 54 - expanding behind the origin does not change the size
ok 55 - expanded rectangle contains original rectangle
ok 56 - expanding after the anti-origin does not change the origin
ok 57 - expanding after the anti-origin changes the size
ok 58 - expanded rectangle contains original rectangle
ok 59 - expanding half in/half out does not change the origin
ok 60 - expanding horizontally inside the rectangle to not change width
ok 61 - expanding vertically outside the rectangle to change the height
ok 62 - expanded rectangle contains original rectangle
# can interpolate
ok 63 - lerp(0) to produce the initial rectangle
ok 64 - lerp(1) to produce the final rectangle
ok 65 - lerp(0.25) to produce the expect rectangle
# can scale
ok 66 - Scaling by 1 does not change the rectangle
ok 67 - Scaling by (2, 5) preserves the origin sign but changes the size sign
ok 68 - Scaling by a fraction moves the origin and reduces the size
ok 69 - Scaling by (0, -10) moves the origin in (0, 0) and flips the negative sign of the size
1..69
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/simd.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/simd
```

Exit: 0.

**Output:**

```text
# graphene_simd4f_t
# can copy 4 components
ok 1 - dup_4f() to work with an array
ok 2 - dup_4f() to work with a structure
# can copy 3 components
ok 3 - dup_3f() to work with an array
ok 4 - dup_3f() to work with a structure
# can copy 2 components
ok 5 - dup_2f() to work with an array
ok 6 - dup_2f() to work with a structure
# can compare for equality
ok 7 - to be equal to itself
ok 8 - two vectors with the same values to be equal
ok 9 - two different vectors to be different
ok 10 - two different vectors to not be equal
# has less than ordering
ok 11 - a < b to be true if all components satisfy the order relation
ok 12 - a < b to be false if any component does not satify the order relation
# has less than or equal ordering
ok 13 - a ≤ b to be true if all components satisfy the order relation
ok 14 - a ≤ b to be false if any component does not satify the order relation
# has greater than or equal ordering
ok 15 - a ≤ b to be true if all components satisfy the order relation
ok 16 - a ≤ b to be false if any component does not satify the order relation
# has greater than ordering
ok 17 - a ≤ b to be true if all components satisfy the order relation
ok 18 - a ≤ b to be false if any component does not satify the order relation
# can compute the dot product
ok 19 - dot2() to compute the dot product of the first 2 components
ok 20 - dot3() to compute the dot product of the first 3 components
ok 21 - dot4() to compute the dot product of all four components
# can compute the minimum vector and scalar
ok 22 - min() to return the minimum of each component
ok 23 - min_val() to put the minimum value in the X component
# can compute the maximum vector and scalar
ok 24 - max() to return the maximum of each component
ok 25 - max_val() to put the maximum value in the X component
# can compute the reciprocal of vector
ok 26 - reciprocal() to return the reciprocal of the X component
ok 27 - reciprocal() to return the reciprocal of the Y component
ok 28 - reciprocal() to return the reciprocal of the Z component
ok 29 - reciprocal() to return the reciprocal of the W component
ok 30 - reciprocal() to return the approximate reciprocal of the X component
ok 31 - reciprocal() to return the approximate reciprocal of the Y component
ok 32 - reciprocal() to return the approximate reciprocal of the Z component
ok 33 - reciprocal() to return the approximate reciprocal of the W component
ok 34 - reciprocal() to return positive infinity in the X component
ok 35 - reciprocal() to return negative infinity in the Y component
1..35
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/size.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/size
```

Exit: 0.

**Output:**

```text
# graphene_size_t
# initializes components
ok 1 - graphene_size_init() does not return null
ok 2 - graphene_size_init() sets the width
ok 3 - graphene_size_init() sets the height
# has a valid zero size constant
ok 4 - graphene_size_zero() to not be null
ok 5 - graphene_size_zero().width is zero
ok 6 - graphene_size_zero().height is zero
ok 7 - graphene_size_zero() to return the same pointer
ok 8 - graphene_size_zero() to return its own pointer
ok 9 - graphene_size_zero() to match a zero size
# checks for null pointers in equal()
ok 10 - graphene_size_equal() works on the same pointer
ok 11 - graphene_size_equal() works when b is null
ok 12 - graphene_size_equal() works when a is null
# scales the size components
ok 13 - graphene_size_scale() changes the width
ok 14 - graphene_size_scale() changes the height
# interpolates size components
ok 15 - lerp(a, b, 0.0) = a
ok 16 - lerp(a, b, 0.5) = half
ok 17 - lerp(a, b, 1.0) = b
1..17
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/sphere.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/sphere
```

Exit: 0.

**Output:**

```text
# graphene_sphere_t
# initialize
ok 1 - alloc to not return null
ok 2 - unit sphere not to be empty
ok 3 - init to set the center
ok 4 - init to set the radius
ok 5 - null center to be the origin
# contains point
ok 6 - unit sphere to contain origin
ok 7 - unit sphere to contain x=1
ok 8 - unit sphere to contain y=-1
ok 9 - unit sphere to contain z=1
ok 10 - unit sphere to not contain (1, 1, 1)
# bounding box
ok 11 - bounding box for a unit sphere centered in (1, 1, 1) is (0, 2)
ok 12 - bounding box for degenerate sphere is degenerate box
# distance
ok 13 - distance of unit sphere from (0, 0, 0) is 0.7320
ok 14 - distance of unit sphere from (1, 1, 1) is -1
# translate
ok 15 - translating a unit sphere from (1, 1, 1) by -1 puts it at (0, 0, 0)
# empty
ok 16 - sphere with a radius of zero is empty
ok 17 - unit sphere is not empty
1..17
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/triangle.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/triangle
```

Exit: 0.

**Output:**

```text
# graphene_triangle_t
# initializes from points
ok 1 - triangle.a to match first point
ok 2 - triangle.b to match second point
ok 3 - triangle.c to match third point
ok 4 - a unit triangle to have an area of 2
ok 5 - triangle.a to be 0 when initialized to NULL
ok 6 - triangle.b to be 0 when initialized to NULL
ok 7 - triangle.c to be 0 when initialized to NULL
ok 8 - degenerate triangle to have an area of zero
# initializes from vectors
ok 9 - triangle.a to match first vector
ok 10 - triangle.b to match second vector
ok 11 - triangle.c to match third vector
ok 12 - a unit triangle to have an area of 2
ok 13 - triangle.a to be 0 when initialized to NULL
ok 14 - triangle.b to be 0 when initialized to NULL
ok 15 - triangle.c to be 0 when initialized to NULL
ok 16 - degenerate triangle to have an area of zero
# initialized from float arrays
ok 17 - triangle.a to match first vector
ok 18 - triangle.b to match second vector
ok 19 - triangle.c to match third vector
ok 20 - a unit triangle to have an area of 2
# contains points
ok 21 - triangle contains (0, 0, 0)
ok 22 - triangle does not contain (1, 1, 1)
ok 23 - triangle contains its midpoint
# defines planes
ok 24 - degenerate triangle point A sits on the triangle's plane
ok 25 - degenerate triangle point B sits on the triangle's plane
ok 26 - degenerate triangle point C sits on the triangle's plane
ok 27 - degenerate triangle normal is zero vector
ok 28 - degenerate triangle normal is equal to the plane normal
ok 29 - unit triangle point A sits on the triangle's plane
ok 30 - unit triangle point B sits on the triangle's plane
ok 31 - unit triangle point C sits on the triangle's plane
ok 32 - unit triangle normal is equal to the plane normal
ok 33 - triangle point A sits on the triangle's plane
ok 34 - triangle point B sits on the triangle's plane
ok 35 - triangle point C sits on the triangle's plane
ok 36 - triangle normal is equal to the plane normal
# defines barycoords
ok 37 - barycoords for unit triangle point A to exist
ok 38 - barycoords for unit triangle point A to be (0, 0)
ok 39 - barycoords for unit triangle point B to exist
ok 40 - barycoords for unit triangle point B to be (0, 1)
ok 41 - barycoords for unit triangle point C to exist
ok 42 - barycoords for unit triangle point C to be (1, 0)
ok 43 - barycoords for inside point (0.5, 0, 0) to exists
ok 44 - barycoords for inside point (0.5, 0, 0) to be (0, 0.5)
ok 45 - barycoords for inside point (0.5, 0.5, 0) to exists
ok 46 - barycoords for inside point (0.5, 0.5, 0) to be (0.5, 0)
ok 47 - barycoords for inside point (1, 0.5, 0) to exists
ok 48 - barycoords for inside point (1, 0.5, 0) to be (0.5, 0.5)
ok 49 - barycoords for outside point (2, 1, 0) to exists
ok 50 - barycoords for outside point (2, 1, 0) to be (1, 1)
ok 51 - barycoords for outside point (-1, 0, 0) to exists
ok 52 - barycoords for outside point (-1, 0, 0) to be (0, -1)
ok 53 - barycoords for point outside triangle plane to exist
ok 54 - barycoords for point outside triangle plane to be (0, 0)
# defines areas
ok 55 - area of unit triangle constructed counterclockwise to be 0.5
ok 56 - area of unit triangle constructed clockwise to be 0.5
1..56
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/vec2.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/vec2
```

Exit: 0.

**Output:**

```text
# graphene_vec2_t
# has constant vectors
ok 1 - zero() vec2 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - length(zero()) to be 0
ok 6 - one() to not return null
ok 7 - one() to return the same pointer
ok 8 - one().x to be 1
ok 9 - one().y to be 1
ok 10 - x_axis() to not return null
ok 11 - x_axis() to return the same pointer
ok 12 - x_axis().x to be 1
ok 13 - y_axis() to not return null
ok 14 - y_axis() to return the same pointer
ok 15 - y_axis().y to be 1
# initializes channels
ok 16 - init() to initialize x component
ok 17 - init() to initialize y component
ok 18 - init_from_vec2() to initialize x component
ok 19 - init_from_vec2() to initialize y component
ok 20 - init_from_float() to initialize x component
ok 21 - init_from_float() to initialize y component
ok 22 - roundtrip between init_from_float() and to_float()
# can add
ok 23 - add() to subtract each component
# can subtract
ok 24 - sub() to subtract each component
# can multiply
ok 25 - mul() to multiply each component
# can divide
ok 26 - divide() to divide each component
# can compute the dot product
ok 27 - dot() to compute the dot product of all component
# can scale
ok 28 - scale() to scale every component
# can negate
ok 29 - negate() to flip the sign on every component
# can compute the length
ok 30 - length() to be the square distance on all components
# can normalize
ok 31 - normalize() to scale components with the inverse of the length
# can compare
ok 32 - min() to return the minimum value in each channel
ok 33 - max() to return the maximum value in each channel
# can check for equality
ok 34 - a vector to be equal to itself
ok 35 - a vector not to be equal to null
ok 36 - null not to be equal to a vector
ok 37 - two different vectors to not be equal
1..37
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/vec3.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/vec3
```

Exit: 0.

**Output:**

```text
# graphene_vec3_t
# has constant vectors
ok 1 - zero() vec3 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - length(zero()) to be 0
ok 7 - one() to not return null
ok 8 - one() to return the same pointer
ok 9 - one().x to be 1
ok 10 - one().y to be 1
ok 11 - one().z to be 1
ok 12 - x_axis() to not return null
ok 13 - x_axis() to return the same pointer
ok 14 - x_axis().x to be 1
ok 15 - y_axis() to not return null
ok 16 - y_axis() to return the same pointer
ok 17 - y_axis().y to be 1
ok 18 - z_axis() to not return null
ok 19 - z_axis() to return the same pointer
ok 20 - z_axis().z to be 1
# initializes channels
ok 21 - init() to initialize x component
ok 22 - init() to initialize y component
ok 23 - init() to initialize z component
ok 24 - init_from_vec3() to initialize x component
ok 25 - init_from_vec3() to initialize y component
ok 26 - init_from_vec3() to initialize z component
ok 27 - init_from_float() to initialize x component
ok 28 - init_from_float() to initialize y component
ok 29 - init_from_float() to initialize z component
ok 30 - roundtrip between init_from_float() and to_float()
# can add
ok 31 - add() to subtract each component
# can subtract
ok 32 - sub() to subtract each component
# can multiply
ok 33 - mul() to multiply each component
# can divide
ok 34 - divide() to divide each component
# can compute the dot product
ok 35 - dot() to compute the dot product of all component
# can compute the cross product
ok 36 - cross() to compute the cross product of all component
# can scale
ok 37 - scale() to scale every component
# can negate
ok 38 - negate() to flip the sign on every component
# can compute the length
ok 39 - length() to be the square distance on all components
# can normalize
ok 40 - normalize() to scale components with the inverse of the length
# can compare
ok 41 - min() to return the minimum value in each channel
ok 42 - max() to return the maximum value in each channel
# can convert to other vector types
ok 43 - get_xy() to use the first two components
ok 44 - get_xy0() to use the first two components, and set the third to 0
ok 45 - get_xyz0() to use all three components, and set the fourth to 0
ok 46 - get_xyz1() to use all three components, and set the fourth to 1
ok 47 - get_xyzw() to use all three components, and set the fourth to the w argument
# can check for equality
ok 48 - a vector to be equal to itself
ok 49 - a vector not to be equal to null
ok 50 - null not to be equal to a vector
ok 51 - two different vectors to not be equal
1..51
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/graphene-1.0/vec4.test — Passed (exit 0)</summary>

Environment:

```json
{
  "MUTEST_OUTPUT": "tap"
}
```

**Command and arguments:**

```sh
/usr/libexec/installed-tests/graphene-1.0/vec4
```

Exit: 0.

**Output:**

```text
# graphene_vec4_t
# has constant vectors
ok 1 - zero() vec4 to not be null
ok 2 - zero() to return the same pointer
ok 3 - zero().x to be 0
ok 4 - zero().y to be 0
ok 5 - zero().z to be 0
ok 6 - zero().w to be 0
ok 7 - length(zero()) to be 0
ok 8 - one() to not return null
ok 9 - one() to return the same pointer
ok 10 - one().x to be 1
ok 11 - one().y to be 1
ok 12 - one().z to be 1
ok 13 - one().w to be 1
ok 14 - x_axis() to not return null
ok 15 - x_axis() to return the same pointer
ok 16 - x_axis().x to be 1
ok 17 - y_axis() to not return null
ok 18 - y_axis() to return the same pointer
ok 19 - y_axis().y to be 1
ok 20 - z_axis() to not return null
ok 21 - z_axis() to return the same pointer
ok 22 - z_axis().z to be 1
… 7 output lines omitted here; the complete original log is linked below …
ok 29 - init() to initialize w component
ok 30 - init_from_vec4() to initialize x component
ok 31 - init_from_vec4() to initialize y component
ok 32 - init_from_vec4() to initialize z component
ok 33 - init_from_vec4() to initialize w component
ok 34 - init_from_vec3() to initialize x component
ok 35 - init_from_vec3() to initialize y component
ok 36 - init_from_vec3() to initialize z component
ok 37 - init_from_vec3() to initialize w component
ok 38 - init_from_vec2() to initialize x component
ok 39 - init_from_vec2() to initialize y component
ok 40 - init_from_vec2() to initialize z component
ok 41 - init_from_vec4() to initialize w component
ok 42 - init_from_float() to initialize x component
ok 43 - init_from_float() to initialize y component
ok 44 - init_from_float() to initialize z component
ok 45 - init_from_float() to initialize w component
ok 46 - roundtrip between init_from_float() and to_float()
# can add
ok 47 - add() to subtract each component
# can subtract
ok 48 - sub() to subtract each component
# can multiply
ok 49 - mul() to multiply each component
# can divide
ok 50 - divide() to divide each component
# can compute the dot product
ok 51 - dot() to compute the dot product of all component
# can scale
ok 52 - scale() to scale every component
# can negate
ok 53 - negate() to flip the sign on every component
# can compute the length
ok 54 - length() to be the square distance on all components
# can normalize
ok 55 - normalize() to scale components with the inverse of the length
# can compare
ok 56 - min() to return the minimum value in each channel
ok 57 - max() to return the maximum value in each channel
# can convert to other vector types
ok 58 - get_xy() to return the first two channels of a vec4
ok 59 - get_xyz() to return the first three channels of a vec4
# can check for equality
ok 60 - a vector to be equal to itself
ok 61 - a vector not to be equal to null
ok 62 - null not to be equal to a vector
ok 63 - two different vectors to not be equal
1..63
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

