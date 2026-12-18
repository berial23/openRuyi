# hdf5 — riscv64 commands and output

[Return to the reviewer report](README.md#test-results).

## Result coverage

| Final result | Entries | Recorded process output | Not executed |
|---|---:|---:|---:|
| Passed | 2 | 2 | 0 |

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201off.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  11.8 MiB/s |  23.4 MiB |  00m02s
Repositories loaded.
Package Arch    Version                       Repository        Size
Installing:
 hdf5   riscv64 0:2.2.0-5.1.nor.it20261201off @commandline   6.0 MiB
Installing dependencies:
 libaec riscv64 0:1.1.6-5.10.or               Base          72.6 KiB

Transaction Summary:
 Installing:         2 packages

Total size of inbound packages is 3 MiB. Need to download 36 KiB.
After this operation, 6 MiB extra will be used (install 6 MiB, remove 0 B).
[1/1] libaec-0:1.1.6-5.10.or.riscv64    100% |   2.1 MiB/s |  35.9 KiB |  00m00s
--------------------------------------------------------------------------------
[1/1] Total                             100% | 876.2 KiB/s |  35.9 KiB |  00m00s
Running transaction
[1/4] Verify package files              100% | 166.0   B/s |   2.0   B |  00m00s
[2/4] Prepare transaction               100% |  55.0   B/s |   2.0   B |  00m00s
[3/4] Installing libaec-0:1.1.6-5.10.or 100% |   2.9 MiB/s |  74.9 KiB |  00m00s
[4/4] Installing hdf5-0:2.2.0-5.1.nor.i 100% |  13.4 MiB/s |   6.0 MiB |  00m00s
Warning: skipped OpenPGP checks for 1 package from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5
```

Exit: 0.

```text
hdf5-2.2.0-5.1.nor.it20261201off.riscv64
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
libgomp 0:16.2.0-16.3.or.riscv64
hdf5 0:2.2.0-5.1.nor.it20261201off.riscv64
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
… 14 output lines omitted here; the complete original log is linked below …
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

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so.320'"'"'); print("HDF5 library load OK")'
```

Exit: 0.

```text
HDF5 library load OK
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/hdf5/riscv64/manifest.json).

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
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201on.riscv64.rpm /bundle/rpms/hdf5-devel-2.2.0-5.1.nor.it20261201on.riscv64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  15.9 MiB/s |  23.2 MiB |  00m01s
Repositories loaded.
Package                     Arch    Version                      Repository        Size
Upgrading:
 zlib-ng-compat             riscv64 0:2.3.3-10.11.or             Base         122.4 KiB
   replacing zlib-ng-compat riscv64 0:2.3.3-10.10.or             Base         122.4 KiB
Installing:
 hdf5                       riscv64 0:2.2.0-5.1.nor.it20261201on @commandline   9.2 MiB
 hdf5-devel                 riscv64 0:2.2.0-5.1.nor.it20261201on @commandline   2.3 MiB
Installing dependencies:
 cmake-filesystem           riscv64 0:4.4.5-19.3.or              Base           0.0   B
 libaec                     riscv64 0:1.1.6-5.10.or              Base          72.6 KiB
 libaec-devel               riscv64 0:1.1.6-5.10.or              Base           2.4 MiB
 libpkgconf8                riscv64 0:3.0.11-9.1.or              Base         102.4 KiB
 pkgconf                    riscv64 0:3.0.11-9.1.or              Base         203.0 KiB
 pkgconf-m4                 noarch  0:3.0.11-9.1.or              Base          14.3 KiB
 pkgconf-pkg-config         riscv64 0:3.0.11-9.1.or              Base           1.3 KiB
 zlib-ng-compat-devel       riscv64 0:2.3.3-10.11.or             Base           6.1 MiB

Transaction Summary:
 Installing:        10 packages
 Upgrading:          1 package
 Replacing:          1 package

Total size of inbound packages is 7 MiB. Need to download 2 MiB.
After this operation, 20 MiB extra will be used (install 20 MiB, remove 122 KiB).
[1/9] libaec-0:1.1.6-5.10.or.riscv64    100% |   1.5 MiB/s |  35.9 KiB |  00m00s
[2/9] cmake-filesystem-0:4.4.5-19.3.or. 100% | 603.6 KiB/s |  12.7 KiB |  00m00s
[3/9] pkgconf-pkg-config-0:3.0.11-9.1.o 100% | 456.2 KiB/s |   9.1 KiB |  00m00s
[4/9] libaec-devel-0:1.1.6-5.10.or.risc 100% |   6.7 MiB/s | 390.4 KiB |  00m00s
[5/9] pkgconf-0:3.0.11-9.1.or.riscv64   100% |   2.8 MiB/s | 105.0 KiB |  00m00s
[6/9] pkgconf-m4-0:3.0.11-9.1.or.noarch 100% | 647.2 KiB/s |  14.2 KiB |  00m00s
[7/9] libpkgconf8-0:3.0.11-9.1.or.riscv 100% |   2.0 MiB/s |  58.7 KiB |  00m00s
[8/9] zlib-ng-compat-0:2.3.3-10.11.or.r 100% |   3.3 MiB/s |  83.4 KiB |  00m00s
[9/9] zlib-ng-compat-devel-0:2.3.3-10.1 100% |   9.2 MiB/s |   1.8 MiB |  00m00s
--------------------------------------------------------------------------------
[9/9] Total                             100% |   9.8 MiB/s |   2.5 MiB |  00m00s
Running transaction
[ 1/14] Verify package files            100% | 305.0   B/s |  11.0   B |  00m00s
[ 2/14] Prepare transaction             100% | 250.0   B/s |  12.0   B |  00m00s
[ 3/14] Installing cmake-filesystem-0:4 100% | 180.8 KiB/s |   9.9 KiB |  00m00s
[ 4/14] Upgrading zlib-ng-compat-0:2.3. 100% |   2.6 MiB/s | 123.9 KiB |  00m00s
[ 5/14] Installing libaec-0:1.1.6-5.10. 100% |   2.6 MiB/s |  74.9 KiB |  00m00s
[ 6/14] Installing hdf5-0:2.2.0-5.1.nor 100% | 106.3 MiB/s |   9.3 MiB |  00m00s
[ 7/14] Installing libaec-devel-0:1.1.6 100% |  84.8 MiB/s |   2.4 MiB |  00m00s
[ 8/14] Installing libpkgconf8-0:3.0.11 100% |   4.8 MiB/s | 103.5 KiB |  00m00s
[ 9/14] Installing pkgconf-0:3.0.11-9.1 100% |   6.5 MiB/s | 207.5 KiB |  00m00s
[10/14] Installing pkgconf-m4-0:3.0.11- 100% | 841.1 KiB/s |  15.1 KiB |  00m00s
[11/14] Installing pkgconf-pkg-config-0 100% | 110.0 KiB/s |   2.2 KiB |  00m00s
[12/14] Installing zlib-ng-compat-devel 100% | 141.8 MiB/s |   6.1 MiB |  00m00s
[13/14] Installing hdf5-devel-0:2.2.0-5 100% |  42.8 MiB/s |   2.3 MiB |  00m00s
[14/14] Removing zlib-ng-compat-0:2.3.3 100% |  11.0   B/s |  10.0   B |  00m01s
Warning: skipped OpenPGP checks for 2 packages from repository: @commandline
Complete!
```

#### installed-nevra

```sh
rpm -q --qf '%{NAME}-%{VERSION}-%{RELEASE}.%{ARCH}
' hdf5 hdf5-devel
```

Exit: 0.

```text
hdf5-2.2.0-5.1.nor.it20261201on.riscv64
hdf5-devel-2.2.0-5.1.nor.it20261201on.riscv64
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
libgomp 0:16.2.0-16.3.or.riscv64
libaec 0:1.1.6-5.10.or.riscv64
hdf5 0:2.2.0-5.1.nor.it20261201on.riscv64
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
… 22 output lines omitted here; the complete original log is linked below …
pkgconf 0:3.0.11-9.1.or.riscv64
pkgconf-pkg-config 0:3.0.11-9.1.or.riscv64
zlib-ng-compat-devel 0:2.3.3-10.11.or.riscv64
libassuan 0:3.0.2-6.2.or.riscv64
fmt 0:12.1.0-7.10.or.riscv64
gmp 0:6.3.0-3.36.or.riscv64
bash 0:5.3.3-9.3.or.riscv64
bzip2 0:1.0.8-3.28.or.riscv64
zstd 0:1.5.7-5.5.or.riscv64
mpdecimal 0:4.0.1-5.2.or.riscv64
libsolv 0:0.7.37-10.19.or.riscv64
rpm-config-openruyi 0:20251216-41.1.or.noarch
hdf5-devel 0:2.2.0-5.1.nor.it20261201on.riscv64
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
libksba 0:1.8.1-6.2.or.riscv64
```

#### owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/h5_api_test /usr/bin/testhdf5 /usr/lib64/libhdf5_test.so /usr/lib64/libhdf5_test.so.320 /usr/lib64/libhdf5_test.so.320.2.0
```

Exit: 0.

```text
hdf5
hdf5
hdf5-devel
hdf5
hdf5
```

#### rpm-verify

```sh
rpm -V hdf5 hdf5-devel
```

Exit: 0.

```text

```

#### smoke-0

```sh
python3 -c 'import ctypes; ctypes.CDLL('"'"'/usr/lib64/libhdf5.so'"'"'); print("HDF5 library load OK")'
```

Exit: 0.

```text
HDF5 library load OK
```

#### inventory-owners-000

```sh
rpm -qf --qf '%{NAME}
' /usr/bin/h5_api_test /usr/bin/testhdf5 /usr/lib64/libhdf5_test.so /usr/lib64/libhdf5_test.so.320 /usr/lib64/libhdf5_test.so.320.2.0
```

Exit: 0.

```text
hdf5
hdf5
hdf5-devel
hdf5
hdf5
```

#### inventory-rpm-integrity

```sh
rpm -V hdf5 hdf5-devel
```

Exit: 0.

```text

```

#### test-0000

```sh
/usr/bin/testhdf5
```

Exit: 0.

```text

For help use: /usr/bin/testhdf5 -help
Linked with hdf5 version 2.2 release 0
Testing  -- Configure definitions (config) 
Testing  -- H5system routines (h5system) 
Testing  -- Encoding/decoding metadata (metadata) 
Testing  -- Checksum algorithm (checksum) 
Testing  -- Skip Lists (skiplist) 
Testing  -- Reference Counted Strings (refstr) 
Testing  -- Low-Level File I/O (file) 
Testing  -- Generic Object Functions (objects) 
Testing  -- Dataspaces (h5s) 
Testing  -- Dataspace coordinates (coords) 
Testing  -- Shared Object Header Messages (sohm) 
Testing  -- Attributes (attr) 
Testing  -- Selections (select) 
Testing deserialization of malformed serialized selections             PASSED
Testing serialization of hyperslab selection on a scalar extent        PASSED
Testing  -- Time Datatypes (time) 
Testing  -- Deprecated References (ref_deprec) 
Testing  -- References (ref) 
Testing  -- Variable-Length Datatypes (vltypes) 
Testing  -- Variable-Length Strings (vlstrings) 
Testing  -- Group & Attribute Iteration (iterate) 
Testing  -- Array Datatypes (array) 
Testing  -- Generic Properties (genprop) 
Testing  -- UTF-8 Encoding (unicode) 
Testing  -- User-Created Identifiers (id) 
Testing  -- Miscellaneous (misc) 


All tests were successful. 
```

#### test-0001

```sh
/usr/bin/h5_api_test
```

Exit: 0.

```text

For help use: /usr/bin/h5_api_test -help
Linked with hdf5 version 2.2 release 0
No VOL connector selected; using native VOL connector
Running API tests with VOL connector 'native' and info string ''

Test parameters:
  - Test file name: 'H5_api_test.h5'
  - Test seed: 1797437790

Creating container file for tests
    created container file
    created container group for Group tests
    created container group for Attribute tests
    created container group for Dataset tests
    created container group for Datatype tests
    created container group for Link tests
    created container group for Object tests
    created container group for Miscellaneous tests

**********************************************
*                                            *
*               API File Tests               *
*                                            *
… 3806 output lines omitted here; the complete original log is linked below …
Testing H5Oclose invalid objects                                      
  Testing test setup                                                   PASSED
  Testing H5Oclose with an invalid object - file                       PASSED
  Testing H5Oclose with an invalid object - property list              PASSED
  Testing H5Oclose with an invalid object - data space                 PASSED
  Testing H5Oclose with an invalid object - attribute                  PASSED
  Testing test cleanup                                                 PASSED
Testing H5Oflush                                                       -SKIP-
Testing H5Oflush with invalid parameters                               -SKIP-
Testing H5Orefresh                                                     -SKIP-
Testing H5Orefresh with invalid parameters                             -SKIP-

**********************************************
*                                            *
*          API Miscellaneous Tests           *
*                                            *
**********************************************

Testing opening a link without a leading slash                         PASSED
Testing object creation by absolute path                              
  Testing test setup                                                   PASSED
  Testing creation of group using absolute pathname                    PASSED
  Testing creation of dataset using absolute pathname                  PASSED
  Testing creation of committed datatype using absolute pathname       PASSED
  Testing test cleanup                                                 PASSED
Testing absolute vs. relative pathnames                               
  Testing test setup                                                   PASSED
  Testing dataset creation by absolute path from root group            PASSED
  Testing dataset creation by absolute path from non-root group        PASSED
  Testing dataset creation by relative path from root group            -SKIP-
  Testing dataset creation by relative path from non-root group        PASSED
  Testing dataset creation by path with leading '.' from root group    PASSED
  Testing dataset creation by path with leading '.' from non-root group PASSED
  Testing test cleanup                                                 PASSED
Testing creating objects with "." as the name                         
  Testing test setup                                                   PASSED
  Testing invalid creation of group with '.' as name                   PASSED
  Testing invalid creation of dataset with '.' as name                 PASSED
  Testing invalid creation of committed datatype with '.' as name      PASSED
  Testing test cleanup                                                 PASSED
Testing usage of '{', '}' and '\"' symbols in compound field name      PASSED
Testing double init/term correctness                                   -SKIP-

Deleting container file for tests

1081/1142 (94.66%) API tests passed with VOL connector 'native'
0/1142 (0.00%) API tests did not pass with VOL connector 'native'
62/1142 (5.43%) API tests were skipped with VOL connector 'native'
```

</details>

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/hdf5/riscv64-tests-on/manifest.json).

## tests ON — passed entries

<details>
<summary>h5_api_test — Passed (exit 0)</summary>

Environment:

```json
{
  "srcdir": "/tmp/hdf5-source-data"
}
```

**Command and arguments:**

```sh
/usr/bin/h5_api_test
```

Exit: 0.

**Output:**

```text

For help use: /usr/bin/h5_api_test -help
Linked with hdf5 version 2.2 release 0
No VOL connector selected; using native VOL connector
Running API tests with VOL connector 'native' and info string ''

Test parameters:
  - Test file name: 'H5_api_test.h5'
  - Test seed: 1797437790

Creating container file for tests
    created container file
    created container group for Group tests
    created container group for Attribute tests
    created container group for Dataset tests
    created container group for Datatype tests
    created container group for Link tests
    created container group for Object tests
    created container group for Miscellaneous tests

**********************************************
*                                            *
*               API File Tests               *
*                                            *
… 3806 output lines omitted here; the complete original log is linked below …
Testing H5Oclose invalid objects                                      
  Testing test setup                                                   PASSED
  Testing H5Oclose with an invalid object - file                       PASSED
  Testing H5Oclose with an invalid object - property list              PASSED
  Testing H5Oclose with an invalid object - data space                 PASSED
  Testing H5Oclose with an invalid object - attribute                  PASSED
  Testing test cleanup                                                 PASSED
Testing H5Oflush                                                       -SKIP-
Testing H5Oflush with invalid parameters                               -SKIP-
Testing H5Orefresh                                                     -SKIP-
Testing H5Orefresh with invalid parameters                             -SKIP-

**********************************************
*                                            *
*          API Miscellaneous Tests           *
*                                            *
**********************************************

Testing opening a link without a leading slash                         PASSED
Testing object creation by absolute path                              
  Testing test setup                                                   PASSED
  Testing creation of group using absolute pathname                    PASSED
  Testing creation of dataset using absolute pathname                  PASSED
  Testing creation of committed datatype using absolute pathname       PASSED
  Testing test cleanup                                                 PASSED
Testing absolute vs. relative pathnames                               
  Testing test setup                                                   PASSED
  Testing dataset creation by absolute path from root group            PASSED
  Testing dataset creation by absolute path from non-root group        PASSED
  Testing dataset creation by relative path from root group            -SKIP-
  Testing dataset creation by relative path from non-root group        PASSED
  Testing dataset creation by path with leading '.' from root group    PASSED
  Testing dataset creation by path with leading '.' from non-root group PASSED
  Testing test cleanup                                                 PASSED
Testing creating objects with "." as the name                         
  Testing test setup                                                   PASSED
  Testing invalid creation of group with '.' as name                   PASSED
  Testing invalid creation of dataset with '.' as name                 PASSED
  Testing invalid creation of committed datatype with '.' as name      PASSED
  Testing test cleanup                                                 PASSED
Testing usage of '{', '}' and '\"' symbols in compound field name      PASSED
Testing double init/term correctness                                   -SKIP-

Deleting container file for tests

1081/1142 (94.66%) API tests passed with VOL connector 'native'
0/1142 (0.00%) API tests did not pass with VOL connector 'native'
62/1142 (5.43%) API tests were skipped with VOL connector 'native'
```

The complete original output is retained in the profile archive linked in the appendix.

Tap:

```json
{
  "pass": 0,
  "fail": 0,
  "skip": 0
}
```

</details>

<details>
<summary>testhdf5 — Passed (exit 0)</summary>

Environment:

```json
{
  "srcdir": "/tmp/hdf5-source-data"
}
```

**Command and arguments:**

```sh
/usr/bin/testhdf5
```

Exit: 0.

**Output:**

```text

For help use: /usr/bin/testhdf5 -help
Linked with hdf5 version 2.2 release 0
Testing  -- Configure definitions (config) 
Testing  -- H5system routines (h5system) 
Testing  -- Encoding/decoding metadata (metadata) 
Testing  -- Checksum algorithm (checksum) 
Testing  -- Skip Lists (skiplist) 
Testing  -- Reference Counted Strings (refstr) 
Testing  -- Low-Level File I/O (file) 
Testing  -- Generic Object Functions (objects) 
Testing  -- Dataspaces (h5s) 
Testing  -- Dataspace coordinates (coords) 
Testing  -- Shared Object Header Messages (sohm) 
Testing  -- Attributes (attr) 
Testing  -- Selections (select) 
Testing deserialization of malformed serialized selections             PASSED
Testing serialization of hyperslab selection on a scalar extent        PASSED
Testing  -- Time Datatypes (time) 
Testing  -- Deprecated References (ref_deprec) 
Testing  -- References (ref) 
Testing  -- Variable-Length Datatypes (vltypes) 
Testing  -- Variable-Length Strings (vlstrings) 
Testing  -- Group & Attribute Iteration (iterate) 
Testing  -- Array Datatypes (array) 
Testing  -- Generic Properties (genprop) 
Testing  -- UTF-8 Encoding (unicode) 
Testing  -- User-Created Identifiers (id) 
Testing  -- Miscellaneous (misc) 


All tests were successful. 
```

The complete original output is retained in the profile archive linked in the appendix.

Tap:

```json
{
  "pass": 0,
  "fail": 0,
  "skip": 0
}
```

</details>

