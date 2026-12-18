# glib-networking — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 3 | 3 | 0 |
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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.9 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package          Arch   Version                        Repository        Size
Installing:
 glib-networking x86_64 0:2.80.1-3.1.nor.it20261201off @commandline 232.3 KiB
Installing dependencies:
 duktape         x86_64 0:2.7.0-6.3.or                 Base         564.8 KiB
 libproxy        x86_64 0:0.5.12-7.26.or               Base         109.5 KiB

Transaction Summary:
 Installing:         3 packages

Total size of inbound packages is 305 KiB. Need to download 210 KiB.
After this operation, 907 KiB extra will be used (install 907 KiB, remove 0 B).
[1/2] libproxy-0:0.5.12-7.26.or.x86_64  100% | 114.1 KiB/s |  44.6 KiB |  00m00s
[2/2] duktape-0:2.7.0-6.3.or.x86_64     100% | 315.1 KiB/s | 165.7 KiB |  00m01s
--------------------------------------------------------------------------------
[2/2] Total                             100% | 332.3 KiB/s | 210.3 KiB |  00m01s
Running transaction
[1/5] Verify package files              100% | 750.0   B/s |   3.0   B |  00m00s
[2/5] Prepare transaction               100% | 111.0   B/s |   3.0   B |  00m00s
[3/5] Installing duktape-0:2.7.0-6.3.or 100% |  15.0 MiB/s | 566.7 KiB |  00m00s
[4/5] Installing libproxy-0:0.5.12-7.26 100% |   3.9 MiB/s | 112.3 KiB |  00m00s
[5/5] Installing glib-networking-0:2.80 100% | 649.9 KiB/s | 235.3 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
```

Exit: 0.

```text
glib-networking-2.80.1-3.1.nor.it20261201off.x86_64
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
… 12 output lines omitted here; the complete original log is linked below …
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
duktape 0:2.7.0-6.3.or.x86_64
libproxy 0:0.5.12-7.26.or.x86_64
glib-networking 0:2.80.1-3.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/glib-networking/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/glib-networking-2.80.1-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.9 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package          Arch   Version                       Repository        Size
Installing:
 glib-networking x86_64 0:2.80.1-3.1.nor.it20261201on @commandline 601.6 KiB
Installing dependencies:
 duktape         x86_64 0:2.7.0-6.3.or                Base         564.8 KiB
 libproxy        x86_64 0:0.5.12-7.26.or              Base         109.5 KiB

Transaction Summary:
 Installing:         3 packages

Total size of inbound packages is 440 KiB. Need to download 210 KiB.
After this operation, 1 MiB extra will be used (install 1 MiB, remove 0 B).
[1/2] libproxy-0:0.5.12-7.26.or.x86_64  100% | 268.8 KiB/s |  44.6 KiB |  00m00s
[2/2] duktape-0:2.7.0-6.3.or.x86_64     100% | 778.1 KiB/s | 165.7 KiB |  00m00s
--------------------------------------------------------------------------------
[2/2] Total                             100% | 665.6 KiB/s | 210.3 KiB |  00m00s
Running transaction
[1/5] Verify package files              100% | 600.0   B/s |   3.0   B |  00m00s
[2/5] Prepare transaction               100% |  93.0   B/s |   3.0   B |  00m00s
[3/5] Installing duktape-0:2.7.0-6.3.or 100% |  13.5 MiB/s | 566.7 KiB |  00m00s
[4/5] Installing libproxy-0:0.5.12-7.26 100% |   4.2 MiB/s | 112.3 KiB |  00m00s
[5/5] Installing glib-networking-0:2.80 100% |   1.3 MiB/s | 620.6 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' glib-networking
```

Exit: 0.

```text
glib-networking-2.80.1-3.1.nor.it20261201on.x86_64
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
… 12 output lines omitted here; the complete original log is linked below …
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
duktape 0:2.7.0-6.3.or.x86_64
libproxy 0:0.5.12-7.26.or.x86_64
glib-networking 0:2.80.1-3.1.nor.it20261201on.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/glib-networking/certificate-gnutls /usr/libexec/installed-tests/glib-networking/connection-gnutls /usr/libexec/installed-tests/glib-networking/environment-libproxy /usr/libexec/installed-tests/glib-networking/file-database-gnutls /usr/libexec/installed-tests/glib-networking/files/ca-alternative.pem /usr/libexec/installed-tests/glib-networking/files/ca-key.pem /usr/libexec/installed-tests/glib-networking/files/ca-ocsp.pem /usr/libexec/installed-tests/glib-networking/files/ca-roots-bad.pem /usr/libexec/installed-tests/glib-networking/files/ca-roots.pem /usr/libexec/installed-tests/glib-networking/files/ca-verisign-sha1.pem /usr/libexec/installed-tests/glib-networking/files/ca.pem /usr/libexec/installed-tests/glib-networking/files/chain-with-verisign-md2.pem /usr/libexec/installed-tests/glib-networking/files/chain.pem /usr/libexec/installed-tests/glib-networking/files/client-and-key-fullchain.pem /usr/libexec/installed-tests/glib-networking/files/client-and-key-password-enckey.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key-password.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key.pem /usr/libexec/installed-tests/glib-networking/files/client-csr.pem /usr/libexec/installed-tests/glib-networking/files/client-future.pem /usr/libexec/installed-tests/glib-networking/files/client-key.pem /usr/libexec/installed-tests/glib-networking/files/client-past.pem /usr/libexec/installed-tests/glib-networking/files/client.pem /usr/libexec/installed-tests/glib-networking/files/client2-and-key.pem /usr/libexec/installed-tests/glib-networking/files/client2-csr.pem /usr/libexec/installed-tests/glib-networking/files/client2-key.pem /usr/libexec/installed-tests/glib-networking/files/client2.pem /usr/libexec/installed-tests/glib-networking/files/create-files.sh /usr/libexec/installed-tests/glib-networking/files/garbage.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca-key.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca.pem /usr/libexec/installed-tests/glib-networking/files/non-ca.pem /usr/libexec/installed-tests/glib-networking/files/old-ca-key.pem /usr/libexec/installed-tests/glib-networking/files/old-ca.pem /usr/libexec/installed-tests/glib-networking/files/root-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate-key.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate.pem /usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.der /usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.pem /usr/libexec/installed-tests/glib-networking/files/server-key.der /usr/libexec/installed-tests/glib-networking/files/server-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-oscp-req.der /usr/libexec/installed-tests/glib-networking/files/server-self.pem /usr/libexec/installed-tests/glib-networking/files/server.csr.pem /usr/libexec/installed-tests/glib-networking/files/server.der /usr/libexec/installed-tests/glib-networking/files/server.pem /usr/libexec/installed-tests/glib-networking/files/ssl/ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/client.conf /usr/libexec/installed-tests/glib-networking/files/ssl/intermediate-ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/old-ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server-intermediate.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server-muststaple.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server.conf /usr/libexec/installed-tests/glib-networking/files/update-certificate-test.py /usr/libexec/installed-tests/glib-networking/files/update-chain-with-new-root.py /usr/libexec/installed-tests/glib-networking/files/update-test-database.py /usr/libexec/installed-tests/glib-networking/mock-pkcs11.so /usr/share/installed-tests/glib-networking/certificate-gnutls.test /usr/share/installed-tests/glib-networking/connection-gnutls.test /usr/share/installed-tests/glib-networking/environment-libproxy.test /usr/share/installed-tests/glib-networking/file-database-gnutls.test
```

Exit: 0.

```text
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
… 3 output lines omitted here; the complete original log is linked below …
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
```

#### rpm-verify

```sh
rpm -V glib-networking
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/gio/modules/libgiognutls.so'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/glib-networking/certificate-gnutls /usr/libexec/installed-tests/glib-networking/connection-gnutls /usr/libexec/installed-tests/glib-networking/environment-libproxy /usr/libexec/installed-tests/glib-networking/file-database-gnutls /usr/libexec/installed-tests/glib-networking/files/ca-alternative.pem /usr/libexec/installed-tests/glib-networking/files/ca-key.pem /usr/libexec/installed-tests/glib-networking/files/ca-ocsp.pem /usr/libexec/installed-tests/glib-networking/files/ca-roots-bad.pem /usr/libexec/installed-tests/glib-networking/files/ca-roots.pem /usr/libexec/installed-tests/glib-networking/files/ca-verisign-sha1.pem /usr/libexec/installed-tests/glib-networking/files/ca.pem /usr/libexec/installed-tests/glib-networking/files/chain-with-verisign-md2.pem /usr/libexec/installed-tests/glib-networking/files/chain.pem /usr/libexec/installed-tests/glib-networking/files/client-and-key-fullchain.pem /usr/libexec/installed-tests/glib-networking/files/client-and-key-password-enckey.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key-password.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key.p12 /usr/libexec/installed-tests/glib-networking/files/client-and-key.pem /usr/libexec/installed-tests/glib-networking/files/client-csr.pem /usr/libexec/installed-tests/glib-networking/files/client-future.pem /usr/libexec/installed-tests/glib-networking/files/client-key.pem /usr/libexec/installed-tests/glib-networking/files/client-past.pem /usr/libexec/installed-tests/glib-networking/files/client.pem /usr/libexec/installed-tests/glib-networking/files/client2-and-key.pem /usr/libexec/installed-tests/glib-networking/files/client2-csr.pem /usr/libexec/installed-tests/glib-networking/files/client2-key.pem /usr/libexec/installed-tests/glib-networking/files/client2.pem /usr/libexec/installed-tests/glib-networking/files/create-files.sh /usr/libexec/installed-tests/glib-networking/files/garbage.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca-key.pem /usr/libexec/installed-tests/glib-networking/files/intermediate-ca.pem /usr/libexec/installed-tests/glib-networking/files/non-ca.pem /usr/libexec/installed-tests/glib-networking/files/old-ca-key.pem /usr/libexec/installed-tests/glib-networking/files/old-ca.pem /usr/libexec/installed-tests/glib-networking/files/root-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate-key.pem /usr/libexec/installed-tests/glib-networking/files/server-intermediate.pem /usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.der /usr/libexec/installed-tests/glib-networking/files/server-key-pkcs8.pem /usr/libexec/installed-tests/glib-networking/files/server-key.der /usr/libexec/installed-tests/glib-networking/files/server-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-missing.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-ca.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-and-key.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-by-server.pem /usr/libexec/installed-tests/glib-networking/files/server-ocsp-required-csr.pem /usr/libexec/installed-tests/glib-networking/files/server-oscp-req.der /usr/libexec/installed-tests/glib-networking/files/server-self.pem /usr/libexec/installed-tests/glib-networking/files/server.csr.pem /usr/libexec/installed-tests/glib-networking/files/server.der /usr/libexec/installed-tests/glib-networking/files/server.pem /usr/libexec/installed-tests/glib-networking/files/ssl/ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/client.conf /usr/libexec/installed-tests/glib-networking/files/ssl/intermediate-ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/old-ca.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server-intermediate.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server-muststaple.conf /usr/libexec/installed-tests/glib-networking/files/ssl/server.conf /usr/libexec/installed-tests/glib-networking/files/update-certificate-test.py /usr/libexec/installed-tests/glib-networking/files/update-chain-with-new-root.py /usr/libexec/installed-tests/glib-networking/files/update-test-database.py /usr/libexec/installed-tests/glib-networking/mock-pkcs11.so /usr/share/installed-tests/glib-networking/certificate-gnutls.test /usr/share/installed-tests/glib-networking/connection-gnutls.test /usr/share/installed-tests/glib-networking/environment-libproxy.test /usr/share/installed-tests/glib-networking/file-database-gnutls.test
```

Exit: 0.

```text
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
… 3 output lines omitted here; the complete original log is linked below …
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
glib-networking
```

#### inventory-rpm-integrity

```sh
rpm -V glib-networking
```

Exit: 0.

```text

```

#### entry-00000

```sh
env /usr/libexec/installed-tests/glib-networking/certificate-gnutls
```

Exit: 0.

```text
TAP version 14
# random seed: R02S7bbd2929912a1a4587964ecc1a2bc77e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of tls tests
# Start of gnutls tests
# Start of certificate tests
ok 1 /tls/gnutls/certificate/create-pem
ok 2 /tls/gnutls/certificate/create-der
ok 3 /tls/gnutls/certificate/create-with-key-pem
ok 4 /tls/gnutls/certificate/create-with-key-der
ok 5 /tls/gnutls/certificate/create-with-issuer
ok 6 /tls/gnutls/certificate/create-with-garbage-input
ok 7 /tls/gnutls/certificate/private-key
ok 8 /tls/gnutls/certificate/pkcs11
ok 9 /tls/gnutls/certificate/private-key-pkcs11
ok 10 /tls/gnutls/certificate/create-chain
ok 11 /tls/gnutls/certificate/create-no-chain
ok 12 /tls/gnutls/certificate/create-list
ok 13 /tls/gnutls/certificate/create-list-bad
ok 14 /tls/gnutls/certificate/verify-good
ok 15 /tls/gnutls/certificate/verify-bad-identity
ok 16 /tls/gnutls/certificate/verify-bad-ca
ok 17 /tls/gnutls/certificate/verify-bad-before
ok 18 /tls/gnutls/certificate/verify-bad-expired
ok 19 /tls/gnutls/certificate/verify-bad-combo
ok 20 /tls/gnutls/certificate/is-same
ok 21 /tls/gnutls/certificate/not-valid-before
ok 22 /tls/gnutls/certificate/not-valid-after
ok 23 /tls/gnutls/certificate/subject-name
ok 24 /tls/gnutls/certificate/issuer-name
ok 25 /tls/gnutls/certificate/dns-names
ok 26 /tls/gnutls/certificate/ip-addresses
# Start of pkcs12 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 27 /tls/gnutls/certificate/pkcs12/basic
ok 28 /tls/gnutls/certificate/pkcs12/password
ok 29 /tls/gnutls/certificate/pkcs12/encrypted
# End of pkcs12 tests
# End of certificate tests
# End of gnutls tests
# End of tls tests
```

#### entry-00001

```sh
env /usr/libexec/installed-tests/glib-networking/connection-gnutls
```

Exit: 0.

```text
TAP version 14
# random seed: R02S060e8285406fe31cec1a88d454f35254
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..47
# Start of tls tests
# Start of gnutls tests
# Start of connection tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# pxbackend-DEBUG: px_config_sysconfig_set_config_file: Could not read file /etc/sysconfig/proxy
# pxbackend-DEBUG: Active config plugins:
# pxbackend-DEBUG:  - config-env
# pxbackend-DEBUG:  - config-xdp
# pxbackend-DEBUG:  - config-sysconfig
# GLib-GIO-DEBUG: Failed to initialize portal (GNetworkMonitorPortal) for gio-network-monitor: Not using portals
# GLib-GIO-DEBUG: Failed to initialize networkmanager (GNetworkMonitorNM) for gio-network-monitor: Could not connect: No such file or directory
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation netlink (GNetworkMonitorNetlink) for ‘gio-network-monitor’
# pxbackend-DEBUG: px_manager_constructed: Up and running
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation libproxy (GLibproxyResolver) for ‘gio-proxy-resolver’
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:37783 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 1 /tls/gnutls/connection/basic
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41661 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 2 /tls/gnutls/connection/verified
… 174 output lines omitted here; the complete original log is linked below …
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 37 /tls/gnutls/connection/session/resume_multiple_times
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 38 /tls/gnutls/connection/session/reuse_ten_minute_expiry
# End of session tests
# Start of alpn tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 39 /tls/gnutls/connection/alpn/match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41739 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 40 /tls/gnutls/connection/alpn/no-match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41019 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 41 /tls/gnutls/connection/alpn/client-only
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 42 /tls/gnutls/connection/alpn/server-only
# End of alpn tests
# Start of binding tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43485 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 43 /tls/gnutls/connection/binding/match-tls-unique # SKIP tls-unique is not supported
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45923 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 44 /tls/gnutls/connection/binding/match-tls-server-end-point
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33139 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 45 /tls/gnutls/connection/binding/match-tls-exporter
# End of binding tests
# Start of oscp tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45087 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 46 /tls/gnutls/connection/oscp/must-staple
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42915 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 47 /tls/gnutls/connection/oscp/must-staple-intermediate-certificate
# End of oscp tests
# End of connection tests
# End of gnutls tests
# End of tls tests
```

#### entry-00002

```sh
env GIO_PROXY_TEST_NAME=libproxy /usr/libexec/installed-tests/glib-networking/environment-libproxy
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sc10d92a6db5c0817510f199aa96be5dc
1..3
# Start of proxy tests
# Start of environment tests
ok 1 /proxy/environment/uri
ok 2 /proxy/environment/socks
ok 3 /proxy/environment/ignore
# End of environment tests
# End of proxy tests
```

#### entry-00003

```sh
env /usr/libexec/installed-tests/glib-networking/file-database-gnutls
```

Exit: 0.

```text
TAP version 14
# random seed: R02S70f712e595d2ccdf190f88091c243515
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of tls tests
# Start of gnutls tests
# Start of backend tests
ok 1 /tls/gnutls/backend/default-database-is-singleton
# End of backend tests
# Start of database tests
ok 2 /tls/gnutls/database/verify-good
ok 3 /tls/gnutls/database/verify-bad-identity
ok 4 /tls/gnutls/database/verify-bad-ca
ok 5 /tls/gnutls/database/verify-bad-before
ok 6 /tls/gnutls/database/verify-bad-expired
ok 7 /tls/gnutls/database/verify-bad-combo
ok 8 /tls/gnutls/database/verify-with-incorrect-root-in-chain
# End of database tests
# Start of file-database tests
ok 9 /tls/gnutls/file-database/anchors-property
ok 10 /tls/gnutls/file-database/lookup-certificates-issued-by
ok 11 /tls/gnutls/file-database/test-handle
ok 12 /tls/gnutls/file-database/test-handle-invalid
# End of file-database tests
# End of gnutls tests
# End of tls tests
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/glib-networking/x86_64-tests-on/manifest.json).

## tests ON — skipped, prerequisite-limited and failed entries

<details open>
<summary>/usr/share/installed-tests/glib-networking/connection-gnutls.test — Passed with upstream skips (exit 0)</summary>

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/glib-networking/connection-gnutls
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S060e8285406fe31cec1a88d454f35254
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..47
# Start of tls tests
# Start of gnutls tests
# Start of connection tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
# pxbackend-DEBUG: px_config_sysconfig_set_config_file: Could not read file /etc/sysconfig/proxy
# pxbackend-DEBUG: Active config plugins:
# pxbackend-DEBUG:  - config-env
# pxbackend-DEBUG:  - config-xdp
# pxbackend-DEBUG:  - config-sysconfig
# GLib-GIO-DEBUG: Failed to initialize portal (GNetworkMonitorPortal) for gio-network-monitor: Not using portals
# GLib-GIO-DEBUG: Failed to initialize networkmanager (GNetworkMonitorNM) for gio-network-monitor: Could not connect: No such file or directory
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation netlink (GNetworkMonitorNetlink) for ‘gio-network-monitor’
# pxbackend-DEBUG: px_manager_constructed: Up and running
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation libproxy (GLibproxyResolver) for ‘gio-proxy-resolver’
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:37783 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 1 /tls/gnutls/connection/basic
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41661 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 2 /tls/gnutls/connection/verified
… 174 output lines omitted here; the complete original log is linked below …
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42743 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 37 /tls/gnutls/connection/session/resume_multiple_times
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:38039 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 38 /tls/gnutls/connection/session/reuse_ten_minute_expiry
# End of session tests
# Start of alpn tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 39 /tls/gnutls/connection/alpn/match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41739 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 40 /tls/gnutls/connection/alpn/no-match
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:41019 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 41 /tls/gnutls/connection/alpn/client-only
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33135 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 42 /tls/gnutls/connection/alpn/server-only
# End of alpn tests
# Start of binding tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:43485 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 43 /tls/gnutls/connection/binding/match-tls-unique # SKIP tls-unique is not supported
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45923 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 44 /tls/gnutls/connection/binding/match-tls-server-end-point
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:33139 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 45 /tls/gnutls/connection/binding/match-tls-exporter
# End of binding tests
# Start of oscp tests
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:45087 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 46 /tls/gnutls/connection/oscp/must-staple
# pxbackend-DEBUG: px_manager_get_proxies_sync: url=none://127.0.0.1:42915 online=1
# pxbackend-DEBUG: px_manager_get_proxies_sync: Proxy[0] = direct://
ok 47 /tls/gnutls/connection/oscp/must-staple-intermediate-certificate
# End of oscp tests
# End of connection tests
# End of gnutls tests
# End of tls tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/glib-networking/certificate-gnutls.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/glib-networking/certificate-gnutls
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S7bbd2929912a1a4587964ecc1a2bc77e
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..29
# Start of tls tests
# Start of gnutls tests
# Start of certificate tests
ok 1 /tls/gnutls/certificate/create-pem
ok 2 /tls/gnutls/certificate/create-der
ok 3 /tls/gnutls/certificate/create-with-key-pem
ok 4 /tls/gnutls/certificate/create-with-key-der
ok 5 /tls/gnutls/certificate/create-with-issuer
ok 6 /tls/gnutls/certificate/create-with-garbage-input
ok 7 /tls/gnutls/certificate/private-key
ok 8 /tls/gnutls/certificate/pkcs11
ok 9 /tls/gnutls/certificate/private-key-pkcs11
ok 10 /tls/gnutls/certificate/create-chain
ok 11 /tls/gnutls/certificate/create-no-chain
ok 12 /tls/gnutls/certificate/create-list
ok 13 /tls/gnutls/certificate/create-list-bad
ok 14 /tls/gnutls/certificate/verify-good
ok 15 /tls/gnutls/certificate/verify-bad-identity
ok 16 /tls/gnutls/certificate/verify-bad-ca
ok 17 /tls/gnutls/certificate/verify-bad-before
ok 18 /tls/gnutls/certificate/verify-bad-expired
ok 19 /tls/gnutls/certificate/verify-bad-combo
ok 20 /tls/gnutls/certificate/is-same
ok 21 /tls/gnutls/certificate/not-valid-before
ok 22 /tls/gnutls/certificate/not-valid-after
ok 23 /tls/gnutls/certificate/subject-name
ok 24 /tls/gnutls/certificate/issuer-name
ok 25 /tls/gnutls/certificate/dns-names
ok 26 /tls/gnutls/certificate/ip-addresses
# Start of pkcs12 tests
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 27 /tls/gnutls/certificate/pkcs12/basic
ok 28 /tls/gnutls/certificate/pkcs12/password
ok 29 /tls/gnutls/certificate/pkcs12/encrypted
# End of pkcs12 tests
# End of certificate tests
# End of gnutls tests
# End of tls tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/glib-networking/environment-libproxy.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env GIO_PROXY_TEST_NAME=libproxy /usr/libexec/installed-tests/glib-networking/environment-libproxy
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sc10d92a6db5c0817510f199aa96be5dc
1..3
# Start of proxy tests
# Start of environment tests
ok 1 /proxy/environment/uri
ok 2 /proxy/environment/socks
ok 3 /proxy/environment/ignore
# End of environment tests
# End of proxy tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/glib-networking/file-database-gnutls.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
env /usr/libexec/installed-tests/glib-networking/file-database-gnutls
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S70f712e595d2ccdf190f88091c243515
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation gnutls (GTlsBackendGnutls) for ‘gio-tls-backend’
1..12
# Start of tls tests
# Start of gnutls tests
# Start of backend tests
ok 1 /tls/gnutls/backend/default-database-is-singleton
# End of backend tests
# Start of database tests
ok 2 /tls/gnutls/database/verify-good
ok 3 /tls/gnutls/database/verify-bad-identity
ok 4 /tls/gnutls/database/verify-bad-ca
ok 5 /tls/gnutls/database/verify-bad-before
ok 6 /tls/gnutls/database/verify-bad-expired
ok 7 /tls/gnutls/database/verify-bad-combo
ok 8 /tls/gnutls/database/verify-with-incorrect-root-in-chain
# End of database tests
# Start of file-database tests
ok 9 /tls/gnutls/file-database/anchors-property
ok 10 /tls/gnutls/file-database/lookup-certificates-issued-by
ok 11 /tls/gnutls/file-database/test-handle
ok 12 /tls/gnutls/file-database/test-handle-invalid
# End of file-database tests
# End of gnutls tests
# End of tls tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

