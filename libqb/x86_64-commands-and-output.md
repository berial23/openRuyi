# libqb — x86_64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 10 | 10 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.3 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package Arch   Version                       Repository        Size
Installing:
 libqb  x86_64 0:2.0.9-3.1.nor.it20261201off @commandline 201.4 KiB

Transaction Summary:
 Installing:         1 package

Total size of inbound packages is 102 KiB. Need to download 0 B.
After this operation, 201 KiB extra will be used (install 201 KiB, remove 0 B).
Running transaction
[1/3] Verify package files              100% |   1.0 KiB/s |   1.0   B |  00m00s
[2/3] Prepare transaction               100% |  52.0   B/s |   1.0   B |  00m00s
[3/3] Installing libqb-0:2.0.9-3.1.nor. 100% | 793.3 KiB/s | 203.1 KiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
```

Exit: 0.

```text
libqb-2.0.9-3.1.nor.it20261201off.x86_64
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
libqb 0:2.0.9-3.1.nor.it20261201off.x86_64
```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
```

Exit: 0.

```text
libqb load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libqb/x86_64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/libqb-2.0.9-3.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  14.2 KiB/s |   1.6 KiB |  00m00s
Repositories loaded.
Package Arch   Version                      Repository        Size
Installing:
 libqb  x86_64 0:2.0.9-3.1.nor.it20261201on @commandline 580.6 KiB
Installing dependencies:
 check  x86_64 0:0.15.2-6.9.or              Base          72.0 KiB

Transaction Summary:
 Installing:         2 packages

Total size of inbound packages is 238 KiB. Need to download 39 KiB.
After this operation, 653 KiB extra will be used (install 653 KiB, remove 0 B).
[1/1] check-0:0.15.2-6.9.or.x86_64      100% | 205.7 KiB/s |  38.7 KiB |  00m00s
--------------------------------------------------------------------------------
[1/1] Total                             100% | 133.4 KiB/s |  38.7 KiB |  00m00s
Running transaction
[1/4] Verify package files              100% |   1.0 KiB/s |   2.0   B |  00m00s
[2/4] Prepare transaction               100% |  71.0   B/s |   2.0   B |  00m00s
[3/4] Installing check-0:0.15.2-6.9.or. 100% |   1.5 MiB/s |  73.1 KiB |  00m00s
[4/4] Installing libqb-0:2.0.9-3.1.nor. 100% | 886.1 KiB/s | 588.4 KiB |  00m01s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' libqb
```

Exit: 0.

```text
libqb-2.0.9-3.1.nor.it20261201on.x86_64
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
… 11 output lines omitted here; the complete original log is linked below …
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
check 0:0.15.2-6.9.or.x86_64
libqb 0:2.0.9-3.1.nor.it20261201on.x86_64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/libqb/tests/array.test /usr/lib64/libqb/tests/blackbox-segfault.sh /usr/lib64/libqb/tests/crash_test_dummy /usr/lib64/libqb/tests/file_change_bytes /usr/lib64/libqb/tests/ipc.test /usr/lib64/libqb/tests/ipc_sock.test /usr/lib64/libqb/tests/list.test /usr/lib64/libqb/tests/log.test /usr/lib64/libqb/tests/loop.test /usr/lib64/libqb/tests/map.test /usr/lib64/libqb/tests/rb.test /usr/lib64/libqb/tests/sock_ipc_wrapper.test /usr/lib64/libqb/tests/test.conf /usr/lib64/libqb/tests/tlist.test /usr/lib64/libqb/tests/util.test
```

Exit: 0.

```text
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
```

#### rpm-verify

```sh
rpm -V libqb
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL("libqb.so.100"); print("libqb load OK")'
```

Exit: 0.

```text
libqb load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/lib64/libqb/tests/array.test /usr/lib64/libqb/tests/blackbox-segfault.sh /usr/lib64/libqb/tests/crash_test_dummy /usr/lib64/libqb/tests/file_change_bytes /usr/lib64/libqb/tests/ipc.test /usr/lib64/libqb/tests/ipc_sock.test /usr/lib64/libqb/tests/list.test /usr/lib64/libqb/tests/log.test /usr/lib64/libqb/tests/loop.test /usr/lib64/libqb/tests/map.test /usr/lib64/libqb/tests/rb.test /usr/lib64/libqb/tests/sock_ipc_wrapper.test /usr/lib64/libqb/tests/test.conf /usr/lib64/libqb/tests/tlist.test /usr/lib64/libqb/tests/util.test
```

Exit: 0.

```text
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
libqb
```

#### inventory-rpm-integrity

```sh
rpm -V libqb
```

Exit: 0.

```text

```

#### entry-00000

```sh
/usr/lib64/libqb/tests/array.test
```

Exit: 0.

```text
Running suite(s): qb_array
100%: Checks: 4, Failures: 0, Errors: 0
check_array.c:65:P:array_limits:test_array_limits:0: Passed
check_array.c:71:P:array_alloc_free:test_array_alloc_free:0: Passed
check_array.c:103:P:array_correct_retrieval:test_array_correct_retrieval:0: Passed
check_array.c:132:P:array_static_memory:test_array_static_memory:0: Passed
```

#### entry-00001

```sh
/usr/lib64/libqb/tests/ipc.test
```

Exit: 0.

```text
Running suite(s): socket
lib/check_ipc.c|1312| ENTERING test_ipc_us_connect_async_fn()
lib/ipc_socket.c|137| 0: getsockopt(4, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(4, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(5, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(5, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_setup.c|572|server[33] server name: test_ipc_us_connect_async_fn271Fbaf1
lib/loop_poll.c|367|server[33] grown poll array to 2 for FD 7
lib/loop_poll.c|367| grown poll array to 2 for FD 4
lib/loop_poll.c|367|server[33] grown poll array to 3 for FD 8
lib/ipc_setup.c|739|server[33] IPC credentials authenticated (/dev/shm/qb-33-31-8-KbReAp/qb)
lib/ipc_socket.c|790|server[33] connecting to client (/dev/shm/qb-33-31-8-KbReAp/qb)
lib/ipc_socket.c|137|server[33] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[33] 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[33] 0: getsockopt(10, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[33] 0: getsockopt(10, SO_RCVBUF, needed:131072) actual:212992
lib/loop_poll.c|367|server[33] grown poll array to 4 for FD 9
lib/loop_poll.c|367|server[33] grown poll array to 5 for FD 8
lib/ipc_socket.c|702|server[33] added 8 to poll loop (liveness)
lib/ipc_socket.c|137| 0: getsockopt(8, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(8, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[33] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
… 1197 output lines omitted here; the complete original log is linked below …
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-131-129-8-Ljxp4L/qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-131-129-8-Ljxp4L/qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/check_ipc.c|2256| LEAVING test_ipcc_truncate_when_unlink_fails_shm_fn()
100%: Checks: 33, Failures: 0, Errors: 0
check_ipc.c:941:P:ipc_us_connect_async:test_ipc_us_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_us_getauth:test_ipc_txrx_us_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_us_timeout:test_ipc_txrx_us_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_soc:test_ipc_server_fail_soc:0: Passed
check_ipc.c:941:P:ipc_txrx_us_block:test_ipc_txrx_us_block:0: Passed
check_ipc.c:941:P:ipc_txrx_us_tmo:test_ipc_txrx_us_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_us:test_ipc_fc_us:0: Passed
check_ipc.c:941:P:ipc_exit_us:test_ipc_exit_us:0: Passed
check_ipc.c:941:P:ipc_dispatch_us:test_ipc_dispatch_us:0: Passed
check_ipc.c:941:P:ipc_stress_test_us:test_ipc_stress_test_us:0: Passed
check_ipc.c:941:P:ipc_bulk_events_us:test_ipc_bulk_events_us:0: Passed
check_ipc.c:941:P:ipc_event_on_created_us:test_ipc_event_on_created_us:0: Passed
check_ipc.c:1968:P:ipc_disconnect_after_created_us:test_ipc_disconnect_after_created_us:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_us:test_ipc_service_ref_count_us:0: Passed
check_ipc.c:941:P:ipc_stress_connections_us:test_ipc_stress_connections_us:0: Passed
check_ipc.c:941:P:ipc_us_native_prio_dlock:test_ipc_us_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipc_shm_connect_async:test_ipc_shm_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_getauth:test_ipc_txrx_shm_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_timeout:test_ipc_txrx_shm_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_shm:test_ipc_server_fail_shm:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_block:test_ipc_txrx_shm_block:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_tmo:test_ipc_txrx_shm_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_shm:test_ipc_fc_shm:0: Passed
check_ipc.c:941:P:ipc_dispatch_shm:test_ipc_dispatch_shm:0: Passed
check_ipc.c:941:P:ipc_stress_test_shm:test_ipc_stress_test_shm:0: Passed
check_ipc.c:941:P:ipc_bulk_events_shm:test_ipc_bulk_events_shm:0: Passed
check_ipc.c:941:P:ipc_exit_shm:test_ipc_exit_shm:0: Passed
check_ipc.c:941:P:ipc_event_on_created_shm:test_ipc_event_on_created_shm:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_shm:test_ipc_service_ref_count_shm:0: Passed
check_ipc.c:2064:P:ipc_server_perms:test_ipc_server_perms:0: Passed
check_ipc.c:941:P:ipc_stress_connections_shm:test_ipc_stress_connections_shm:0: Passed
check_ipc.c:941:P:ipc_disp_shm_native_prio_dlock:test_ipc_disp_shm_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipcc_truncate_when_unlink_fails_shm:test_ipcc_truncate_when_unlink_fails_shm:0: Passed
```

#### entry-00002

```sh
/usr/lib64/libqb/tests/list.test
```

Exit: 0.

```text
Running suite(s): qb_list
100%: Checks: 1, Failures: 0, Errors: 0
check_list.c:74:P:list_iter:test_list_iter:0: Passed
```

#### entry-00003

```sh
/usr/lib64/libqb/tests/log.test
```

Exit: 0.

```text
Running suite(s): logging
thr_send_logs_1
thr_send_logs_1
thr_send_logs_2
thr_send_logs_2
ERROR: qb_rb_chunk_read failed: Connection timed out
Ringbuffer: 
 ->OVERWRITE
 ->write_pt [990]
 ->read_pt [22]
 ->size [1024 words]
 =>free [220 bytes]
 =>used [3872 bytes]
Ringbuffer: 
 ->NORMAL
 ->write_pt [990]
 ->read_pt [22]
 ->size [1024 words]
 =>free [220 bytes]
 =>used [3872 bytes]
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 985 385 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcde
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 987 387 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefg
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 989 389 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghi
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 991 391 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghija
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 993 393 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabc
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 995 395 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcde
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 997 397 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefg
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 999 399 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghi
100%: Checks: 16, Failures: 0, Errors: 0
check_log.c:131:P:va_serialize:test_va_serialize:0: Passed
check_log.c:189:P:log_stupid_inputs:test_log_stupid_inputs:0: Passed
check_log.c:597:P:log_basic:test_log_basic:0: Passed
check_log.c:678:P:log_format:test_log_format:0: Passed
check_log.c:716:P:log_enable:test_log_enable:0: Passed
check_log.c:783:P:log_threads:test_log_threads:0: Passed
check_log.c:838:P:log_long_msg:test_log_long_msg:0: Passed
check_log.c:295:P:log_filter_fn:test_log_filter_fn:0: Passed
check_log.c:880:P:threaded_logging:test_threaded_logging:0: Passed
check_log.c:432:P:line_length:test_line_length:0: Passed
check_log.c:340:P:file_logging:test_file_logging:0: Passed
check_log.c:914:P:threaded_logging_bad_sched_params:test_threaded_logging_bad_sched_params:0: Passed
check_log.c:374:P:timestamps:test_timestamps:0: Passed
check_log.c:971:P:extended_information:test_extended_information:0: Passed
check_log.c:1009:P:zero_tags:test_zero_tags:0: Passed
check_log.c:1083:P:syslog:test_syslog:0: Passed
```

#### entry-00004

```sh
/usr/lib64/libqb/tests/loop.test
```

Exit: 0.

```text
Running suite(s): loop_job
 loop_timers
average error for 1500000 ns timer is 360348 (ns) (24.023243)
average error for 10500000 ns timer is 169037 (ns) (1.609882)
average error for 19500000 ns timer is 211053 (ns) (1.082325)
average error for 28500000 ns timer is 144433 (ns) (0.506785)
average error for 37500000 ns timer is 147565 (ns) (0.393509)
average error for 46500000 ns timer is 165332 (ns) (0.355554)
average error for 55500000 ns timer is 167464 (ns) (0.301737)
average error for 64500000 ns timer is 186114 (ns) (0.288549)
average error for 73500000 ns timer is 177420 (ns) (0.241388)
average error for 82500000 ns timer is 182599 (ns) (0.221333)
average error for 100000000 ns timer is 332137 (ns) (0.332138)
 loop_signal_suite
100%: Checks: 16, Failures: 0, Errors: 0
check_loop.c:158:P:loop_job_input:test_loop_job_input:0: Passed
check_loop.c:175:P:loop_job_1:test_loop_job_1:0: Passed
check_loop.c:192:P:loop_job_4:test_loop_job_4:0: Passed
check_loop.c:207:P:loop_job_nuts:test_loop_job_nuts:0: Passed
check_loop.c:286:P:job_rate_limit:test_job_rate_limit:0: Passed
check_loop.c:323:P:job_add_del:test_job_add_del:0: Passed
check_loop.c:62:P:loop_job_order:test_loop_job_order:0: Passed
check_loop.c:383:P:loop_timer_input:test_loop_timer_input:0: Passed
check_loop.c:436:P:loop_timer_basic:test_loop_timer_basic:0: Passed
check_loop.c:515:P:loop_timer_precision:test_loop_timer_precision:0: Passed
check_loop.c:635:P:loop_timer_expire_leak:test_loop_timer_expire_leak:0: Passed
check_loop.c:482:P:loop_timer_threads:test_loop_timer_threads:0: Passed
check_loop.c:671:P:loop_sig_handling:test_loop_sig_handling:0: Passed
check_loop.c:738:P:loop_sig_only_get_one:test_loop_sig_only_get_one:0: Passed
check_loop.c:779:P:loop_sig_delete:test_loop_sig_delete:0: Passed
check_loop.c:700:P:loop_dont_override_other_signals:test_loop_dont_override_other_signals:0: Passed
```

#### entry-00005

```sh
/usr/lib64/libqb/tests/map.test
```

Exit: 0.

```text
Running suite(s): qb_map
  test_skiplist_simple_fn(0) k1 > one
  test_skiplist_simple_fn(1) k12 > two
  test_skiplist_simple_fn(2) k3 > four
  test_skiplist_simple_fn(3) k34 > three
 test_hashtable_simple_fn(0) k1 > one
 test_hashtable_simple_fn(1) k34 > three
 test_hashtable_simple_fn(2) k3 > four
 test_hashtable_simple_fn(3) k12 > two
      test_trie_simple_fn(0) k1 > one
      test_trie_simple_fn(1) k12 > two
      test_trie_simple_fn(2) k3 > four
      test_trie_simple_fn(3) k34 > three
testobj.testkey = one
k1 > one
k34 > three
1: aaaa == aye
1: bbbb == bee
2: fffff == yum
2: ggggg == good
1: fffff == yum
1: ggggg == good
1: aaaa == aye
1: bbbb == bee
2: bbbb == bee
2: fffff == yum
1: ggggg == good
1: fffff == yum
1: aaaa == aye
1: bbbb == bee
2: bbbb == bee
2: fffff == yum
2: ggggg == good
1: fffff == yum
1: ggggg == good
1: aaaa == aye
1: aacc == yip
2: a.ac == nope
2: aaaa == aye
2: aacc == yip
2: abbb == bee
3: c == ----
3: cacc == nope
no dict/words - not testing
no dict/words - not testing
no dict/words - not testing
100%: Checks: 20, Failures: 0, Errors: 0
check_map.c:146:P:skiplist_simple:test_skiplist_simple:0: Passed
check_map.c:146:P:hashtable_simple:test_hashtable_simple:0: Passed
check_map.c:146:P:trie_simple:test_trie_simple:0: Passed
check_map.c:983:P:trie_partial_iterate:test_trie_partial_iterate:0: Passed
check_map.c:327:P:skiplist_remove:test_skiplist_remove:0: Passed
check_map.c:327:P:hashtable_remove:test_hashtable_remove:0: Passed
check_map.c:108:P:trie_notifications:test_trie_notifications:0: Passed
check_map.c:445:P:hash_notifications:test_hash_notifications:0: Passed
check_map.c:445:P:skiplist_notifications:test_skiplist_notifications:0: Passed
check_map.c:246:P:skiplist_search:test_skiplist_search:0: Passed
check_map.c:246:P:trie_search:test_trie_search:0: Passed
check_map.c:566:P:skiplist_traverse:test_skiplist_traverse:0: Passed
check_map.c:872:P:hashtable_traverse:test_hashtable_traverse:0: Passed
check_map.c:622:P:trie_traverse:test_trie_traverse:0: Passed
check_map.c:894:P:skiplist_load:test_skiplist_load:0: Passed
check_map.c:906:P:hashtable_load:test_hashtable_load:0: Passed
check_map.c:918:P:trie_load:test_trie_load:0: Passed
check_map.c:771:P:skiplist_accents:test_skiplist_accents:0: Passed
check_map.c:771:P:hashtable_accents:test_hashtable_accents:0: Passed
check_map.c:771:P:trie_accents:test_trie_accents:0: Passed
```

#### entry-00006

```sh
/usr/lib64/libqb/tests/rb.test
```

Exit: 0.

```text
Running suite(s): ringbuffer
100%: Checks: 4, Failures: 0, Errors: 0
check_rb.c:84:P:ring_buffer1:test_ring_buffer1:0: Passed
check_rb.c:125:P:ring_buffer2:test_ring_buffer2:0: Passed
check_rb.c:157:P:ring_buffer3:test_ring_buffer3:0: Passed
check_rb.c:186:P:ring_buffer4:test_ring_buffer4:0: Passed
```

#### entry-00007

```sh
/usr/lib64/libqb/tests/sock_ipc_wrapper.test
```

Exit: 0.

```text
Running suite(s): socket
lib/check_ipc.c|1312| ENTERING test_ipc_us_connect_async_fn()
lib/ipc_socket.c|137| 0: getsockopt(4, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(4, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(5, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(5, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_setup.c|572|server[207] server name: test_ipc_us_connect_async_fn27CDbb87
stat called for /etc/libqb/force-filesystem-sockets
lib/loop_poll.c|367|server[207] grown poll array to 2 for FD 7
stat called for /etc/libqb/force-filesystem-sockets
lib/loop_poll.c|367|server[207] grown poll array to 3 for FD 8
lib/loop_poll.c|367| grown poll array to 2 for FD 4
lib/ipc_setup.c|739|server[207] IPC credentials authenticated (/dev/shm/qb-207-205-8-eGkAHF/qb)
lib/ipc_socket.c|790|server[207] connecting to client (/dev/shm/qb-207-205-8-eGkAHF/qb)
lib/ipc_socket.c|137|server[207] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[207] 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[207] 0: getsockopt(10, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[207] 0: getsockopt(10, SO_RCVBUF, needed:131072) actual:212992
lib/loop_poll.c|367|server[207] grown poll array to 4 for FD 9
lib/loop_poll.c|367|server[207] grown poll array to 5 for FD 8
lib/ipc_socket.c|702|server[207] added 8 to poll loop (liveness)
lib/ipc_socket.c|137| 0: getsockopt(8, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(8, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
… 1385 output lines omitted here; the complete original log is linked below …
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-307-305-8-yHjU3A/qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-307-305-8-yHjU3A/qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/check_ipc.c|2256| LEAVING test_ipcc_truncate_when_unlink_fails_shm_fn()
100%: Checks: 33, Failures: 0, Errors: 0
check_ipc.c:941:P:ipc_us_connect_async:test_ipc_us_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_us_getauth:test_ipc_txrx_us_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_us_timeout:test_ipc_txrx_us_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_soc:test_ipc_server_fail_soc:0: Passed
check_ipc.c:941:P:ipc_txrx_us_block:test_ipc_txrx_us_block:0: Passed
check_ipc.c:941:P:ipc_txrx_us_tmo:test_ipc_txrx_us_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_us:test_ipc_fc_us:0: Passed
check_ipc.c:941:P:ipc_exit_us:test_ipc_exit_us:0: Passed
check_ipc.c:941:P:ipc_dispatch_us:test_ipc_dispatch_us:0: Passed
check_ipc.c:941:P:ipc_stress_test_us:test_ipc_stress_test_us:0: Passed
check_ipc.c:941:P:ipc_bulk_events_us:test_ipc_bulk_events_us:0: Passed
check_ipc.c:941:P:ipc_event_on_created_us:test_ipc_event_on_created_us:0: Passed
check_ipc.c:1968:P:ipc_disconnect_after_created_us:test_ipc_disconnect_after_created_us:0: Passed
check_ipc.c:717:P:ipc_service_ref_count_us:test_ipc_service_ref_count_us:0: Passed
check_ipc.c:941:P:ipc_stress_connections_us:test_ipc_stress_connections_us:0: Passed
check_ipc.c:941:P:ipc_us_native_prio_dlock:test_ipc_us_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipc_shm_connect_async:test_ipc_shm_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_getauth:test_ipc_txrx_shm_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_timeout:test_ipc_txrx_shm_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_shm:test_ipc_server_fail_shm:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_block:test_ipc_txrx_shm_block:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_tmo:test_ipc_txrx_shm_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_shm:test_ipc_fc_shm:0: Passed
check_ipc.c:941:P:ipc_dispatch_shm:test_ipc_dispatch_shm:0: Passed
check_ipc.c:941:P:ipc_stress_test_shm:test_ipc_stress_test_shm:0: Passed
check_ipc.c:941:P:ipc_bulk_events_shm:test_ipc_bulk_events_shm:0: Passed
check_ipc.c:941:P:ipc_exit_shm:test_ipc_exit_shm:0: Passed
check_ipc.c:941:P:ipc_event_on_created_shm:test_ipc_event_on_created_shm:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_shm:test_ipc_service_ref_count_shm:0: Passed
check_ipc.c:941:P:ipc_server_perms:test_ipc_server_perms:0: Passed
check_ipc.c:941:P:ipc_stress_connections_shm:test_ipc_stress_connections_shm:0: Passed
check_ipc.c:941:P:ipc_disp_shm_native_prio_dlock:test_ipc_disp_shm_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipcc_truncate_when_unlink_fails_shm:test_ipcc_truncate_when_unlink_fails_shm:0: Passed
```

#### entry-00008

```sh
/usr/lib64/libqb/tests/tlist.test
```

Exit: 0.

```text
Running suite(s): tlist
100%: Checks: 3, Failures: 0, Errors: 0
check_tlist.c:113:P:check_basic:test_check_basic:0: Passed
check_tlist.c:164:P:check_speed:test_check_speed:0: Passed
check_tlist.c:254:P:check_heap:test_check_heap:0: Passed
```

#### entry-00009

```sh
/usr/lib64/libqb/tests/util.test
```

Exit: 0.

```text
Running suite(s): qb_util
[info] overwrite split 6 is 178978
[info] overwrite split 5 is 152912
[info] overwrite split 4 is 101333
[info] overwrite split 3 is 61067
[info] overwrite split 2 is 30844
[info] overwrite split 1 is 0
[info] normal split 2 is 63808
[info] normal split 1 is 43547
[info] normal split 0 is 33349
[info] normal split -1 is 0
100%: Checks: 2, Failures: 0, Errors: 0
check_util.c:87:P:check_overwrite:test_check_overwrite:0: Passed
check_util.c:143:P:check_normal:test_check_normal:0: Passed
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/libqb/x86_64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>/usr/lib64/libqb/tests/array.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/array.test
```

Exit: 0.

**Output:**

```text
Running suite(s): qb_array
100%: Checks: 4, Failures: 0, Errors: 0
check_array.c:65:P:array_limits:test_array_limits:0: Passed
check_array.c:71:P:array_alloc_free:test_array_alloc_free:0: Passed
check_array.c:103:P:array_correct_retrieval:test_array_correct_retrieval:0: Passed
check_array.c:132:P:array_static_memory:test_array_static_memory:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/ipc.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/ipc.test
```

Exit: 0.

**Output:**

```text
Running suite(s): socket
lib/check_ipc.c|1312| ENTERING test_ipc_us_connect_async_fn()
lib/ipc_socket.c|137| 0: getsockopt(4, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(4, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(5, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(5, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_setup.c|572|server[33] server name: test_ipc_us_connect_async_fn271Fbaf1
lib/loop_poll.c|367|server[33] grown poll array to 2 for FD 7
lib/loop_poll.c|367| grown poll array to 2 for FD 4
lib/loop_poll.c|367|server[33] grown poll array to 3 for FD 8
lib/ipc_setup.c|739|server[33] IPC credentials authenticated (/dev/shm/qb-33-31-8-KbReAp/qb)
lib/ipc_socket.c|790|server[33] connecting to client (/dev/shm/qb-33-31-8-KbReAp/qb)
lib/ipc_socket.c|137|server[33] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[33] 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[33] 0: getsockopt(10, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[33] 0: getsockopt(10, SO_RCVBUF, needed:131072) actual:212992
lib/loop_poll.c|367|server[33] grown poll array to 4 for FD 9
lib/loop_poll.c|367|server[33] grown poll array to 5 for FD 8
lib/ipc_socket.c|702|server[33] added 8 to poll loop (liveness)
lib/ipc_socket.c|137| 0: getsockopt(8, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(8, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[33] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
… 1197 output lines omitted here; the complete original log is linked below …
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-131-129-8-Ljxp4L/qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-131-129-8-Ljxp4L/qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn2781bb6e-header: Permission denied (13)
lib/check_ipc.c|2256| LEAVING test_ipcc_truncate_when_unlink_fails_shm_fn()
100%: Checks: 33, Failures: 0, Errors: 0
check_ipc.c:941:P:ipc_us_connect_async:test_ipc_us_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_us_getauth:test_ipc_txrx_us_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_us_timeout:test_ipc_txrx_us_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_soc:test_ipc_server_fail_soc:0: Passed
check_ipc.c:941:P:ipc_txrx_us_block:test_ipc_txrx_us_block:0: Passed
check_ipc.c:941:P:ipc_txrx_us_tmo:test_ipc_txrx_us_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_us:test_ipc_fc_us:0: Passed
check_ipc.c:941:P:ipc_exit_us:test_ipc_exit_us:0: Passed
check_ipc.c:941:P:ipc_dispatch_us:test_ipc_dispatch_us:0: Passed
check_ipc.c:941:P:ipc_stress_test_us:test_ipc_stress_test_us:0: Passed
check_ipc.c:941:P:ipc_bulk_events_us:test_ipc_bulk_events_us:0: Passed
check_ipc.c:941:P:ipc_event_on_created_us:test_ipc_event_on_created_us:0: Passed
check_ipc.c:1968:P:ipc_disconnect_after_created_us:test_ipc_disconnect_after_created_us:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_us:test_ipc_service_ref_count_us:0: Passed
check_ipc.c:941:P:ipc_stress_connections_us:test_ipc_stress_connections_us:0: Passed
check_ipc.c:941:P:ipc_us_native_prio_dlock:test_ipc_us_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipc_shm_connect_async:test_ipc_shm_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_getauth:test_ipc_txrx_shm_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_timeout:test_ipc_txrx_shm_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_shm:test_ipc_server_fail_shm:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_block:test_ipc_txrx_shm_block:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_tmo:test_ipc_txrx_shm_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_shm:test_ipc_fc_shm:0: Passed
check_ipc.c:941:P:ipc_dispatch_shm:test_ipc_dispatch_shm:0: Passed
check_ipc.c:941:P:ipc_stress_test_shm:test_ipc_stress_test_shm:0: Passed
check_ipc.c:941:P:ipc_bulk_events_shm:test_ipc_bulk_events_shm:0: Passed
check_ipc.c:941:P:ipc_exit_shm:test_ipc_exit_shm:0: Passed
check_ipc.c:941:P:ipc_event_on_created_shm:test_ipc_event_on_created_shm:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_shm:test_ipc_service_ref_count_shm:0: Passed
check_ipc.c:2064:P:ipc_server_perms:test_ipc_server_perms:0: Passed
check_ipc.c:941:P:ipc_stress_connections_shm:test_ipc_stress_connections_shm:0: Passed
check_ipc.c:941:P:ipc_disp_shm_native_prio_dlock:test_ipc_disp_shm_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipcc_truncate_when_unlink_fails_shm:test_ipcc_truncate_when_unlink_fails_shm:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/list.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/list.test
```

Exit: 0.

**Output:**

```text
Running suite(s): qb_list
100%: Checks: 1, Failures: 0, Errors: 0
check_list.c:74:P:list_iter:test_list_iter:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/log.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/log.test
```

Exit: 0.

**Output:**

```text
Running suite(s): logging
thr_send_logs_1
thr_send_logs_1
thr_send_logs_2
thr_send_logs_2
ERROR: qb_rb_chunk_read failed: Connection timed out
Ringbuffer: 
 ->OVERWRITE
 ->write_pt [990]
 ->read_pt [22]
 ->size [1024 words]
 =>free [220 bytes]
 =>used [3872 bytes]
Ringbuffer: 
 ->NORMAL
 ->write_pt [990]
 ->read_pt [22]
 ->size [1024 words]
 =>free [220 bytes]
 =>used [3872 bytes]
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 985 385 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcde
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 987 387 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefg
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 989 389 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghi
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 991 391 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghija
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 993 393 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabc
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 995 395 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcde
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 997 397 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefg
info    Dec 16 16:25:23.642 test_log_long_msg_fn(832):0: Message 999 399 - abcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghijabcdefghi
100%: Checks: 16, Failures: 0, Errors: 0
check_log.c:131:P:va_serialize:test_va_serialize:0: Passed
check_log.c:189:P:log_stupid_inputs:test_log_stupid_inputs:0: Passed
check_log.c:597:P:log_basic:test_log_basic:0: Passed
check_log.c:678:P:log_format:test_log_format:0: Passed
check_log.c:716:P:log_enable:test_log_enable:0: Passed
check_log.c:783:P:log_threads:test_log_threads:0: Passed
check_log.c:838:P:log_long_msg:test_log_long_msg:0: Passed
check_log.c:295:P:log_filter_fn:test_log_filter_fn:0: Passed
check_log.c:880:P:threaded_logging:test_threaded_logging:0: Passed
check_log.c:432:P:line_length:test_line_length:0: Passed
check_log.c:340:P:file_logging:test_file_logging:0: Passed
check_log.c:914:P:threaded_logging_bad_sched_params:test_threaded_logging_bad_sched_params:0: Passed
check_log.c:374:P:timestamps:test_timestamps:0: Passed
check_log.c:971:P:extended_information:test_extended_information:0: Passed
check_log.c:1009:P:zero_tags:test_zero_tags:0: Passed
check_log.c:1083:P:syslog:test_syslog:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/loop.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/loop.test
```

Exit: 0.

**Output:**

```text
Running suite(s): loop_job
 loop_timers
average error for 1500000 ns timer is 360348 (ns) (24.023243)
average error for 10500000 ns timer is 169037 (ns) (1.609882)
average error for 19500000 ns timer is 211053 (ns) (1.082325)
average error for 28500000 ns timer is 144433 (ns) (0.506785)
average error for 37500000 ns timer is 147565 (ns) (0.393509)
average error for 46500000 ns timer is 165332 (ns) (0.355554)
average error for 55500000 ns timer is 167464 (ns) (0.301737)
average error for 64500000 ns timer is 186114 (ns) (0.288549)
average error for 73500000 ns timer is 177420 (ns) (0.241388)
average error for 82500000 ns timer is 182599 (ns) (0.221333)
average error for 100000000 ns timer is 332137 (ns) (0.332138)
 loop_signal_suite
100%: Checks: 16, Failures: 0, Errors: 0
check_loop.c:158:P:loop_job_input:test_loop_job_input:0: Passed
check_loop.c:175:P:loop_job_1:test_loop_job_1:0: Passed
check_loop.c:192:P:loop_job_4:test_loop_job_4:0: Passed
check_loop.c:207:P:loop_job_nuts:test_loop_job_nuts:0: Passed
check_loop.c:286:P:job_rate_limit:test_job_rate_limit:0: Passed
check_loop.c:323:P:job_add_del:test_job_add_del:0: Passed
check_loop.c:62:P:loop_job_order:test_loop_job_order:0: Passed
check_loop.c:383:P:loop_timer_input:test_loop_timer_input:0: Passed
check_loop.c:436:P:loop_timer_basic:test_loop_timer_basic:0: Passed
check_loop.c:515:P:loop_timer_precision:test_loop_timer_precision:0: Passed
check_loop.c:635:P:loop_timer_expire_leak:test_loop_timer_expire_leak:0: Passed
check_loop.c:482:P:loop_timer_threads:test_loop_timer_threads:0: Passed
check_loop.c:671:P:loop_sig_handling:test_loop_sig_handling:0: Passed
check_loop.c:738:P:loop_sig_only_get_one:test_loop_sig_only_get_one:0: Passed
check_loop.c:779:P:loop_sig_delete:test_loop_sig_delete:0: Passed
check_loop.c:700:P:loop_dont_override_other_signals:test_loop_dont_override_other_signals:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/map.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/map.test
```

Exit: 0.

**Output:**

```text
Running suite(s): qb_map
  test_skiplist_simple_fn(0) k1 > one
  test_skiplist_simple_fn(1) k12 > two
  test_skiplist_simple_fn(2) k3 > four
  test_skiplist_simple_fn(3) k34 > three
 test_hashtable_simple_fn(0) k1 > one
 test_hashtable_simple_fn(1) k34 > three
 test_hashtable_simple_fn(2) k3 > four
 test_hashtable_simple_fn(3) k12 > two
      test_trie_simple_fn(0) k1 > one
      test_trie_simple_fn(1) k12 > two
      test_trie_simple_fn(2) k3 > four
      test_trie_simple_fn(3) k34 > three
testobj.testkey = one
k1 > one
k34 > three
1: aaaa == aye
1: bbbb == bee
2: fffff == yum
2: ggggg == good
1: fffff == yum
1: ggggg == good
1: aaaa == aye
1: bbbb == bee
2: bbbb == bee
2: fffff == yum
1: ggggg == good
1: fffff == yum
1: aaaa == aye
1: bbbb == bee
2: bbbb == bee
2: fffff == yum
2: ggggg == good
1: fffff == yum
1: ggggg == good
1: aaaa == aye
1: aacc == yip
2: a.ac == nope
2: aaaa == aye
2: aacc == yip
2: abbb == bee
3: c == ----
3: cacc == nope
no dict/words - not testing
no dict/words - not testing
no dict/words - not testing
100%: Checks: 20, Failures: 0, Errors: 0
check_map.c:146:P:skiplist_simple:test_skiplist_simple:0: Passed
check_map.c:146:P:hashtable_simple:test_hashtable_simple:0: Passed
check_map.c:146:P:trie_simple:test_trie_simple:0: Passed
check_map.c:983:P:trie_partial_iterate:test_trie_partial_iterate:0: Passed
check_map.c:327:P:skiplist_remove:test_skiplist_remove:0: Passed
check_map.c:327:P:hashtable_remove:test_hashtable_remove:0: Passed
check_map.c:108:P:trie_notifications:test_trie_notifications:0: Passed
check_map.c:445:P:hash_notifications:test_hash_notifications:0: Passed
check_map.c:445:P:skiplist_notifications:test_skiplist_notifications:0: Passed
check_map.c:246:P:skiplist_search:test_skiplist_search:0: Passed
check_map.c:246:P:trie_search:test_trie_search:0: Passed
check_map.c:566:P:skiplist_traverse:test_skiplist_traverse:0: Passed
check_map.c:872:P:hashtable_traverse:test_hashtable_traverse:0: Passed
check_map.c:622:P:trie_traverse:test_trie_traverse:0: Passed
check_map.c:894:P:skiplist_load:test_skiplist_load:0: Passed
check_map.c:906:P:hashtable_load:test_hashtable_load:0: Passed
check_map.c:918:P:trie_load:test_trie_load:0: Passed
check_map.c:771:P:skiplist_accents:test_skiplist_accents:0: Passed
check_map.c:771:P:hashtable_accents:test_hashtable_accents:0: Passed
check_map.c:771:P:trie_accents:test_trie_accents:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/rb.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/rb.test
```

Exit: 0.

**Output:**

```text
Running suite(s): ringbuffer
100%: Checks: 4, Failures: 0, Errors: 0
check_rb.c:84:P:ring_buffer1:test_ring_buffer1:0: Passed
check_rb.c:125:P:ring_buffer2:test_ring_buffer2:0: Passed
check_rb.c:157:P:ring_buffer3:test_ring_buffer3:0: Passed
check_rb.c:186:P:ring_buffer4:test_ring_buffer4:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/sock_ipc_wrapper.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/sock_ipc_wrapper.test
```

Exit: 0.

**Output:**

```text
Running suite(s): socket
lib/check_ipc.c|1312| ENTERING test_ipc_us_connect_async_fn()
lib/ipc_socket.c|137| 0: getsockopt(4, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(4, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(5, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(5, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_setup.c|572|server[207] server name: test_ipc_us_connect_async_fn27CDbb87
stat called for /etc/libqb/force-filesystem-sockets
lib/loop_poll.c|367|server[207] grown poll array to 2 for FD 7
stat called for /etc/libqb/force-filesystem-sockets
lib/loop_poll.c|367|server[207] grown poll array to 3 for FD 8
lib/loop_poll.c|367| grown poll array to 2 for FD 4
lib/ipc_setup.c|739|server[207] IPC credentials authenticated (/dev/shm/qb-207-205-8-eGkAHF/qb)
lib/ipc_socket.c|790|server[207] connecting to client (/dev/shm/qb-207-205-8-eGkAHF/qb)
lib/ipc_socket.c|137|server[207] 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[207] 0: getsockopt(9, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137|server[207] 0: getsockopt(10, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158|server[207] 0: getsockopt(10, SO_RCVBUF, needed:131072) actual:212992
lib/loop_poll.c|367|server[207] grown poll array to 4 for FD 9
lib/loop_poll.c|367|server[207] grown poll array to 5 for FD 8
lib/ipc_socket.c|702|server[207] added 8 to poll loop (liveness)
lib/ipc_socket.c|137| 0: getsockopt(8, SO_SNDBUF, needed:131072) actual:212992
lib/ipc_socket.c|158| 0: getsockopt(8, SO_RCVBUF, needed:131072) actual:212992
lib/ipc_socket.c|137| 0: getsockopt(9, SO_SNDBUF, needed:131072) actual:212992
… 1385 output lines omitted here; the complete original log is linked below …
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-request-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-307-305-8-yHjU3A/qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-response-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/ringbuffer.c|302| ENTERING qb_rb_force_close()
lib/ringbuffer_helper.c|337| Free'ing ringbuffer: /dev/shm/qb-307-305-8-yHjU3A/qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header
lib/ringbuffer_helper.c|91| ENTERING my_posix_sem_destroy()
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-data: Permission denied (13)
lib/unix.c|349| Unlinking file at dir: qb-event-test_ipcc_truncate_when_unlink_fails_shm_fn27131bbff-header: Permission denied (13)
lib/check_ipc.c|2256| LEAVING test_ipcc_truncate_when_unlink_fails_shm_fn()
100%: Checks: 33, Failures: 0, Errors: 0
check_ipc.c:941:P:ipc_us_connect_async:test_ipc_us_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_us_getauth:test_ipc_txrx_us_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_us_timeout:test_ipc_txrx_us_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_soc:test_ipc_server_fail_soc:0: Passed
check_ipc.c:941:P:ipc_txrx_us_block:test_ipc_txrx_us_block:0: Passed
check_ipc.c:941:P:ipc_txrx_us_tmo:test_ipc_txrx_us_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_us:test_ipc_fc_us:0: Passed
check_ipc.c:941:P:ipc_exit_us:test_ipc_exit_us:0: Passed
check_ipc.c:941:P:ipc_dispatch_us:test_ipc_dispatch_us:0: Passed
check_ipc.c:941:P:ipc_stress_test_us:test_ipc_stress_test_us:0: Passed
check_ipc.c:941:P:ipc_bulk_events_us:test_ipc_bulk_events_us:0: Passed
check_ipc.c:941:P:ipc_event_on_created_us:test_ipc_event_on_created_us:0: Passed
check_ipc.c:1968:P:ipc_disconnect_after_created_us:test_ipc_disconnect_after_created_us:0: Passed
check_ipc.c:717:P:ipc_service_ref_count_us:test_ipc_service_ref_count_us:0: Passed
check_ipc.c:941:P:ipc_stress_connections_us:test_ipc_stress_connections_us:0: Passed
check_ipc.c:941:P:ipc_us_native_prio_dlock:test_ipc_us_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipc_shm_connect_async:test_ipc_shm_connect_async:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_getauth:test_ipc_txrx_shm_getauth:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_timeout:test_ipc_txrx_shm_timeout:0: Passed
check_ipc.c:941:P:ipc_server_fail_shm:test_ipc_server_fail_shm:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_block:test_ipc_txrx_shm_block:0: Passed
check_ipc.c:941:P:ipc_txrx_shm_tmo:test_ipc_txrx_shm_tmo:0: Passed
check_ipc.c:1156:P:ipc_fc_shm:test_ipc_fc_shm:0: Passed
check_ipc.c:941:P:ipc_dispatch_shm:test_ipc_dispatch_shm:0: Passed
check_ipc.c:941:P:ipc_stress_test_shm:test_ipc_stress_test_shm:0: Passed
check_ipc.c:941:P:ipc_bulk_events_shm:test_ipc_bulk_events_shm:0: Passed
check_ipc.c:941:P:ipc_exit_shm:test_ipc_exit_shm:0: Passed
check_ipc.c:941:P:ipc_event_on_created_shm:test_ipc_event_on_created_shm:0: Passed
check_ipc.c:2283:P:ipc_service_ref_count_shm:test_ipc_service_ref_count_shm:0: Passed
check_ipc.c:941:P:ipc_server_perms:test_ipc_server_perms:0: Passed
check_ipc.c:941:P:ipc_stress_connections_shm:test_ipc_stress_connections_shm:0: Passed
check_ipc.c:941:P:ipc_disp_shm_native_prio_dlock:test_ipc_disp_shm_native_prio_dlock:0: Passed
check_ipc.c:941:P:ipcc_truncate_when_unlink_fails_shm:test_ipcc_truncate_when_unlink_fails_shm:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/tlist.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/tlist.test
```

Exit: 0.

**Output:**

```text
Running suite(s): tlist
100%: Checks: 3, Failures: 0, Errors: 0
check_tlist.c:113:P:check_basic:test_check_basic:0: Passed
check_tlist.c:164:P:check_speed:test_check_speed:0: Passed
check_tlist.c:254:P:check_heap:test_check_heap:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

<details>
<summary>/usr/lib64/libqb/tests/util.test — Passed (exit 0)</summary>

**Command and arguments:**

```sh
/usr/lib64/libqb/tests/util.test
```

Exit: 0.

**Output:**

```text
Running suite(s): qb_util
[info] overwrite split 6 is 178978
[info] overwrite split 5 is 152912
[info] overwrite split 4 is 101333
[info] overwrite split 3 is 61067
[info] overwrite split 2 is 30844
[info] overwrite split 1 is 0
[info] normal split 2 is 63808
[info] normal split 1 is 43547
[info] normal split 0 is 33349
[info] normal split -1 is 0
100%: Checks: 2, Failures: 0, Errors: 0
check_util.c:87:P:check_overwrite:test_check_overwrite:0: Passed
check_util.c:143:P:check_normal:test_check_normal:0: Passed
```

The complete original output is retained in the profile archive linked in the appendix.

</details>

