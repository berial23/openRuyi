# json-glib — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 14 | 14 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.5 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package    Arch   Version                        Repository        Size
Installing:
 json-glib x86_64 0:1.10.8-3.1.nor.it20261201off @commandline 239.9 KiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 105 KiB. Need to download 0 B.
After this operation, 240 KiB extra will be used (install 240 KiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |   1.0 KiB/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  41.0   B/s |   1.0   B |  00m00s
[3/3] Installing json-glib-0:1.10.8-3.1 100% |   1.1 MiB/s | 242.0 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
```

Exit: 0.

```text
json-glib-1.10.8-3.1.nor.it20261201off.x86_64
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
json-glib 0:1.10.8-3.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/json-glib/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/json-glib-1.10.8-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.6 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package    Arch   Version                       Repository        Size
Installing:
 json-glib x86_64 0:1.10.8-3.1.nor.it20261201on @commandline 559.9 KiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 180 KiB. Need to download 0 B.
After this operation, 560 KiB extra will be used (install 560 KiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |   1.0 KiB/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  35.0   B/s |   1.0   B |  00m00s
[3/3] Installing json-glib-0:1.10.8-3.1 100% |   2.8 MiB/s | 571.7 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' json-glib
```

Exit: 0.

```text
json-glib-1.10.8-3.1.nor.it20261201on.x86_64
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
json-glib 0:1.10.8-3.1.nor.it20261201on.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/json-glib-1.0/array /usr/libexec/installed-tests/json-glib-1.0/boxed /usr/libexec/installed-tests/json-glib-1.0/builder /usr/libexec/installed-tests/json-glib-1.0/generator /usr/libexec/installed-tests/json-glib-1.0/gvariant /usr/libexec/installed-tests/json-glib-1.0/invalid /usr/libexec/installed-tests/json-glib-1.0/invalid.json /usr/libexec/installed-tests/json-glib-1.0/node /usr/libexec/installed-tests/json-glib-1.0/object /usr/libexec/installed-tests/json-glib-1.0/parser /usr/libexec/installed-tests/json-glib-1.0/path /usr/libexec/installed-tests/json-glib-1.0/reader /usr/libexec/installed-tests/json-glib-1.0/serialize-complex /usr/libexec/installed-tests/json-glib-1.0/serialize-full /usr/libexec/installed-tests/json-glib-1.0/serialize-simple /usr/libexec/installed-tests/json-glib-1.0/skip-bom.json /usr/libexec/installed-tests/json-glib-1.0/stream-load.json /usr/share/installed-tests/json-glib-1.0/array.test /usr/share/installed-tests/json-glib-1.0/boxed.test /usr/share/installed-tests/json-glib-1.0/builder.test /usr/share/installed-tests/json-glib-1.0/generator.test /usr/share/installed-tests/json-glib-1.0/gvariant.test /usr/share/installed-tests/json-glib-1.0/invalid.test /usr/share/installed-tests/json-glib-1.0/node.test /usr/share/installed-tests/json-glib-1.0/object.test /usr/share/installed-tests/json-glib-1.0/parser.test /usr/share/installed-tests/json-glib-1.0/path.test /usr/share/installed-tests/json-glib-1.0/reader.test /usr/share/installed-tests/json-glib-1.0/serialize-complex.test /usr/share/installed-tests/json-glib-1.0/serialize-full.test /usr/share/installed-tests/json-glib-1.0/serialize-simple.test
```

Exit: 0.

```text
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
```

#### rpm-verify

```sh
rpm -V json-glib
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libjson-glib-1.0.so.0'"'"'); print("library load OK")'
```

Exit: 0.

```text
library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/libexec/installed-tests/json-glib-1.0/array /usr/libexec/installed-tests/json-glib-1.0/boxed /usr/libexec/installed-tests/json-glib-1.0/builder /usr/libexec/installed-tests/json-glib-1.0/generator /usr/libexec/installed-tests/json-glib-1.0/gvariant /usr/libexec/installed-tests/json-glib-1.0/invalid /usr/libexec/installed-tests/json-glib-1.0/invalid.json /usr/libexec/installed-tests/json-glib-1.0/node /usr/libexec/installed-tests/json-glib-1.0/object /usr/libexec/installed-tests/json-glib-1.0/parser /usr/libexec/installed-tests/json-glib-1.0/path /usr/libexec/installed-tests/json-glib-1.0/reader /usr/libexec/installed-tests/json-glib-1.0/serialize-complex /usr/libexec/installed-tests/json-glib-1.0/serialize-full /usr/libexec/installed-tests/json-glib-1.0/serialize-simple /usr/libexec/installed-tests/json-glib-1.0/skip-bom.json /usr/libexec/installed-tests/json-glib-1.0/stream-load.json /usr/share/installed-tests/json-glib-1.0/array.test /usr/share/installed-tests/json-glib-1.0/boxed.test /usr/share/installed-tests/json-glib-1.0/builder.test /usr/share/installed-tests/json-glib-1.0/generator.test /usr/share/installed-tests/json-glib-1.0/gvariant.test /usr/share/installed-tests/json-glib-1.0/invalid.test /usr/share/installed-tests/json-glib-1.0/node.test /usr/share/installed-tests/json-glib-1.0/object.test /usr/share/installed-tests/json-glib-1.0/parser.test /usr/share/installed-tests/json-glib-1.0/path.test /usr/share/installed-tests/json-glib-1.0/reader.test /usr/share/installed-tests/json-glib-1.0/serialize-complex.test /usr/share/installed-tests/json-glib-1.0/serialize-full.test /usr/share/installed-tests/json-glib-1.0/serialize-simple.test
```

Exit: 0.

```text
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
json-glib
```

#### inventory-rpm-integrity

```sh
rpm -V json-glib
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/libexec/installed-tests/json-glib-1.0/array
```

Exit: 0.

```text
TAP version 14
# random seed: R02Saa04c7198a9fcff7baf7b29fd5753d5e
1..4
# Start of array tests
ok 1 /array/empty-array
ok 2 /array/add-element
ok 3 /array/remove-element
ok 4 /array/foreach-element
# End of array tests
```

#### entry-00001

```sh
/usr/libexec/installed-tests/json-glib-1.0/boxed
```

Exit: 0.

```text
TAP version 14
# random seed: R02S82510bc75568c26facb13e1a163ec738
1..2
# Start of boxed tests
# Registering transform functions
# Serialize: { foo: 42, bar: true }
# TestObject: {
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   }
# }
ok 1 /boxed/serialize-property
# Deserialize: { foo: 42, bar: true }
ok 2 /boxed/deserialize-property
# End of boxed tests
```

#### entry-00002

```sh
/usr/libexec/installed-tests/json-glib-1.0/builder
```

Exit: 0.

```text
TAP version 14
# random seed: R02S13b8d32987f3d97ce5432bb918ed01c7
1..3
# Start of builder tests
# Builder complex: '{"depth1":[1,{"depth2":[3,[null,false],"after array"],"value2":true}],"object1":{},"value3":null,"value4":42,"":54}'
ok 1 /builder/complex
# Builder empty: '{"a":{}}'
ok 2 /builder/empty
ok 3 /builder/reset
# End of builder tests
```

#### entry-00003

```sh
/usr/libexec/installed-tests/json-glib-1.0/generator
```

Exit: 0.

```text
TAP version 14
# random seed: R02S6991d8e0aefbdd3d2a0c257c54a990df
1..17
# Start of generator tests
ok 1 /generator/empty-array
ok 2 /generator/empty-object
# checking simple array '[true,false,null,42,"foo"]' (expected: '[true,false,null,42,"foo"]')
ok 3 /generator/simple-array
ok 4 /generator/nested-array
# checking simple object '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}' (expected: '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}')
ok 5 /generator/simple-object
# checking nested object '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}' (expected: '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}')
ok 6 /generator/nested-object
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
ok 7 /generator/decimal-separator
ok 8 /generator/double-stays-double
# test_double_valid: value: '0.00' - string: '1e-08'
ok 9 /generator/double-valid
# checking pretty printing: []	expected: []
# checking pretty printing: {}	expected: {}
# checking pretty printing: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]	expected: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]
# checking pretty printing: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }	expected: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }
ok 10 /generator/pretty
# Start of string tests
ok 11 /generator/string/abc
ok 12 /generator/string/a\177xc
ok 13 /generator/string/a\033xc
ok 14 /generator/string/a\nxc
ok 15 /generator/string/a\\xc
ok 16 /generator/string/Barney B\303\244r
ok 17 /generator/string/a\001\037 z
# End of string tests
# End of generator tests
```

#### entry-00004

```sh
/usr/libexec/installed-tests/json-glib-1.0/gvariant
```

Exit: 0.

```text
TAP version 14
# random seed: R02S75f3a32deb095ddc02043ca2bdb9dd39
1..89
# Start of gvariant tests
# Start of to-json tests
# Serializing: '(true,)' (signature: '(b)')
ok 1 /gvariant/to-json/boolean
# Serializing: '(byte 0xff,)' (signature: '(y)')
ok 2 /gvariant/to-json/byte
# Serializing: '(int16 -12345,)' (signature: '(n)')
ok 3 /gvariant/to-json/int16
# Serializing: '(uint16 40001,)' (signature: '(q)')
ok 4 /gvariant/to-json/uint16
# Serializing: '(-7654321,)' (signature: '(i)')
ok 5 /gvariant/to-json/int32
# Serializing: '(uint32 12345678,)' (signature: '(u)')
ok 6 /gvariant/to-json/uint32
# Serializing: '(int64 -666999666999,)' (signature: '(x)')
ok 7 /gvariant/to-json/int64
# Serializing: '(uint64 1999999999999999,)' (signature: '(t)')
ok 8 /gvariant/to-json/uint64
# Serializing: '(handle 1,)' (signature: '(h)')
ok 9 /gvariant/to-json/handle
# Serializing: '(1.23,)' (signature: '(d)')
… 155 output lines omitted here; the complete original log is linked below …
# Start of array tests
# Deserializing: '[]' (signature: 'as')
ok 73 /gvariant/from-json/array/empty
# Deserializing: '[1,10,3,255]' (signature: 'ay')
ok 74 /gvariant/from-json/array/byte
# Deserializing: '["a","b","ab","ba"]' (signature: 'as')
ok 75 /gvariant/from-json/array/string
# Deserializing: '[true,1,"oops",-2,0.5]' (signature: 'av')
ok 76 /gvariant/from-json/array/variant
# Start of array tests
# Deserializing: '[[1,2],[3,4],[5,6]]' (signature: 'aai')
ok 77 /gvariant/from-json/array/array/int32
# End of array tests
# End of array tests
# Start of dictionary tests
# Deserializing: '{}' (signature: 'a{sv}')
ok 78 /gvariant/from-json/dictionary/empty
# Deserializing: '{"hello":"world"}' (signature: '{ss}')
ok 79 /gvariant/from-json/dictionary/single-entry
# Deserializing: '{"foo":1,"bar":2}' (signature: 'a{si}')
ok 80 /gvariant/from-json/dictionary/string-int32
# Deserializing: '{"str":"hi!","bool":true}' (signature: 'a{sv}')
ok 81 /gvariant/from-json/dictionary/string-variant
# Deserializing: '{"-5":"minus five","10":"ten"}' (signature: 'a{xv}')
ok 82 /gvariant/from-json/dictionary/int64-variant
# Deserializing: '{"999888777666":true,"0":false}' (signature: 'a{tb}')
ok 83 /gvariant/from-json/dictionary/uint64-boolean
# Deserializing: '{"true":1,"false":0}' (signature: 'a{by}')
ok 84 /gvariant/from-json/dictionary/boolean-variant
# Deserializing: '{"1.000000":"one point zero"}' (signature: 'a{ds}')
ok 85 /gvariant/from-json/dictionary/double-string
# End of dictionary tests
# Start of variant tests
# Deserializing: '["string within variant"]' (signature: '(v)')
ok 86 /gvariant/from-json/variant/string
# Deserializing: '{"foo":"bar","hi":1024}' (signature: 'v')
ok 87 /gvariant/from-json/variant/dictionary
# Start of maybe tests
# Deserializing: '[null]' (signature: '(v)')
ok 88 /gvariant/from-json/variant/maybe/null
# End of maybe tests
# Start of variant tests
# Deserializing: '["any","thing",0,-1]' (signature: 'v')
ok 89 /gvariant/from-json/variant/variant/array
# End of variant tests
# End of variant tests
# End of from-json tests
# End of gvariant tests
```

#### entry-00005

```sh
/usr/libexec/installed-tests/json-glib-1.0/invalid
```

Exit: 0.

```text
TAP version 14
# random seed: R02S4c46a7416510c791e19577715c79041d
1..29
# Start of invalid tests
# Start of json tests
# invalid data: 'rainbows'...
ok 1 /invalid/json/bareword-1
# invalid data: '[ unicorns ]'...
ok 2 /invalid/json/bareword-2
# invalid data: '{ "foo" : ponies }'...
ok 3 /invalid/json/bareword-3
# invalid data: '[ 3, 2, 1, lift_off ]'...
ok 4 /invalid/json/bareword-4
# invalid data: '{ foo : 42 }'...
ok 5 /invalid/json/bareword-5
# invalid data: '"st"ring"'...
ok 6 /invalid/json/bareword-6
# invalid data: '[ -false ]'...
# error: <data>:1:3: Parse error: scanner: non digit in constant
ok 7 /invalid/json/values-1
# invalid data: '["\uD800\uD800"]'...
# error: <data>:1:15: Parse error: scanner: malformed surrogate pair
ok 8 /invalid/json/values-2
# invalid data: '["\uDB00\uD800"]'...
… 12 output lines omitted here; the complete original log is linked below …
# error: <data>:1:5: Parse error: unexpected character `=', expected identifier
ok 13 /invalid/json/assignment-3
# invalid data: 'var blah = 42:'...
# error: <data>:1:14: Parse error: unexpected character `:', expected end of file
ok 14 /invalid/json/assignment-4
# invalid data: 'let foo = true;'...
# error: <data>:1:3: Parse error: unexpected identifier `let', expected value
ok 15 /invalid/json/assignment-5
# invalid data: '[ true, false'...
# error: <data>:1:13: Parse error: unexpected value `false', expected character `,'
ok 16 /invalid/json/array-1
# invalid data: '[ true }'...
# error: <data>:1:6: Parse error: unexpected value `true', expected character `,'
ok 17 /invalid/json/array-2
# invalid data: '[ "foo" : 42 ]'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `,'
ok 18 /invalid/json/array-3
# invalid data: '{ foo : 42 }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 19 /invalid/json/object-1
# invalid data: '{ 42 : "foo" }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 20 /invalid/json/object-2
# invalid data: '{ "foo", 42 }'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `:'
ok 21 /invalid/json/object-3
# invalid data: '{ "foo" : 42 ]'...
# error: <data>:1:12: Parse error: unexpected number `42', expected string constant
ok 22 /invalid/json/object-4
# invalid data: '{ "blah" }'...
# error: <data>:1:8: Parse error: unexpected string constant "blah", expected character `:'
ok 23 /invalid/json/object-5
# invalid data: '{ "a" : 0 "b" : 1 }'...
# error: <data>:1:9: Parse error: unexpected number `0', expected character `,'
ok 24 /invalid/json/object-6
# invalid data: '{ null: false }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 25 /invalid/json/object-7
# invalid data: '[ true false ]'...
ok 26 /invalid/json/missing-comma-1
# invalid data: '{ "foo" : 42 "bar": null }'...
ok 27 /invalid/json/missing-comma-2
# invalid data: '[ true, ]'...
ok 28 /invalid/json/trailing-comma-1
# invalid data: '{ "foo" : 42, }'...
ok 29 /invalid/json/trailing-comma-2
# End of json tests
# End of invalid tests
```

#### entry-00006

```sh
/usr/libexec/installed-tests/json-glib-1.0/node
```

Exit: 0.

```text
TAP version 14
# random seed: R02S11dd670075bf879afb15a09322c6da1d
1..28
# Start of nodes tests
ok 1 /nodes/gvalue
# Start of init tests
ok 2 /nodes/init/int
ok 3 /nodes/init/double
ok 4 /nodes/init/boolean
ok 5 /nodes/init/string
ok 6 /nodes/init/null
ok 7 /nodes/init/reinit
# End of init tests
# Start of copy tests
ok 8 /nodes/copy/null
ok 9 /nodes/copy/value
ok 10 /nodes/copy/object
# End of copy tests
# Start of get tests
ok 11 /nodes/get/int
ok 12 /nodes/get/double
# End of get tests
# Start of gvalue tests
# Autopromotion of int to int64
# Expecting an gint64, got a 'gint64'
# Autopromotion of float to double
# Expecting a gdouble, got a 'gdouble'
ok 13 /nodes/gvalue/autopromotion
# End of gvalue tests
# Start of seal tests
ok 14 /nodes/seal/int
ok 15 /nodes/seal/double
ok 16 /nodes/seal/boolean
ok 17 /nodes/seal/string
ok 18 /nodes/seal/null
ok 19 /nodes/seal/object
ok 20 /nodes/seal/array
# End of seal tests
# Start of immutable tests
ok 21 /nodes/immutable/int
ok 22 /nodes/immutable/double
ok 23 /nodes/immutable/boolean
ok 24 /nodes/immutable/string
ok 25 /nodes/immutable/object
ok 26 /nodes/immutable/array
ok 27 /nodes/immutable/value
ok 28 /nodes/immutable/parent
# End of immutable tests
# End of nodes tests
```

#### entry-00007

```sh
/usr/libexec/installed-tests/json-glib-1.0/object
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sdcf19edf4e76f75f421c54e59b3c0664
1..9
# Start of object tests
ok 1 /object/empty-object
ok 2 /object/add-member
ok 3 /object/set-member
ok 4 /object/get-member-default
ok 5 /object/remove-member
ok 6 /object/foreach-member
ok 7 /object/iter
ok 8 /object/ordered-iter
ok 9 /object/empty-member
# End of object tests
```

#### entry-00008

```sh
/usr/libexec/installed-tests/json-glib-1.0/parser
```

Exit: 0.

```text
TAP version 14
# random seed: R02S07497552884627d1d9d78799686f28a9
1..18
# Start of parser tests
ok 1 /parser/empty-string
# Checking root node type 'NULL'...
# Checking root node type 'Integer'...
# Checking root node type 'Boolean'...
# Checking root node type 'String'...
# Checking root node type 'Floating Point'...
# Checking root node type 'Integer'...
# Checking root node type 'Floating Point'...
ok 2 /parser/base-value
ok 3 /parser/empty-array
# Parsing: '[ true ]'
# checking element 0 is of the desired type gboolean...
# Parsing: '[ true, false, null ]'
# checking element 2 is of the desired type (null)...
# Parsing: '[ 1, 2, 3.14, "test" ]'
# checking element 3 is of the desired type gchararray...
ok 4 /parser/simple-array
ok 5 /parser/nested-array
ok 6 /parser/empty-object
# checking root node is an object...
… 6 output lines omitted here; the complete original log is linked below …
# checking object is of the desired size '2'...
# checking member 'baz' exists and is of the desired type '(null)'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member 'channel' exists and is of the desired type 'gchararray'...
# checking root node is an object...
# checking object is of the desired size '2'...
# checking member 'valign' exists and is of the desired type 'gdouble'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member '' exists and is of the desired type 'gchararray'...
ok 7 /parser/simple-object
# checking root node is an object...
# checking object is not empty...
# checking root node is an object...
# checking object is not empty...
ok 8 /parser/nested-object
# checking variable 'foo' is assigned...
# checking for a root of the desired type...
# checking variable 'bar' is assigned...
# checking for a root of the desired type...
# checking variable 'baz' is assigned...
# checking for a root of the desired type...
ok 9 /parser/assignment
# checking root node is an object...
# checking object is not empty...
# checking for object member 'test'...
# checking simple string equality...
# checking for valid UTF-8...
ok 10 /parser/unicode-escape
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 11 /parser/stream-sync
ok 12 /parser/stream-async
ok 13 /parser/multiple-roots
# extension: comment, data: { /* test */ }
# extension: single quotes, data: { 'foo': true }
ok 14 /parser/extensions
# data: 'foo'
# data: "\012"
# data: "\a"
# data: "\$"
ok 15 /parser/string-extensions
ok 16 /parser/mapped
# Start of mapped tests
ok 17 /parser/mapped/file-error
ok 18 /parser/mapped/json-error
# End of mapped tests
# End of parser tests
```

#### entry-00009

```sh
/usr/libexec/installed-tests/json-glib-1.0/path
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sf09d4ba0a1194db6cd9b74889df4b72c
1..32
# Start of path tests
# Start of expressions tests
# Start of valid tests
# * Title of the first book in the store, using objct notation. ('$.store.book[0].title')
ok 1 /path/expressions/valid/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']')
ok 2 /path/expressions/valid/2
# * All the authors from the every book. ('$.store.book[*].author')
ok 3 /path/expressions/valid/3
# * All the authors. ('$..author')
ok 4 /path/expressions/valid/4
# * Everything inside the store. ('$.store.*')
ok 5 /path/expressions/valid/5
# * All the prices in the store. ('$.store..price')
ok 6 /path/expressions/valid/6
# * The third book. ('$..book[2]')
ok 7 /path/expressions/valid/7
# * The last book. ('$..book[-1:]')
ok 8 /path/expressions/valid/8
# * The first two books. ('$..book[0,1]')
ok 9 /path/expressions/valid/9
… 29 output lines omitted here; the complete original log is linked below …
# - expected: ["Sayings of the Century"]
ok 21 /path/match/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']') =>
# - result:   ["Sayings of the Century"]
# - expected: ["Sayings of the Century"]
ok 22 /path/match/2
# * All the authors from the every book. ('$.store.book[*].author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 23 /path/match/3
# * All the authors. ('$..author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 24 /path/match/4
# * All the prices in the store. ('$.store..price') =>
# - result:   ["8.95","12.99","8.99","22.99","19.95"]
# - expected: ["8.95","12.99","8.99","22.99","19.95"]
ok 25 /path/match/5
# * The third book. ('$..book[2]') =>
# - result:   [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
# - expected: [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
ok 26 /path/match/6
# * The last book. ('$..book[-1:]') =>
# - result:   [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 27 /path/match/7
# * The first two books. ('$..book[0,1]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 28 /path/match/8
# * The first two books, using a slice. ('$..book[:2]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 29 /path/match/9
# * All the books. ('$['store']['book'][*]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 30 /path/match/10
# * All the members of the bicycle object. ('$.store.bicycle.*') =>
# - result:   ["red","19.95"]
# - expected: ["red","19.95"]
ok 31 /path/match/11
# * The root node. ('$') =>
# - result:   [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
# - expected: [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
ok 32 /path/match/12
# End of match tests
# End of path tests
```

#### entry-00010

```sh
/usr/libexec/installed-tests/json-glib-1.0/reader
```

Exit: 0.

```text
TAP version 14
# random seed: R02S8c306f5cc8ed93019f85758fdb2e7663
1..6
# Start of reader tests
ok 1 /reader/base-array
ok 2 /reader/base-object
ok 3 /reader/level
# Bug Reference: http://bugzilla.gnome.org/show_bug.cgi?id=758580
ok 4 /reader/null-value
ok 5 /reader/bom
ok 6 /reader/currrent-node
# End of reader tests
```

#### entry-00011

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sd28b30767c46d2e931427dbba8b8b8de
1..1
# Start of serialize tests
# TestObject: {
#   "foo" : 47,
#   "bar" : false,
#   "baz" : "Hello, World!",
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   },
#   "meh" : 0.5
# }
ok 1 /serialize/gobject-boxed
# End of serialize tests
```

#### entry-00012

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-full
```

Exit: 0.

```text
TAP version 14
# random seed: R02Sceb56851fca9274ff8764f2f569b1f9f
1..1
# Start of deserialize tests
# *** TestObject ***
#  foo: <true>
#  bar: <true>
#  baz: <true>
#  meh: <true>
ok 1 /deserialize/json-to-gobject
# End of deserialize tests
```

#### entry-00013

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple
```

Exit: 0.

```text
TAP version 14
# random seed: R02S89b6103a3f8b9812e954a6d07e37f71c
1..1
# Start of serialize tests
# TestObject: {
#   "bar" : true,
#   "baz" : "Test"
# }
ok 1 /serialize/gobject
# End of serialize tests
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/json-glib/x86_64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/array.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/array
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Saa04c7198a9fcff7baf7b29fd5753d5e
1..4
# Start of array tests
ok 1 /array/empty-array
ok 2 /array/add-element
ok 3 /array/remove-element
ok 4 /array/foreach-element
# End of array tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/boxed.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/boxed
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S82510bc75568c26facb13e1a163ec738
1..2
# Start of boxed tests
# Registering transform functions
# Serialize: { foo: 42, bar: true }
# TestObject: {
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   }
# }
ok 1 /boxed/serialize-property
# Deserialize: { foo: 42, bar: true }
ok 2 /boxed/deserialize-property
# End of boxed tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/builder.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/builder
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S13b8d32987f3d97ce5432bb918ed01c7
1..3
# Start of builder tests
# Builder complex: '{"depth1":[1,{"depth2":[3,[null,false],"after array"],"value2":true}],"object1":{},"value3":null,"value4":42,"":54}'
ok 1 /builder/complex
# Builder empty: '{"a":{}}'
ok 2 /builder/empty
ok 3 /builder/reset
# End of builder tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/generator.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/generator
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S6991d8e0aefbdd3d2a0c257c54a990df
1..17
# Start of generator tests
ok 1 /generator/empty-array
ok 2 /generator/empty-object
# checking simple array '[true,false,null,42,"foo"]' (expected: '[true,false,null,42,"foo"]')
ok 3 /generator/simple-array
ok 4 /generator/nested-array
# checking simple object '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}' (expected: '{"Bool1":true,"Bool2":false,"Null":null,"Int":42,"":54,"String":"foo"}')
ok 5 /generator/simple-object
# checking nested object '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}' (expected: '{"Image":{"Width":800,"Height":600,"Title":"View from 15th Floor","Thumbnail":{"Url":"http://www.example.com/image/481989943","Height":125,"Width":"100"},"IDs":[116,943,234,38793]}}')
ok 6 /generator/nested-object
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
# test_decimal_separator: value: '3.14' - string: '3.1400000000000001'
ok 7 /generator/decimal-separator
ok 8 /generator/double-stays-double
# test_double_valid: value: '0.00' - string: '1e-08'
ok 9 /generator/double-valid
# checking pretty printing: []	expected: []
# checking pretty printing: {}	expected: {}
# checking pretty printing: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]	expected: [
# 	true,
# 	false,
# 	null,
# 	"hello"
# ]
# checking pretty printing: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }	expected: {
# 	"foo" : 42,
# 	"bar" : true,
# 	"baz" : null
# }
ok 10 /generator/pretty
# Start of string tests
ok 11 /generator/string/abc
ok 12 /generator/string/a\177xc
ok 13 /generator/string/a\033xc
ok 14 /generator/string/a\nxc
ok 15 /generator/string/a\\xc
ok 16 /generator/string/Barney B\303\244r
ok 17 /generator/string/a\001\037 z
# End of string tests
# End of generator tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/gvariant.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/gvariant
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S75f3a32deb095ddc02043ca2bdb9dd39
1..89
# Start of gvariant tests
# Start of to-json tests
# Serializing: '(true,)' (signature: '(b)')
ok 1 /gvariant/to-json/boolean
# Serializing: '(byte 0xff,)' (signature: '(y)')
ok 2 /gvariant/to-json/byte
# Serializing: '(int16 -12345,)' (signature: '(n)')
ok 3 /gvariant/to-json/int16
# Serializing: '(uint16 40001,)' (signature: '(q)')
ok 4 /gvariant/to-json/uint16
# Serializing: '(-7654321,)' (signature: '(i)')
ok 5 /gvariant/to-json/int32
# Serializing: '(uint32 12345678,)' (signature: '(u)')
ok 6 /gvariant/to-json/uint32
# Serializing: '(int64 -666999666999,)' (signature: '(x)')
ok 7 /gvariant/to-json/int64
# Serializing: '(uint64 1999999999999999,)' (signature: '(t)')
ok 8 /gvariant/to-json/uint64
# Serializing: '(handle 1,)' (signature: '(h)')
ok 9 /gvariant/to-json/handle
# Serializing: '(1.23,)' (signature: '(d)')
… 155 output lines omitted here; the complete original log is linked below …
# Start of array tests
# Deserializing: '[]' (signature: 'as')
ok 73 /gvariant/from-json/array/empty
# Deserializing: '[1,10,3,255]' (signature: 'ay')
ok 74 /gvariant/from-json/array/byte
# Deserializing: '["a","b","ab","ba"]' (signature: 'as')
ok 75 /gvariant/from-json/array/string
# Deserializing: '[true,1,"oops",-2,0.5]' (signature: 'av')
ok 76 /gvariant/from-json/array/variant
# Start of array tests
# Deserializing: '[[1,2],[3,4],[5,6]]' (signature: 'aai')
ok 77 /gvariant/from-json/array/array/int32
# End of array tests
# End of array tests
# Start of dictionary tests
# Deserializing: '{}' (signature: 'a{sv}')
ok 78 /gvariant/from-json/dictionary/empty
# Deserializing: '{"hello":"world"}' (signature: '{ss}')
ok 79 /gvariant/from-json/dictionary/single-entry
# Deserializing: '{"foo":1,"bar":2}' (signature: 'a{si}')
ok 80 /gvariant/from-json/dictionary/string-int32
# Deserializing: '{"str":"hi!","bool":true}' (signature: 'a{sv}')
ok 81 /gvariant/from-json/dictionary/string-variant
# Deserializing: '{"-5":"minus five","10":"ten"}' (signature: 'a{xv}')
ok 82 /gvariant/from-json/dictionary/int64-variant
# Deserializing: '{"999888777666":true,"0":false}' (signature: 'a{tb}')
ok 83 /gvariant/from-json/dictionary/uint64-boolean
# Deserializing: '{"true":1,"false":0}' (signature: 'a{by}')
ok 84 /gvariant/from-json/dictionary/boolean-variant
# Deserializing: '{"1.000000":"one point zero"}' (signature: 'a{ds}')
ok 85 /gvariant/from-json/dictionary/double-string
# End of dictionary tests
# Start of variant tests
# Deserializing: '["string within variant"]' (signature: '(v)')
ok 86 /gvariant/from-json/variant/string
# Deserializing: '{"foo":"bar","hi":1024}' (signature: 'v')
ok 87 /gvariant/from-json/variant/dictionary
# Start of maybe tests
# Deserializing: '[null]' (signature: '(v)')
ok 88 /gvariant/from-json/variant/maybe/null
# End of maybe tests
# Start of variant tests
# Deserializing: '["any","thing",0,-1]' (signature: 'v')
ok 89 /gvariant/from-json/variant/variant/array
# End of variant tests
# End of variant tests
# End of from-json tests
# End of gvariant tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/invalid.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/invalid
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S4c46a7416510c791e19577715c79041d
1..29
# Start of invalid tests
# Start of json tests
# invalid data: 'rainbows'...
ok 1 /invalid/json/bareword-1
# invalid data: '[ unicorns ]'...
ok 2 /invalid/json/bareword-2
# invalid data: '{ "foo" : ponies }'...
ok 3 /invalid/json/bareword-3
# invalid data: '[ 3, 2, 1, lift_off ]'...
ok 4 /invalid/json/bareword-4
# invalid data: '{ foo : 42 }'...
ok 5 /invalid/json/bareword-5
# invalid data: '"st"ring"'...
ok 6 /invalid/json/bareword-6
# invalid data: '[ -false ]'...
# error: <data>:1:3: Parse error: scanner: non digit in constant
ok 7 /invalid/json/values-1
# invalid data: '["\uD800\uD800"]'...
# error: <data>:1:15: Parse error: scanner: malformed surrogate pair
ok 8 /invalid/json/values-2
# invalid data: '["\uDB00\uD800"]'...
… 12 output lines omitted here; the complete original log is linked below …
# error: <data>:1:5: Parse error: unexpected character `=', expected identifier
ok 13 /invalid/json/assignment-3
# invalid data: 'var blah = 42:'...
# error: <data>:1:14: Parse error: unexpected character `:', expected end of file
ok 14 /invalid/json/assignment-4
# invalid data: 'let foo = true;'...
# error: <data>:1:3: Parse error: unexpected identifier `let', expected value
ok 15 /invalid/json/assignment-5
# invalid data: '[ true, false'...
# error: <data>:1:13: Parse error: unexpected value `false', expected character `,'
ok 16 /invalid/json/array-1
# invalid data: '[ true }'...
# error: <data>:1:6: Parse error: unexpected value `true', expected character `,'
ok 17 /invalid/json/array-2
# invalid data: '[ "foo" : 42 ]'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `,'
ok 18 /invalid/json/array-3
# invalid data: '{ foo : 42 }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 19 /invalid/json/object-1
# invalid data: '{ 42 : "foo" }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 20 /invalid/json/object-2
# invalid data: '{ "foo", 42 }'...
# error: <data>:1:7: Parse error: unexpected string constant "foo", expected character `:'
ok 21 /invalid/json/object-3
# invalid data: '{ "foo" : 42 ]'...
# error: <data>:1:12: Parse error: unexpected number `42', expected string constant
ok 22 /invalid/json/object-4
# invalid data: '{ "blah" }'...
# error: <data>:1:8: Parse error: unexpected string constant "blah", expected character `:'
ok 23 /invalid/json/object-5
# invalid data: '{ "a" : 0 "b" : 1 }'...
# error: <data>:1:9: Parse error: unexpected number `0', expected character `,'
ok 24 /invalid/json/object-6
# invalid data: '{ null: false }'...
# error: <data>:1:1: Parse error: unexpected character `{', expected string constant
ok 25 /invalid/json/object-7
# invalid data: '[ true false ]'...
ok 26 /invalid/json/missing-comma-1
# invalid data: '{ "foo" : 42 "bar": null }'...
ok 27 /invalid/json/missing-comma-2
# invalid data: '[ true, ]'...
ok 28 /invalid/json/trailing-comma-1
# invalid data: '{ "foo" : 42, }'...
ok 29 /invalid/json/trailing-comma-2
# End of json tests
# End of invalid tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/node.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/node
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S11dd670075bf879afb15a09322c6da1d
1..28
# Start of nodes tests
ok 1 /nodes/gvalue
# Start of init tests
ok 2 /nodes/init/int
ok 3 /nodes/init/double
ok 4 /nodes/init/boolean
ok 5 /nodes/init/string
ok 6 /nodes/init/null
ok 7 /nodes/init/reinit
# End of init tests
# Start of copy tests
ok 8 /nodes/copy/null
ok 9 /nodes/copy/value
ok 10 /nodes/copy/object
# End of copy tests
# Start of get tests
ok 11 /nodes/get/int
ok 12 /nodes/get/double
# End of get tests
# Start of gvalue tests
# Autopromotion of int to int64
# Expecting an gint64, got a 'gint64'
# Autopromotion of float to double
# Expecting a gdouble, got a 'gdouble'
ok 13 /nodes/gvalue/autopromotion
# End of gvalue tests
# Start of seal tests
ok 14 /nodes/seal/int
ok 15 /nodes/seal/double
ok 16 /nodes/seal/boolean
ok 17 /nodes/seal/string
ok 18 /nodes/seal/null
ok 19 /nodes/seal/object
ok 20 /nodes/seal/array
# End of seal tests
# Start of immutable tests
ok 21 /nodes/immutable/int
ok 22 /nodes/immutable/double
ok 23 /nodes/immutable/boolean
ok 24 /nodes/immutable/string
ok 25 /nodes/immutable/object
ok 26 /nodes/immutable/array
ok 27 /nodes/immutable/value
ok 28 /nodes/immutable/parent
# End of immutable tests
# End of nodes tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/object.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/object
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sdcf19edf4e76f75f421c54e59b3c0664
1..9
# Start of object tests
ok 1 /object/empty-object
ok 2 /object/add-member
ok 3 /object/set-member
ok 4 /object/get-member-default
ok 5 /object/remove-member
ok 6 /object/foreach-member
ok 7 /object/iter
ok 8 /object/ordered-iter
ok 9 /object/empty-member
# End of object tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/parser.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/parser
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S07497552884627d1d9d78799686f28a9
1..18
# Start of parser tests
ok 1 /parser/empty-string
# Checking root node type 'NULL'...
# Checking root node type 'Integer'...
# Checking root node type 'Boolean'...
# Checking root node type 'String'...
# Checking root node type 'Floating Point'...
# Checking root node type 'Integer'...
# Checking root node type 'Floating Point'...
ok 2 /parser/base-value
ok 3 /parser/empty-array
# Parsing: '[ true ]'
# checking element 0 is of the desired type gboolean...
# Parsing: '[ true, false, null ]'
# checking element 2 is of the desired type (null)...
# Parsing: '[ 1, 2, 3.14, "test" ]'
# checking element 3 is of the desired type gchararray...
ok 4 /parser/simple-array
ok 5 /parser/nested-array
ok 6 /parser/empty-object
# checking root node is an object...
… 6 output lines omitted here; the complete original log is linked below …
# checking object is of the desired size '2'...
# checking member 'baz' exists and is of the desired type '(null)'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member 'channel' exists and is of the desired type 'gchararray'...
# checking root node is an object...
# checking object is of the desired size '2'...
# checking member 'valign' exists and is of the desired type 'gdouble'...
# checking root node is an object...
# checking object is of the desired size '1'...
# checking member '' exists and is of the desired type 'gchararray'...
ok 7 /parser/simple-object
# checking root node is an object...
# checking object is not empty...
# checking root node is an object...
# checking object is not empty...
ok 8 /parser/nested-object
# checking variable 'foo' is assigned...
# checking for a root of the desired type...
# checking variable 'bar' is assigned...
# checking for a root of the desired type...
# checking variable 'baz' is assigned...
# checking for a root of the desired type...
ok 9 /parser/assignment
# checking root node is an object...
# checking object is not empty...
# checking for object member 'test'...
# checking simple string equality...
# checking for valid UTF-8...
ok 10 /parser/unicode-escape
# GLib-GIO-DEBUG: _g_io_module_get_default: Found default implementation local (GLocalVfs) for ‘gio-vfs’
ok 11 /parser/stream-sync
ok 12 /parser/stream-async
ok 13 /parser/multiple-roots
# extension: comment, data: { /* test */ }
# extension: single quotes, data: { 'foo': true }
ok 14 /parser/extensions
# data: 'foo'
# data: "\012"
# data: "\a"
# data: "\$"
ok 15 /parser/string-extensions
ok 16 /parser/mapped
# Start of mapped tests
ok 17 /parser/mapped/file-error
ok 18 /parser/mapped/json-error
# End of mapped tests
# End of parser tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/path.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/path
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sf09d4ba0a1194db6cd9b74889df4b72c
1..32
# Start of path tests
# Start of expressions tests
# Start of valid tests
# * Title of the first book in the store, using objct notation. ('$.store.book[0].title')
ok 1 /path/expressions/valid/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']')
ok 2 /path/expressions/valid/2
# * All the authors from the every book. ('$.store.book[*].author')
ok 3 /path/expressions/valid/3
# * All the authors. ('$..author')
ok 4 /path/expressions/valid/4
# * Everything inside the store. ('$.store.*')
ok 5 /path/expressions/valid/5
# * All the prices in the store. ('$.store..price')
ok 6 /path/expressions/valid/6
# * The third book. ('$..book[2]')
ok 7 /path/expressions/valid/7
# * The last book. ('$..book[-1:]')
ok 8 /path/expressions/valid/8
# * The first two books. ('$..book[0,1]')
ok 9 /path/expressions/valid/9
… 29 output lines omitted here; the complete original log is linked below …
# - expected: ["Sayings of the Century"]
ok 21 /path/match/1
# * Title of the first book in the store, using array notation. ('$['store']['book'][0]['title']') =>
# - result:   ["Sayings of the Century"]
# - expected: ["Sayings of the Century"]
ok 22 /path/match/2
# * All the authors from the every book. ('$.store.book[*].author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 23 /path/match/3
# * All the authors. ('$..author') =>
# - result:   ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
# - expected: ["Nigel Rees","Evelyn Waugh","Herman Melville","J. R. R. Tolkien"]
ok 24 /path/match/4
# * All the prices in the store. ('$.store..price') =>
# - result:   ["8.95","12.99","8.99","22.99","19.95"]
# - expected: ["8.95","12.99","8.99","22.99","19.95"]
ok 25 /path/match/5
# * The third book. ('$..book[2]') =>
# - result:   [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
# - expected: [{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"}]
ok 26 /path/match/6
# * The last book. ('$..book[-1:]') =>
# - result:   [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 27 /path/match/7
# * The first two books. ('$..book[0,1]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 28 /path/match/8
# * The first two books, using a slice. ('$..book[:2]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"}]
ok 29 /path/match/9
# * All the books. ('$['store']['book'][*]') =>
# - result:   [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
# - expected: [{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}]
ok 30 /path/match/10
# * All the members of the bicycle object. ('$.store.bicycle.*') =>
# - result:   ["red","19.95"]
# - expected: ["red","19.95"]
ok 31 /path/match/11
# * The root node. ('$') =>
# - result:   [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
# - expected: [{"store":{"book":[{"category":"reference","author":"Nigel Rees","title":"Sayings of the Century","price":"8.95"},{"category":"fiction","author":"Evelyn Waugh","title":"Sword of Honour","price":"12.99"},{"category":"fiction","author":"Herman Melville","title":"Moby Dick","isbn":"0-553-21311-3","price":"8.99"},{"category":"fiction","author":"J. R. R. Tolkien","title":"The Lord of the Rings","isbn":"0-395-19395-8","price":"22.99"}],"bicycle":{"color":"red","price":"19.95"}}}]
ok 32 /path/match/12
# End of match tests
# End of path tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/reader.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/reader
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S8c306f5cc8ed93019f85758fdb2e7663
1..6
# Start of reader tests
ok 1 /reader/base-array
ok 2 /reader/base-object
ok 3 /reader/level
# Bug Reference: http://bugzilla.gnome.org/show_bug.cgi?id=758580
ok 4 /reader/null-value
ok 5 /reader/bom
ok 6 /reader/currrent-node
# End of reader tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/serialize-complex.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-complex
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sd28b30767c46d2e931427dbba8b8b8de
1..1
# Start of serialize tests
# TestObject: {
#   "foo" : 47,
#   "bar" : false,
#   "baz" : "Hello, World!",
#   "blah" : {
#     "foo" : 42,
#     "bar" : true
#   },
#   "meh" : 0.5
# }
ok 1 /serialize/gobject-boxed
# End of serialize tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/serialize-full.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-full
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02Sceb56851fca9274ff8764f2f569b1f9f
1..1
# Start of deserialize tests
# *** TestObject ***
#  foo: <true>
#  bar: <true>
#  baz: <true>
#  meh: <true>
ok 1 /deserialize/json-to-gobject
# End of deserialize tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/share/installed-tests/json-glib-1.0/serialize-simple.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/libexec/installed-tests/json-glib-1.0/serialize-simple
```

Exit: 0.

**Output:**

```text
TAP version 14
# random seed: R02S89b6103a3f8b9812e954a6d07e37f71c
1..1
# Start of serialize tests
# TestObject: {
#   "bar" : true,
#   "baz" : "Test"
# }
ok 1 /serialize/gobject
# End of serialize tests
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

