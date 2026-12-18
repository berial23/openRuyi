# hdf5 — x86_64 commands and output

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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
curl 0:8.23.0-14.2.or.x86_64
libpsl 0:0.21.5-4.135.or.x86_64
gpgme 0:2.3.1-8.2.or.x86_64
sdbus-cpp 0:2.1.0-4.46.or.x86_64
lua 0:5.4.8-6.76.or.x86_64
… 9 output lines omitted here; the complete original log is linked below …
libksba 0:1.8.1-6.3.or.x86_64
openssl 0:4.1.0-22.20.or.x86_64
expat 0:2.11.0-16.2.or.x86_64
gnupg 0:2.5.24-17.3.or.x86_64
sed 0:4.9-3.115.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
openruyi-repos 0:4-6.3.or.x86_64
publicsuffix-list 0:20260701-6.10.or.x86_64
openruyi-release 0:2-11.10.or.x86_64
setup 0:2.15-11.33.or.noarch
filesystem 0:3.18-16.19.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libgcc-s 0:16.2.0-16.23.or.x86_64
libstdc++ 0:16.2.0-16.23.or.x86_64
libgpg-error 0:1.61-6.4.or.x86_64
ncurses 0:6.5-9.48.or.x86_64
bash 0:5.3.3-9.5.or.x86_64
bzip2 0:1.0.8-3.126.or.x86_64
zstd 0:1.5.7-5.13.or.x86_64
readline 0:8.3-5.76.or.x86_64
xz 0:5.8.4-7.5.or.x86_64
libxml2 0:2.14.5-8.71.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libassuan 0:3.0.2-6.3.or.x86_64
fmt 0:12.1.0-7.19.or.x86_64
gmp 0:6.3.0-3.109.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libunistring 0:1.4.2-6.12.or.x86_64
libidn2 0:2.3.8-6.9.or.x86_64
systemd-libs 0:262.2-29.10.or.x86_64
nettle 0:3.10.2-3.106.or.x86_64
libgcrypt 0:1.12.4-5.3.or.x86_64
attr 0:2.6.0-9.3.or.x86_64
acl 0:2.3.2-10.76.or.x86_64
json-c 0:0.19-8.19.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201off.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.6 MiB/s |  23.8 MiB |  00m01s
Repositories loaded.
Package Arch   Version                       Repository        Size
Installing:
 hdf5   x86_64 0:2.2.0-5.1.nor.it20261201off @commandline   6.7 MiB
Installing dependencies:
 libaec x86_64 0:1.1.6-5.20.or               Base          93.1 KiB

Transaction Summary:
 Installing:         2 packages

Total size of inbound packages is 3 MiB. Need to download 37 KiB.
After this operation, 7 MiB extra will be used (install 7 MiB, remove 0 B).
[1/1] libaec-0:1.1.6-5.20.or.x86_64     100% | 235.3 KiB/s |  36.7 KiB |  00m00s
--------------------------------------------------------------------------------
[1/1] Total                             100% | 149.2 KiB/s |  36.7 KiB |  00m00s
Running transaction
[1/4] Verify package files              100% | 153.0   B/s |   2.0   B |  00m00s
[2/4] Prepare transaction               100% |  43.0   B/s |   2.0   B |  00m00s
[3/4] Installing libaec-0:1.1.6-5.20.or 100% |   6.7 MiB/s |  95.3 KiB |  00m00s
[4/4] Installing hdf5-0:2.2.0-5.1.nor.i 100% |  34.8 MiB/s |   6.8 MiB |  00m00s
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
hdf5-2.2.0-5.1.nor.it20261201off.x86_64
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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
libaec 0:1.1.6-5.20.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
curl 0:8.23.0-14.2.or.x86_64
libpsl 0:0.21.5-4.135.or.x86_64
gpgme 0:2.3.1-8.2.or.x86_64
sdbus-cpp 0:2.1.0-4.46.or.x86_64
… 11 output lines omitted here; the complete original log is linked below …
openssl 0:4.1.0-22.20.or.x86_64
expat 0:2.11.0-16.2.or.x86_64
gnupg 0:2.5.24-17.3.or.x86_64
sed 0:4.9-3.115.or.x86_64
hdf5 0:2.2.0-5.1.nor.it20261201off.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
openruyi-repos 0:4-6.3.or.x86_64
publicsuffix-list 0:20260701-6.10.or.x86_64
openruyi-release 0:2-11.10.or.x86_64
setup 0:2.15-11.33.or.noarch
filesystem 0:3.18-16.19.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libgcc-s 0:16.2.0-16.23.or.x86_64
libstdc++ 0:16.2.0-16.23.or.x86_64
libgpg-error 0:1.61-6.4.or.x86_64
ncurses 0:6.5-9.48.or.x86_64
bash 0:5.3.3-9.5.or.x86_64
bzip2 0:1.0.8-3.126.or.x86_64
zstd 0:1.5.7-5.13.or.x86_64
readline 0:8.3-5.76.or.x86_64
xz 0:5.8.4-7.5.or.x86_64
libxml2 0:2.14.5-8.71.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libassuan 0:3.0.2-6.3.or.x86_64
fmt 0:12.1.0-7.19.or.x86_64
gmp 0:6.3.0-3.109.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libunistring 0:1.4.2-6.12.or.x86_64
libidn2 0:2.3.8-6.9.or.x86_64
systemd-libs 0:262.2-29.10.or.x86_64
nettle 0:3.10.2-3.106.or.x86_64
libgcrypt 0:1.12.4-5.3.or.x86_64
attr 0:2.6.0-9.3.or.x86_64
acl 0:2.3.2-10.76.or.x86_64
json-c 0:0.19-8.19.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/hdf5/x86_64/manifest.json).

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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
curl 0:8.23.0-14.2.or.x86_64
libpsl 0:0.21.5-4.135.or.x86_64
gpgme 0:2.3.1-8.2.or.x86_64
sdbus-cpp 0:2.1.0-4.46.or.x86_64
lua 0:5.4.8-6.76.or.x86_64
… 9 output lines omitted here; the complete original log is linked below …
libksba 0:1.8.1-6.3.or.x86_64
openssl 0:4.1.0-22.20.or.x86_64
expat 0:2.11.0-16.2.or.x86_64
gnupg 0:2.5.24-17.3.or.x86_64
sed 0:4.9-3.115.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
openruyi-repos 0:4-6.3.or.x86_64
publicsuffix-list 0:20260701-6.10.or.x86_64
openruyi-release 0:2-11.10.or.x86_64
setup 0:2.15-11.33.or.noarch
filesystem 0:3.18-16.19.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libgcc-s 0:16.2.0-16.23.or.x86_64
libstdc++ 0:16.2.0-16.23.or.x86_64
libgpg-error 0:1.61-6.4.or.x86_64
ncurses 0:6.5-9.48.or.x86_64
bash 0:5.3.3-9.5.or.x86_64
bzip2 0:1.0.8-3.126.or.x86_64
zstd 0:1.5.7-5.13.or.x86_64
readline 0:8.3-5.76.or.x86_64
xz 0:5.8.4-7.5.or.x86_64
libxml2 0:2.14.5-8.71.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libassuan 0:3.0.2-6.3.or.x86_64
fmt 0:12.1.0-7.19.or.x86_64
gmp 0:6.3.0-3.109.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libunistring 0:1.4.2-6.12.or.x86_64
libidn2 0:2.3.8-6.9.or.x86_64
systemd-libs 0:262.2-29.10.or.x86_64
nettle 0:3.10.2-3.106.or.x86_64
libgcrypt 0:1.12.4-5.3.or.x86_64
attr 0:2.6.0-9.3.or.x86_64
acl 0:2.3.2-10.76.or.x86_64
json-c 0:0.19-8.19.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
```

#### install

```sh
dnf -y --setopt=install_weak_deps=False --setopt=localpkg_gpgcheck=False --setopt=optional_metadata_types=filelists --refresh install /bundle/rpms/hdf5-2.2.0-5.1.nor.it20261201on.x86_64.rpm /bundle/rpms/hdf5-devel-2.2.0-5.1.nor.it20261201on.x86_64.rpm
```

Exit: 0.

```text
Updating and loading repositories:
 openruyi Base                          100% |  16.0 MiB/s |  23.8 MiB |  00m01s
Repositories loaded.
Package               Arch   Version                      Repository        Size
Installing:
 hdf5                 x86_64 0:2.2.0-5.1.nor.it20261201on @commandline  10.4 MiB
 hdf5-devel           x86_64 0:2.2.0-5.1.nor.it20261201on @commandline   2.3 MiB
Installing dependencies:
 cmake-filesystem     x86_64 0:4.4.5-19.4.or              Base           0.0   B
 libaec               x86_64 0:1.1.6-5.20.or              Base          93.1 KiB
 libaec-devel         x86_64 0:1.1.6-5.20.or              Base         690.6 KiB
 libpkgconf8          x86_64 0:3.0.11-9.2.or              Base         114.6 KiB
 pkgconf              x86_64 0:3.0.11-9.2.or              Base         235.2 KiB
 pkgconf-m4           noarch 0:3.0.11-9.2.or              Base          14.3 KiB
 pkgconf-pkg-config   x86_64 0:3.0.11-9.2.or              Base           1.3 KiB
 zlib-ng-compat-devel x86_64 0:2.3.3-10.61.or             Base           2.8 MiB

Transaction Summary:
 Installing:        10 packages

Total size of inbound packages is 7 MiB. Need to download 2 MiB.
After this operation, 16 MiB extra will be used (install 16 MiB, remove 0 B).
[1/8] libaec-0:1.1.6-5.20.or.x86_64     100% | 262.2 KiB/s |  36.7 KiB |  00m00s
[2/8] cmake-filesystem-0:4.4.5-19.4.or. 100% |  88.9 KiB/s |  12.6 KiB |  00m00s
[3/8] pkgconf-pkg-config-0:3.0.11-9.2.o 100% | 239.2 KiB/s |   9.1 KiB |  00m00s
[4/8] pkgconf-0:3.0.11-9.2.or.x86_64    100% |   1.2 MiB/s | 105.1 KiB |  00m00s
[5/8] libaec-devel-0:1.1.6-5.20.or.x86_ 100% | 993.6 KiB/s | 256.3 KiB |  00m00s
[6/8] pkgconf-m4-0:3.0.11-9.2.or.noarch 100% | 394.5 KiB/s |  14.2 KiB |  00m00s
[7/8] libpkgconf8-0:3.0.11-9.2.or.x86_6 100% |   1.4 MiB/s |  60.2 KiB |  00m00s
[8/8] zlib-ng-compat-devel-0:2.3.3-10.6 100% |   3.6 MiB/s |   1.7 MiB |  00m00s
--------------------------------------------------------------------------------
[8/8] Total                             100% |   3.1 MiB/s |   2.2 MiB |  00m01s
Running transaction
[ 1/12] Verify package files            100% | 217.0   B/s |  10.0   B |  00m00s
[ 2/12] Prepare transaction             100% | 181.0   B/s |  10.0   B |  00m00s
[ 3/12] Installing cmake-filesystem-0:4 100% | 382.4 KiB/s |   9.9 KiB |  00m00s
[ 4/12] Installing libaec-0:1.1.6-5.20. 100% |   5.8 MiB/s |  95.3 KiB |  00m00s
[ 5/12] Installing hdf5-0:2.2.0-5.1.nor 100% | 134.6 MiB/s |  10.4 MiB |  00m00s
[ 6/12] Installing libaec-devel-0:1.1.6 100% |  45.1 MiB/s | 692.7 KiB |  00m00s
[ 7/12] Installing libpkgconf8-0:3.0.11 100% |   8.7 MiB/s | 115.8 KiB |  00m00s
[ 8/12] Installing pkgconf-0:3.0.11-9.2 100% |  10.2 MiB/s | 239.7 KiB |  00m00s
[ 9/12] Installing pkgconf-m4-0:3.0.11- 100% |   1.8 MiB/s |  15.1 KiB |  00m00s
[10/12] Installing pkgconf-pkg-config-0 100% | 156.8 KiB/s |   2.2 KiB |  00m00s
[11/12] Installing zlib-ng-compat-devel 100% |  86.1 MiB/s |   2.8 MiB |  00m00s
[12/12] Installing hdf5-devel-0:2.2.0-5 100% |   6.9 MiB/s |   2.3 MiB |  00m00s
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
hdf5-2.2.0-5.1.nor.it20261201on.x86_64
hdf5-devel-2.2.0-5.1.nor.it20261201on.x86_64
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
libcap 0:2.78-9.15.or.x86_64
libeconf 0:0.7.8-4.140.or.x86_64
libaec 0:1.1.6-5.20.or.x86_64
p11-kit 0:0.26.5-10.81.or.x86_64
libuuid 0:2.42.4-17.11.or.x86_64
glib 0:2.90.2-19.4.or.x86_64
libblkid 0:2.42.4-17.11.or.x86_64
zlib-ng-compat-devel 0:2.3.3-10.61.or.x86_64
libmount 0:2.42.4-17.11.or.x86_64
libpkgconf8 0:3.0.11-9.2.or.x86_64
gnutls-libs 0:3.8.13-11.57.or.x86_64
tzdata 0:2026f-10.3.or.x86_64
coreutils 0:9.11-13.81.or.x86_64
jitterentropy 0:3.6.3-3.107.or.x86_64
pinentry 0:1.3.2-5.18.or.x86_64
libgomp 0:16.2.0-16.23.or.x86_64
lz4 0:1.10.0-8.77.or.x86_64
nghttp2 0:1.69.0-8.76.or.x86_64
findutils 0:4.10.0-3.108.or.x86_64
libaec-devel 0:1.1.6-5.20.or.x86_64
ca-certificates 0:20251015-3.115.or.x86_64
curl 0:8.23.0-14.2.or.x86_64
… 19 output lines omitted here; the complete original log is linked below …
gnupg 0:2.5.24-17.3.or.x86_64
sed 0:4.9-3.115.or.x86_64
hdf5 0:2.2.0-5.1.nor.it20261201on.x86_64
pkgconf-pkg-config 0:3.0.11-9.2.or.x86_64
libarchive 0:3.8.9-9.6.or.x86_64
libsmartcols 0:2.42.4-17.11.or.x86_64
npth 0:1.8-5.3.or.x86_64
popt 0:1.19-5.3.or.x86_64
rpm 0:6.1.0-24.2.or.x86_64
rpm-config-openruyi 0:20251216-43.1.or.noarch
python3-libs 0:3.15.2-18.10.or.x86_64
mpdecimal 0:4.0.1-5.3.or.x86_64
dnf5 0:5.4.9.0-15.1.or.x86_64
python3 0:3.15.2-18.10.or.x86_64
cmake-filesystem 0:4.4.5-19.4.or.x86_64
openruyi-repos 0:4-6.3.or.x86_64
publicsuffix-list 0:20260701-6.10.or.x86_64
openruyi-release 0:2-11.10.or.x86_64
setup 0:2.15-11.33.or.noarch
filesystem 0:3.18-16.19.or.x86_64
glibc 0:2.44+git20261107.c5c6fc6f449d-26.20.or.x86_64
zlib-ng-compat 0:2.3.3-10.61.or.x86_64
libgcc-s 0:16.2.0-16.23.or.x86_64
libstdc++ 0:16.2.0-16.23.or.x86_64
libgpg-error 0:1.61-6.4.or.x86_64
ncurses 0:6.5-9.48.or.x86_64
bash 0:5.3.3-9.5.or.x86_64
bzip2 0:1.0.8-3.126.or.x86_64
zstd 0:1.5.7-5.13.or.x86_64
readline 0:8.3-5.76.or.x86_64
xz 0:5.8.4-7.5.or.x86_64
libxml2 0:2.14.5-8.71.or.x86_64
pcre2 0:10.49-15.21.or.x86_64
libselinux 0:3.10-8.94.or.x86_64
sqlite 0:3.54.1-11.4.or.x86_64
libassuan 0:3.0.2-6.3.or.x86_64
fmt 0:12.1.0-7.19.or.x86_64
gmp 0:6.3.0-3.109.or.x86_64
libffi 0:3.8.0-8.11.or.x86_64
libunistring 0:1.4.2-6.12.or.x86_64
libidn2 0:2.3.8-6.9.or.x86_64
systemd-libs 0:262.2-29.10.or.x86_64
nettle 0:3.10.2-3.106.or.x86_64
libgcrypt 0:1.12.4-5.3.or.x86_64
attr 0:2.6.0-9.3.or.x86_64
acl 0:2.3.2-10.76.or.x86_64
json-c 0:0.19-8.19.or.x86_64
libtasn1 0:4.21.0-6.87.or.x86_64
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
  - Test seed: 1797440326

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

[Build/source/RPM identity manifest](https://github.com/berial23/openRuyi/blob/1beb4895c2bbeafb83c872aa8330ac07c8b64db9/artifacts/pr-ready-10-20261218/builds/hdf5/x86_64-tests-on/manifest.json).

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
  - Test seed: 1797440326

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

